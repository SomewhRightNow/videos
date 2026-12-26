# SFX bed for crawl1 (CC0 sfx-kit): hits on hook, whoosh on each graphic, count-ups, clock, fuel drain, level slide, cut swishes.
import sys, os, numpy as np, soundfile as sf
sys.argv = [sys.argv[0]]; os.environ.pop('PREVIEW', None)
import short as S
K = '/home/user/Filmler/_sfx/sfx-kit/sounds'; sr = 48000
out = np.zeros(int(S.END * sr) + sr, np.float32)
def add(name, t, g=0.5):
    a, r = sf.read(f'{K}/{name}.wav', dtype='float32', always_2d=True); a = a.mean(1)
    if r != sr: a = np.interp(np.arange(0, len(a), r / sr), np.arange(len(a)), a).astype(np.float32)
    k = int(max(0, t) * sr); n = min(len(a), len(out) - k); out[k:k + n] += a[:n] * g
wt = S.wt
add('cinematic-hits/cinematic-slam-massive', 0.0, 0.55)
add('booms-and-bass/bass-rumble-long', 0.0, 0.35)
for p in S.pieces[1:]: add('whooshes/whoosh-fast-soft', p['ta'] - 0.08, 0.22)
add('whooshes/whoosh-medium-medium', S.start[1], 0.3)
add('data/data-countup-medium', wt(1, '6.6'), 0.4); add('data/data-number-land', wt(1, '6.6') + 0.9, 0.45)
add('data/data-progress-long', wt(1, '6.6') + 1.0, 0.3)
add('data/data-bar-grow', wt(2, '11'), 0.45); add('cinematic-hits/cinematic-metal-big', wt(2, '11') + 0.85, 0.35)
add('data/data-progress-short', wt(3, 'Less'), 0.35)
add('time/time-clock-fast', wt(3, '4'), 0.35)
add('data/data-decrease-long', wt(4, 'gallon'), 0.4); add('data/data-countup-long', wt(4, 'gallon'), 0.25)
add('mechanical/mechanical-slider-heavy', wt(5, 'ramp'), 0.45); add('data/data-number-land', wt(5, 'level'), 0.4)
add('data/data-countup-medium', wt(6, '60'), 0.4); add('cinematic-hits/cinematic-drum-big', wt(6, '60') + 1.2, 0.35)
add('whooshes/whoosh-slow-medium', S.END - S.TAIL, 0.35)
pk = np.abs(out).max()
if pk > 0.95: out *= 0.95 / pk
sf.write('/dev/shm/crawl1/sfx.wav', out[:int(S.END * sr)], sr); print('sfx ok', round(S.END, 2))
