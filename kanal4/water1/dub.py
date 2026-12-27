# dub track: dub.py <lang> <vo dir> -> out/dub/water1_<lang>.m4a (same length as the video, same music + effects)
import os, sys, subprocess, numpy as np, soundfile as sf
os.environ.pop('PREVIEW', None); import film as G
lg, V = sys.argv[1:3]; sr = 48000; O = '/dev/shm/water1/out/dub'; os.makedirs(O, exist_ok=True); vo = np.zeros(int(G.END * sr) + sr, np.float32); mx = 0; late = 0.
for i in range(G.N):
    p = f'{V}/{i:02d}.wav'; d = sf.info(p).duration; nxt = G.start[i + 1] if i + 1 < G.N else G.END - .5; slot = nxt - G.start[i] - .10; t0 = max(G.start[i], late); av = nxt + .25 - t0 - .10 if i + 1 < G.N else slot; k = max(1., d / av); mx = max(mx, k); k = min(k, 1.32)
    if k > 1.01: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', p, '-af', f'atempo={k:.4f}', '-ar', '48000', '-ac', '1', f'/dev/shm/w/dub_{lg}.wav'], check=True); p = f'/dev/shm/w/dub_{lg}.wav'
    a, _ = sf.read(p, dtype='float32'); j = int(t0 * sr); vo[j:j + len(a)] += a; late = t0 + len(a) / sr + .08
    if k > 1.2 or late > nxt + .45: print('TIGHT', i, 'tempo', round(k, 2), 'over', round(late - nxt, 2))
sf.write(f'{G.B}/vo_{lg}.wav', vo[:int(G.END * sr)], sr); print(lg, 'max tempo', round(mx, 2))
