# whisper-check each VO line against script 'spoken' text
import json, re, sys, difflib, os
import soundfile as sf, numpy as np
os.environ.setdefault('HF_HOME', '/dev/shm/hf')
from faster_whisper import WhisperModel
P = '/home/user/Filmler/kanal3/xmas1926/film'
s = json.load(open(f'{P}/script.json'))
lines = [l for t in s['takes'] for l in t['lines']]
m = WhisperModel('small.en', device='cpu', compute_type='int8')
norm = lambda x: re.sub(r'[^a-z0-9 ]', '', x.lower().replace('-', ' ')).split()
bad = []
ids = [int(a) for a in sys.argv[1:]] or range(1, len(lines) + 1)
for i in ids:
    l = lines[i - 1]
    a0, sr = sf.read(f'{P}/audio/lines/seg{i:02d}.wav', dtype='float32')
    if a0.ndim > 1: a0 = a0.mean(1)
    if sr != 16000:
        from scipy.signal import resample_poly; a0 = resample_poly(a0, 1, sr // 16000).astype('float32')
    segs, _ = m.transcribe(a0, beam_size=5, language='en')
    got = ' '.join(x.text for x in segs).strip()
    a, b = norm(l.get('spoken') or l['text']), norm(got)
    r = difflib.SequenceMatcher(None, a, b).ratio()
    head = b[:2] == a[:2]
    flag = '' if (r >= 0.9 and head) else '  <-- BAD'
    if flag: bad.append(i)
    print(f'{i:02d} {r:.2f} {"H" if head else "-"} | {got}{flag}', flush=True)
print('BAD', ' '.join(map(str, bad)))
