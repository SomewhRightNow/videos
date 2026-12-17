# render a time span of the v3 film (silent) to /dev/shm/x3/span.mp4: python3 span.py <t0> <t1>
import sys, subprocess, importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('v3build', os.path.join(HERE, 'build.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
b2 = m.b2; film = b2.Film(); t0, t1 = float(sys.argv[1]), float(sys.argv[2])
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{b2.W}x{b2.H}', '-r', str(b2.FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', '/dev/shm/x3/span.mp4'], stdin=subprocess.PIPE)
for f in range(int(round(t0 * b2.FPS)), int(round(t1 * b2.FPS))):
    p.stdin.write(film.frame(f / b2.FPS, f).tobytes())
p.stdin.close(); p.wait(); print('span', t0, t1)
