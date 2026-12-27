# Whole-Earth shots: real relief (NOAA/NCEI), NASA Blue Marble, PB2002 plate edges. Continents are moved with a real rotation pole (Bullard 1965).
import numpy as np, cv2, math, json, os
from numba import njit, prange
from terra import tone, glow
D = '/dev/shm/rift/dem'; R_ = math.pi / 180; smooth = lambda u: (lambda x: x * x * (3 - 2 * x))(min(1., max(0., u)))
BOX = (-85., -75., 35., 45.)
def shade(e, dlon, lat, ex=14.):
    ky = 111320. * dlon; kx = ky * np.cos(lat * R_)[:, None]; gy, gx = np.gradient(e); gx = gx * ex / kx; gy = gy * ex / ky; q = 1 / np.sqrt(gx * gx + gy * gy + 1); return np.clip((gx * .55 + gy * .48 + .68) * q, 0, 1.25)
def bake():
    e = np.vstack([cv2.imread(f'{D}/big1.tif', -1), cv2.imread(f'{D}/big2.tif', -1)]); bm = cv2.imread(f'{D}/big_bm.jpg')[..., ::-1]; lat = np.linspace(45, -75, 4096); out = {}
    for nm, E, B, lt, dl in (('A', e, bm, lat, 120 / 4096), ('G', cv2.resize(cv2.imread(f'{D}/glb.tif', -1), (3600, 1800), interpolation=cv2.INTER_AREA), cv2.resize(cv2.imread(f'{D}/glb_bm.jpg'), (3600, 1800), interpolation=cv2.INTER_AREA)[..., ::-1], np.linspace(90, -90, 1800), .1), ('R', cv2.imread(f'{D}/ri.tif', -1), cv2.imread(f'{D}/ri_bm.jpg')[..., ::-1], np.linspace(46, 37, 1800), 12 / 2400)):
        E = np.nan_to_num(E); s = shade(cv2.GaussianBlur(E, (0, 0), .8), dl, lt, 14. if nm != 'R' else 7.); b = (B / 255.) ** 2.2; land = np.clip((E + 25) / 50, 0, 1)[..., None]; d = np.clip((E + 6200) / 6000, 0, 1); sea = np.stack([.020 + .22 * d ** 2.6, .040 + .25 * d ** 2.2, .075 + .27 * d ** 1.9], -1) * (s[..., None] * 1.55) ** 1.5; lb = np.clip(b * 1.5, 0, 1) * (.45 + .75 * s[..., None]); wet = b * 1.35 + np.array([.004, .018, .045]); w = lb * land + wet * (1 - land); dr = lb * land + sea * (1 - land)
        for k, v in (('w', w), ('d', dr)): out[nm + k] = np.clip(v ** (1 / 2.2) * 255, 0, 255).astype(np.uint8)
        out[nm + 'l'] = (np.clip((E + 1100) / 250, 0, 1) * 255).astype(np.uint8)          # continental crust incl. shelf
    np.savez(f'{D}/globe.npz', **out); print('globe baked')
T = {}
def L():
    if not T: z = np.load(f'{D}/globe.npz'); T.update({k: z[k] for k in z.files})
    return T
def vec(lon, lat): return np.array([math.cos(lat * R_) * math.cos(lon * R_), math.cos(lat * R_) * math.sin(lon * R_), math.sin(lat * R_)])
def rot(plon, plat, a):
    k = vec(plon, plat); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); a = a * R_; return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
@njit(cache=True, fastmath=True)
def samp(A, x, y, o):
    h, w = A.shape[0], A.shape[1]; x = min(max(x, 0.), w - 1.001); y = min(max(y, 0.), h - 1.001); i, j = int(x), int(y); a, b = x - i, y - j
    for c in range(3): o[c] = ((A[j, i, c] / 255.) ** 2 * (1 - a) + (A[j, i + 1, c] / 255.) ** 2 * a) * (1 - b) + ((A[j + 1, i, c] / 255.) ** 2 * (1 - a) + (A[j + 1, i + 1, c] / 255.) ** 2 * a) * b
@njit(cache=True, fastmath=True)
def samp1(A, x, y):
    h, w = A.shape[0], A.shape[1]; x = min(max(x, 0.), w - 1.001); y = min(max(y, 0.), h - 1.001); i, j = int(x), int(y); a, b = x - i, y - j; return ((A[j, i] * (1 - a) + A[j, i + 1] * a) * (1 - b) + (A[j + 1, i] * (1 - a) + A[j + 1, i + 1] * a) * b) / 255.
