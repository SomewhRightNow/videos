# TR dub track for the 16x9 video: each TR line starts where the EN line starts; if longer than its slot it is sped up (max 1.3x, pitch kept).
# Same music (Five Armies), ducking and hits as film.audio(); output out/...TR.m4a, exact video length, -14 LUFS.
import os, subprocess, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import film
sr = 48000; n = int(film.TOTAL * sr) + sr; vo = np.zeros(n, np.float32)
starts = sorted((ls, l) for t0, t1, k, st, tr in film.T for l, ls in st)
cur = 0.0
for j, (ls, l) in enumerate(starts):
    ls = max(ls, cur)
    nxt = starts[j + 1][0] if j + 1 < len(starts) else film.TOTAL
    w0, s0 = sf.read(f'vo_tr/{l}.wav', dtype='float32')
    e = np.convolve(np.abs(w0), np.ones(s0 // 50) / (s0 // 50), 'same') > 0.008; keep = np.ones(len(w0), bool); run = 0
    for q in range(len(w0)):  # trim edges, shorten pauses longer than 0.25 s
        run = 0 if e[q] else run + 1
        if run > s0 * 0.25: keep[q] = False
    nz = np.where(e)[0]; keep[:max(0, nz[0] - s0 // 50)] = False; keep[nz[-1] + s0 // 20:] = False
    sf.write('logs/_tr.wav', w0[keep], s0)
    slot = nxt - ls - 0.06; d = keep.sum() / s0; sp = min(1.35, max(1.0, d / slot))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'logs/_tr.wav', '-af', f'atempo={sp:.3f}', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
    w = np.frombuffer(raw, np.float32); i = int(ls * sr); vo[i:i + len(w)] += w[:n - i]; cur = ls + len(w) / sr + 0.08
    if sp > 1.0: print(l, 'tempo', round(sp, 2), 'over %.2f' % (d / slot) if d / slot > 1.35 else '')
raw_ = subprocess.run(['ffmpeg', '-v', 'error', '-i', '/home/user/Filmler/_music/Five Armies.mp3', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
mu = np.frombuffer(raw_, np.float32)[:n]; mu = np.pad(mu, (0, n - len(mu)))
env = np.convolve((np.abs(vo) > 0.01).astype(np.float32), np.ones(sr // 3) / (sr // 3), 'same'); duck = 1 - 0.65 * np.clip(env * 3, 0, 1)
for t0, t1, k, st, tr in film.T:
    if tr in ('cut', 'dive') or k in ('wif', 'c04'):
        i = int(t0 * sr); L = int(0.5 * sr); tt = np.arange(L) / sr; vo[i:i + L] += ((np.sin(2 * np.pi * 52 * tt) * np.exp(-tt * 8)) * 0.45).astype(np.float32)[:n - i]
fe = int(film.TOTAL * sr); fade = np.ones(n, np.float32); fade[fe - sr:fe] = np.linspace(1, 0, sr); fade[fe:] = 0
mix = (vo + mu * 0.22 * duck) * fade; sf.write('logs/trmix.wav', np.stack([mix, mix], 1)[:fe], sr)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'logs/trmix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', 'out/What If Haaland and Mbappe - 16x9.TR.m4a'], check=True)
os.remove('logs/trmix.wav'); print('OK', film.TOTAL)
