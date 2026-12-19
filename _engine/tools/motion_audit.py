# Motion audit (KANAL4 PROFESYONEL STANDART): share of static seconds + first-3-second check.
# python3 motion_audit.py <video> [--thr 0.35] [--max-static 0.05]  -> exit 2 on fail
# A second is "static" when the median frame-to-frame mean abs difference (gray, 320px, 10 fps) is below thr.
import argparse, subprocess, sys, numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('--thr', type=float, default=0.35)
ap.add_argument('--max-static', type=float, default=0.05); ap.add_argument('--fps', type=int, default=10); a = ap.parse_args()
w, h = 320, 180
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', a.video, '-vf', f'fps={a.fps},scale={w}:{h},format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
prev = None; d = []
while True:
    b = p.stdout.read(w * h)
    if len(b) < w * h: break
    f = np.frombuffer(b, np.uint8).astype(np.float32)
    if prev is not None: d.append(np.abs(f - prev).mean())
    prev = f
d = np.array(d); n = len(d) // a.fps
sec = np.array([np.median(d[k * a.fps:(k + 1) * a.fps]) for k in range(n)])
static = sec < a.thr; ratio = static.mean() if n else 1
runs = []; k = 0
while k < n:
    if static[k]:
        j = k
        while j < n and static[j]: j += 1
        runs.append((k, j)); k = j
    else: k += 1
first3 = sec[:3].mean() if n >= 3 else 0
print(f'seconds {n}  static {static.sum()} ({ratio:.1%})  first3_motion {first3:.2f}')
for r in runs: print(f'  static {r[0]}s-{r[1]}s')
ok = ratio <= a.max_static and first3 >= a.thr * 2
print('MOTION_AUDIT', 'PASS' if ok else 'FAIL'); sys.exit(0 if ok else 2)
