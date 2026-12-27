# scenes.py - all 3D shots of rift1.  test: scenes.py test name u,u,u   | render: scenes.py render name seconds [part/parts]
import sys, os, math, time; from terra import *
_C = {}
def L(n):
    if n not in _C:
        z = np.load(f'{D}/{n}.npz'); d = {k: z[k] for k in z.files}; d['HM'] = mips(d['H']); _C[n] = d
    return _C[n]
ROCK = np.zeros((2, 1, 3), np.float32); ROCK[0, 0] = (.095, .10, .108); ROCK[1, 0] = (.215, .215, .205)       # cliff / mud
Z1 = np.zeros((1, 1), np.float32); NOLP = np.zeros((1, 8)); NZ = fbm(1024, 9, 1.5, 3); SN = Snow(1500, 60.)
def frame(d, cam, tgt, foc, W, H, P, lp=NOLP, roll=0., col=None):
    F, R, U = look(cam, tgt, roll); out = np.zeros((H, W, 3), np.float32); dep = np.zeros((H, W), np.float32)
    render(d['HM'], d['S'], d['A'], d.get('COL', ROCK) if col is None else col, d.get('ST', Z1), d.get('NT', Z1), NZ, np.array(cam, float), F, R, U, foc, W, H, P, lp, out, dep); return out, dep, (np.array(cam, float), F, R, U, foc)
def lx(lon): return (lon + 22.8) * 960
def ly(lat): return (1.0 - lat) * 960
def mix(a, b, u): return np.array(a, float) * (1 - u) + np.array(b, float) * u
def yc(x): Y = L('crack')['YC']; return float(np.interp(x, np.arange(len(Y)), Y))
DEEP = dict(kstep=.28, bump=1.3, dens=.0046, zmax=-20., tmax=2600., amb=1.0, key=1.7, fl=(.0015, .005, .014), fh=(.010, .050, .105), zlo=-270., shaft=0.)
def flo(x):
    d = L('crack')
    if 'FL' not in d: Y = d['YC']; f = d['H'][Y.astype(int), np.arange(len(Y))]; d['FL'] = cv2.GaussianBlur(f[None], (0, 0), 45)[0]
    return float(np.interp(x, np.arange(len(d['FL'])), d['FL']))
def fly(x0, x1, z0, z1, off0=0., off1=0., ahead=330., dz=-14., foc=.75, sub=False, **kw):     # flight along the crack
    d = L('crack')
    def f(u, t, W, H):
        x = x0 + (x1 - x0) * u; o = off0 + (off1 - off0) * u; s = 1 if x1 > x0 else -1; ys = np.mean([yc(x + k) for k in (-60, -30, 0, 30, 60)]); xt = x + s * ahead; yt = np.mean([yc(xt + k) for k in (-90, -45, 0, 45, 90)]); z = z0 + (z1 - z0) * u + max(flo(x), flo(x + s * 90) - 6); cam = [x, ys + o, z]; tg = [xt, yt + o * .3, z + dz]
        P = {**DEEP, **kw}; lp = NOLP
        if sub:
            q = [x + s * (90 + 25 * u), np.mean([yc(x + s * 100 + k) for k in (-40, 0, 40)]) + o * .5 + 6 * math.sin(t * .7), z - 9 + 2 * math.sin(t * .9)]; lp = np.array([[*q, 5.5, 48., 1., .93, .74]])
        im, dep, c = frame(d, cam, tg, foc, W, H, pack(tm=t, **P), lp, roll=.03 * math.sin(t * .4))
        if sub:
            X, Y, Zz = project(q, *c, W, H)
            if Zz > 0: glow(im, X, Y, W * .0045 * 100 / Zz, (2.4, 2.2, 1.7))
        SN.draw(im, c[0], *c[1:], t, .35); return tone(im, 1.25, seed=int(t * 30))
    return f
SC = {}
SC['fly1'] = fly(3300, 4100, 52, 30, 0, 0)
SC['fly2'] = fly(5400, 4450, 70, 26, 20, 0)
SC['sub1'] = fly(3850, 4120, 34, 24, 0, 0, ahead=260, sub=True, key=.9)
def opens(u, t, W, H):                                       # over the flat sea floor, then the ground drops away
    d = L('crack'); X0 = 4900
    if 'OP' not in d: h = d['H'][:, X0 - 40:X0 + 90].max(1); m = cv2.dilate(h[:, None], np.ones((121, 1)))[:, 0]; d['OP'] = cv2.GaussianBlur(m[None], (0, 0), 40)[0]
    e = smooth(u) * .7 + u * .3; y0 = yc(X0); y = y0 + 560 - 500 * e; k = smooth((u - .52) / .48); z = float(d['OP'][int(y)]) + 13; z = z * (1 - k) + min(z, -165.) * k; x = X0 + 30 * u; q = smooth((u - .40) / .5); tg = [x + 40 + 330 * q, y - 330 + 235 * q, z - 40 - 95 * q]
    im, dep, c = frame(d, [x, y, z], tg, .72, W, H, pack(tm=t, **{**DEEP, 'dens': .0030, 'key': 1.9}), roll=-.06 * q); SN.draw(im, c[0], *c[1:], t, .3); return tone(im, 1.35, seed=int(t * 30))
