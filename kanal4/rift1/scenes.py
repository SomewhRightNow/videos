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
RV = None
def river(u, t, W, H):
    global RV
    d = L('crack')
    if RV is None: g = np.random.default_rng(5); n = 6000; RV = dict(x0=g.uniform(0, 1100, n), o=g.normal(0, 1, n), h=g.exponential(1, n), v=g.uniform(.75, 1.35, n), p=g.uniform(0, 6.28, n), F=cv2.GaussianBlur(d['HM'][0], (0, 0), 9))
    x = 3500 + 420 * u; y0 = np.mean([yc(x + k) for k in (-80, 0, 80)]); xt = x + 420; yt = np.mean([yc(xt + k) for k in (-90, 0, 90)]); z = flo(x) + 62; im, dep, c = frame(d, [x, y0 + 10, z], [xt, yt, z - 66], .75, W, H, pack(tm=t, **{**DEEP, 'dens': .0030, 'key': .95}), roll=.03 * math.sin(t * .4))
    q = RV; F = q['F']; lay = np.zeros((H, W), np.float32); X0 = x + 15; px = X0 + (q['x0'] + t * 95 * q['v'] - 420 * u) % 1100; Yc = d['YC']
    def pos(px):
        yy = np.interp(px, np.arange(len(Yc)), Yc) + q['o'] * 13 + 3 * np.sin(px * .03 + q['p']); f = F[np.clip(yy, 0, F.shape[0] - 1).astype(int), np.clip(px, 0, F.shape[1] - 1).astype(int)]; return np.stack([px, yy, f + 4 + q['h'] * 6.5 + 1.5 * np.sin(px * .06 + q['p'] * 2)], 1)
    def prj(P): v = P - c[0]; f, r, w = c[1], c[2], c[3]; zz = v @ f; return W / 2 + (v @ r) / np.maximum(zz, 1) * c[4] * W, H / 2 - (v @ w) / np.maximum(zz, 1) * c[4] * W, zz
    A, B = pos(px), pos(px - 9 * q['v']); xa, ya, za = prj(A); xb, yb, zb = prj(B); ok = (za > 60) & (zb > 60) & (xa > 0) & (xa < W - 1) & (ya > 0) & (ya < H - 1); ii = np.nonzero(ok)[0]; ii = ii[dep[ya[ii].astype(int), xa[ii].astype(int)] > za[ii] * .97]; fo = np.exp(-za * .0022)
    for lv in range(6):
        l2 = np.zeros((H, W), np.uint8); w = [260, 150, 100, 70, 45, 0]; sel = [i for i in ii if w[lv] <= za[i] < ([1e9] + w)[lv]]
        for i in sel: cv2.line(l2, (int(xa[i] * 8), int(ya[i] * 8)), (int(xb[i] * 8), int(yb[i] * 8)), int(255 * min(1, .35 + .4 * q['v'][i])), max(1, int((1, 1, 1.6, 1.8, 2, 2.4)[lv] * W / 1600)), cv2.LINE_AA, 3)
        lay += l2.astype(np.float32) / 255 * (.22, .38, .5, .6, .6, .5)[lv]
    s = W / 1600; im += (lay * .75 + cv2.GaussianBlur(lay, (0, 0), 7 * s) * .8 + cv2.GaussianBlur(lay, (0, 0), 28 * s) * .8)[..., None] * np.array([.10, .62, .95], np.float32); SN.draw(im, c[0], *c[1:], t, .2); return tone(im, 1.3, seed=int(t * 30))
