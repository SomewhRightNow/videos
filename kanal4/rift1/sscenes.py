# sscenes.py - the vertical (9:16) shots of the rift1 Short (the sunken island).  python3 sscenes.py test <name> u,u,u | render <name> <seconds>
import scenes as S; from scenes import *
C = 1024.; SC = {}; POS = {}
ABY = dict(fl=(.0006, .0022, .0065), fh=(.0045, .025, .055)); SUN = dict(fl=(.004, .10, .16), fh=(.05, .46, .62))
TJ = json.load(open('voS/times.json')) if os.path.exists('voS/times.json') else {}
def tj(k, d): return float(TJ.get(k, d))
def pol(a, r, z): return [C + r * math.cos(a), C - r * math.sin(a), z]
def lerpP(A, B, k): return {q: tuple(np.array(A[q]) * (1 - k) + np.array(B[q]) * k) for q in A}
def isle(name):                                              # 'atolld' with a clear ring: the old lagoon floor lies lower than the rim
    if name != 'atolld': return L(name)
    if 'ring' not in S._C:
        d = dict(L('atolld')); n = 2048; y, x = np.mgrid[0:n, 0:n].astype(np.float32); X, Y = x - 1024, y - 1024; th = np.arctan2(Y, X); w = 1 + .10 * np.cos(2 * th + .6) + .05 * np.cos(3 * th + 2) + .035 * fbm(2048, 31, 2.0, 2); r = np.hypot(X * .84, Y * 1.12) / w; q = np.clip((124 - r) / 34, 0, 1); q = q * q * (3 - 2 * q)
        H = d['H'] - 9.5 * q + 2.2 * np.exp(-((r - 137) / 11) ** 2); lt = np.array((-.5, .45, .62)); lt /= np.linalg.norm(lt); d['H'] = H.astype(np.float32); d['S'] = cv2.GaussianBlur(shade_map(d['H'], *lt, 60), (0, 0), .8); d['A'] = ao_map(d['H']); d['HM'] = mips(d['H']); S._C['ring'] = d
    return S._C['ring']
def rays(im, t, a, W, H, cx=.62):                            # sunlight falling through the surface
    y, x = np.mgrid[0:H:6, 0:W:6].astype(np.float32); th = np.arctan2(x - W * cx, y + H * .45); g = np.zeros_like(th)
    for f, s, p, k in ((23, .35, 0, .6), (41, -.5, 2, .4), (71, .8, 4, .3)): g += k * np.sin(th * f + t * s + p)
    g = np.clip(g, 0, None) ** 1.4 * np.exp(-y / H * 1.9) * np.clip(1.25 - np.abs(x / W - cx) * .7, 0, 1); im += cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * np.array([.35, .8, .95], np.float32) * a
def above(cam, tg, wl, t, W, H, foc, sun=1.):
    return frame(isle('atoll'), cam, tg, foc, W, H, pack(wl=wl, tm=t, sunny=sun, sea=1.1, wclear=.40, clo=.28, dens=.00016, amb=.42, key=2.2, lcol=(1.08, 1., .88), zmax=3., tmax=3000., lt=(-.5, .45, .62)), col=isle('atoll')['COL'])[0]
def under(cam, tg, k, t, W, H, foc, dens=.0024, lp=NOLP, live=0., shaft=0., snow=.3):      # k = 0 sunny water .. 1 the abyss
    d = isle('atolld' if live < .5 else 'atoll'); c_ = d['COL']
    if live > 0: c_ = isle('atolld')['COL'] * (1 - live) + isle('atoll')['COL'] * live * .42
    F_ = lerpP(SUN, ABY, k); im, dep, c = frame(d, cam, tg, foc, W, H, pack(bump=1.2, wl=1e3, tm=t, dens=dens, amb=.95 - .15 * k, key=2.2 * (1 - k) + .85 * k, zmax=8., tmax=1500., lt=(-.5, .45, .62), lcol=tuple(np.array((.75, 1.05, 1.0)) * (1 - k) + np.array((.5, .8, 1.05)) * k), shaft=shaft, **F_), lp, col=c_)
    if snow > 0: SN.draw(im, c[0], *c[1:], t, snow)
    return im, dep, c
