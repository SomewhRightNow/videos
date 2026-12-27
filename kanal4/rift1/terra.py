# terra.py - own CPU terrain film engine (numba): real bathymetry height fields, camera flights, falling / rising sea level, fog, robot lights, glowing fault + currents
import numpy as np, cv2, math, os, subprocess, sys
from numba import njit, prange
D = '/dev/shm/rift/dem'
def smooth(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def fbm(n, seed=1, beta=1.9, lo=2, ridged=False):          # periodic noise tile, mean 0, std ~1
    r = np.random.default_rng(seed); f = np.fft.fftfreq(n)[:, None] ** 2 + np.fft.rfftfreq(n)[None] ** 2; f = np.sqrt(f) * n; a = np.where(f < lo, 0, 1 / np.maximum(f, 1) ** beta)
    x = np.fft.irfft2(a * np.exp(2j * np.pi * r.random(a.shape)), s=(n, n)); x /= x.std(); 
    if ridged: x = 1 - np.abs(x) * 1.3; x -= x.mean(); x /= x.std()
    return x.astype(np.float32)
def mips(H, k=5):
    o = [np.ascontiguousarray(H.astype(np.float32))]
    for _ in range(k - 1): o.append(np.ascontiguousarray(cv2.resize(o[-1], (max(2, o[-1].shape[1] // 2), max(2, o[-1].shape[0] // 2)), interpolation=cv2.INTER_AREA)))
    return tuple(o)
@njit(parallel=True, fastmath=True, cache=True)
def shade_map(H, lx, ly, lz, steps):                        # soft sun shadow, light comes from (lx,ly,lz)
    h, w = H.shape; S = np.ones((h, w), np.float32); n = math.sqrt(lx * lx + ly * ly); dx, dy, dz = lx / n, ly / n, lz / n
    for y in prange(h):
        for x in range(w):
            m = 1.0; t = 1.5
            for _ in range(steps):
                px = x + dx * t; py = y + dy * t
                if px < 0 or py < 0 or px >= w - 1 or py >= h - 1: break
                c = H[y, x] + dz * t + .05 - H[int(py), int(px)]
                m = min(m, .5 + 7 * c / t)
                if m <= 0: m = 0.; break
                t *= 1.09; t += .4
            S[y, x] = m if m < 1 else 1.
    return S
def ao_map(H):
    a = np.zeros_like(H)
    for s, k in ((3, .5), (9, .8), (27, 1.), (80, 1.)): a += k * np.clip((cv2.GaussianBlur(H, (0, 0), s) - H) / s, -1, 1)
    return np.clip(1 - .62 * np.clip(a, 0, 2) + .10 * np.clip(-a, 0, 1), .16, 1.12).astype(np.float32)
@njit(fastmath=True, inline='always')
def bil(A, x, y):
    h, w = A.shape
    x = min(max(x, 0.), w - 1.001); y = min(max(y, 0.), h - 1.001); i = int(x); j = int(y); u = x - i; v = y - j
    return (A[j, i] * (1 - u) + A[j, i + 1] * u) * (1 - v) + (A[j + 1, i] * (1 - u) + A[j + 1, i + 1] * u) * v
@njit(fastmath=True, inline='always')
def wrap(A, x, y):
    n = A.shape[0]; i = int(math.floor(x)); j = int(math.floor(y)); u = x - i; v = y - j; n -= 1; i0 = i & n; j0 = j & n; i1 = (i0 + 1) & n; j1 = (j0 + 1) & n   # tile size is a power of two
    return (A[j0, i0] * (1 - u) + A[j0, i1] * u) * (1 - v) + (A[j1, i0] * (1 - u) + A[j1, i1] * u) * v
@njit(fastmath=True, inline='always')
def lev(HM, x, y, l):
    if l <= 0: return bil(HM[0], x, y)
    if l == 1: return bil(HM[1], (x - .5) * .5, (y - .5) * .5)
    if l == 2: return bil(HM[2], (x - 1.5) * .25, (y - 1.5) * .25)
    if l == 3: return bil(HM[3], (x - 3.5) * .125, (y - 3.5) * .125)
    return bil(HM[4], (x - 7.5) * .0625, (y - 7.5) * .0625)
@njit(fastmath=True, cache=True)
def pre_row(j, HM, cam, F, R, U, foc, W, Hh, P, T, q8, TP, qp):       # cone march per block: stop well before anything can be touched
    wl, R2, zmax, tmax, kstep, sea = P[0], P[2], P[3], P[4], max(P[14], .42), P[17]; pix = 1. / (foc * W); gh, gw = HM[0].shape
    for i in range(T.shape[1]):
        a = ((i + .5) * q8 - W / 2) * pix; b = (Hh / 2 - (j + .5) * q8) * pix; dx = F[0] + a * R[0] + b * U[0]; dy = F[1] + a * R[1] + b * U[1]; dz = F[2] + a * R[2] + b * U[2]; q = 1 / math.sqrt(dx * dx + dy * dy + dz * dz); dx *= q; dy *= q; dz *= q; hh = math.sqrt(dx * dx + dy * dy); cone = pix * q8 * 1.5; t = .02; ok = .02
        if qp > 0:                                             # second level starts where the coarse one stopped
            ci = int((i + .5) * q8) // qp; cj = int((j + .5) * q8) // qp; ts = 1e9
            for k in range(max(0, cj - 1), min(TP.shape[0], cj + 2)):
                for m in range(max(0, ci - 1), min(TP.shape[1], ci + 2)): ts = min(ts, TP[k, m])
            t = max(t, ts * .985); ok = t
        for _ in range(420):
            x = cam[0] + dx * t; y = cam[1] + dy * t; z = cam[2] + dz * t + (hh * t) ** 2 / (2 * R2); r = t * cone
            if t > tmax: ok = tmax; break
            if x < 0 or y < 0 or x > gw - 1 or y > gh - 1:
                if (x < -r and dx < 0) or (y < -r and dy < 0) or (x > gw - 1 + r and dx > 0) or (y > gh - 1 + r and dy > 0): ok = t; break
            c = z - lev(HM, x, y, int(math.log2(max(1., t * pix * 1.3)))) - r * 1.6
            if sea > 0 and R2 < 1e8: c = min(c, z - wl - r)
            if c < .05: break
            ok = t; t += max(.12 + t * pix * .7, c * kstep)
        T[j, i] = ok
# P: parameter vector, see pack()
@njit(fastmath=True, cache=True)
def row(j, HM, SH, AO, COL, ST, NT, NZ, cam, F, R, U, foc, W, Hh, P, LP, out, dep, T0, q8):
    wl, dens, R2, zmax, tmax, amb, key, tm, mode, e0, e1, e2, e3, wclear, kstep, sunny, clo, sea, under, shaft = P[0], P[1], P[2], P[3], P[4], P[5], P[6], P[7], P[8], P[9], P[10], P[11], P[12], P[13], P[14], P[15], P[16], P[17], P[18], P[19]
    fl = P[20:23]; fh = P[23:26]; lt = P[26:29]; lcol = P[29:32]; zlo = P[32]; bump = P[33]; pix = 1. / (foc * W)
    H0 = HM[0]; gh, gw = H0.shape; kf = max(kstep, .65)       # the empty part is already skipped by the prepass: bigger steps are safe here
    if 1:
        for i in range(W):
            a = (i + .5 - W / 2) * pix; b = (Hh / 2 - j - .5) * pix; dx = F[0] + a * R[0] + b * U[0]; dy = F[1] + a * R[1] + b * U[1]; dz = F[2] + a * R[2] + b * U[2]; q = 1 / math.sqrt(dx * dx + dy * dy + dz * dz); dx *= q; dy *= q; dz *= q; hh = math.sqrt(dx * dx + dy * dy)
            t = .02; hit = 0; tw = 1e9
            if cam[2] > zmax and dz < -1e-6 and R2 > 1e8: t = (zmax - cam[2]) / dz
            if sea > 0 and R2 > 1e8 and abs(dz) > 1e-6:      # flat sea plane crossing
                q = (wl - cam[2]) / dz
                if q > 0: tw = q
            ci = i // q8; cj = j // q8; ts = 1e9
            for k in range(max(0, cj - 1), min(T0.shape[0], cj + 2)):
                for m in range(max(0, ci - 1), min(T0.shape[1], ci + 2)): ts = min(ts, T0[k, m])
            t = max(t, ts * .985); pt = t * .97; x = y = z = 0.
            for _ in range(420):
                x = cam[0] + dx * t; y = cam[1] + dy * t; z = cam[2] + dz * t + (hh * t) ** 2 / (2 * R2); 
                if t > tmax or (z > zmax and dz > 0 and R2 > 1e8): break
                if x < 0 or y < 0 or x > gw - 1 or y > gh - 1:
                    if (x < 0 and dx < 0) or (y < 0 and dy < 0) or (x > gw - 1 and dx > 0) or (y > gh - 1 and dy > 0): break
                l = int(math.log2(max(1., t * pix * 1.3))); c = z - lev(HM, x, y, l)
                if c < 0: hit = 1; break
                pt = t; t += max(.12 + t * pix * .7, c * kf)
                if sea > 0 and R2 < 1e8 and tw > 1e8 and cam[2] + dz * t + (hh * t) ** 2 / (2 * R2) < wl: tw = t
            if hit:
                lo = pt; hi = t
                for _ in range(6):
                    m = (lo + hi) * .5; x = cam[0] + dx * m; y = cam[1] + dy * m; z = cam[2] + dz * m + (hh * m) ** 2 / (2 * R2)
                    if z < lev(HM, x, y, l): hi = m
                    else: lo = m
                t = hi
            cr = cg = cb = 0.; v = min(1., max(0., dz * 1.3 + .45)); fr = fl[0] + (fh[0] - fl[0]) * v; fg = fl[1] + (fh[1] - fl[1]) * v; fb = fl[2] + (fh[2] - fl[2]) * v; er = eg = eb = 0.
            if hit:
                e = max(.7, t * pix * 1.4); l = int(math.log2(max(1., e))); nx = (lev(HM, x - e, y, l) - lev(HM, x + e, y, l)) / (2 * e); ny = (lev(HM, x, y - e, l) - lev(HM, x, y + e, l)) / (2 * e); q = 1 / math.sqrt(nx * nx + ny * ny + 1); nx *= q; ny *= q; nz = q
                if bump > 0:                                   # fine rock relief close to the camera
                    g = bump * (1.15 - nz) / (1 + (t * pix * 2.2) ** 2); q = .06; n0 = wrap(NZ, x * 2.1, y * 2.1); m0 = wrap(NZ, x * 6.3 + 31, y * 6.3); nx -= g * (wrap(NZ, x * 2.1 + .6, y * 2.1) - n0) * 1.2 + g * .6 * (wrap(NZ, x * 6.3 + 31.6, y * 6.3) - m0); ny -= g * (wrap(NZ, x * 2.1, y * 2.1 + .6) - n0) * 1.2 + g * .6 * (wrap(NZ, x * 6.3 + 31, y * 6.3 + .6) - m0); q = 1 / math.sqrt(nx * nx + ny * ny + nz * nz); nx *= q; ny *= q; nz *= q
                sh = bil(SH, x, y); ao = bil(AO, x, y); n1 = wrap(NZ, x * .9, y * .9) * .5 + wrap(NZ, x * .21, y * .21)
                if COL.shape[0] > 4:
                    u = x / (gw - 1) * (COL.shape[1] - 1); w = y / (gh - 1) * (COL.shape[0] - 1); ar = bil(COL[:, :, 0], u, w); ag = bil(COL[:, :, 1], u, w); ab = bil(COL[:, :, 2], u, w)
                else:
                    s = min(1., max(0., (nz - .42) * 2.4 + n1 * .10)); d = min(1., max(0., (z - zlo) / (zmax - zlo))); g = 1 + .16 * n1
                    ar = (COL[0, 0, 0] * (1 - s) + COL[1, 0, 0] * s) * g * (.55 + .6 * d); ag = (COL[0, 0, 1] * (1 - s) + COL[1, 0, 1] * s) * g * (.55 + .6 * d); ab = (COL[0, 0, 2] * (1 - s) + COL[1, 0, 2] * s) * g * (.62 + .5 * d)
                ld = max(0., nx * lt[0] + ny * lt[1] + nz * lt[2]) * sh * key; rim = max(0., -(nx * lt[0] + ny * lt[1]) * .55 + .2) * .22 * key
                if under > 0 and shaft > 0: ld *= 1 + shaft * wrap(NZ, x * .5 + tm * 1.3, y * .5 - tm * .8)
                A = amb * ao * (.55 + .45 * nz); cr = ar * (A * fh[0] * 6 * (1 - sunny) + A * sunny + (ld + rim) * lcol[0]); cg = ag * (A * fh[1] * 6 * (1 - sunny) + A * sunny + (ld + rim) * lcol[1]); cb = ab * (A * fh[2] * 6 * (1 - sunny) + A * sunny + (ld + rim) * lcol[2])
                for k in range(LP.shape[0]):                   # robot lights
                    if LP[k, 3] > 0:
                        vx = LP[k, 0] - x; vy = LP[k, 1] - y; vz = LP[k, 2] - z; d2 = vx * vx + vy * vy + vz * vz; d = math.sqrt(d2) + 1e-6; g = LP[k, 3] * max(0., (nx * vx + ny * vy + nz * vz) / d * .85 + .15) / (1 + d2 / (LP[k, 4] ** 2)) ** 1.5
                        cr += ar * g * LP[k, 5]; cg += ag * g * LP[k, 6]; cb += ab * g * LP[k, 7]
                if mode > 0:                                   # things that glow along the crack: ST = distance along it, NT = distance off it
                    s = bil(ST, x, y); n = bil(NT, x, y); lw = max(e3, t * pix * 1.2)
                    if mode == 1: g = math.exp(-(n / lw) ** 2) * (1. if e0 <= s <= e1 else 0.); er += .25 * g; eg += .95 * g; eb += 1.25 * g
                    elif mode == 2:                            # rupture: e0 start, e1 front of leg one, e2 front of leg two (-1 = not yet)
                        g = math.exp(-(n / lw) ** 2); wd = math.exp(-abs(n) / (lw * 9)) * .30
                        if s >= e0 and s <= e1: k1 = math.exp(-(e1 - s) / (lw * 34)) if e2 < 0 else .25; er += (g + wd * k1) * (.35 + 1.5 * k1); eg += (g + wd * k1) * (.12 + .62 * k1); eb += g * .1
                        if e2 >= 0 and s >= e2 and s <= e1: k1 = math.exp(-(s - e2) / (lw * 60)); er += (g * 1.3 + wd * k1) * (.6 + 1.9 * k1); eg += (g * 1.3 + wd * k1) * (.22 + 1.25 * k1); eb += (g + wd * k1) * (.10 + .8 * k1)
                    elif mode == 3:
                        m = wrap(NZ, (s - tm * e2) * .07, n * 1.7) * .6 + wrap(NZ, (s - tm * e2 * 1.4) * .16, n * 4.1 + 60) * .55; g = math.exp(-(n / e3) ** 2) * min(1.5, max(0., m - .15) ** 1.5 * 1.5 + .05) * min(1., max(0., (-168. - z) / 25.)) * min(1., max(0., (e1 - s) / 60)); er += .10 * g; eg += .62 * g; eb += 1.15 * g
            if sea > 0 and tw < t + (0 if hit else 1e9) and cam[2] > wl:     # looking at the sea from above
                L = min((t - tw), 1e5) if hit else 1e5; dpt = max(0., wl - z) if hit else 1e5; k = wclear
                wx = cam[0] + dx * tw; wy = cam[1] + dy * tw; f = min(1., sunny * 1.) ; a1 = 1 / (1 + (tw * pix * sea * 3) ** 2)
                qx = (wrap(NZ, wx * sea + tm * 2.2, wy * sea + tm) - wrap(NZ, wx * sea - tm * 1.7, wy * sea + 1.5 * tm + 30)) * .035 * a1 + .02 * wrap(NZ, wx * sea * .13 + tm, wy * sea * .13) ; qy = (wrap(NZ, wx * sea + 9, wy * sea + tm * 1.9) - wrap(NZ, wx * sea + tm, wy * sea - 40)) * .035 * a1
                tr = math.exp(-dpt * k * 4.2); tg = math.exp(-dpt * k * 1.05); tb = math.exp(-dpt * k * .62); sr, sg, sb = .004, .042, .105
                cr = cr * tr * .9 + sr * (1 - tr); cg = cg * tg * .95 + sg * (1 - tg); cb = cb * tb + sb * (1 - tb); er *= tr; eg *= tg; eb *= tb
                cs = min(1., max(0., -dz * 1. + qx)); fz = .02 + .98 * (1 - cs) ** 5; rz = max(0., -dz + qx * 2); skr = .13 + .42 * (1 - rz) ** 5; skg = .30 + .36 * (1 - rz) ** 5; skb = .58 + .24 * (1 - rz) ** 5
                rx = dx + qx * 2.2; ry = dy + qy * 2.2; rd = rx * lt[0] + ry * lt[1] + (-dz) * lt[2]; sp = max(0., rd / math.sqrt(rx * rx + ry * ry + dz * dz)) ** 420 * 5 * f
                f *= (.16 if R2 < 1e8 else 1.); cr = cr * (1 - fz) + skr * fz * f + sp; cg = cg * (1 - fz) + skg * fz * f + sp * .93; cb = cb * (1 - fz) + skb * fz * f + sp * .8
                if hit and dpt < clo: q = (1 - dpt / clo) * (.55 + .45 * wrap(NZ, wx * sea * 1.4 + tm * 4, wy * sea * 1.4)) * .8; q = max(0., q); cr += q * (.95 - cr); cg += q * (.98 - cg); cb += q * (1 - cb)      # surf
                tt = tw
            else: tt = t if hit else tmax
            if hit or (sea > 0 and tw < 1e8 and cam[2] > wl):
                f = 1 - math.exp(-(tt * dens) ** 1.25) if dens > 0 else 0.
            else: f = 1.
            if R2 < 1e8:                                       # seen from orbit: black space + thin glowing air
                q = -dz * R2 / (hh * hh + 1e-9); v = cam[2] + dz * q * .5 if q > 0 else cam[2] + 50; v = max(0., v); g = math.exp(-v / 14.) * .55 + math.exp(-v / 55.) * .16; fr, fg, fb = .10 * g, .36 * g, .95 * g
            elif sunny > 0 and cam[2] > wl:                    # daylight air / sky
                v = max(0., dz); q = max(0., dx * lt[0] + dy * lt[1] + dz * lt[2]); ar = .52 - .42 * min(1., v * 2.4) + q ** 8 * .25 + q ** 900 * 6; ag = .66 - .42 * min(1., v * 2.2) + q ** 8 * .18 + q ** 900 * 5.5; ab = .84 - .30 * min(1., v * 1.8) + q ** 8 * .08 + q ** 900 * 4
                if f >= 1 and dz > 0: cc = wrap(NZ, dx / (dz + .12) * 26 + tm * .2, dy / (dz + .12) * 26); cc = max(0., min(1., cc * .5 - .05)) * min(1., dz * 6); ar += (1 - ar) * cc * .8; ag += (1 - ag) * cc * .8; ab += (1 - ab) * cc * .8
                fr, fg, fb = ar, ag, ab
            o = out[j, i]; o[0] = cr * (1 - f) + fr * f + er * (1 - f * .75); o[1] = cg * (1 - f) + fg * f + eg * (1 - f * .75); o[2] = cb * (1 - f) + fb * f + eb * (1 - f * .75); dep[j, i] = tt
@njit(parallel=True, fastmath=True, cache=True)
def render(HM, SH, AO, COL, ST, NT, NZ, cam, F, R, U, foc, W, Hh, P, LP, out, dep):
    T1 = np.zeros((Hh // 12 + 1, W // 12 + 1), np.float32)
    for j in prange(T1.shape[0]): pre_row(j, HM, cam, F, R, U, foc, W, Hh, P, T1, 12, T1, 0)
    q8 = 3; T0 = np.zeros((Hh // q8 + 1, W // q8 + 1), np.float32)
    for j in prange(T0.shape[0]): pre_row(j, HM, cam, F, R, U, foc, W, Hh, P, T0, q8, T1, 12)
    for j in prange(Hh): row(j, HM, SH, AO, COL, ST, NT, NZ, cam, F, R, U, foc, W, Hh, P, LP, out, dep, T0, q8)
def pack(wl=0., dens=.002, R2=1e12, zmax=10., tmax=4000., amb=1., key=1., tm=0., mode=0, e=(0, 0, 0, 1), wclear=.1, kstep=.45, sunny=0., clo=.5, sea=0., under=1, shaft=0., fl=(.002, .006, .018), fh=(.012, .055, .12), lt=(-.62, .60, .50), lcol=(.55, .85, 1.1), zlo=-10., bump=0.):
    l = np.array(lt, float); l /= np.linalg.norm(l); return np.array([wl, dens, R2, zmax, tmax, amb, key, tm, mode, *e, wclear, kstep, sunny, clo, sea, under, shaft, *fl, *fh, *l, *lcol, zlo, bump], np.float64)
def look(cam, tgt, roll=0.):
    f = np.array(tgt, float) - np.array(cam, float); f /= np.linalg.norm(f); r = np.cross([0, 0, 1.], f); r /= np.linalg.norm(r); u = np.cross(f, r)          # x east, y south, z up
    if roll: c, s = math.cos(roll), math.sin(roll); r, u = r * c + u * s, u * c - r * s
    return f, r, u
def project(p, cam, F, R, U, foc, W, H):
    v = np.asarray(p, float) - np.asarray(cam, float); z = v @ F
    return ((v @ R) / z * foc * W + W / 2, H / 2 - (v @ U) / z * foc * W, z) if z > 1e-6 else (None, None, z)
def tone(c, exp=1.0, vig=.30, seed=0, grain=.006, bloom=.35):  # film finish
    c = np.maximum(c, 0) * exp; h, w = c.shape[:2]
    if bloom: b = cv2.resize(np.clip(c - .55, 0, 4), (w // 8, h // 8), interpolation=cv2.INTER_AREA); b = cv2.GaussianBlur(b, (0, 0), 3) * .6 + cv2.GaussianBlur(b, (0, 0), 11) * .5; c = c + cv2.resize(b, (w, h)) * bloom
    c = (c * (2.51 * c + .03)) / (c * (2.43 * c + .59) + .14); c = np.clip(c, 0, 1) ** (1 / 2.2)
    global _V
    if '_V' not in globals() or _V.shape[:2] != (h, w): y, x = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]; _V = (np.clip(x ** 2 * .6 + y ** 2 * .7, 0, 1.4) ** 1.4)[..., None].astype(np.float32)
    c = c * (1 - vig * _V)
    if grain: r = np.random.default_rng(seed); c = c + cv2.resize(r.standard_normal((h // 2, w // 2)).astype(np.float32), (w, h))[..., None] * grain
    return (np.clip(c, 0, 1) * 255).astype(np.uint8)
def glow(img, x, y, r, col, a=1.):                          # additive light sprite on the linear image
    if x is None: return
    h, w = img.shape[:2]; R = int(r * 5); x0, x1, y0, y1 = max(0, int(x) - R), min(w, int(x) + R), max(0, int(y) - R), min(h, int(y) + R)
    if x1 <= x0 or y1 <= y0: return
    yy, xx = np.mgrid[y0:y1, x0:x1]; d = np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r; g = (np.exp(-d ** 2 * 2.2) * 1.6 + .10 / (1 + d ** 2) * np.clip(1 - d / 5, 0, 1)) * a; img[y0:y1, x0:x1] += (g[..., None] * np.array(col)).astype(np.float32)
class Snow:                                                 # drifting marine snow in front of the camera (box that wraps around the camera)
    def __init__(s, n=900, box=1., seed=3): r = np.random.default_rng(seed); s.p = r.random((n, 3)) ; s.s = r.random(n) ** 3 * 1.6 + .5; s.box = box
    def draw(s, img, cam, F, R, U, foc, t, a=.5, col=(.55, .8, 1.)):
        h, w = img.shape[:2]; q = s.p.copy(); q[:, 2] -= t * .012; q = ((q - np.asarray(cam) / s.box) % 1. - .5) * s.box; z = q @ F; k = z > s.box * .02; q, z, sz = q[k], z[k], s.s[k]; x = (q @ R) / z * foc * w + w / 2; y = h / 2 - (q @ U) / z * foc * w; lay = np.zeros((h, w), np.float32); f = np.clip(1.15 - z / (s.box * .5), 0, 1) * a
        for X, Y, rr, A in zip(x, y, np.clip(sz * w * .0011 * s.box * .16 / z, .7, w * .007), f):
            if 0 <= X < w and 0 <= Y < h and A > .01: cv2.circle(lay, (int(X * 8), int(Y * 8)), int(rr * 8), float(A * min(1, 1.6 / rr)), -1, cv2.LINE_AA, 3)
        lay = cv2.GaussianBlur(lay, (0, 0), w / 1600); img += lay[..., None] * np.array(col, np.float32)
class Out:
    def __init__(s, path, w, h, fps=30, vw=2560, vh=1440): s.path = path; s.p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(fps), '-i', '-', '-vf', f'scale={vw}:{vh}:flags=lanczos:out_color_matrix=bt709,unsharp=5:5:0.35', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-rc-lookahead', '10', '-threads', '2', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', path + '.part.mp4'], stdin=subprocess.PIPE)
    def w(s, f): s.p.stdin.write(f.tobytes())
    def close(s): s.p.stdin.close(); s.p.wait(); os.replace(s.path + '.part.mp4', s.path)
