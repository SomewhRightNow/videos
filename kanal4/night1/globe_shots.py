# night1 globe shots (vertical 1440x2560). python3 globe_shots.py <shot> <n_frames> [frame_idx_for_test]
import sys, math, numpy as np, subprocess, json
from PIL import Image
sys.path.insert(0, '/home/user/Filmler/kanal4/night1'); import earthlib as E
VW, VH = 1440, 2560; DEC = -23.44
def sunw(lat, lon):
    la, lo = math.radians(lat), math.radians(lon); return np.array([math.cos(la)*math.sin(lo), math.sin(la), math.cos(la)*math.cos(lo)])
def proj(lat, lon, lat0, lon0, roll, cx, cy, R):
    M = E.rot(lat0, lon0, roll); v = M @ sunw(lat, lon); return cx + v[0]*R, cy - v[1]*R, v[2] > 0
sm = lambda x: x*x*(3-2*x)
BG = E.stars(VW, VH, 900, seed=7)
def shot(name, u):
    if name == 'g1':     # approach Alaska in polar night; Alaska at local noon
        lat0 = 38 + 26*sm(u); lon0 = -150 - 7*sm(u); R = 760 + 520*sm(u); roll = 0
        s = sunw(DEC, -156.8); cx, cy = VW/2, VH*0.47 + 150*sm(u)
    elif name == 'g2':   # tilt diagram, sun from the right, Earth spinning
        lam = -40 + 50*u; lat0, lon0, roll = 0, lam - 90, -DEC; R = 600; cx, cy = VW/2, VH*0.47
        s = sunw(DEC, lam)
    elif name == 'g3':   # from above the north: Arctic stays dark while Earth turns
        lat0 = 62; lon0 = -60 + 120*u; roll = 0; R = 640; cx, cy = VW/2, VH*0.47
        s = sunw(DEC, -20)
    elif name == 'g4':   # from below the south: Antarctica in full sun
        lat0 = -64; lon0 = 0 + 60*u; roll = 0; R = 640; cx, cy = VW/2, VH*0.47
        s = sunw(DEC, 10)
    M = E.rot(lat0, lon0, roll); sc = M @ s
    im = E.render(VW, VH, cx, cy, R, lat0, lon0, tuple(sc), roll=roll, ss=1, lights=2.2, atmo=0.05)
    out = E.screen(BG, im)
    meta = dict(lat0=lat0, lon0=lon0, roll=roll, cx=cx, cy=cy, R=R)
    return out, meta
if __name__ == '__main__':
    name, n = sys.argv[1], int(sys.argv[2])
    if len(sys.argv) > 3:
        k = int(sys.argv[3]); im, m = shot(name, k/(n-1)); im.save(f'/dev/shm/night1/test_{name}_{k}.jpg', quality=90); print(m); sys.exit()
    metas = []
    p = subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r','30','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',f'/dev/shm/night1/{name}.mp4'], stdin=subprocess.PIPE)
    for k in range(n):
        im, m = shot(name, k/(n-1)); metas.append(m); p.stdin.write(np.asarray(im.convert('RGB')).tobytes())
    p.stdin.close(); p.wait(); json.dump(metas, open(f'/dev/shm/night1/{name}.json','w')); print('done', name)