SC['river'] = river
# ---- the island
def atoll(kind):
    d = L('atoll' if kind != 'dark' else 'atolld'); Q = d['COL']
    def f(u, t, W, H):
        e = smooth(u); C = 1024.
        if kind == 'live': a = -1.9 + .75 * u; r = 330 - 70 * e; cam = [C + r * math.cos(a), C - r * math.sin(a), 118 - 46 * e]; tg = [C, C, -4 + 14 * e]; P = dict(wl=0., tm=t, sunny=1., sea=1.1, wclear=.42, clo=.28, dens=.00016, amb=.40, key=2.1, lcol=(1.08, 1., .88), zmax=3., tmax=3000., lt=(-.5, .45, .62)); ex = 1.15
        elif kind == 'sink': a = -1.15 + .35 * u; r = 330; wl = 14 * smooth((u - .12) / .8) ** 1.6; cam = [C + r * math.cos(a), C - r * math.sin(a), 135 + wl]; tg = [C, C, -4 + wl]; P = dict(wl=wl, tm=t, sunny=1 - .45 * e, sea=1.1, wclear=.30, clo=.28, dens=.00016, amb=.40 - .15 * e, key=2.1 - .6 * e, lcol=(1.08, 1., .88), zmax=3., tmax=3000., lt=(-.5, .45, .62)); ex = 1.15 - .2 * e
        else:
            a = -2.3 + .8 * u; r = 380 - 90 * e; cam = [C + r * math.cos(a), C - r * math.sin(a), 120 - 50 * e]; tg = [C, C, -16]; P = dict(bump=1.2, wl=1e3, tm=t, dens=.0028, amb=.75, key=1.15, fl=(.0015, .005, .014), fh=(.010, .050, .105), zmax=8., tmax=1500., lt=(-.5, .45, .62), lcol=(.5, .8, 1.05)); ex = 1.35
        lp = NOLP
        if kind == 'dark': b = a + .35; q = [C + 168 * math.cos(b), C - 168 * math.sin(b), 16 + 2 * math.sin(t)]; lp = np.array([[*q, 8., 42., 1., .93, .76]])
        im, dep, c = frame(d, cam, tg, .95 if kind != 'dark' else .8, W, H, pack(**P), lp, col=Q)
        if kind == 'dark':
            X, Y, Z = project(q, *c, W, H); X is not None and glow(im, X, Y, W * .004 * 160 / Z, (2.4, 2.2, 1.7)); SN.draw(im, c[0], *c[1:], t, .35)
        return tone(im, ex, seed=int(t * 30))
    return f
for k in ('live', 'sink', 'dark'): SC['ato_' + k] = atoll(k)
def ever(u, t, W, H):                                        # tip above the waves, then down the whole mountain
    d = L('ever'); cx, cy = d['C']; e = smooth((u - .30) / .62); a = -.75 + .95 * smooth(u * 1.05); r = 100 + 165 * e; z = 9 - 52 * e; cam = [cx + r * math.cos(a), cy - r * math.sin(a), z]; tg = [cx, cy, 5 - 40 * e]
    if 'BL' not in d: d['BL'] = cv2.GaussianBlur(cv2.dilate(d['HM'][0], np.ones((41, 41))), (0, 0), 14)
    k = [cx + (r - q) * math.cos(a) for q in (0, 30, 60)], [cy - (r - q) * math.sin(a) for q in (0, 30, 60)]; g = max(d['BL'][int(np.clip(y, 0, 1418)), int(np.clip(x, 0, 1418))] for x, y in zip(*k)); cam[2] = max(z, g + 5)
    if cam[2] > .3: P = dict(wl=0., tm=t, sunny=1., sea=1.6, wclear=.35, clo=.10, dens=.0002, amb=.34, key=1.7, lcol=(1.08, 1., .9), zmax=12., tmax=2500., lt=(-.5, .5, .55)); ex = 1.1
    else: P = dict(bump=.9, wl=1e3, tm=t, dens=.0030, amb=.42, key=1.35, fl=(.002, .010, .026), fh=(.015, .090, .165), zmax=12., tmax=1600., lt=(-.5, .5, .55), lcol=(.62, .88, 1.0)); ex = 1.2
    im, dep, c = frame(d, cam, tg, .85, W, H, pack(**P), col=d['COL']); z <= .3 and SN.draw(im, c[0], *c[1:], t, .25); return tone(im, ex, seed=int(t * 30))
SC['ever'] = ever
import globe as G
def _tr(P, k): return P[max(0, int(k[0])):int(k[1])]
def ridgeP():                                                # present South America / Africa plate edge as unit vectors
    o = [p for n, p in bounds() if ('SA' in n and 'AF' in n)]; return [np.array([G.vec(a, b) for a, b in p]) for p in o]
def tear(u, t, W, H):                                        # today -> back together -> torn apart along a stepped line
    k = 1 - smooth(u / .30) if u < .36 else smooth((u - .42) / .52); th = 57. * (1 - k); cam = G.camera(-14 - 8 * k + 2 * u, -6 + 2 * k, 3.05 - .35 * smooth(u), roll=.02); f = 1.32
    pl = 1. if u < .90 else 1 - smooth((u - .90) / .1); im = G.draw(cam, W, H, f, 1., pl, th, sun=(-38, 22)); g = smooth((u - .33) / .06)
    if g > 0:
        M = G.rot(-30.6, 44., -G.SGN * th / 2)
        for p in ridgeP(): G.line3(im, (p @ M.T) * 1.001, cam, W, H, f, (1.5, .50, .10), 2.4 + 2 * math.exp(-abs(u - .40) * 30), g * (1 + .25 * math.sin(t * 6)))
    return tone(im, 1.25, seed=int(t * 30))
