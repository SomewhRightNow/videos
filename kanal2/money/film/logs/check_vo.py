# transcribe each line with whisper small.en; flag word-level mismatches vs spoken text
import json, os, re, sys, difflib
from faster_whisper import WhisperModel
import subprocess, numpy as np
def load(f):
    raw = subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(f'{P}/script.json'))
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
NUM = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred hundreds thousand million billion trillion and percent fifteenth third iii s dollars point".split())
norm = lambda s: [w for w in re.sub(r"[^a-z ]", " ", s.lower().replace("-", " ")).split() if w not in NUM]
only = set(int(x) for x in sys.argv[1:])
bad = []
for t in d['takes']:
    for l in t['lines']:
        if only and l['id'] not in only: continue
        segs, _ = m.transcribe(load(f"{P}/audio/lines/seg{l['id']:02d}.wav"), language="en", beam_size=5)
        hyp = " ".join(s.text for s in segs)
        a, b = norm(l['spoken']), norm(hyp)
        r = difflib.SequenceMatcher(None, a, b).ratio()
        if r < 0.9:
            bad.append(l['id']); print(f"{l['id']:02d} {r:.2f}\n   want: {' '.join(a)}\n   got:  {' '.join(b)}", flush=True)
print("BAD:", ",".join(map(str, bad)))