def bot(q, r=8., rad=42.): return np.array([[*q, r, rad, 1., .93, .76]])
def lamp(im, q, c, W, H, k=1.):
    X, Y, Z = project(q, *c, W, H)
    if X is not None and Z > 0: glow(im, X, Y, W * .0065 * 160 / Z * k, (2.4, 2.2, 1.7)); return X / W, Y / H
def swallow(u, t, W, H):                                     # the hook: a green island, the sea closes over it, the light goes out
    a = -1.25 + .16 * t; cam = pol(a, 262 - 16 * t, 322 - 24 * t); tg = [C, C + 6, -6]; A = None; k = smooth((t - 1.05) / .55); ex = 1.15
    if k < 1: wl = .15 + 13 * smooth((t - .30) / 1.15) ** 2.1; A = above(cam, tg, wl, t, W, H, .98, 1 - .35 * smooth(t / 1.4))
    if k > 0:
        d_ = smooth((t - 1.05) / 1.25); al = smooth((t - 2.0) / .5); b = a + .55 + .5 * max(0, t - 2); q = pol(b, 168, 15.); im, dep, c = under(cam, tg, d_ ** .8, t, W, H, .98, .0016 + .0006 * d_, bot(q, 11. * al, 46.), snow=.3 * d_)
        if al > 0: lamp(im, q, c, W, H, 1.3 * al)
        ex = 1.15 + .2 * k; A = im if A is None else A * (1 - k) + im * k
    return tone(A, ex, seed=int(t * 30))
SC['swallow'] = swallow
def robot(u, t, W, H):                                       # close: the lights crawl along the dead rim
    a = 2.5 + .42 * u; cam = pol(a, 236 - 30 * u, 44 - 6 * u); tg = pol(a + .16, 84, -8); q = pol(a + .27 - .05 * u, 164, 14 + 1.6 * math.sin(t)); im, dep, c = under(cam, tg, 1., t, W, H, 1.12, .0030, bot(q, 3.6, 40.), snow=.4); lamp(im, q, c, W, H, 1.25); return tone(im, 1.35, seed=int(t * 30))
SC['robot'] = robot
def dive(u, t, W, H):                                        # from space to the middle of the Atlantic
    e = smooth(u * 1.02); cam = G.camera(-24 + 6 * e, 6 - 6.5 * e, 1 + 2.5 * (1 - e) ** 1.3 + 1.05, -20 + 2.5 * e, 3 - 3.5 * e, roll=.10 * (1 - e)); f = 1.45; im = G.draw(cam, W, H, f, 1., 0., sun=(-30, 18)); p = G.vec(-17.2, -.6)[None] * 1.0008; x, y, z, fr = G.proj(p, cam, W, H, f); POS['pin'] = (float(x[0] / W), float(y[0] / H))
    lay = np.zeros((H, W), np.float32); s = W / 1080
    for k in range(3): r = ((t * .9 + k / 3) % 1); cv2.circle(lay, (int(x[0] * 8), int(y[0] * 8)), int((14 + 95 * r) * s * 8), float(.9 * (1 - r) * smooth(u * 5)), max(1, int(5 * s)), cv2.LINE_AA, 3)
    cv2.circle(lay, (int(x[0] * 8), int(y[0] * 8)), int(13 * s * 8), 1., -1, cv2.LINE_AA, 3); im += (lay + cv2.GaussianBlur(lay, (0, 0), 12 * s) * 1.3)[..., None] * np.array([1.6, .85, .12], np.float32); return tone(im, 1.3, seed=int(t * 30))
SC['dive'] = dive
def dark(u, t, W, H):                                        # the whole ring in the dark
    a = -2.3 + .55 * u; e = smooth(u); cam = pol(a, 330 - 60 * e, 250 - 70 * e); q = pol(a + .30, 166, 15 + 2 * math.sin(t)); im, dep, c = under(cam, [C, C, -14], .97, t, W, H, 1.05, .0021, bot(q, 5., 50.)); lamp(im, q, c, W, H, 1.5); return tone(im, 1.5, seed=int(t * 30))
