# Whisper word timings for vo/a*.wav, aligned onto the DISPLAY script (real spellings) with difflib; prints the check.
import sys, json, os, re, subprocess, difflib, unicodedata
import numpy as np
from faster_whisper import WhisperModel
D = os.path.dirname(os.path.abspath(__file__))
DISPLAY = [
    "Eight transfers that would break football. Number one is unthinkable.",
    "Number eight. Nico Paz, in Manchester United red.",
    "Seven. Neymar, in Inter Miami pink.",
    "Six. Julián Álvarez, in Barcelona blue and red.",
    "Five. Michael Olise, in Paris.",
    "Four. Pau Cubarsí, at Anfield.",
    "Three. Erling Haaland, in Real Madrid white.",
    "Two. Vinícius Júnior, in Manchester City blue.",
    "And number one. Lamine Yamal. Barcelona's golden boy. In a PSG shirt.",
    "Which one would be the craziest? Tell me in the comments.",
]
NUM = {'1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight'}
def nrm(w):
    w = unicodedata.normalize('NFKD', w).encode('ascii', 'ignore').decode().lower()
    w = re.sub(r'[^a-z0-9]', '', w); return NUM.get(w, w)
m = WhisperModel('small.en', device='cpu', compute_type='int8'); out = {}
for i, l in enumerate(DISPLAY):
    p = os.path.join(D, 'vo', f'a{i:02d}.wav')
    pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    segs, info = m.transcribe(pcm, word_timestamps=True)
    ws = [w for s in segs for w in s.words if nrm(w.word)]
    dt = l.split(); a = [nrm(x) for x in dt]; b = [nrm(w.word) for w in ws]
    T = [None] * len(dt)
    for blk in difflib.SequenceMatcher(None, a, b).get_matching_blocks():
        for j in range(blk.size): T[blk.a + j] = (ws[blk.b + j].start, ws[blk.b + j].end)
    # unmatched display words: share the gap between neighbours
    j = 0
    while j < len(dt):
        if T[j] is None:
            k = j
            while k < len(dt) and T[k] is None: k += 1
            s0 = T[j - 1][1] if j > 0 else (ws[0].start if ws else 0.0)
            s1 = T[k][0] if k < len(dt) else info.duration
            step = max(0.05, (s1 - s0) / (k - j))
            for q in range(j, k): T[q] = (s0 + (q - j) * step, s0 + (q - j + 1) * step)
            j = k
        else: j += 1
    miss = [dt[q] for q in range(len(dt)) if a[q] not in b]
    print(f"{i:02d} {info.duration:.2f}s | heard: {' '.join(w.word.strip() for w in ws)} | not heard: {miss}", flush=True)
    out[str(i)] = [{'w': dt[q], 's': round(T[q][0], 3), 'e': round(T[q][1], 3)} for q in range(len(dt))]
json.dump(out, open(os.path.join(D, 'vo', 'words.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