@njit(cache=True, fastmath=True)
def look_up(Aw, Ad, Gw, Gd, Rw, Rd, lon, lat, wet, o, q):
    if -76.9 < lon < -65.1 and 37.1 < lat < 45.9: a, b, x, y = Rw, Rd, (lon + 77) / 12 * 2400, (46 - lat) / 9 * 1800
    elif -84.9 < lon < 34.9 and -74.9 < lat < 44.9: a, b, x, y = Aw, Ad, (lon + 85) / 120 * 4096, (45 - lat) / 120 * 4096
    else: a, b, x, y = Gw, Gd, (lon + 180) / 360 * 3600, (90 - lat) / 180 * 1800
    samp(a, x, y, o)
    if wet < 1:
        samp(b, x, y, q)
        for c in range(3): o[c] = o[c] * wet + q[c] * (1 - wet)
@njit(cache=True, fastmath=True)
def row(j, W, H, cam, F, Rt, U, foc, Aw, Ad, Al, Gw, Gd, Rw, Rd, wet, plates, M, sun, dim, dotv, dotr, out):
    o = np.zeros(3); q = np.zeros(3); D2 = 180 / math.pi
    for i in range(W):
        u = (i + .5 - W / 2) / W; v = (H / 2 - j - .5) / W; dx = F[0] * foc + Rt[0] * u + U[0] * v; dy = F[1] * foc + Rt[1] * u + U[1] * v; dz = F[2] * foc + Rt[2] * u + U[2] * v; n = 1 / math.sqrt(dx * dx + dy * dy + dz * dz); dx *= n; dy *= n; dz *= n
        b = cam[0] * dx + cam[1] * dy + cam[2] * dz; c2 = cam[0] ** 2 + cam[1] ** 2 + cam[2] ** 2; disc = b * b - c2 + 1
        if disc < 0:
            m = math.sqrt(max(0., c2 - b * b)) - 1; g = math.exp(-m / .016) * .75 + math.exp(-m / .06) * .16; px, py, pz = cam[0] - b * dx, cam[1] - b * dy, cam[2] - b * dz; g *= max(.12, .55 + .6 * (px * sun[0] + py * sun[1] + pz * sun[2])); out[j, i, 0] = .10 * g; out[j, i, 1] = .36 * g; out[j, i, 2] = .95 * g; continue
        t = -b - math.sqrt(disc); px, py, pz = cam[0] + t * dx, cam[1] + t * dy, cam[2] + t * dz; lat = math.asin(max(-1., min(1., pz))) * D2; lon = math.atan2(py, px) * D2; lf = 0.
        look_up(Aw, Ad, Gw, Gd, Rw, Rd, lon, lat, wet, o, q)
        if plates > 0:                                        # Africa stays, South America is turned back towards it; everything else is plain ocean
            af = samp1(Al, (lon + 85) / 120 * 4096, (45 - lat) / 120 * 4096) if (-19 < lon < 34.8 and -40 < lat < 37 and not (lon < -8 and lat < -10)) else 0.
            x, y, z = M[0, 0] * px + M[0, 1] * py + M[0, 2] * pz, M[1, 0] * px + M[1, 1] * py + M[1, 2] * pz, M[2, 0] * px + M[2, 1] * py + M[2, 2] * pz; la = math.asin(max(-1., min(1., z))) * D2; lo = math.atan2(y, x) * D2; sa = samp1(Al, (lo + 85) / 120 * 4096, (45 - la) / 120 * 4096) if (-82 < lo < -33.5 and -56 < la < 12.8 and not (lo > -55 and la < -48) and not (lo > -42 and la < -28)) else 0.
            r0, g0, b0 = .006, .036, .098; r1, g1, b1 = o[0], o[1], o[2]; w0 = 1 - plates
            r, g, bb = r0, g0, b0
            if af > 0:
                samp(Aw, (lon + 85) / 120 * 4096, (45 - lat) / 120 * 4096, q); s = .55 + .45 * samp1(Al, (lon + 85) / 120 * 4096, (45 - lat) / 120 * 4096); r = r * (1 - af) + (q[0] * 1.1 + .02) * af * s; g = g * (1 - af) + (q[1] * 1.1 + .02) * af * s; bb = bb * (1 - af) + (q[2] * 1.0 + .015) * af * s
            if sa > 0: samp(Aw, (lo + 85) / 120 * 4096, (45 - la) / 120 * 4096, q); r = r * (1 - sa) + (q[0] * 1.1 + .02) * sa; g = g * (1 - sa) + (q[1] * 1.1 + .02) * sa; bb = bb * (1 - sa) + (q[2] * 1.0 + .015) * sa
            o[0], o[1], o[2] = r * plates + r1 * w0, g * plates + g1 * w0, bb * plates + b1 * w0
        nl = px * sun[0] + py * sun[1] + pz * sun[2]; k = max(0., min(1., nl * 1.25 + .28)); k = .05 + 1.25 * k; mu = -(px * dx + py * dy + pz * dz); rim = (1 - max(0., mu)) ** 3.2; sp = 0.
        if dim > 0:
            x = 1 - dim; dd = math.sqrt((px - dotv[0]) ** 2 + (py - dotv[1]) ** 2 + (pz - dotv[2]) ** 2)
            f = max(0., 1 - dd / dotr); f = min(1., f * 5); k = k * (x + dim * .10) + f * dim * 1.6
        out[j, i, 0] = o[0] * k * 1.5 * (1 - rim * .6) + .10 * rim * .8; out[j, i, 1] = o[1] * k * 1.5 * (1 - rim * .6) + .34 * rim * .8; out[j, i, 2] = o[2] * k * 1.5 * (1 - rim * .4) + .85 * rim * .8
