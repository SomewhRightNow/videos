import sys, json, re, subprocess, numpy as np
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
sys.path.insert(0, '.')
from script import L
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8')
out = {}
norm = lambda s: re.sub(r'[^a-z0-9 ]', '', s.lower().replace('-', ' ')).split()
for i, t in enumerate(L):
    segs, _ = m.transcribe(load(f'vo/{i:02d}.wav'), word_timestamps=True, language='en')
    ws = [w for s in segs for w in s.words]
    got = ' '.join(w.word.strip() for w in ws)
    a, b = norm(t), norm(got)
    ok = a == b
    out[i] = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for w in ws]
    print(i, 'OK ' if ok else 'BAD', '|', got)
json.dump(out, open('words.json', 'w'))