SC['dark'] = dark
def eiffel(foot, h, n=9):                                    # line model of the tower: segments (p, q), h = height in scene units
    y_, w_ = [0, .08, .174, .35, .55, .8, .91], [.190, .142, .104, .058, .031, .014, .008]; hw = lambda q: float(np.interp(q, y_, w_)) * h; g = lambda sx, sy, q, k=1.: (foot[0] + sx * hw(q) * k, foot[1] + sy * hw(q) * k, foot[2] + q * h); o = []; lv = list(np.linspace(0, .91, 27)); cor = ((-1, -1), (1, -1), (1, 1), (-1, 1))
    for a, b in zip(lv, lv[1:]):
        for i, (sx, sy) in enumerate(cor):
            o.append((g(sx, sy, a), g(sx, sy, b))); sx2, sy2 = cor[(i + 1) % 4]
            if a < .35:                                      # split legs: inner edges + their own lattice
                k = .50 + .10 * (a > .174); o += [((lambda P, Q: tuple(np.array(P) * k + np.array(Q) * (1 - k)))(g(sx, sy, z), g(sx2, sy2, z)), (lambda P, Q: tuple(np.array(P) * k + np.array(Q) * (1 - k)))(g(sx, sy, z2), g(sx2, sy2, z2))) for z, z2 in ()]
                m1, m2 = (lambda z: tuple(np.array(g(sx, sy, z)) * .68 + np.array(g(sx2, sy2, z)) * .32)), (lambda z: tuple(np.array(g(sx, sy, z)) * .32 + np.array(g(sx2, sy2, z)) * .68)); o += [(m1(a), m1(b)), (m2(a), m2(b)), (g(sx, sy, a), m1(b)), (m1(a), g(sx, sy, b)), (g(sx2, sy2, a), m2(b)), (m2(a), g(sx2, sy2, b))]
            else: o += [(g(sx, sy, a), g(sx2, sy2, b)), (g(sx2, sy2, a), g(sx, sy, b))]
    for q, k in ((.174, 1.18), (.188, 1.18), (.35, 1.25), (.36, 1.25), (.90, 2.2), (.91, 2.2)):
        for i in range(4): o.append((g(*cor[i], q, k), g(*cor[(i + 1) % 4], q, k)))
    o.append(((foot[0], foot[1], foot[2] + .91 * h), (foot[0], foot[1], foot[2] + h))); return o
def wire(im, c, segs, W, H, dep, col, r, a=1.):
    lay = np.zeros((H, W), np.uint8)
    for p, q in segs:
        X, Y, Z = project(p, *c, W, H); X2, Y2, Z2 = project(q, *c, W, H)
        if X is None or X2 is None or max(abs(X), abs(X2), abs(Y), abs(Y2)) > 9e3: continue
        xm, ym = int((X + X2) / 2), int((Y + Y2) / 2)
        if 0 <= xm < W and 0 <= ym < H and dep[ym, xm] < (Z + Z2) / 2 * .985: continue
        cv2.line(lay, (int(X * 8), int(Y * 8)), (int(X2 * 8), int(Y2 * 8)), 255, max(1, int(round(r * W / 1080))), cv2.LINE_AA, 3)
    f = lay.astype(np.float32) / 255; s = W / 1080; im += ((f * .9 + cv2.GaussianBlur(f, (0, 0), 5 * s) * .8 + cv2.GaussianBlur(f, (0, 0), 20 * s) * .9) * a)[..., None] * np.array(col, np.float32)
