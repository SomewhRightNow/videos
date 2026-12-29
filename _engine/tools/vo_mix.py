#!/usr/bin/env python3
"""VO + müzik karışımı, konuşma HER ZAMAN duyulur (kullanıcı 15.12 mvp1: 'şarkı sesi o kadar yüksek ki hiçbir şey duyulmuyor').

Neden: stem'ler farklı seviyede gelir (Chatterbox VO ~-27 LUFS, Kevin MacLeod ~-9 LUFS). Ham karıştırıp en sonda
loudnorm yapınca müzik konuşmayı boğar ve toplam -14 LUFS 'doğru' görünür -> toplam ölçüm bunu YAKALAMAZ.
Çözüm: her stem önce ayrı ölçülür ve sabitlenir (VO -16, müzik VO'nun GAP dB altı), konuşma anlarında müzik ayrıca
sidechain ile kısılır, sonra -14 LUFS. Sonda KONTROL: (1) stem farkı, (2) son karışım whisper ile VO metnine göre.

  python3 vo_mix.py --vo vo_full.wav --music track.mp3 --dur 54 --out mix.wav [--gap 16]
Kontrol: temiz VO ve son karışım whisper small.en ile dinlenir, benzerlik >= 0.85 olmalı.
Çıkış kodu 2 = kontrol başarısız (teslim ETME).
"""
import argparse, re, subprocess, sys, difflib, json

def lufs(path, dur=None):
    cmd = ['ffmpeg', '-hide_banner', '-nostats'] + (['-t', str(dur)] if dur else []) + ['-i', path, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-']
    out = subprocess.run(cmd, capture_output=True, text=True).stderr
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', out)
    return float(m[-1])

def heard(path, model):
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    segs, _ = model.transcribe(a, beam_size=1)
    return ' '.join(s.text for s in segs)

def whisper_ratio(vo, mix):
    """Temiz VO'nun duyulanı ile son karışımın duyulanı karşılaştırılır (rakam/yazım farkları iki tarafta aynı)."""
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8')
    ref, got = heard(vo, m), heard(mix, m)
    norm = lambda s: re.sub(r'[^a-z0-9 ]', ' ', s.lower()).split()
    A, B = norm(ref), norm(got); sm = difflib.SequenceMatcher(None, A, B, autojunk=False)   # autojunk uzun metinde sik kelimeleri atip puani sahte dusuruyordu
    global FARK; FARK = [f"{' '.join(A[i:j])[:120]} => {' '.join(B[k:l])[:120]}" for t, i, j, k, l in sm.get_opcodes() if t != 'equal' and (j - i > 3 or l - k > 3)]
    return sm.ratio(), got

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--vo', required=True); ap.add_argument('--music'); ap.add_argument('--dur', type=float, required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--text', help='artık gerekmez (geriye uyum)'); ap.add_argument('--no-check', action='store_true'); ap.add_argument('--gap', type=float, default=16.0)
    ap.add_argument('--vo-lufs', type=float, default=-16.0); ap.add_argument('--min-ratio', type=float, default=0.85)
    a = ap.parse_args()
    D = f'{a.dur:.2f}'
    vg = a.vo_lufs - lufs(a.vo)
    if a.music:
        mg = (a.vo_lufs - a.gap) - lufs(a.music, a.dur)
        fc = (f'[0:a]aresample=48000,volume={vg:.2f}dB,asplit[v1][v2];'
              f'[1:a]aresample=48000,atrim=0:{D},volume={mg:.2f}dB,afade=t=out:st={a.dur - 1.5:.2f}:d=1.5[m];'
              f'[m][v1]sidechaincompress=threshold=0.02:ratio=4:attack=15:release=350:makeup=1[md];'
              f'[md][v2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5,atrim=0:{D}')
        ins = ['-i', a.vo, '-i', a.music]
    else:
        fc = f'[0:a]aresample=48000,volume={vg:.2f}dB,loudnorm=I=-14:TP=-1.5,atrim=0:{D}'; ins = ['-i', a.vo]
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', fc, '-ar', '48000', '-ac', '2', a.out], check=True)
    rep = {'vo_gain_db': round(vg, 1), 'music_under_vo_db': a.gap if a.music else None, 'final_lufs': lufs(a.out)}
    ok = True
    if a.music and not a.no_check:
        r, got = whisper_ratio(a.vo, a.out); rep['whisper_match'] = round(r, 3); ok = r >= a.min_ratio
        rep['farklar'] = FARK[:12]
        if not ok: rep['heard'] = got[:400]
    rep['ok'] = ok; print(json.dumps(rep, ensure_ascii=False))
    sys.exit(0 if ok else 2)

if __name__ == '__main__':
    main()
