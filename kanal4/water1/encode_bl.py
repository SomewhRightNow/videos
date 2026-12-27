# Blender frames -> 60 fps clips (motion-compensated in-betweens of our own slow 3D shots) : encode_bl.py [names]
import subprocess, sys, os, glob, re, concurrent.futures as cf
I = '/dev/shm/water1/bl'; O = '/dev/shm/water1/src'; J = {}
for j in re.search(r'JOBS:-([^}]*)', open('/home/user/Filmler/kanal4/water1/bl/queue.sh').read()).group(1).split(): s, n, st = j.split(':'); J[s] = (int(n), int(st))
def run(s):
    n, st = J[s]; f = sorted(glob.glob(f'{I}/{s}/f_*.jpg')); need = len(range(0, n + 1, st)); o = f'{O}/b_{s}.mp4'
    if len(f) < need: return s, f'WAIT {len(f)}/{need}'
    if os.path.exists(o) and os.path.getmtime(o) > max(map(os.path.getmtime, f)): return s, 'have'
    vf = 'minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,' if s not in ('jet', 'jet2') else 'minterpolate=fps=60:mi_mode=blend,'
    r = subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', f'30/{st}', '-pattern_type', 'glob', '-i', f'{I}/{s}/f_*.jpg', '-vf', vf + 'scale=2560:1440:flags=lanczos,unsharp=5:5:0.35,format=yuv420p', '-c:v', 'libx264', '-crf', '13', '-preset', 'veryfast', '-threads', '1', o + '.p.mp4'], capture_output=True, text=True)
    if r.returncode: return s, r.stderr[-200:]
    os.rename(o + '.p.mp4', o); return s, 'ok'
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(int(os.environ.get("J", "4"))) as ex:
        for r in ex.map(run, sys.argv[1:] or list(J)): print(*r, flush=True)
