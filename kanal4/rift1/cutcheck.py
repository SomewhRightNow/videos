# unplanned cuts in base.mp4: scene peaks away from planned piece boundaries (flash frames = very close to a boundary)
import os, subprocess, re, io, contextlib
os.environ.setdefault('VO', 'vo')
from concurrent.futures import ThreadPoolExecutor
with contextlib.redirect_stdout(io.StringIO()): import film as G
cuts = [p['ta'] for p in G.pieces] + [G.END]
def run(k):
    a = k * 45; r = subprocess.run(['ffmpeg', '-v', 'info', '-threads', '1', '-ss', str(a), '-t', '45.2', '-i', f'{G.B}/base.mp4', '-vf', "scale=320:-2,select='gt(scene,0.16)',showinfo", '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return [a + float(x) for x in re.findall(r'pts_time:([\d.]+)', r)]
with ThreadPoolExecutor(3) as ex: T = sorted({round(x, 2) for l in ex.map(run, range(int(os.environ.get("K0", 0)), int(os.environ.get("K1", G.END // 45 + 1)))) for x in l})
bad = [(t, round(min((abs(t - c) for c in cuts)), 2)) for t in T if min(abs(t - c) for c in cuts) > 0.05]
print('peaks', len(T), 'planned', len(cuts) - 1, 'inside shots (time, distance):', bad, 'FLASH FRAMES:', [b for b in bad if b[1] < 0.6])