SC['opens'] = opens
PB = None
def bounds():
    global PB
    if PB is None: import json; PB = [(f['properties'].get('Name', ''), np.array(f['geometry']['coordinates'], float)) for f in json.load(open(f'{D}/PB2002_boundaries.json'))['features'] if f['geometry']['type'] == 'LineString']
    return PB
ax = lambda lon: (lon + 62) * 48
ay = lambda lat: (28 - lat) * 48
def poly3(im, c, pts, W, H, dep, col, r, upto=1., R2=1e12, pulse=0.):   # glowing line lying on the terrain (pts: x, y, z)
    lay = np.zeros((H, W), np.float32); P2 = []; n = max(2, int(len(pts) * upto)); cam = c[0]
    for p in pts[:n]:
        q = np.array(p, float); g = math.hypot(q[0] - cam[0], q[1] - cam[1]); q[2] -= g * g / (2 * R2); X, Y, Z = project(q, *c, W, H); ok = X is not None and -W < X < 2 * W and -H < Y < 2 * H
        if ok and 0 <= X < W and 0 <= Y < H and dep[int(Y), int(X)] < Z * .93: ok = False
        P2.append((X, Y) if ok else None)
    for a, b in zip(P2, P2[1:]):
        if a and b: cv2.line(lay, (int(a[0] * 8), int(a[1] * 8)), (int(b[0] * 8), int(b[1] * 8)), 1., max(1, int(r * W / 1600)), cv2.LINE_AA, 3)
    s = W / 1600; g = lay * 1.0 + cv2.GaussianBlur(lay, (0, 0), 5 * s) * 1.1 + cv2.GaussianBlur(lay, (0, 0), 18 * s) * 1.2; im += g[..., None] * np.array(col, np.float32) * (1 + pulse); return [p for p in P2 if p]
def crackline():                                             # the real crack, ridge to ridge, in atl coordinates
    H = L('atl')['HM'][0]; o = []
    for lo, la in np.load(f'{D}/trace.npy'): X, YY = ax(lo), ay(la); o.append((X, YY, H[int(YY) - 2:int(YY) + 3, int(X) - 1:int(X) + 2].max() + .8))
    return o
def orbit(cam0, cam1, tg0, tg1, wl0, wl1, u0=.12, u1=.85, foc=1.0, lines=False, ln0=.42, ex=1.35, **kw):
    d = L('atl'); K = {}
    def f(u, t, W, H):
        e = smooth(u); k = min(1., max(0., (u - u0) / (u1 - u0))); wl = wl0 + (wl1 - wl0) * smooth(k) ** .9; cam = mix(cam0, cam1, e); tg = mix(tg0, tg1, e)
        im, dep, c = frame(d, cam, tg, foc, W, H, pack(tm=t, wl=wl, R2=2758., zmax=45., tmax=3600., dens=.00016, amb=.55, key=2.3, lcol=(1.05, 1., .92), sunny=1., sea=.35, wclear=.16, clo=.0, kstep=.40, lt=(-.6, -.55, .58)))
        if lines:
            if not K: K['c'] = crackline(); HH = d['HM'][0]; K['r'] = [[(ax(a), ay(b), HH[int(np.clip(ay(b), 0, 2879)), int(np.clip(ax(a), 0, 4031))] + 1.) for a, b in zip(np.interp(np.linspace(0, len(p) - 1, len(p) * 6), range(len(p)), p[:, 0]), np.interp(np.linspace(0, len(p) - 1, len(p) * 6), range(len(p)), p[:, 1]))] for n, p in bounds() if p[:, 0].min() > -60 and p[:, 0].max() < 20 and p[:, 1].min() > -31 and p[:, 1].max() < 27]
            a1 = smooth((u - .05) / .3)
            for p in (K['r'] if lines != 'crack' else []): poly3(im, c, p, W, H, dep, (1.5 * a1, .50 * a1, .10 * a1), 2.2, 1., 2758.)
            if u > ln0: poly3(im, c, K['c'], W, H, dep, (.35, 1.2, 1.6), 4., smooth((u - ln0) / .22), 2758., .35 * math.sin(t * 5))
        return tone(im, ex, seed=int(t * 30))
    return f
