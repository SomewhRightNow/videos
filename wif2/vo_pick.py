# stage B (system python): whisper-score takes, pick best per sentence, join with pauses, broadcast chain -> vo_pro2/<i>.wav
import os, re, sys, difflib, subprocess, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
from vo import SCRIPT
wm = WhisperModel('small.en', device='cpu', compute_type='int8')
def norm(s): return re.sub(r'[^a-z ]', '', s.lower().replace('-', ' ')).split()
def sents(t): return [x.strip() for x in re.findall(r'[^.?!]+(?:\.\.\.|[.?!])?', t) if x.strip(' .')]
CH = ('rubberband=pitch=0.95:formant=preserved,highpass=f=70,equalizer=f=170:t=q:w=1:g=2,equalizer=f=450:t=q:w=1.5:g=-1.5,'
      'equalizer=f=3200:t=q:w=1.2:g=2,equalizer=f=9500:t=q:w=1.5:g=1,deesser=i=0.4,acompressor=threshold=-21dB:ratio=3.5:attack=5:release=110:makeup=2.5,alimiter=limit=0.93')
idx = [int(x) for x in sys.argv[1:]] or range(len(SCRIPT))
for i in idx:
    ss = sents(SCRIPT[i][1]); parts = []
    for j, s in enumerate(ss):
        best = None
        for take in range(3):
            f = f'vo_pro2/takes/{i}_{j}_{take}.wav'
            if not os.path.exists(f): continue
            w, sr = sf.read(f, dtype='float32')
            segs, _ = wm.transcribe(resample_poly(w, 16000, sr).astype(np.float32), language='en')
            heard = ' '.join(x.text for x in segs); ref, hy = norm(s), norm(heard)
            acc = difflib.SequenceMatcher(None, ref, hy).ratio(); wps = len(s.split()) / (len(w) / sr)
            score = acc - 0.15 * abs(wps - 2.7) - (0.5 if len(hy) > len(ref) + 2 else 0)
            print(i, j, take, round(acc, 2), round(wps, 2), '|', heard.strip(), flush=True)
            if best is None or score > best[0]: best = (score, w, take)
        parts.append(best[1]); print('  pick', i, j, best[2], round(best[0], 2))
        if j < len(ss) - 1: parts.append(np.zeros(int(sr * (0.42 if s.endswith(('?', '...')) else 0.3)), dtype=np.float32))
    sf.write(f'vo_pro2/{i}_raw.wav', np.concatenate(parts), sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'vo_pro2/{i}_raw.wav', '-af', CH, '-ar', '24000', f'vo_pro2/{i}.wav'], check=True)
    print('LINE', i, round(sf.info(f'vo_pro2/{i}.wav').duration, 2), flush=True)
