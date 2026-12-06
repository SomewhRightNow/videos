# Chatterbox pro broadcaster VO (calm: exaggeration 0.45, cfg 0.5, temp 0.65), 3 takes/line, whisper base.en picks the best match.
import sys, json, re, os, torch, soundfile as sf, numpy as np, difflib
from chatterbox.tts import ChatterboxTTS
from transformers import pipeline
torch.set_num_threads(4)
L = json.load(open('lines.json'))
only = set(sys.argv[1:])
m = ChatterboxTTS.from_pretrained(device='cpu'); asr = pipeline('automatic-speech-recognition', model='openai/whisper-base.en', device='cpu')
norm = lambda s: re.sub(r'[^a-z0-9 ]', '', s.lower().replace('-', ' ').replace('–', ' '))
for k, txt in L.items():
    if only and k not in only: continue
    if not only and os.path.exists(f'vo/{k}.wav'): continue
    best = None
    for s in range(3):
        torch.manual_seed(31 + s)
        w = m.generate(txt, exaggeration=0.45, cfg_weight=0.5, temperature=0.65).squeeze(0).numpy()
        sf.write('vo/_t.wav', w, m.sr); hyp = asr('vo/_t.wav')['text']
        sc = difflib.SequenceMatcher(None, norm(txt), norm(hyp)).ratio()
        print(k, s, round(sc, 3), hyp, flush=True)
        if not best or sc > best[0]: best = (sc, w)
        if sc > 0.97: break
    sf.write(f'vo/{k}.wav', best[1], m.sr)
