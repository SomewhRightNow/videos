# re-render only the changed pieces and splice them into ov.mp4 at its own keyframes (closed GOPs, stream copy for the rest)
# usage: patch_ov.py OLD_LONG.py   (compares the shot lists; run `PIECES=only python3 long.py` first)
import subprocess, sys, os, importlib.util, io, contextlib, bisect, numpy as np
def load(path, name):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp)
    with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(m)
    return m
G = load('long.py', 'gnew'); O = load(sys.argv[1], 'gold'); B, FPS, VW, VH = G.B, G.FPS, G.VW, G.VH; NF = round(G.END * FPS)
key = lambda p: (p['src'], p['off'], p['mv'], round(p['ta'] * FPS), round(p['tb'] * FPS)); old = {key(p) for p in O.pieces}
ch = [(round(p['ta'] * FPS), round(p['tb'] * FPS)) for p in G.pieces if key(p) not in old]
kf = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts_time,flags', '-of', 'csv=p=0', f'{B}/ov.mp4'], capture_output=True, text=True).stdout
K = sorted(round(float(l.split(',')[0]) * FPS) for l in kf.split() if 'K' in l.split(',')[1]) + [NF]
R = []
for a, b in ch:
    a = K[bisect.bisect_right(K, a) - 1]; b = K[bisect.bisect_left(K, b)]
    if R and a <= R[-1][1]: R[-1][1] = max(b, R[-1][1])
    else: R.append([a, b])
print('changed', ch, '\nre-render', R, sum(b - a for a, b in R), 'of', NF)
def enc(a, b, out):
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{max(0, (a - 0.5) / FPS):.4f}', '-i', f'{B}/base.mp4', '-frames:v', str(b - a), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    e = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'faster', '-threads', '2',
        '-vf', 'scale=out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    n = a
    while n < b:
        buf = dec.stdout.read(VW * VH * 3)
        if len(buf) < VW * VH * 3: break
        e.stdin.write(G.compose(np.frombuffer(buf, np.uint8).reshape(VH, VW, 3), n / FPS).tobytes()); n += 1
    e.stdin.close(); e.wait(); return n == b
jobs = []
for a, b in R:                                   # split long ranges so 4 workers finish together
    k = max(1, round((b - a) / 110)); jobs += [(a + (b - a) * j // k, a + (b - a) * (j + 1) // k) for j in range(k)]
q = [[] for _ in range(4)]
for j in sorted(jobs, key=lambda x: x[0] - x[1]): min(q, key=lambda w: sum(b - a for a, b in w)).append(j)
pids = []
for w in q:
    pid = os.fork()
    if pid == 0: os._exit(0 if all([enc(a, b, f'{B}/x{a}.mp4') for a, b in w]) else 3)
    pids.append(pid)
assert all(os.waitpid(p, 0)[1] == 0 for p in pids), 'segment failed'
L = []; pos = 0
def keep(a, b):
    o = f'{B}/k{a}.mp4'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{(a + 0.3) / FPS:.4f}', '-i', f'{B}/ov.mp4', '-frames:v', str(b - a), '-c', 'copy', '-avoid_negative_ts', 'make_zero', o], check=True); L.append(o)
for a, b in R:
    if a > pos: keep(pos, a)
    L += [f'{B}/x{x}.mp4' for x, y in sorted(jobs) if a <= x < b]; pos = b
if pos < NF: keep(pos, NF)
open(f'{B}/xl.txt', 'w').write(''.join(f"file '{f}'\n" for f in L))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/xl.txt', '-c', 'copy', f'{B}/ov_new.mp4'], check=True)
n = int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f'{B}/ov_new.mp4'], capture_output=True, text=True).stdout.strip().strip(','))
print('frames', n, 'expected', NF, 'OK' if n == NF else 'MISMATCH')