SC['tear'] = tear
def spl(P, n=400): P = np.array(P, float); q = np.linspace(0, len(P) - 1, n); from scipy.interpolate import CubicSpline; return CubicSpline(np.arange(len(P)), P)(q)
def abw(u, t, W, H):                                         # cold water from Antarctica: north along the west side, blocked by the ridge, then through the gap
    cam = G.camera(-30 + 8 * smooth(u), -46 + 40 * smooth(u), 2.9 - 1.15 * smooth(u), -28 + 7 * smooth(u), -40 + 38 * smooth(u)); f = 1.15; im = G.draw(cam, W, H, f, 0., 0., sun=(-60, 5)); lay = np.zeros((H, W), np.float32); g = np.random.default_rng(3); n = 1500
    A = spl([(-42, -72), (-46, -62), (-50, -52), (-46, -44), (-39, -33), (-34, -24), (-31, -14), (-32, -5), (-28, -1.5), (-24, -.6), (-18.5, -.3), (-15, .0), (-10, -1.5), (-4, -5)], 1200); head = smooth(u * 1.12) * 1.02; w = np.interp(np.arange(1200) / 1200, [0, .35, .55, .74, .80, .88, 1], [4.2, 3.2, 3.0, 2.2, .42, .5, 3.])
    s0, of, v = g.uniform(0, 1, n), g.normal(0, .5, n), g.uniform(.8, 1.2, n); s = (s0 + t * .05 * v) % 1.; s = s[(s < head)]; m = len(s); of = of[:m]
    def P(s): i = np.clip(s * 1199, 0, 1198.9); lo, la = np.interp(i, np.arange(1200), A[:, 0]), np.interp(i, np.arange(1200), A[:, 1]); dl = np.gradient(A[:, 0]), np.gradient(A[:, 1]); q = np.hypot(*dl); nx, ny = -dl[1] / q, dl[0] / q; j = i.astype(int); lo = lo + nx[j] * of * w[j] + .3 * np.sin(s * 60 + of * 9); la = la + ny[j] * of * w[j]; return np.stack([np.cos(la * G.R_) * np.cos(lo * G.R_), np.cos(la * G.R_) * np.sin(lo * G.R_), np.sin(la * G.R_)], 1) * 1.001
    xa, ya, za, fr = G.proj(P(s), cam, W, H, f); xb, yb, _, _ = G.proj(P(np.maximum(0, s - .010)), cam, W, H, f); l2 = np.zeros((H, W), np.uint8)
    for i in np.nonzero(fr)[0]: cv2.line(l2, (int(xa[i] * 8), int(ya[i] * 8)), (int(xb[i] * 8), int(yb[i] * 8)), 235, max(1, int(2.2 * W / 1600)), cv2.LINE_AA, 3)
    lay = l2.astype(np.float32) / 255; q = W / 1600; im += (lay * .9 + cv2.GaussianBlur(lay, (0, 0), 6 * q) * 1.0 + cv2.GaussianBlur(lay, (0, 0), 24 * q) * 1.2)[..., None] * np.array([.12, .75, 1.15], np.float32)
    for p in ridgeP(): G.line3(im, p * 1.001, cam, W, H, f, (1.2, .42, .10), 1.6, .55)
    return tone(im, 1.25, seed=int(t * 30))
SC['abw'] = abw
def dot(u, t, W, H):                                         # everything humans have seen of the deep sea floor = one Rhode Island
    e = smooth(u * 1.02); dist = 1 + 1.9 * (1 - e) + .105 * e; cam = G.camera(-44 - 27.0 * smooth(u * 1.25), 14 + 26.2 * smooth(u * 1.25), dist, -46 - 25.5 * smooth(u * 1.3), 12 + 29.6 * smooth(u * 1.3)); im = G.draw(cam, W, H, 1.15, 0., 0., 0., smooth((u - .22) / .3), (-71.5, 41.6, .0060), sun=(-62, 25)); return tone(im, 1.2, seed=int(t * 30))
SC['dot'] = dot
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