WL = {}
def wall(u, t, W, H):                                        # the coral cap next to the Eiffel Tower (same scale)
    H0 = isle('atolld')['HM'][0]; h = 330 / 15.; w0 = tj('wall_ruler', 1.6); w1 = tj('wall_tower', 3.6)
    if not WL:                                               # walk out along the ridge crest: rim edge, then the first saddle 20+ units lower
        xs = np.arange(150, 300); ys_ = []; zs = []
        for x in xs: col = H0[int(C - .18 * x) - 30:int(C - .18 * x) + 31, int(C + x)]; j = int(np.argmax(cv2.GaussianBlur(col[:, None], (1, 9), 2)[:, 0])); ys_.append(C - .18 * x - 30 + j); zs.append(float(col[j]))
        zs = np.array(zs); i = next((k for k in range(len(xs)) if zs[k] < zs[:20].max() - 19.5), 80) + 7; WL.update(fx=C + xs[i], fy=ys_[i], fz=zs[i] - .6, top=zs[:20].max()); e_ = int(np.nonzero(zs > WL['top'] - 3.5)[0].max()); WL.update(rx=C + xs[e_] + 1, ry=ys_[e_])
    fx, fy, gz, rx, ry, zt = (WL[k] for k in ('fx', 'fy', 'fz', 'rx', 'ry', 'top')); bx = fx - 17; mx = fx - 9; e = smooth(u); cam = [mx + 14 - 12 * e, fy + 104 - 12 * e, zt + 5 + 3 * e]; tg = [mx, fy, zt - 15]; q = [rx - 6 + 3 * math.sin(t * .5), ry + 9, zt + 5 + .6 * math.sin(t)]
    im, dep, c = under(cam, tg, 1., t, W, H, 1.75, .0036, bot(q, 1.9, 34.), snow=.3); lamp(im, q, c, W, H, .45); k1 = smooth((t - w0) / .6); k2 = smooth((t - w1) / .8); yy = fy + 6
    if k1 > 0: wire(im, c, [((bx, yy, zt - 20), (bx, yy, zt - 20 + 20 * k1)), ((bx - 2, yy, zt - 20), (bx + 2, yy, zt - 20))] + ([((bx - 2, yy, zt), (bx + 2, yy, zt))] if k1 > .97 else []), W, H, dep * 0 + 1e9, (.25, 1.0, 1.35), 7)
    if k2 > 0: sg = eiffel((fx, fy + 4, gz), h); wire(im, c, [s for s in sg if (s[0][2] - gz) / h <= k2], W, H, dep * 0 + 1e9, (1.35, .80, .26), 2.4, .95)
    for n_, p in (('ruler', (bx, yy, zt - 10)), ('tower', (fx, fy + 4, gz + h)), ('foot', (fx, fy + 4, gz))): x_, y_, z_ = project(p, *c, W, H); POS[n_] = (x_ / W, y_ / H) if x_ is not None else None
    return tone(im, 1.5, seed=int(t * 30))
SC['wall'] = wall
def reef(u, t, W, H):                                        # sunlit reef just below the surface, then the same place 900 m down
    td = tj('reef_dark', 5.2); k = smooth((t - td) / .9); a = -.55 + .10 * u; cam = pol(a, 214 - 12 * u, 3.4 - 1.4 * u); tg = pol(a + .20, 138, -4.2); im, dep, c = under(cam, tg, k, t, W, H, .95, .0050 - .0008 * k, live=1 - k, shaft=.5 * (1 - k), snow=.35 * k + .08); (1 - k) > .02 and rays(im, t, .55 * (1 - k), W, H); return tone(im, 1.05 + .45 * k, seed=int(t * 30))
SC['reef'] = reef
def rewind(u, t, W, H):                                      # five million years backwards: the sea lets go of the island
    a = -.75 + .20 * t; tb = tj('rew_up', 1.2); cam = pol(a, 300 - 22 * t, 250 - 20 * t); tg = [C, C, -6]; k = 1 - smooth((t - .15) / tb); m = smooth((t - tb * .75) / .45); A = None; ex = 1.15
    if m < 1: im, dep, c = under(cam, tg, k, t, W, H, 1.0, .0021 - .0006 * (1 - k)); A = im; ex = 1.15 + .35 * k
    if m > 0: B = above(cam, tg, 13 * (1 - smooth((t - tb * .75) / .9)) ** 2, t, W, H, 1.0); A = B if A is None else A * (1 - m) + B * m
    return tone(A, ex, seed=int(t * 30))
SC['rewind'] = rewind
def beach(u, t, W, H):                                       # low over surf and lagoon
    a = -2.05 + .30 * u; cam = pol(a, 214 - 22 * u, 24 - 4 * u); tg = pol(a + .55, 120, -2); return tone(above(cam, tg, 0., t, W, H, .95), 1.12, seed=int(t * 30))
