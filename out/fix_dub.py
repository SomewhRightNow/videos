# 1) regenerate specific lines with more seeds, scored by whisper 'medium' (better with numbers); 2) cap internal pauses at 0.45 s for all wavs
import os, sys, re, json, difflib, unicodedata, numpy as np, soundfile as sf, torch
D = 'C:/Filmler/dub_flight1/dub'; REF = f'{D}/ref.wav'
def norm(s):
    s = unicodedata.normalize('NFKC', s.lower()); s = re.sub(r'[^\w\s]', ' ', s); return ' '.join(s.split())
def trim(a):
    nz = np.where(np.abs(a) > 0.008)[0]; return a[max(0, nz[0] - 240): nz[-1] + 1200] if len(nz) else a
def cap_pauses(a, sr, thr=0.01, maxgap=0.45):
    loud = np.abs(a) > thr; hop = int(sr * 0.01); out = []; i = 0; n = len(a); silent_run = 0; keep = int(maxgap * sr)
    w = np.convolve(loud, np.ones(int(sr * 0.03)), 'same') > 0
    res = []; run_start = None
    for k in range(n):
        pass
    # vectorized: find silent runs
    idx = np.flatnonzero(np.diff(np.concatenate([[0], (~w).astype(np.int8), [0]])))
    starts, ends = idx[0::2], idx[1::2]; pieces = []; prev = 0; cut = 0
    for s, e in zip(starts, ends):
        if s == 0 or e == n or e - s <= keep: continue
        pieces.append(a[prev:s + keep // 2]); prev = e - keep // 2; cut += (e - s) - keep
    pieces.append(a[prev:]); return np.concatenate(pieces), cut / sr
regen = [x.split(':') for x in sys.argv[1:]]  # lang:line
if regen:
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    from faster_whisper import WhisperModel
    m = ChatterboxMultilingualTTS.from_pretrained(device='cuda'); SR = m.sr
    wm = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=8)
    for lang, li in regen:
        i = int(li); text = [l.strip() for l in open(f'{D}/lines_{lang}.txt', encoding='utf-8') if l.strip()][i]
        sents = [p for p in re.split(r'(?<=[.!?।؟])\s+', text.strip()) if p]
        best = None
        for seed in (7, 21, 42, 99, 3, 11, 123, 555):
            torch.manual_seed(seed); ch = []
            for s in sents:
                w = m.generate(s, language_id=lang, audio_prompt_path=REF, exaggeration=0.5, cfg_weight=0.5, temperature=0.7).squeeze(0).cpu().numpy()
                ch += [trim(w), np.zeros(int(0.16 * SR), np.float32)]
            a = np.concatenate(ch[:-1]).astype(np.float32)
            a16 = np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a).astype(np.float32)
            hyp = ' '.join(x.text for x in wm.transcribe(a16, language=lang, beam_size=5)[0])
            r = difflib.SequenceMatcher(None, norm(text), norm(hyp)).ratio()
            print(lang, i, seed, round(r, 3), hyp, flush=True)
            if best is None or r > best[0]: best = (r, a, hyp, seed)
            if r >= 0.9: break
        sf.write(f'{D}/{lang}/{i:02d}.wav', best[1], SR)
        q = json.load(open(f'{D}/{lang}/qc_{i:02d}.json', encoding='utf-8'))
        q[str(i)].update(score=round(best[0], 3), seed=best[3], dur=round(len(best[1]) / SR, 2), hyp=best[2], regen='whisper-medium')
        json.dump(q, open(f'{D}/{lang}/qc_{i:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False)
        print('REGEN', lang, i, round(best[0], 3), best[3], flush=True)
if os.environ.get('CAP'):
    tot = 0
    for lang in os.environ['CAP'].split(','):
        for f in sorted(os.listdir(f'{D}/{lang}')):
            if not f.endswith('.wav'): continue
            a, sr = sf.read(f'{D}/{lang}/{f}', dtype='float32'); b, cut = cap_pauses(a, sr)
            if cut > 0.05: sf.write(f'{D}/{lang}/{f}', b, sr); tot += 1; print('cap', lang, f, f'-{cut:.2f}s')
    print('CAPPED', tot)
