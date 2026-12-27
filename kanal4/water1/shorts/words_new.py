# word times + loudness/pace evening for the 5 new Shorts lines (same recipe as vofit.py) -> shorts/voN/fit/NN.wav, words.json
import os, json, subprocess, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('voN/fit', exist_ok=True)
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=2); L = [x[1] for x in json.load(open('lines_new.json'))]; W = {}
for i, tx in enumerate(L):
    a, sr = sf.read(f'voN/{i:02d}.wav', dtype='float32'); a = a.mean(1) if a.ndim > 1 else a
    k = np.nonzero(np.abs(a) > .01)[0]; a = a[max(0, k[0] - int(.03 * sr)):k[-1] + int(.10 * sr)]
    wps = len(tx.split()) / (len(a) / sr); tempo = min(1.12, max(1.0, 2.9 / wps)); a = a * (10 ** (-23 / 20) / np.sqrt(np.mean(a[np.abs(a) > .01] ** 2)))
    sf.write('voN/fit/t.wav', np.clip(a, -.98, .98), sr); o = f'voN/fit/{i:02d}.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'voN/fit/t.wav', '-af', f'atempo={tempo:.4f}', '-ar', '48000', '-ac', '1', o], check=True)
    b, r = sf.read(o, dtype='float32'); b16 = np.interp(np.arange(0, len(b), r / 16000), np.arange(len(b)), b).astype(np.float32)
    W[str(i)] = [(w.word.strip(), w.start, w.end) for s in m.transcribe(b16, language='en', word_timestamps=True, temperature=0.0, condition_on_previous_text=False)[0] for w in s.words]
    print(i, round(len(b) / r, 2), 'tempo', round(tempo, 2), ' '.join(w[0] for w in W[str(i)]))
os.remove('voN/fit/t.wav'); json.dump(W, open('voN/fit/words.json', 'w')); print('WORDS_DONE')