SC['beach'] = beach
def lost(u, t, W, H):                                        # the island drops away below us
    e = u ** 1.5; a = 1.2 + .25 * u; cam = pol(a, 150 + 60 * e, 165 + 330 * e); tg = [C, C, -10]; k = smooth(u * 1.15); im, dep, c = under(cam, tg, .35 + .65 * k, t, W, H, 1.0, .0016 + .0026 * k, live=0., snow=.35); return tone(im, 1.1 + .3 * k, seed=int(t * 30))
SC['lost'] = lost
def gloom(u, t, W, H):                                       # no lamp: the island as it is, almost nothing to see
    a = .9 + .30 * u; cam = pol(a, 250 - 40 * u, 150 - 30 * u); im, dep, c = under(cam, [C, C, -12], .9, t, W, H, 1.0, .0026, snow=.6); return tone(im, .95 - .35 * u, seed=int(t * 30))
SC['gloom'] = gloom
KN = None
def cut(u, t, W, H):                                         # cross-section: mountain sinks, coral grows, then loses (drawn, not to scale)
    global KN
    if KN is None: y, x = np.mgrid[0:H, 0:W].astype(np.float32); KN = (x / W - .5, y / H, NZ, fbm(1024, 21, 1.7, 3), np.random.default_rng(2).random((260, 4)))
    X, Yp, N1, N2, PT = KN; ts, tl, te = tj('cut_sink', 1.4), tj('cut_lost', 6.0), tj('cut_end', 8.0); asp = H / W
    sk = lambda q: .235 * smooth((q - ts) / (tl - ts)) ** 1.15 * .999 + (.0 if q < tl - .5 else .62 * ((q - tl + .5) / (te - tl + .5)) ** 2.0)          # how far the mountain has sunk (frame heights)
    s = sk(t); s1 = sk(tl); g = max(0., s - s1); cy = .30 * smooth((t - tl + .3) / 1.1) * 0 + max(0., g - .02) * .96; Y = Yp + cy; ys = .30; surf = ys + .0035 * np.sin(X * 38 + t * 2.1) + .0022 * np.sin(X * 83 - t * 2.9); dp = np.clip(Y - surf, 0, None)
    sky = np.clip(Y / ys, 0, 1); im = np.stack([.10 + .34 * sky ** 2, .26 + .30 * sky ** 1.6, .58 + .14 * sky], -1); sd = np.hypot(X - .26, (Y - .085) * asp); im += (np.exp(-(sd / .05) ** 4) * 2.6 + np.exp(-sd / .11) * .55)[..., None] * np.array([1., .86, .62], np.float32)
    cl = np.clip(cv2.remap(N1, ((X + .5) * 190 + t * 3) % 1023, (Y * 420) % 1023, 1) * .55 - .10, 0, 1) * np.clip(sky * 1.6 - .1, 0, 1) * np.clip((ys - Y) * 14, 0, 1); im = im * (1 - cl[..., None] * .75) + cl[..., None] * np.array([.95, .95, .95]) * .75
    att = np.exp(-dp[..., None] * np.array([17., 5.2, 3.4])); w = att * np.array([.30, .78, .92]) + np.array([.0012, .005, .014]); ry = np.zeros_like(X); th = np.arctan2(X - .26, Y - ys + .55)
    for f, sp, p, k in ((31, .4, 0, .6), (57, -.6, 2, .4), (97, .9, 4, .3)): ry += k * np.sin(th * f + t * sp + p)
    w = w + (np.clip(ry, 0, None) ** 1.5 * np.exp(-dp * 7.5) * .16)[..., None] * np.array([.5, .95, 1.]); wm = np.clip((Y - surf) * H * .7, 0, 1)[..., None]; im = im * (1 - wm) + w * wm
    Ym = Y - s; nz = cv2.remap(N2, ((X + .5) * 300) % 1023, (Ym * 540) % 1023, 1); nf = cv2.remap(N1, ((X + .5) * 760) % 1023, (Ym * 1350) % 1023, 1); xn = X + .008 * nz
    prof = lambda x: .236 + .085 * (np.abs(x + .03) / .30) ** 1.5 + 1.55 * np.clip(np.abs(x) - .315, 0, None) + .010 * np.sin(x * 27 + .6) + .004 * np.sin(x * 71 + 1); M = prof(xn) + .003 * nf; side = np.clip(np.gradient(cv2.GaussianBlur(M.astype(np.float32), (0, 0), W * .012), axis=1) * W * .9, -1, 1); rock = np.clip((Ym - M) * H * .5, 0, 1); inn = Ym - M
    gx = cv2.remap(N1, ((X + .5) * 760 + 2.2) % 1023, (Ym * 1350 - 2.2) % 1023, 1) - nf; lum = np.exp(-dp * 4.6); rl = np.clip(.62 + .55 * gx + .18 * nz + .35 * side + .9 * np.exp(-np.clip(inn, 0, 1) / .012), .10, 2.4); band = .5 + .5 * np.sin(inn * 210 + nz * 2.4); rc = (np.array([.175, .135, .115])[None, None] * rl[..., None] * (.82 + .25 * band[..., None])); rc = rc * (.10 + 1.0 * lum[..., None]) + np.array([.004, .010, .018])
    vg = np.clip(1 - inn / .016, 0, 1) * np.clip((ys - .004 - (Ym + s)) * 90, 0, 1); rc = rc * (1 - vg[..., None]) + np.array([.07, .20, .05]) * vg[..., None] * (1 + .4 * nf[..., None])
    # coral: everything between the rock and the living top, inside a steep rim
    top_m = (ys + .004 - s) if t < tl else (ys + .004 - s1); wr = .318 + .16 * (Ym - .30) + .007 * nz; lag = .013 * smooth(min(1, s / .06)) * np.clip(1 - np.abs(xn / .25) ** 6, 0, 1); knob = .0045 * nf + .003 * np.sin(X * 210) * np.sin(X * 67 + 2); tp = top_m + lag + knob; cor = np.clip((Ym - tp) * H * .5, 0, 1) * np.clip((M + .004 - Ym) * H * .5, 0, 1) * np.clip((.352 + .01 * nz - Ym) * H * .5, 0, 1) * np.clip((wr - np.abs(xn)) * W * .4, 0, 1)
    lay = (Ym - .30) / .0125 + .35 * nz; fr = lay - np.floor(lay); hsh = np.sin(np.floor(lay) * 12.9898) * 43758.5453; hsh = hsh - np.floor(hsh); cc = np.stack([.62 + .16 * hsh, .21 + .24 * hsh, .13 + .20 * hsh], -1) * (.72 + .28 * np.clip(fr * 5, 0, 1))[..., None] * np.clip(.82 + .30 * gx + .14 * nf, .3, 1.5)[..., None]
    dead = smooth((t - tl) / 1.1); gr = cc.mean(-1, keepdims=True) * np.array([.62, .68, .70]); cc = cc * (1 - dead) + gr * dead; cc = cc * (.10 + .95 * np.exp(-dp * 4.2)[..., None]) + np.array([.004, .010, .018])
    al = np.exp(-np.clip(Ym - tp, 0, None) / .009) * (1 - dead); cc = cc + al[..., None] * np.array([1.5, .42, .50]) * (.75 + .25 * math.sin(t * 7)); im = im * (1 - rock[..., None]) + rc * rock[..., None]; im = im * (1 - cor[..., None]) + cc * cor[..., None]
    s_ = W / 1080; ly = np.zeros((H, W), np.float32)
    for a, b, r, v in PT:
        yy = ((b * 1.6 - .1 + .010 * math.sin(t + v * 9)) - cy * 1.0) % 1.5
        if yy + cy > ys + .02 and yy < 1: cv2.circle(ly, (int((a + .01 * math.sin(t * .7 + v * 20)) * W * 8), int(yy * H * 8)), int((1. + 2.2 * r ** 3) * s_ * 8), .28, -1, cv2.LINE_AA, 3)
    im += ly[..., None] * np.array([.5, .8, .9]); POS['top'] = (.5, float(top_m + s - cy)); POS['surf'] = (.5, float(ys - cy)); POS['peak'] = (.5, float(.24 + s - cy)); POS['base'] = (.5, float(.40 + s - cy)); POS['zone'] = (.5, float(ys + .115 - cy)); POS['k'] = float(s); return tone(np.ascontiguousarray(im.astype(np.float32)), 1.08, seed=int(t * 30), bloom=.2)
