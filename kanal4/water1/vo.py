# Chatterbox Turbo per line + faster-whisper check; best of up to 4 seeds -> vo/NN.wav (48k mono)
import json, os, sys, re, difflib, subprocess, torch, numpy as np, soundfile as sf
torch.set_num_threads(int(os.environ.get('TH', 3)))
from chatterbox.tts_turbo import ChatterboxTurboTTS
from faster_whisper import WhisperModel
P = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(f'{P}/lines.json'))
only = set(int(x) for x in sys.argv[1:])
m = ChatterboxTurboTTS.from_pretrained(device='cpu')
w = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=1)
NUM = set('zero one two three four five six seven eight nine ten eleven twelve twenty twentynine thirty thirtyseven thirtyeight thirtythree forty fortytwo fifty fiftythree fiftyfive seventy ninety hundred thousand million billion trillion and sixtynine'.split())
FIX = {'vapour': 'vapor', 'centre': 'center', 'skyscraper': 'skyscraper'}
norm = lambda s: ' '.join(FIX.get(w, w) for w in re.sub(r'[^a-z ]', ' ', re.sub(r'[0-9,.]+(st|nd|rd|th|s)?', ' ', s.lower().replace('-', ' '))).split() if w not in NUM)
res = json.load(open(f'{P}/vo/check.json')) if os.path.exists(f'{P}/vo/check.json') else {}
for i, (_, text) in enumerate(L):
    out = f'{P}/vo/{i:02d}.wav'
    if (only and i not in only) or (not only and os.path.exists(out)): continue
    best = (-1, None)
    for k in range(4):
        torch.manual_seed(100 + i * 13 + k * 1000)
        a = m.generate(text).squeeze(0).numpy()
        raw = f'/dev/shm/w/vo_{i}_{k}.wav'; sf.write(raw, a, m.sr)
        a16 = np.interp(np.arange(0, len(a), m.sr / 16000), np.arange(len(a)), a).astype(np.float32)
        hyp = ' '.join(s.text for s in w.transcribe(a16, language='en')[0])
        r = difflib.SequenceMatcher(None, norm(text).split(), norm(hyp).split()).ratio()
        if r > best[0]: best = (r, raw, hyp)
        if r >= 0.95: break
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', best[1], '-ar', '48000', '-ac', '1', out], check=True)
    res[str(i)] = [round(best[0], 3), best[2]]
    json.dump(res, open(f'{P}/vo/check_{os.getpid()}.json', 'w'), indent=1)
    print(i, round(best[0], 3), flush=True)
print('VO_DONE')
