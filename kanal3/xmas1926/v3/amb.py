#!/usr/bin/env python3
"""Sound bed for v3: score (Kevin MacLeod, film/audio/score.wav) + ambience under it.
Ambience: synthesized hearth crackle + winter wind (no samples), CC0 room tone / city night / clock from _sfx.
Sections follow the narration: parlor (1-24, 33-40), Prohibition streets (25-32), exterior night (41).
  python3 amb.py  -> /dev/shm/x3/bed.wav
"""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt
SR = 48000
F = '/home/user/Filmler/kanal3/xmas1926/film'
X = '/home/user/Filmler/_sfx'
tim = json.load(open(f'{F}/audio/timing.json')); DUR = tim['total_duration'] + 0.5
SEG = {s['id']: s for s in tim['segments']}
N = int(DUR * SR); rng = np.random.default_rng(3)

def rd(p, ch=2):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy()

def loop(a, n):
    r = np.tile(a, (n // len(a) + 1, 1))[:n]; return r

def rms(a): return float(np.sqrt((a ** 2).mean()) + 1e-9)

def env(spans, fade=1.5):
    e = np.zeros(N, np.float32); t = np.arange(N) / SR
    for a, b in spans:
        e = np.maximum(e, np.clip((t - a) / fade, 0, 1) * np.clip((b - t) / fade, 0, 1))
    return e[:, None]

def at(i): return SEG[i]['start'] - 0.6
def to(i): return SEG[i]['end'] + 0.6

# hearth crackle: brown-ish hiss + random pops
hiss = sosfilt(butter(2, [300, 4000], 'bandpass', fs=SR, output='sos'), rng.normal(0, 1, N)).astype(np.float32)
hiss *= (0.5 + 0.5 * np.abs(np.convolve(rng.normal(0, 1, N // 2400 + 2), np.ones(3) / 3, 'same')).repeat(2400)[:N]).astype(np.float32)
pops = np.zeros(N, np.float32)
for k in rng.integers(0, N - 4000, int(DUR * 9)):
    L = int(rng.integers(60, 900)); pops[k:k + L] += rng.normal(0, 1, L) * np.exp(-np.arange(L) / (L / 4)) * rng.uniform(0.6, 3.5)
pops = sosfilt(butter(2, 900, 'highpass', fs=SR, output='sos'), pops).astype(np.float32)
fire = (hiss * 0.25 + pops)[:, None] * np.array([[1.0, 0.85]], np.float32)
# winter wind: low-passed noise with slow gusts
wn = sosfilt(butter(2, [80, 900], 'bandpass', fs=SR, output='sos'), rng.normal(0, 1, (N, 2)), axis=0).astype(np.float32)
t = np.arange(N) / SR
wind = wn * (0.55 + 0.45 * np.sin(t * 0.37) * np.sin(t * 0.11 + 1))[:, None]

room = loop(rd(f'{X}/Meta-open-sound/corpora/oculus-audio-pack/ogg/AMBHome_RoomTone_LOOP_01.ogg'), N)
city = loop(rd(f'{X}/Meta-open-sound/corpora/oculus-audio-pack/ogg/AMBUrbn_CityAmerican_LOOP_01.ogg'), N)
city = sosfilt(butter(2, 2500, 'lowpass', fs=SR, output='sos'), city, axis=0).astype(np.float32)   # distant, night

parlor = [(0, to(24)), (at(33), to(40))]
street = [(at(25), to(32))]
outside = [(0, to(1)), (at(41), DUR)]
amb = (fire / rms(fire) * 0.06 * env(parlor) + room / rms(room) * 0.035 * env(parlor + street)
       + city / rms(city) * 0.05 * env(street) + wind / rms(wind) * 0.05 * env(outside))

score = rd(f'{F}/audio/score.wav')[:N]
if len(score) < N: score = np.vstack([score, np.zeros((N - len(score), 2), np.float32)])
bed = score + amb * rms(score[score.any(1)]) / 0.06 * 0.25     # ambience ~12 dB under the score
bed /= max(1.0, np.abs(bed).max() / 0.95)
import soundfile as sf
sf.write('/dev/shm/x3/bed.wav', bed, SR); print('bed', DUR)