SC['cut'] = cut
def _w(f, fk):                                               # scenes from the long film, portrait lens
    def g(u, t, W, H):
        S.FK = fk
        try: return f(u, t, W, H)
        finally: S.FK = 1.
    return g
SC['opens'] = _w(S.SC['opens'], 1.35); SC['plunge'] = _w(S.SC['plunge'], 1.35); SC['bottom'] = _w(S.SC['bottom'], 1.3)
def hang(u, t, W, H):                                        # the robot stops, the drop goes on below it
    d = L('crack'); x = 4120 + 26 * u; f = S.flo(4300); y = np.mean([yc(x + k) for k in (-60, 0, 60)]); z = f + 104 - 10 * u; q = [x + 80, y + 3 * math.sin(t * .7), z - 9 + 2 * math.sin(t * .9)]; im, dep, c = frame(d, [x, y, z], [x + 190, y, z - 74], 1.0, W, H, pack(tm=t, **{**DEEP, 'dens': .0062, 'key': .42, 'amb': .32}), np.array([[*q, 15., 60., 1., .93, .74]])); lamp(im, q, c, W, H, .75); SN.draw(im, c[0], *c[1:], t, .4); X_, Y_, _ = project(q, *c, W, H); POS['bot'] = (X_ / W, Y_ / H); return tone(im, 1.35, seed=int(t * 30))
