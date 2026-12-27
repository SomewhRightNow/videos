# dub_check.py <lang>: hear the finished .m4a (voice + music) line by line -> match per line, length, loudness
import sys, json, subprocess, re, numpy as np; sys.path.insert(0, '/home/user/Filmler/_engine/voice'); lg = sys.argv[1]; W = '/home/user/Filmler/kanal4/water1'; f = f'/dev/shm/water1/out/dub/water1_{lg}.m4a'
src = open('/home/user/Filmler/_engine/voice/dub_vo.py').read(); ns = {}; exec('import re, unicodedata, difflib\n' + src[src.index('def norm'):src.index('Q = [')], ns); score = ns['score']
from faster_whisper import WhisperModel
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
R = json.load(open(f'/dev/shm/water1/L/vo_{lg}.json')); L = json.load(open(f'{W}/lines_{lg}2.json')); w = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2); tot = []; low = []
P = int(sys.argv[2]) if len(sys.argv) > 2 else None
for i, (s, e, k) in enumerate(R):
    if P is not None and i % 2 != P: continue
    h = ' '.join(x.text for x in w.transcribe(a[int(max(0, s - .15) * 16000):int((e + .25) * 16000)], language=lg, beam_size=1, temperature=0.0, condition_on_previous_text=False)[0]); r = score(L[i], h)[0]; tot.append(r)
    if r < .85: low.append((i, round(r, 2), h[:160]))
lu = re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1]
print(lg, 'mix match avg', round(float(np.mean(tot)), 3), 'min', round(min(tot), 2), 'LUFS', lu, 'max tempo', max(x[2] for x in R), 'gaps>1.6s', [(i, round(R[i + 1][0] - R[i][1], 1)) for i in range(len(R) - 1) if R[i + 1][0] - R[i][1] > 1.6]); [print('  LOW', *x) for x in low]
