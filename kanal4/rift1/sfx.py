# SFX + music bed for rift1 (CC0 sfx-kit + Kevin MacLeod) -> /dev/shm/rift/L/bed.wav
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
w = lambda i, key, n=0, f=.3: G.wt(i, key, n, f); s = G.start; e = lambda i: G.start[i] + G.dur[i]; H = 'cinematic-hits/cinematic-'
for f in G.FLASH: add(H + 'slam-big', f, .36); add('reverse-whooshes/reverse-whoosh-short-strong', f - .55, .24)
for p in G.pieces[1:]:
    if all(abs(p['ta'] - f) > .3 for f in G.FLASH): add('whooshes/whoosh-fast-soft', p['ta'] - .1, .11)
def seg(src, lo, hi, g, seed=1, i=None):
    for p in G.pieces:
        if p['src'] == src and (i is None or p['i'] == i): noise(p['ta'], p['tb'], lo, hi, g, .25, .4, seed)
noise(s[4], s[21] - .1, 28, 170, .16, 1.5, 1.2, 1); noise(s[31], s[37] - .1, 28, 170, .14, 1., .6, 2); noise(s[38], s[41], 28, 170, .14, .8, .6, 3); noise(s[42], s[43], 25, 130, .2, .4, .6, 4)      # deep water around us
# hook
noise(0, w(1, 'years', 0, .45), 30, 260, .26, .3, 1.2, 5); add(H + 'thunder-massive', w(0, 'split', 0, .8), .5); add('impacts/impact-deep-hard', w(0, 'split', 0, .8), .4); add('data/data-number-land', w(1, 'nine|900|950', 0, .3), .34)
add('mechanical/mechanical-ratchet-heavy', w(1, 'nets', 0, .6), .22); add(H + 'drum-big', w(1, 'almost', 0, .85), .4); add('booms-and-bass/boom-drop-soft', w(2, 'dead', 0, .35), .36); add('mechanical/mechanical-switch-heavy', w(2, 'switched', 0, .8), .5); add('digital/digital-power-up', w(2, 'switched', 0, .8), .2)
add('risers-and-fallers/riser-4s-soft', s[3] - .6, .24); add('booms-and-bass/bass-sub-drop-medium', w(3, 'no', 0, .55), .42); add('foley/foley-glass-slide', s[4] + .3, .1)
seg('ctd', 200, 5200, .12, 6)
# colours go out one by one
for k, x in enumerate(G.specT()[:4]): add('digital/digital-power-down', x, .2); add('booms-and-bass/boom-hit-soft', x, .26)
add('digital/digital-glitch-subtle', w(8, 'same', 0, .5) + .7, .3); add('booms-and-bass/bass-sub-drop-short', w(8, 'gone', 0, .92), .5)
add('data/data-number-land', s[9] + .1, .34); add('shimmers/shimmer-long-soft', s[10] + .4, .26); add('shimmers/shimmer-long-sparkle', s[11] + .3, .16); add('impacts/impact-deep-firm', s[12] + .1, .4); add('data/data-number-land', w(12, 'seven|7', 0, .75), .3)
add('data/data-countup-medium', w(13, 'Three|300|350', 0, .65) - .3, .3); add('shimmers/shimmer-long-bright', w(13, 'out', 0, .88) - .2, .24); add('whooshes/whoosh-fast-hard', w(14, 'spit', 0, .6), .3); add('shimmers/shimmer-medium-bright', w(14, 'spit', 0, .6), .3); add('shimmers/shimmer-medium-soft', w(15, 'snow', 0, .9), .26)
add('booms-and-bass/bass-rumble-long', w(17, 'bottom', 0, .4), .36); add(H + 'metal-big', w(17, 'car', 0, .75), .34); add('impacts/impact-heavy-firm', w(18, 'titanium', 0, .2), .24)
add(H + 'thunder-massive', s[19] + .05, .55); add('risers-and-fallers/faller-4s-strong', s[19] + .2, .22); seg('b_opens', 25, 240, .3, 7); seg('b_fly1', 30, 400, .16, 8)
# continents, quake
tt = w(22, 'tore', 0, .5); add(H + 'metal-massive', tt, .34); add('booms-and-bass/bass-rumble-long', tt, .4); noise(tt, e(22) + .3, 24, 200, .24, .1, .8, 9); add('swishes-and-zips/' + (sorted(os.listdir(K + '/swishes-and-zips'))[0][:-4]), w(23, 'jumps', 0, .5), .25); add('booms-and-bass/boom-hit-strong', w(23, 'jumps', 0, .5), .4); add('data/data-number-land', w(23, 'nine|900', 0, .55), .3)
tb = w(24, 'went', 0, .8); add(H + 'thunder-massive', tb, .75); add('booms-and-bass/boom-drop-strong', tb, .5); t1 = w(25, 'turns', 0, .85); noise(tb, t1, 20, 260, .5, .05, .5, 10); add('risers-and-fallers/riser-2s-strong', t1 - 1.9, .22); add('booms-and-bass/bass-sub-drop-medium', t1, .5)
t2 = w(26, 'comes', 0, .05); noise(t2, e(26), 20, 340, .62, .1, .9, 11); add(H + 'slam-massive', w(26, 'breaks|sound', 0, .7), .6); add('booms-and-bass/boom-hit-strong', w(26, 'breaks|sound', 0, .7), .5)
for q in (.30, .66): add('digital/digital-static', w(27, 'instruments', 0, .6) - .1 + 4.6 * q - .3, .1)
# river, robot, island
seg('b_abw', 120, 1600, .1, 12); seg('b_river', 90, 2400, .24, 13); add('data/data-bar-grow', w(30, 'low', 0, .4) - .1, .3); add('data/data-bar-grow', w(30, 'double', 0, .75) - .2, .34); add('data/data-number-land', w(30, 'double', 0, .75) + .6, .34)
add('data/data-number-land', w(31, 'thirty|35', 0, .5), .3); add('booms-and-bass/boom-hit-soft', w(32, "wasn't|not", 0, .08), .4); add('tones/tone-ding-mid', w(32, 'pigs', 0, .3), .16); add('data/data-number-land', w(33, 'thousand|1', 0, .25), .3); add('shimmers/shimmer-medium-soft', w(33, 'garden', 0, .85), .24)
add('risers-and-fallers/riser-2s-soft', s[35] - .3, .24); add('data/data-bar-grow', w(35, 'Three|300', 0, .6) - .1, .34); add('impacts/impact-deep-firm', w(35, 'Eiffel', 0, .85) - .2, .34); add('booms-and-bass/boom-drop-medium', w(36, 'no', 0, .3), .34); seg('b_ato_live', 160, 4200, .24, 14); add('booms-and-bass/bass-sub-drop-long', w(38, 'sank', 0, .45), .45); seg('b_ato_sink', 40, 700, .24, 15); add('shimmers/shimmer-long-soft', s[39] + .2, .22)
# end
add('mechanical/mechanical-lock-heavy', w(40, 'only', 0, .5), .3); add(H + 'drum-big', w(40, 'four|4', 0, .75), .4); seg('b_ever', 60, 1400, .13, 16); add('impacts/impact-deep-hard', w(41, 'tip', 0, .75), .36); add('booms-and-bass/bass-sub-drop-long', w(42, "couldn't", 0, .75), .42); add('data/data-number-land', w(43, 'Rhode', 0, .7), .34); add(H + 'drum-big', w(43, 'else', 0, .88), .3); add('risers-and-fallers/riser-2s-soft', w(44, 'Tell', 0, .85) - 1.6, .16); add('whooshes/whoosh-slow-medium', G.END - G.TAIL, .3); sfx = out[:n]
# music: two Kevin MacLeod pieces, handover on the quake's bang
def cut(f, dur, ss=0): subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(ss), '-i', f'/home/user/Filmler/_music/cand/{f}.mp3', '-t', f'{dur:.3f}', '-ar', '48000', '-ac', '1', f'{B}/mus.wav'], check=True); a = sf.read(f'{B}/mus.wav', dtype='float32')[0]; return a / (np.sqrt(np.mean(a ** 2)) + 1e-9)
mus = np.zeros(n + 9 * sr, np.float32)
def lay(a, t0, fi, fo): m = len(a); env = np.minimum(1, np.arange(m) / (fi * sr)) * np.minimum(1, (m - np.arange(m)) / (fo * sr)); k = int(t0 * sr); q = min(m, len(mus) - k); mus[k:k + q] += (a * env)[:q].astype(np.float32)
A_, B_ = 'Impact_Prelude', 'Echoes_of_Time_v2'; dA = min(196., tb + 1.); a = cut(A_, dA); lay(a, 0, .8, 2.5)
if tb - 1 > dA - 3: lay(cut(A_, tb + 1 - (dA - 3)), dA - 3, 3, 2.5)
rest = G.END - tb; b = cut(B_, min(rest + 1.5, 262), 0); lay(b, tb - 1.5, 2.5, 3.5)
if rest > 258: lay(cut(A_, rest - 252), tb + 252, 4, 3)
mus = mus[:n]; mus[-3 * sr:] *= np.linspace(1, 0, 3 * sr); mus *= .10 / np.sqrt(np.mean(mus ** 2) + 1e-12)
bed = mus + sfx * .9; bed /= max(1., np.abs(bed).max() / .95); sf.write(f'{B}/bed.wav', bed, sr); print('bed ok', round(G.END, 2), 'quake at', round(tb, 1), 'music A', round(dA), 'B', round(rest))
