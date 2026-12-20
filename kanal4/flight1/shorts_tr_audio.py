# Turkish AUDIO TRACK for the (unchanged, English) Shorts: same timeline as shorts.py, TR dub lines (dub_gpu/dub/tr) in the same windows,
# same whooshes + Long_Note_One via vo_mix, -14 LUFS m4a with the exact short duration. python3 shorts_tr_audio.py A|B|C
import os, sys, subprocess, numpy as np, soundfile as sf
os.environ['NO_RENDER'] = '1'
import shorts_tr as S
F = S.F; B = S.B; END = S.END; sr = 48000; N = int(END * sr)
vo = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
for w in S.win:
    a, place, _, _ = S.TRA[w['i']]; k = int(place * sr); m = min(len(a), N - k); vo[k:k + m] += a[:m]
def add(path, t, g):
    a, r = sf.read(path, dtype='float32'); a = a if a.ndim == 1 else a.mean(1)
    if r != sr: a = np.interp(np.arange(0, len(a), r / sr), np.arange(len(a)), a).astype(np.float32)
    k = int(t * sr); m = min(len(a), N - k)
    if m > 0: fx[k:k + m] += a[:m] * g
for p in S.pieces[1:]: add(f'{F.SFX}/whooshes/whoosh-fast-soft.wav', max(0, p['ta'] - 0.12), 0.14)
add(f'{F.SFX}/whooshes/whoosh-medium-soft.wav', END - S.TAIL, 0.35)
sf.write(f'{B}/vo.wav', vo, sr); sf.write(f'{B}/vofx.wav', vo + fx, sr)
subprocess.run(['python3', f'{F.T}/vo_mix.py', '--vo', f'{B}/vofx.wav', '--music', '/home/user/Filmler/_music/doc/Long_Note_One.mp3', '--dur', f'{END:.3f}',
                '--out', f'{B}/mix.wav', '--no-check', '--gap', '15'], check=True, capture_output=True)
os.makedirs('out/dub', exist_ok=True)
out = f"out/dub/Short_{S.key}_{S.cfg['name']}_TR_ses.m4a"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{B}/mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', '-t', f'{END:.3f}', out], check=True)
print('OK', out, round(END, 2))
