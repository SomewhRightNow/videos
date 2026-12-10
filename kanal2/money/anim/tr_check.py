# Whisper (small, tr) check of each TR dub line: prints similarity; low score = regenerate with another seed.
import json, os, sys, difflib, re, subprocess, numpy as np
from faster_whisper import WhisperModel
here = os.path.dirname(os.path.abspath(__file__)); TR = json.load(open(f'{here}/tr.json'))
m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4)
norm = lambda s: re.sub(r'[^a-zçğıöşü0-9 ]', '', s.lower().replace('I', 'ı').replace('İ', 'i')).split()
ids = sys.argv[1:] or list(TR)
for k in ids:
    pcm = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'/dev/shm/ma/tr/{k}.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(pcm, language='tr', beam_size=3)
    got = ' '.join(s.text for s in segs)
    a, b = norm(TR[k]), norm(got)
    r = difflib.SequenceMatcher(None, a, b).ratio()
    head = difflib.SequenceMatcher(None, a[:3], b[:3]).ratio()
    print(f"{k}\t{r:.2f}\t{head:.2f}\t{got.strip()[:90]}", flush=True)
