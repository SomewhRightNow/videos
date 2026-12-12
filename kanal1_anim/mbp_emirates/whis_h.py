# Whisper small.en word timings + text check for horizontal VO lines. Out: /dev/shm/mbvoh/words.json
import json, re, sys, os, subprocess, numpy as np
from faster_whisper import WhisperModel
L = json.load(open('vo_lines_h.json')); m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=4)
D = os.environ.get('VODIR', '/dev/shm/mbvoh/out'); WJ = os.environ.get('WJ', '/dev/shm/mbvoh/words.json'); res = {}
only = set(int(x) for x in sys.argv[1:])
if only: res = json.load(open(WJ))
def norm(s): return re.sub(r'[^a-z0-9 ]', ' ', s.lower()).split()
for l in L:
    if only and l['id'] not in only: continue
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f"{D}/h{l['id']:02d}.wav", '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    seg, _ = m.transcribe(a, language='en', word_timestamps=True, beam_size=5)
    W = [(w.word.strip(), round(w.start, 3), round(w.end, 3)) for s in seg for w in s.words]
    got = ' '.join(w[0] for w in W); ref = norm(l['text'].replace('Ø', 'O').replace('é', 'e').replace('ö', 'o')); hyp = norm(got)
    sc = len(set(ref) & set(hyp)) / max(1, len(set(ref)))
    res[str(l['id'])] = {'words': W, 'dur': len(a) / 16000, 'score': round(sc, 2), 'got': got}
    print(l['id'], round(sc, 2), round(len(a) / 16000, 2), '|', got, flush=True)
json.dump(res, open(WJ, 'w'), indent=0)