SC['hang'] = hang
def alive(u, t, W, H):                                       # a light comes on over the dead coral: colour
    a = .35 + .16 * u; on = smooth((t - .15) / .5); cam = pol(a, 214 - 16 * u, 34 - 4 * u); tg = pol(a + .14, 84, -9); q = pol(a + .16, 170, 15 + math.sin(t)); im, dep, c = under(cam, tg, 1., t, W, H, 1.15, .0030, bot(q, 7. * on, 46.), snow=.4); lamp(im, q, c, W, H, 1.2 * on); return tone(im, 1.0 + .45 * on, seed=int(t * 30))
SC['alive'] = alive
def sink(u, t, W, H):                                        # past the robot, further down, out of the light
    d = L('crack'); x = 4210 + 60 * u; f = S.flo(4300); e = smooth(u); y = np.mean([yc(x + k) for k in (-60, 0, 60)]); z = f + 82 - 58 * e; im, dep, c = frame(d, [x, y, z], [x + 190, y, z - 46 + 10 * e], 1.0, W, H, pack(tm=t, **{**DEEP, 'dens': .0062 + .003 * e, 'key': 1.5 - .9 * e, 'amb': 1.05 - .65 * e}), NOLP); SN.draw(im, c[0], *c[1:], t, .5); return tone(im, 1.45 - .5 * e, seed=int(t * 30))
SC['sink'] = sink
if __name__ == '__main__':
    m, n = sys.argv[1:3]; f = SC[n]
    if m == 'test':
        W, H = 540, 960; ims = []; us = list(map(float, sys.argv[3].split(','))); D_ = float(os.environ.get('DUR', 4))
        for u in us: t = time.time(); ims.append(f(u, u * D_, W, H)); print(n, u, round(time.time() - t, 2), 's', {k: (tuple(round(q, 3) for q in v) if isinstance(v, tuple) else v) for k, v in POS.items()}, flush=True)
        cv2.imwrite(f'/dev/shm/rift/s_{n}.jpg', np.hstack(ims)[..., ::-1], [1, 86])
    else:
        dur = float(sys.argv[3]); W, H = 1080, 1920; N = round(dur * 30); o = Out(f'/dev/shm/rift/src/s_{n}.mp4', W, H, vw=1440, vh=2560); P_ = []
        for k in range(N): POS.clear(); o.w(f(k / max(1, N - 1), k / 30, W, H)); P_.append({q: v for q, v in POS.items()})
        o.close(); json.dump(P_, open(f'/dev/shm/rift/src/s_{n}.json', 'w')); print('DONE', n, N, flush=True)
