# Turkish dub for money-anim: Chatterbox Multilingual tr, one line per kept EN line, placed at the EN start, atempo <=1.3 to fit.
# usage: ttsvenv python tr_dub.py gen | place   (place runs with system python too)
import json, os, sys, subprocess, numpy as np, soundfile as sf
sys.argv += [] ; here = os.path.dirname(os.path.abspath(__file__))
OUT = '/dev/shm/ma'; os.makedirs(f'{OUT}/tr', exist_ok=True)
TR = json.load(open(f'{here}/tr.json'))
if sys.argv[1] == 'gen':
    import torch
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    torch.set_num_threads(4)
    m = ChatterboxMultilingualTTS.from_pretrained(device='cpu')
    ids = sys.argv[2:] or list(TR)
    for k in ids:
        w = f'{OUT}/tr/{k}.wav'
        if os.path.exists(w) and len(sys.argv) <= 2: continue
        seed = int(os.environ.get('SEED', 0))
        torch.manual_seed(11 + int(k) + seed)
        a = m.generate(TR[k], language_id='tr', exaggeration=0.45, cfg_weight=0.5, temperature=0.65).squeeze(0).numpy()
        sf.write(w, a, m.sr); print(k, flush=True)
    sys.exit()
# place
sys.argv = ['film.py', 'plan']; sys.path.insert(0, here)
src = open(f'{here}/film.py').read().split("if __name__")[0]; g = {'__file__': f'{here}/film.py'}; exec(src, g)
L, TOTAL = g['L'], g['TOTAL']
SR = sf.info(f'{OUT}/tr/1.wav').samplerate
out = np.zeros(int((TOTAL + 1) * SR), np.float32); pend = 0; rep = []
for n, l in enumerate(L):
    a, _ = sf.read(f"{OUT}/tr/{l['id']}.wav", dtype='float32')
    nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 300): nz[-1] + 900]
    st = max(l['start'], pend + 0.1)
    nxt = L[n + 1]['start'] if n + 1 < len(L) else TOTAL - 1.3
    room = nxt - st - 0.12; dur = len(a) / SR; f = 1.0
    if dur > room:
        f = min(1.3, dur / room); sf.write(f'{OUT}/_t.wav', a, SR)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/_t.wav', '-af', f'atempo={f:.3f}', f'{OUT}/_t2.wav'], check=True)
        a, _ = sf.read(f'{OUT}/_t2.wav', dtype='float32')
    i0 = int(st * SR); pend = st + len(a) / SR; out[i0:i0 + len(a)] += a[:len(out) - i0]
    rep.append((l['id'], round(dur, 2), round(room, 2), round(f, 2), round(pend - nxt, 2)))
out = out[:int(TOTAL * SR)]
sf.write(f'{OUT}/vo_tr.wav', out, SR)
for r in rep:
    if r[3] > 1.0 or r[4] > 0: print('fit', r)
sc = '/dev/shm/m2/audio/score.mp3'
gph = (f"[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,asplit[v][v2];[1:a]aresample=48000,aloop=loop=-1:size=2e9,atrim=0:{TOTAL:.3f},volume=0.16,afade=t=in:d=2,afade=t=out:st={TOTAL - 3:.3f}:d=3[m];"
       f"[m][v]sidechaincompress=threshold=0.03:ratio=3:attack=20:release=400[md];[v2][md]amix=inputs=2:normalize=0[mx]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/vo_tr.wav', '-stream_loop', '-1', '-i', sc, '-filter_complex', gph, '-map', '[mx]', '-t', f'{TOTAL:.3f}', f'{OUT}/tr_raw.wav'], check=True)
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{OUT}/tr_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/tr_raw.wav', '-af',
                f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",
                '-ar', '48000', '-ac', '2', '-c:a', 'aac', '-b:a', '256k', '-t', f'{TOTAL:.3f}', f'{OUT}/money_anim.TR.m4a'], check=True)
print('done', TOTAL)