@njit(cache=True, parallel=True)
def par(W, H, *a):
    out = np.zeros((H, W, 3), np.float32)
    for j in prange(H): row(j, W, H, *a, out)
    return out
def camera(lon, lat, dist, tlon=None, tlat=None, roll=0.):
    c = vec(lon, lat) * dist; tg = vec(tlon if tlon is not None else lon, tlat if tlat is not None else lat); f = tg - c; f /= np.linalg.norm(f); n = np.array([0, 0, 1.]); r = np.cross(f, n); r /= np.linalg.norm(r); u = np.cross(r, f); c_, s_ = math.cos(roll), math.sin(roll); return c, f, r * c_ + u * s_, u * c_ - r * s_
def draw(cam, W, H, foc=1.0, wet=0., plates=0., theta=0., dim=0., dot=(-71.5, 41.6, .010), sun=(-50, 25)):
    t = L(); c, f, r, u = cam; M = rot(-30.6, 44.0, SGN * theta); s = vec(*sun); return par(W, H, c, f, r, u, foc, t['Aw'], t['Ad'], t['Al'], t['Gw'], t['Gd'], t['Rw'], t['Rd'], wet, plates, M, s, dim, vec(*dot[:2]), dot[2])
SGN = -1.
def proj(P, cam, W, H, foc):
    c, f, r, u = cam; v = P - c; z = v @ f; x = W / 2 + (v @ r) / z * foc * W; y = H / 2 - (v @ u) / z * foc * W; front = (P * (c / np.linalg.norm(c))).sum(-1) > 1 / np.linalg.norm(c) + .004; return x, y, z, front
def line3(im, PS, cam, W, H, foc, col, r, a=1.):           # one or many polylines in one glow layer (blurred at half size: same look, 5x faster)
    lay = np.zeros((H, W), np.uint8)
    for P in (PS if isinstance(PS, list) else [PS]):
        x, y, z, fr = proj(P, cam, W, H, foc)
        for k in range(len(P) - 1):
            if fr[k] and fr[k + 1] and abs(x[k]) < 9e3 and abs(x[k + 1]) < 9e3: cv2.line(lay, (int(x[k] * 8), int(y[k] * 8)), (int(x[k + 1] * 8), int(y[k + 1] * 8)), 255, max(1, int(r * W / 1600)), cv2.LINE_AA, 3)
    lay = lay.astype(np.float32) / 255; s = W / 1600; h = cv2.resize(lay, (W // 2, H // 2), interpolation=cv2.INTER_AREA); g = cv2.resize(cv2.GaussianBlur(h, (0, 0), 2.5 * s) * 1.1 + cv2.GaussianBlur(h, (0, 0), 9 * s) * 1.2, (W, H)); im += ((lay + g) * a)[..., None] * np.array(col, np.float32)
if __name__ == '__main__': bake()
