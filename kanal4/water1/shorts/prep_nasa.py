# public-domain clips -> 1440x2560 vertical pieces for the water1 Shorts -> /dev/shm/water1/V/<name>.mp4
# name: src, offset, seconds, crop w:h (px of source), centre x (0-1), centre y, mode full|fit(black pad)|card
import subprocess, sys, concurrent.futures as cf
S = '/dev/shm/water1/src'; O = '/dev/shm/water1/V'
J = {'wd': ('wd', 6.4, 5.4, 608, 1080, .705, .5, 'full'), 'ns2': ('ns2', .3, 3.2, 810, 1440, .345, .5, 'full'), 'merge': ('ns', 31.0, 2.8, 608, 1080, .505, .5, 'full'),
     'prim': ('prim', 0.0, 5.4, 608, 1080, .33, .5, 'full'), 'app': ('app', 1.0, 5.0, 608, 1080, .5, .5, 'full'), 'bare': ('bare', 1.5, 5.0, 608, 1080, .5, .5, 'full'),
     'boom': ('boom', 0, 1.6, 810, 1440, .53, .5, 'full'), 'boom2': ('boom', 5.7, 2.25, 810, 1440, .45, .5, 'full'), 'redwing': ('redwing', .5, 4.4, 596, 446, 0, 0, 'card'), 'ocean': ('ocean', 7.0, 4.0, 1440, 1440, .5, .5, 'fit'), 'jup': ('jup', 28.5, 3.2, 810, 1440, .5, .5, 'full')}
def run(n):
    s, o, d, w, h, cx, cy, m = J[n]; nf = round(d * 30); u = f'min(t/{d},1)'
    if m == 'card':
        fc = (f"[0:v]fps=30,crop=596:446:22:14,scale=1376:1030:flags=lanczos,setsar=1,split[a][b];[a]scale=-2:2560,crop=1440:2560,boxblur=36:3,eq=brightness=-0.12:saturation=0.8[bg];"
              f"[b]scale='1376*(1+0.08*{u})':-2:eval=frame:flags=lanczos,crop=1376:1030,unsharp=5:5:0.6,pad=1392:1046:8:8:color=0xE8E2D0[fg];[bg][fg]overlay=(W-w)/2:720,format=yuv420p[v]")
    else:
        sh = f"scale=1440:-2:flags=lanczos,pad=1440:2560:0:(oh-ih)/2:black," if m == 'fit' else 'scale=1440:2560:flags=lanczos,'
        fc = f"[0:v]fps=30,crop={w}:{h}:iw*{cx}-{w}/2:(ih-{h})*{cy},{sh}scale='1440*(1+0.07*{u})':-2:eval=frame:flags=lanczos,crop=1440:2560,setsar=1,unsharp=5:5:0.45,format=yuv420p[v]"
    r = subprocess.run(['nice', '-n', '4', 'ffmpeg', '-y', '-v', 'error', '-ss', str(o), '-i', f'{S}/{s}.mp4', '-filter_complex', fc, '-map', '[v]', '-frames:v', str(nf), '-c:v', 'libx264', '-crf', '13', '-preset', 'veryfast', '-threads', '2', f'{O}/{n}.mp4'], capture_output=True, text=True)
    return n, r.stderr[-200:] or 'ok'
with cf.ThreadPoolExecutor(2) as ex: [print(*r, flush=True) for r in ex.map(run, sys.argv[1:] or list(J))]
if not sys.argv[1:]: subprocess.run(f"cd {O}; for n in {' '.join(J)}; do ffmpeg -y -v error -ss 1.2 -i $n.mp4 -frames:v 1 -vf scale=288:512 t_$n.jpg; done; ffmpeg -y -v error {' '.join('-i t_%s.jpg' % n for n in J)} -filter_complex 'xstack=inputs=10:layout=" + '|'.join(f'{(i % 5) * 288}_{(i // 5) * 512}' for i in range(10)) + f"' sheet.jpg", shell=True); print('PREP_DONE')
