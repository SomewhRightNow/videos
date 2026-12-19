# word timestamps per VO line -> words.json  {line: [[word, start, end], ...]}
import json, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
L = json.load(open('lines.json')); m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=2); out = {}
NUM = {'15,300': 'fifteen', '18': 'eighteen', '24': 'twenty-four', '22': 'twenty', '20,000': 'twenty', '2027': 'twenty', '20': 'twenty', '4': 'four', '2': 'two', '8': 'eight'}
for i in range(len(L)):
    a, r = sf.read(f'vo/{i:02d}.wav', dtype='float32'); a = a if a.ndim == 1 else a.mean(1)
    a = np.interp(np.arange(0, len(a), r / 16000), np.arange(len(a)), a).astype(np.float32)
    segs, _ = m.transcribe(a, language='en', word_timestamps=True)
    ws = []
    for s in segs:
        for w in s.words:
            t = w.word.strip().strip('.,!?')
            ws.append([NUM.get(t, t).split('-')[0].lower(), round(w.start, 3), round(w.end, 3)])
    out[i] = ws
json.dump(out, open('words.json', 'w'))
print('ok', len(out))