SC['drain'] = orbit((ax(-23), ay(-31), 1750), (ax(-20), ay(-10), 520), (ax(-20), ay(-1), 0), (ax(-18.5), ay(.5), -80), 0., -88., .10, .62, ex=1.2, lines='crack', ln0=.66)
SC['jump'] = orbit((ax(-24), ay(-19), 1100), (ax(-19), ay(-9), 620), (ax(-19), ay(0), -80), (ax(-18.5), ay(.3), -80), -90., -90., lines=True, ex=1.0)
SC['space'] = orbit((ax(-16), ay(-31), 2100), (ax(-19), ay(-20), 1100), (ax(-18), ay(-2), 0), (ax(-18.5), ay(.5), 0), 0., 0., ex=1.2)
def quake(cam0, cam1, tg0, tg1, T0, T1, T2, T3, foc=.95):    # T0 bang, T0-T1 rupture runs east, T2-T3 back west (seconds)
    d = L('crack'); S = d['ST']; s_ = lambda x: float(S[0, int(x)]); E0, E1, E2 = s_(4776), s_(5560), s_(3700)
    def f(u, t, W, H):
        e = smooth(u); cam = mix(cam0, cam1, e); tg = mix(tg0, tg1, e); cam[1] = yc(cam[0]) + 22; cam[2] += flo(cam[0]); tg[1] = yc(tg[0]); k1 = min(1, max(0, (t - T0) / (T1 - T0))); k2 = max(0, (t - T2) / (T3 - T2)); fr = E0 + (E1 - E0) * k1; bk = -1. if t < T2 else E1 + (E2 - E1) * min(1, k2); sh = 0
        if t > T0: sh = .9 * math.exp(-(t - T0) * 1.6) + (.35 if T0 < t < T1 else 0) * .5 + (.75 if T2 < t < T3 else 0)
        cam = cam + sh * .8 * np.array([math.sin(t * 61), math.sin(t * 73 + 1), math.sin(t * 67 + 2)]); a = 0 if t < T0 else 1
        im, dep, c = frame(d, cam, tg, foc, W, H, pack(tm=t, **{**DEEP, 'dens': .00105, 'tmax': 4200., 'key': 1.0, 'mode': 2 if a else 0, 'e': (min(E0, bk) if bk > 0 else E0, max(fr, E0), bk, 4.6)}))
        def tip(s, r, col):
            x = float(np.interp(s, S[0], np.arange(S.shape[1]))); q = [x, yc(x), float(d['HM'][0][int(yc(x)), int(x)]) + 5]; X, Y, Z = project(q, *c, W, H); X is not None and glow(im, X, Y, r * W / 1600 * 420 / max(60, Z), col)
        if a:
            if t < T0 + 1.2: tip(E0, 26 * (1 - (t - T0) / 1.2) + 4, (3.4, 1.9, .7))
            if t < T1: tip(fr, 10, (2.4, 1.0, .25))
            elif t < T2: tip(E1, 8 + 9 * (t - T1) / max(.1, T2 - T1), (2.6, 1.6, .6))
            elif bk > E2: tip(bk, 15, (3.0, 2.5, 1.7))
        return tone(im, 1.3, seed=int(t * 30))
    return f
SC['quake'] = quake((3950, 0, 118), (4130, 0, 96), (4950, 0, -205), (4950, 0, -200), .8, 5.2, 6.0, 8.4)
def river(u, t, W, H):
    d = L('crack'); x = 3500 + 620 * u; y0 = np.mean([yc(x + k) for k in (-80, 0, 80)]); xt = x + 420; yt = np.mean([yc(xt + k) for k in (-90, 0, 90)]); z = flo(x) + 66; im, dep, c = frame(d, [x, y0 + 10, z], [xt, yt, z - 62], .75, W, H, pack(tm=t, **{**DEEP, 'dens': .0030, 'key': 1.0, 'mode': 3, 'e': (0, 1e5, 95., 34.)}), roll=.03 * math.sin(t * .4)); SN.draw(im, c[0], *c[1:], t, .3); return tone(im, 1.3, seed=int(t * 30))
