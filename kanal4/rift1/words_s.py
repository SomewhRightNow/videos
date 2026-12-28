import json, glob, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=4); W = {}
for f in sorted(glob.glob('voS/[0-9][0-9].wav')):
    a, sr = sf.read(f, dtype='float32'); a = a.mean(1) if a.ndim > 1 else a; a16 = librosa.resample(a, orig_sr=sr, target_sr=16000)
    W[str(int(f[-6:-4]))] = [(w.word.strip(), round(w.start, 3), round(w.end, 3)) for s in m.transcribe(a16, language='en', word_timestamps=True, temperature=0.0, condition_on_previous_text=False)[0] for w in s.words]
    fz = librosa.pyin(a16, fmin=70, fmax=400, sr=16000)[0]; print(f, sr, round(len(a) / sr, 2), 'f0', round(float(np.nanmedian(fz))), 'rms', round(20 * np.log10(np.sqrt((a ** 2).mean())), 1), ' '.join(w[0] for w in W[str(int(f[-6:-4]))]))
json.dump(W, open('voS/words.json', 'w'))
