# splice.py: put re-rendered key-frame aligned patches (RANGE=a,b film.py) back into ov.mp4 without re-encoding. args: a,b ...
import subprocess, sys, os
B = os.environ.get('LB', '/dev/shm/rift/L'); FPS = 30; NF = int(os.environ.get('NF', 10840))
P = sorted(tuple(int(x) for x in a.split(',')) for a in sys.argv[1:]); segs = []; c = 0
def cut(a, b):
    f = f'{B}/sp_{a}.mp4'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f'{(a + .3) / FPS if a else 0:.5f}', '-i', f'{B}/ov.mp4', '-map', '0:v', '-c', 'copy', '-frames:v', str(b - a), '-avoid_negative_ts', 'make_zero', f], check=True); return f
for a, b in P:
    if a > c: segs.append((cut(c, a), a - c))
    segs.append((f'{B}/patch_{a}.mp4', b - a)); c = b
if c < NF: segs.append((cut(c, NF), NF - c))
n = lambda f: int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(','))
for f, k in segs: print(f, k, n(f)); assert n(f) == k
open(f'{B}/sl.txt', 'w').write(''.join(f"file '{f}'\n" for f, _ in segs))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/sl.txt', '-c', 'copy', f'{B}/ov_new.mp4'], check=True)
assert n(f'{B}/ov_new.mp4') == NF; os.replace(f'{B}/ov_new.mp4', f'{B}/ov.mp4')
for f, _ in segs:
    if '/sp_' in f: os.remove(f)
print('splice ok')