SC['river'] = river
# ---- the island
def atoll(kind):
    d = L('atoll' if kind != 'dark' else 'atolld'); Q = d['COL']
    def f(u, t, W, H):
        e = smooth(u); C = 1024.
        if kind == 'live': a = -1.9 + .75 * u; r = 330 - 70 * e; cam = [C + r * math.cos(a), C - r * math.sin(a), 118 - 46 * e]; tg = [C, C, -4 + 14 * e]; P = dict(wl=0., tm=t, sunny=1., sea=1.1, wclear=.42, clo=.28, dens=.00016, amb=.40, key=2.1, lcol=(1.08, 1., .88), zmax=3., tmax=3000., lt=(-.5, .45, .62)); ex = 1.15
        elif kind == 'sink': a = -1.15 + .35 * u; r = 330; wl = 14 * smooth((u - .12) / .8) ** 1.6; cam = [C + r * math.cos(a), C - r * math.sin(a), 135 + wl]; tg = [C, C, -4 + wl]; P = dict(wl=wl, tm=t, sunny=1 - .45 * e, sea=1.1, wclear=.30, clo=.28, dens=.00016, amb=.40 - .15 * e, key=2.1 - .6 * e, lcol=(1.08, 1., .88), zmax=3., tmax=3000., lt=(-.5, .45, .62)); ex = 1.15 - .2 * e
        else:
            a = -2.3 + .8 * u; r = 380 - 90 * e; cam = [C + r * math.cos(a), C - r * math.sin(a), 120 - 50 * e]; tg = [C, C, -16]; P = dict(bump=1.2, wl=1e3, tm=t, dens=.0026, amb=.9, key=1.5, fl=(.0015, .005, .014), fh=(.010, .050, .105), zmax=8., tmax=1500., lt=(-.5, .45, .62), lcol=(.5, .8, 1.05)); ex = 1.35
        lp = NOLP
        if kind == 'dark': b = a + .35; q = [C + 168 * math.cos(b), C - 168 * math.sin(b), 16 + 2 * math.sin(t)]; lp = np.array([[*q, 16., 44., 1., .93, .76]])
        im, dep, c = frame(d, cam, tg, .95 if kind != 'dark' else .8, W, H, pack(**P), lp, col=Q)
        if kind == 'dark':
            X, Y, Z = project(q, *c, W, H); X is not None and glow(im, X, Y, W * .004 * 160 / Z, (2.4, 2.2, 1.7)); SN.draw(im, c[0], *c[1:], t, .35)
        return tone(im, ex, seed=int(t * 30))
    return f
for k in ('live', 'sink', 'dark'): SC['ato_' + k] = atoll(k)
def ever(u, t, W, H):                                        # tip above the waves, then down the whole mountain
    d = L('ever'); cx, cy = d['C']; e = smooth((u - .30) / .62); a = -.55 + .82 * smooth(u * 1.1); r = 100 + 250 * e; z = 9 - 57 * e; cam = [cx + r * math.cos(a), cy - r * math.sin(a), z]; tg = [cx, cy, 5 - 38 * e]
    if z > .3: P = dict(wl=0., tm=t, sunny=1., sea=1.6, wclear=.35, clo=.10, dens=.0002, amb=.34, key=1.7, lcol=(1.08, 1., .9), zmax=12., tmax=2500., lt=(-.5, .5, .55)); ex = 1.1
    else: P = dict(bump=.7, wl=1e3, tm=t, dens=.0014, amb=.55, key=1.7, fl=(.002, .010, .026), fh=(.018, .105, .19), zmax=12., tmax=1800., lt=(-.5, .5, .55), lcol=(.6, .9, 1.05), zlo=-80.); ex = 1.3
    im, dep, c = frame(d, cam, tg, .85, W, H, pack(**P), col=d['COL']); z <= .3 and SN.draw(im, c[0], *c[1:], t, .25); return tone(im, ex, seed=int(t * 30))
SC['ever'] = ever
def main():
    m, n = sys.argv[1:3]; f = SC[n]
    if m == 'test':
        W, H = 960, 540; ims = []
        for u in map(float, sys.argv[3].split(',')): t = time.time(); im = f(u, u * float(os.environ.get('DUR', 8)), W, H); ims.append(im); print(n, u, round(time.time() - t, 2), 's', flush=True)
        r = int(math.ceil(len(ims) / 2)); g = np.zeros((r * H, 2 * W, 3), np.uint8)
        for k, im in enumerate(ims): g[k // 2 * H:k // 2 * H + H, k % 2 * W:k % 2 * W + W] = im
        cv2.imwrite(f'/dev/shm/rift/t_{n}.jpg', g[..., ::-1], [1, 88])
    else:
        dur = float(sys.argv[3]); W, H = 1600, 900; N = round(dur * 30); o = Out(f'/dev/shm/rift/src/b_{n}.mp4', W, H)
        for k in range(N): o.w(f(k / max(1, N - 1), k / 30, W, H))
        o.close(); print('DONE', n, N, flush=True)
if __name__ == '__main__': main()
