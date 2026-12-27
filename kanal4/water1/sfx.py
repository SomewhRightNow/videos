# SFX + music bed for water1 (CC0 sfx-kit + Kevin MacLeod) -> /dev/shm/water1/L/bed.wav
import os, sys, subprocess, numpy as np, soundfile as sf
os.environ.pop('PREVIEW', None); P = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, P); import film as G
K = '/home/user/Filmler/_sfx/sfx-kit/sounds'; sr = 48000; B = G.B; n = int(G.END * sr); out = np.zeros(n + 4 * sr, np.float32)
def add(name, t, g=.5, d=None):
    f = f'{K}/{name}.wav'
    if not os.path.exists(f): print('NO SFX', name); return
    a, r = sf.read(f, dtype='float32', always_2d=True); a = a.mean(1)
    if r != sr: a = np.interp(np.arange(0, len(a), r / sr), np.arange(len(a)), a).astype(np.float32)
    if d: a = a[:int(d * sr)]; a[-2400:] *= np.linspace(1, 0, 2400)
    k = int(max(0, t) * sr); m = min(len(a), len(out) - k); out[k:k + m] += a[:m] * g
def noise(t0, t1, lo, hi, g, fi=.4, fo=.6, seed=1):     # synthetic water / steam / rumble bed under own 3D scenes
    m = int((t1 - t0) * sr); x = np.random.default_rng(seed).standard_normal(m); F = np.fft.rfft(x); fr = np.fft.rfftfreq(m, 1 / sr); F *= 1 / (1 + (lo / np.maximum(fr, 1)) ** 4) / (1 + (fr / hi) ** 4); x = np.fft.irfft(F, m); x /= np.abs(x).max() + 1e-9
    e = np.minimum(1, np.arange(m) / (fi * sr)) * np.minimum(1, (m - np.arange(m)) / (fo * sr)); k = int(t0 * sr); out[k:k + m] += (x * e * g).astype(np.float32)[:len(out) - k]
w = lambda i, key, n=0, f=.3: G.wt(i, key, n, f); s = G.start
for f in G.FLASH: add('cinematic-hits/cinematic-slam-big', f, .42); add('whooshes/whoosh-medium-hard', f - .35, .28)
for p in G.pieces[1:]:
    if all(abs(p['ta'] - f) > .3 for f in G.FLASH): add('whooshes/whoosh-fast-soft', p['ta'] - .1, .12)
G.TS = [G.when(x[0]) for x in G.STEP]
for t in G.TS[1:7]: add('data/data-countup-medium', t, .30); add('data/data-number-land', t + 1.2, .30)
for i, k, f in ((3, 'eleven|11', .3), (4, 'sixty|1960', .3), (5, 'five|5', .6), (6, 'thirty|30', .6), (7, 'three', .75), (9, 'room', .6), (12, 'hotter|boiling', .3), (13, 'diamonds', .8), (16, 'two|2', .5), (23, 'weighs|weigh', .6), (24, 'apartment|building', .75), (26, 'five|5', .75)): add('data/data-number-land', w(i, k, 0, f), .34)
for i, k, f in ((1, 'cut', .2), (1, 'freeze', .4), (1, 'black', .6), (1, 'stop', .85), (10, 'lock', .7), (17, 'solid', .75), (19, 'ends', .9)): add('cinematic-hits/cinematic-drum-big', w(i, k, 0, f), .34)
add('cinematic-hits/cinematic-thunder-big', w(4, 'cracked', 0, .55), .40); add('cinematic-hits/cinematic-metal-big', w(4, 'shook', 0, .7), .32)
PC = {}; [PC.setdefault((p['i'], p['src']), p) for p in G.pieces]
def seg(i, src, lo, hi, g, seed=1):
    p = PC.get((i, src)); 
    if p: noise(p['ta'], p['tb'], lo, hi, g, .15, .3, seed)
seg(1, 'b_jet2', 1800, 11000, .13); seg(7, 'b_jet', 1800, 11000, .16, 2); seg(8, 'b_jet2', 1500, 12000, .18, 3); seg(12, 'steam', 700, 6000, .07, 4); seg(12, 'steam2', 700, 6000, .08, 5); seg(13, 'lava', 40, 500, .22, 6); seg(14, 'lava2', 40, 700, .16, 7); seg(6, 'wave', 150, 3500, .16, 8); seg(6, 'b_flood', 90, 1800, .13, 9); seg(3, 'ship', 200, 3000, .08, 10); seg(3, 'rov', 30, 260, .20, 11); seg(4, 'rov', 30, 260, .24, 12); seg(5, 'snail', 30, 260, .18, 13); seg(16, 'b_black', 30, 200, .22, 14); seg(25, 'bare', 25, 140, .26, 15); seg(28, 'app', 25, 140, .20, 16)
a2 = PC.get((15, 'b_anvil')); an2 = PC.get((15, 'b_anvil2'))
if a2: add('cinematic-hits/cinematic-slam-big', a2['ta'] + (a2['tb'] - a2['ta']) * 128 / 180, .5)
if an2: add('cinematic-hits/cinematic-thunder-big', an2['ta'] + (an2['tb'] - an2['ta']) * 60 / 110, .5)
r = PC.get((26, 'redwing')); r and (noise(r['ta'], r['tb'], 22, 160, .55, .05, 1.5, 20), add('cinematic-hits/cinematic-thunder-big', r['ta'], .55))
b = PC.get((26, 'boom')); b and add('cinematic-hits/cinematic-slam-big', b['ta'], .5); add('whooshes/whoosh-slow-medium', G.END - G.TAIL, .3); sfx = out[:n]
M = os.environ.get('MUS', '/home/user/Filmler/_music/cand/Ascending_the_Vale.mp3'); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-stream_loop', '2', '-i', M, '-t', f'{G.END:.3f}', '-af', f'afade=t=in:d=1.2,afade=t=out:st={G.END - 3:.2f}:d=3', '-ar', '48000', '-ac', '1', f'{B}/mus.wav'], check=True)
mus, _ = sf.read(f'{B}/mus.wav', dtype='float32'); mus = np.pad(mus[:n], (0, max(0, n - len(mus)))); mus *= .10 / np.sqrt(np.mean(mus ** 2) + 1e-12)
bed = mus + sfx * .9; bed /= max(1., np.abs(bed).max() / .95); sf.write(f'{B}/bed.wav', bed, sr); print('bed ok', round(G.END, 2))
