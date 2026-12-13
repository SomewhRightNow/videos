import os, glob, subprocess, re
import numpy as np
from faster_whisper import WhisperModel
D = os.path.dirname(os.path.abspath(__file__)); m = WhisperModel('small.en', device='cpu', compute_type='int8')
for p in sorted(glob.glob(os.path.join(D, 'vo', 'alt', 'a*.wav'))):
    pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    segs, info = m.transcribe(pcm, word_timestamps=True)
    print(os.path.basename(p), f'{info.duration:.2f}s |', ' '.join(w.word.strip() for s in segs for w in s.words), flush=True)
