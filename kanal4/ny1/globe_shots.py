# ny1 globe shots (vertical 1440x2560, 30 fps). python3 globe_shots.py <shot> <n_frames> [test_frame]
# Sun = real position on Dec 31 at UTC hour T (subsolar lat -23.1, lon -15*(T-12)); city lights on the night side.
import sys, math, numpy as np, subprocess, json, os
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import earthlib as E
VW, VH = 1440, 2560; DEC = -23.1; B = '/dev/shm/ny1'
def sunw(lat, lon):
    la, lo = math.radians(lat), math.radians(lon); return np.array([math.cos(la)*math.sin(lo), math.sin(la), math.cos(la)*math.cos(lo)])
def proj(lat, lon, lat0, lon0, roll, cx, cy, R):
    M = E.rot(lat0, lon0, roll); v = M @ sunw(lat, lon); return cx + v[0]*R, cy - v[1]*R, v[2] > 0
sm = lambda x: x*x*(3-2*x)
BG = E.stars(VW, VH, 900, seed=11)
def shot(name, u):
    cx, cy, roll = VW/2, VH*0.47, 0
    if name == 'g1':     # hook: night sweeps over the Pacific, camera drifts west with midnight
        T = 6 + 6*u; lat0, lon0, R = 15, -15*T + 70, 640
    elif name == 'g2':   # dive to Kiritimati just before 10:00 UTC (its midnight)
        T = 2.5; lat0 = 10 - 8*sm(u); lon0 = -180 + 22.6*sm(u); R = 640 + 1900*sm(u)
    elif name == 'g3':   # date line over the Pacific, daylight to read it
        T = 0.5 + 1.5*u; lat0, lon0, R = 2, -172 + 6*u, 1050
    elif name == 'g4':   # midnight races west: camera 30 deg ahead (west) of the midnight meridian
        T = 11 + 17*u; lat0 = 22; lon0 = -15*T - 30; R = 640
    elif name == 'g5':   # Samoa vs American Samoa, 24 hours apart
        T = 22.5; lat0 = -10 - 4*sm(u); lon0 = -176 + 4.8*sm(u); R = 900 + 1500*sm(u)
    s = sunw(DEC, -15*(T - 12)); M = E.rot(lat0, lon0, roll); sc = M @ s
    im = E.render(VW, VH, cx, cy, R, lat0, lon0, tuple(sc), roll=roll, ss=1, lights=2.4, atmo=0.05)
    return E.screen(BG, im), dict(lat0=lat0, lon0=lon0, roll=roll, cx=cx, cy=cy, R=R, T=T)
if __name__ == '__main__':
    name, n = sys.argv[1], int(sys.argv[2])
    if len(sys.argv) > 3:
        k = int(sys.argv[3]); im, m = shot(name, k/(n-1)); im.save(f'{B}/test_{name}_{k}.jpg', quality=90); print(m); sys.exit()
    metas = []
    p = subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r','30','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',f'{B}/{name}.mp4'], stdin=subprocess.PIPE)
    for k in range(n):
        im, m = shot(name, k/(n-1)); metas.append(m); p.stdin.write(np.asarray(im.convert('RGB')).tobytes())
    p.stdin.close(); p.wait(); json.dump(metas, open(f'{B}/{name}.json','w')); print('done', name)
