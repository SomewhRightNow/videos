# SFX + bed for crawl1 long: CC0 sfx-kit hits on graphics/chapters + NASA natural sound (nat.wav) + music -> /dev/shm/crawl1/L/bed.wav
import os, sys, subprocess, numpy as np, soundfile as sf
os.environ.pop('PREVIEW', None); P = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, P); os.chdir(P)
import long as G
K = '/home/user/Filmler/_sfx/sfx-kit/sounds'; sr = 48000; B = G.B; n = int(G.END * sr)
out = np.zeros(n + sr, np.float32)
def add(name, t, g=0.5):
    a, r = sf.read(f'{K}/{name}.wav', dtype='float32', always_2d=True); a = a.mean(1)
    if r != sr: a = np.interp(np.arange(0, len(a), r / sr), np.arange(len(a)), a).astype(np.float32)
    k = int(max(0, t) * sr); m = min(len(a), len(out) - k); out[k:k + m] += a[:m] * g
idx = G.idx; wt = G.wt
for f in G.FLASH: add('cinematic-hits/cinematic-slam-big', f, 0.45); add('whooshes/whoosh-medium-hard', f - 0.35, 0.3)
for p in G.pieces[1:]:
    if all(abs(p['ta'] - f) > 0.3 for f in G.FLASH): add('whooshes/whoosh-fast-soft', p['ta'] - 0.1, 0.12)
def W(key, w, n=0): return max(wt(idx(key), w, n), G.start[idx(key)] + (1.5 if key in G.CHI else 0))
add('cinematic-hits/cinematic-thunder-big', W('h4', 'crawler'), 0.4)
for k, w in (('h3', '4|four'), ('h3', '12|twelve'), ('p5', 'Marion'), ('p6', 'first'), ('m3', 'ton'), ('m2', 'eight'), ('x1', 'Apollo'), ('x2', '30|thirty'), ('x3', 'six'), ('x4', '2016|twenty'), ('e2', 'less')):
    add('data/data-number-land', W(k, w), 0.4)
for k, w in (('m1', '6|six'), ('m2', '131|hundred'), ('m3', '57|fifty'), ('r4', '45|forty')): add('data/data-countup-medium', W(k, w), 0.35); add('data/data-number-land', W(k, w) + 1.0, 0.35)
add('data/data-countup-long', W('p2', '363|three'), 0.3)
add('data/data-progress-long', W('m1', '3|thousand') + 0.4, 0.25)
for j in range(4): add('mechanical/mechanical-switch-heavy', W('m5', 'diesel') + j * 0.7, 0.35)
add('data/data-bar-grow', W('d1', '11|eleven'), 0.4); add('cinematic-hits/cinematic-metal-big', W('d1', '11|eleven') + 0.9, 0.3)
add('data/data-progress-short', W('d2', '0|zero'), 0.35)
add('time/time-clock-fast', W('d3', 'four'), 0.35)
add('data/data-decrease-long', W('d5', 'gallon'), 0.35)
add('mechanical/mechanical-slider-heavy', W('r1', 'ramp'), 0.4)
for j in range(4): add('interface/' + sorted(os.listdir(f'{K}/interface'))[0][:-4], W('x4', 'Bigger') + j * 0.6, 0.3)
add('data/data-countup-medium', W('e1', '60|sixty'), 0.35); add('cinematic-hits/cinematic-drum-big', W('e1', '60|sixty') + 1.4, 0.3)
add('whooshes/whoosh-slow-medium', G.END - G.TAIL, 0.3)
sfx = out[:n]
nat, r = sf.read(f'{B}/nat.wav', dtype='float32', always_2d=True); nat = nat.mean(1)[:n]; nat = np.pad(nat, (0, n - len(nat)))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '/home/user/Filmler/_music/cand/Clash_Defiant.mp3', '-t', f'{G.END:.3f}', '-af', f'afade=t=in:d=1.5,afade=t=out:st={G.END - 3:.2f}:d=3', '-ar', '48000', '-ac', '1', f'{B}/mus.wav'], check=True)
mus, _ = sf.read(f'{B}/mus.wav', dtype='float32'); mus = np.pad(mus[:n], (0, max(0, n - len(mus))))
rms = lambda x: np.sqrt(np.mean(x ** 2) + 1e-12)
mus *= 0.12 / rms(mus)
bed = mus + nat * (0.12 / max(rms(nat), 1e-6)) * 1.1 + sfx * 0.9
# launch roar: let music dip under the opening launch
k0 = int(G.pieces[2]['ta'] * sr); env = np.ones(n, np.float32); env[:k0] = 0.45; bed = mus * env + (bed - mus)
bed /= max(1.0, np.abs(bed).max() / 0.95)
sf.write(f'{B}/bed.wav', bed, sr); print('bed ok', round(G.END, 2))
