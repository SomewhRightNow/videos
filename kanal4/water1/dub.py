# finished dub track: dub.py <lang> [vo dir] -> out/dub/water1_<lang>.m4a (exact video length, same music + effects as the English video, -14 LUFS)
import os, sys, subprocess, json, re, difflib, numpy as np, soundfile as sf
J = json.load(open('/home/user/Filmler/kanal4/water1/dub_job.json')); lg = sys.argv[1]; V = sys.argv[2] if len(sys.argv) > 2 else f"{J['out']}/{lg}"; sr = 48000; END = 269.2333; N = len(J['slots'])
O = '/dev/shm/water1/out/dub'; B = '/dev/shm/water1/L'; T = '/home/user/Filmler/_engine/tools'; os.makedirs(O, exist_ok=True); vo = np.zeros(int(END * sr) + sr, np.float32); start = J['start']; late = 0.; mx = 0; R = []
def spread(a, extra):       # a short line in a long slot: lengthen its own sentence pauses (max +1.1 s each) so the voice follows the pictures, no long silence at the end
    h = int(.01 * sr); e = np.array([np.sqrt(np.mean(a[k:k + h] ** 2)) for k in range(0, len(a) - h, h)]); q = e < e.max() * 10 ** (-32 / 20); runs = []; k = 0
    while k < len(q):
        if q[k]:
            j = k
            while j < len(q) and q[j]: j += 1
            if j - k >= 16 and k > 20 and j < len(q) - 20: runs.append((j - k, (k + j) // 2 * h))
            k = j
        else: k += 1
    runs = sorted(sorted(runs, reverse=True)[:3], key=lambda x: x[1]); tot = sum(r[0] for r in runs) or 1; out = []; p0 = 0
    for ln, m in runs: out += [a[p0:m], np.zeros(int(min(1.1, extra * ln / tot) * sr), np.float32)]; p0 = m
    return np.concatenate(out + [a[p0:]])
rms = lambda a: 20 * np.log10(np.sqrt(np.mean(a[np.abs(a) > .02] ** 2)) + 1e-6)
for i in range(N):
    a, _ = sf.read(f'{V}/{i:02d}.wav', dtype='float32'); a = a * 10 ** ((-20 - rms(a)) / 20); d = len(a) / sr; nxt = start[i + 1] if i + 1 < N else END - .5
    t0 = max(start[i], late); av = nxt + (.22 if i + 1 < N else 0) - t0 - .10; k = max(1., d / av); mx = max(mx, k); k = min(k, 1.25)
    room = nxt - t0 - d
    if room > 1.3 and i + 1 < N: a = spread(a, room - .7); d = len(a) / sr
    if k > 1.01:
        p, q = f'/dev/shm/w/dubi_{lg}.wav', f'/dev/shm/w/dubo_{lg}.wav'; sf.write(p, a, sr, subtype='FLOAT'); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', p, '-af', f'atempo={k:.4f}', '-c:a', 'pcm_f32le', q], check=True); a, _ = sf.read(q, dtype='float32')
    f = int(.008 * sr); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f); j = int(t0 * sr); vo[j:j + len(a)] += a; late = t0 + len(a) / sr + .08; R.append((round(t0, 2), round(t0 + len(a) / sr, 2), round(k, 2)))
    if k > 1.15 or late > nxt + .4: print('TIGHT', lg, i, 'tempo', round(k, 2), 'over', round(late - nxt, 2))
sf.write(f'{B}/vo_{lg}.wav', vo[:int(END * sr)] * .9, sr); json.dump(R, open(f'{B}/vo_{lg}.json', 'w'))
pol = "[0:a]highpass=f=70,equalizer=f=190:t=q:w=1:g=1.2,equalizer=f=3400:t=q:w=1.2:g=-1,acompressor=threshold=-22dB:ratio=2.5:attack=12:release=140:makeup=1.6,asplit[d][w];[w][1:a]afir=dry=0:wet=1,volume=-19dB[r];[d][r]amix=inputs=2:normalize=0:duration=first[o]"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{B}/vo_{lg}.wav', '-i', f'{B}/room.wav', '-filter_complex', pol, '-map', '[o]', '-ar', '48000', f'{B}/volp_{lg}.wav'], check=True)
r = subprocess.run(['python3', f'{T}/vo_mix.py', '--vo', f'{B}/volp_{lg}.wav', '--music', f'{B}/bed.wav', '--dur', str(END), '--out', f'{B}/mix_{lg}.wav', '--gap', '14', '--no-check'], capture_output=True, text=True); print(lg, 'max tempo', round(mx, 2), r.stdout.strip(), r.stderr[-200:])
out = f'{O}/water1_{lg}.m4a'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{B}/mix_{lg}.wav', '-af', 'apad=pad_dur=1', '-t', f'{END + .02:.4f}', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-ac', '2', '-movflags', '+faststart', out], check=True)
print(out, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip())
