# mu5 REVİZYON 1 (mu5/REVIZYON.md): crests (ESPN), cracked-crest hook, Ronaldo 'betrayed' + fan-rumour 'curse' section,
# no repeated phone scores on screen, motion-kit style transitions (whip pan, luma wipe, zoom-dive), shake + red flash on
# notifications, crack glow pulse, ember particles, film grain, light leaks, Anton kinetic type, Blender 3D table, cuts snapped to beats.
# usage: python3 film2.py v|h [stills]
# Facts: scenes.py header + Ronaldo: Piers Morgan interview Nov 2022 'I feel betrayed', left by mutual agreement 22.11.2022 (Sky Sports, NBC Sports, PA/Yahoo).
# Music: 'Heartbreaking' Kevin MacLeod (incompetech.com) Licensed under CC BY 4.0
import os, sys, json, math, subprocess, numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from ui import table, notif, Screen, fO, fB, ease
ORI = sys.argv[1]; V = ORI == 'v'
W, H = (1440, 2560) if V else (2560, 1440); FPS = 30; Z = 1.1; U = W if V else H
fA = lambda s: ImageFont.truetype('/home/user/Filmler/fonts/Anton-Regular.ttf', s)
PRE = json.load(open('table_pre.json'))
R = 'gv/out' if V else 'gh/out'; PH = 'gh/out/v' if V else 'gh/out'; RR = 'gr/out/v' if V else 'gr/out/h'
SRC = {'p01': (f'{PH}/up/p01_b.jpg', None), 's02': (f'{R}/up/s02_b.jpg', None), 's01': (f'{R}/up/s01.jpg', f'{R}/clips/s01'),
 's05': (f'{R}/up/s05_b.jpg', None), 'r01': (f'{RR}/up/r01.jpg' if V else f'{RR}/up/r01_b.jpg', f'{RR}/clips/r01'),
 'r02': (f'{RR}/up/r02.jpg', f'{RR}/clips/r02') if V else (f'{RR}/up/r02_b.jpg', None),
 'p02': (f'{PH}/up/p02_b.jpg', f'{PH}/clips/p02'), 's03': (f'{R}/up/s03.jpg', f'{R}/clips/s03'),
 's04': (f'{R}/up/s04_b.jpg' if V else f'{R}/up/s04.jpg', f'{R}/clips/s04'), 's03w': (f'{R}/up/s03_b.jpg', None),
 's06': (f'{R}/up/s06.jpg', f'{R}/clips/s06'), 'end': (f'{R}/up/e_loss_b.jpg', f'{R}/clips/e_loss'), 'p01b': (f'{PH}/up/p01.jpg', None),
 'tbl': (None, 'tbl_v' if V else 'tbl_h')}
# (scene, vo line or None, hold/len s, transition in)
PLAN = [('hook', None, 2.5, None), ('p01', 'l01', 0.5, 'whip'), ('tbl', 'l02', 0.4, 'dive'), ('s02', None, 1.0, 'cut'), ('s01', 'l03', 0.2, 'fade'),
        ('s05', 'l04', 0.2, 'fade'), ('r01', 'lr1', 0.3, 'luma'), ('r02', 'lr2', 0.5, 'whip'), ('p02', 'l05', 0.6, 'cut'), ('s03', 'l06', 0.3, 'luma'),
        ('s04', 'l07', 0.3, 'whip'), ('s03w', 'l08', 0.3, 'luma'), ('s06', 'l09', 0.3, 'fade'), ('end', 'l11', 0.9, 'luma'), ('p01b', 'l12', 1.4, 'whip')]
LINES = json.load(open('lines.json')); DUR = {k: sf.info(f'vo/{k}.wav').duration for k in LINES}
BEATS = json.load(open('logs/beats.json'))['beats']
T = []; t = 0.0
for k, l, hold, tr in PLAN:
    nb = [b for b in BEATS if t - 0.05 <= b <= t + 0.35]  # snap the cut to the next beat if it is close
    if T and nb: t = nb[0]
    d = (DUR[l] + hold) if l else hold; T.append((t, t + d, k, l, tr)); t += d
TOTAL = t + 0.2
OUT = f"out/Man United 19th v2 - {'Shorts 9x16' if V else '16x9'}.mp4"
CAM = {'p01': (1.0, 1.06), 's02': (1.0, 1.14), 's01': (1.0, 1.07), 's05': (1.0, 1.12), 'r01': (1.0, 1.06), 'r02': (1.0, 1.1), 'p02': (1.0, 1.05),
       's03': (1.0, 1.08), 's04': (1.0, 1.08), 's03w': (1.12, 1.0), 's06': (1.0, 1.08), 'end': (1.0, 1.1), 'p01b': (1.06, 1.0), 'tbl': (1.0, 1.0)}
CRACK = {'s03', 's03w', 's06', 'r01', 'end', 'r02'}
NOTES = [(0.0, 'Liverpool 4–0 Man Utd', 'Premier League · 22 Nov', 'Liverpool', 'Man Utd'), (0.9, 'Man Utd 0–4 Brentford', 'Premier League · 28 Nov', 'Man Utd', 'Brentford'),
         (1.8, 'Newcastle 2–1 Man Utd', 'Premier League · 2 Dec', 'Newcastle', 'Man Utd')]
NOTE_T = [n[0] / 1.6 for n in NOTES]  # notif() runs at lt*1.6
rng = np.random.default_rng(7)
GRAIN = [cv2.resize(rng.normal(0, 2.2, (H // 2, W // 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST)[..., None] for _ in range(4)]
_x = np.linspace(0, 1, W, dtype=np.float32)[None, :]; _y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
LEAK = (np.exp(-((_x - 0.85) ** 2 + (_y - 0.15) ** 2) / 0.08)[..., None] * np.array([255, 150, 70], np.float32)).astype(np.float32)
EMB = [dict(x=rng.uniform(0, 1), y=rng.uniform(0, 1), v=rng.uniform(0.04, 0.12), r=rng.uniform(0.002, 0.006), ph=rng.uniform(0, 6.3)) for _ in range(70)]
CACHE = {}
def canvas(p):
    if p not in CACHE:
        im = Image.open(p).convert('RGB'); w, h = im.size; r = W / H
        if w / h > r: cw = int(h * r); im = im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h))
        else: ch = int(w / r); im = im.crop((0, (h - ch) // 2, w, (h - ch) // 2 + ch))
        CACHE[p] = im.resize((int(W * Z), int(H * Z)), Image.LANCZOS if '/up/' in p else Image.BILINEAR)
        if len(CACHE) > 40: CACHE.pop(next(iter(CACHE)))
    return CACHE[p]
SCR = {}
def phone(k, img, lt, dur):
    bgr = cv2.cvtColor(np.asarray(img), cv2.COLOR_RGB2BGR); key = (k, img.size)
    if key not in SCR or k == 'p02': SCR[key] = Screen(bgr)
    s = SCR[key]
    if k == 'p01': ui = table(PRE, min(1, lt / max(0.1, dur - 0.9)), s.w, s.h)
    elif k == 'p01b': ui = table(PRE, min(1, lt / 1.2), s.w, s.h)
    else: ui = notif(NOTES, lt * 1.6, s.w, s.h, clock='16:58')
    return Image.fromarray(cv2.cvtColor(s.put(bgr, ui), cv2.COLOR_BGR2RGB))
# ---------- hook: cracked Man United crest ----------
CREST = Image.open('crests/360.png').convert('RGBA'); HOOKBG = None
CRK = [(0.52, 0.0), (0.47, 0.18), (0.56, 0.33), (0.45, 0.5), (0.55, 0.66), (0.48, 0.82), (0.53, 1.0)]
def hook(lt):
    bg = Image.new('RGB', (W, H), (18, 4, 6)); d = ImageDraw.Draw(bg)
    for i in range(0, max(W, H), 6):  # radial-ish vignette
        pass
    global HOOKBG
    if HOOKBG is None:
        g = np.zeros((H // 8, W // 8), np.float32); cv2.circle(g, (W // 16, int(H * 0.47 / 8)), int(U * 0.55 / 8), 1.0, -1); g = cv2.resize(cv2.GaussianBlur(g, (0, 0), U * 0.2 / 8), (W, H))
        HOOKBG = Image.fromarray(np.clip(np.asarray(bg).astype(np.float32) + g[..., None] * np.array([120, 18, 20], np.float32), 0, 255).astype(np.uint8))
    bg = HOOKBG.copy()
    cs = int(U * 0.62); cr = CREST.resize((cs, cs), Image.LANCZOS); cx, cy = (W - cs) // 2, int(H * 0.47) - cs // 2
    sc = 1.0 + 0.03 * ease(lt / 2.5)
    cr = cr.resize((int(cs * sc), int(cs * sc)), Image.LANCZOS); cx, cy = (W - cr.width) // 2, int(H * 0.47) - cr.height // 2
    split = ease((lt - 1.45) / 0.35) * U * 0.022  # crest breaks in two along the crack
    pts = [(int(x * cr.width), int(y * cr.height)) for x, y in CRK]
    m = Image.new('L', cr.size, 0); ImageDraw.Draw(m).polygon([(0, 0)] + pts + [(0, cr.height)], fill=255)
    left = Image.new('RGBA', cr.size); left.paste(cr, (0, 0), m); right = cr.copy(); right.putalpha(Image.fromarray(np.minimum(np.asarray(cr.getchannel('A')), 255 - np.asarray(m))))
    bg = bg.convert('RGBA'); bg.alpha_composite(left, (int(cx - split), cy)); bg.alpha_composite(right, (int(cx + split), int(cy + split * 0.4)))
    # glowing crack drawn progressively
    prog = ease((lt - 0.55) / 0.9)
    if prog > 0:
        n = max(2, int(len(pts) * prog + 1)); seg = [(cx + x, cy + y) for x, y in pts[:n]]
        gl = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(gl)
        gd.line(seg, fill=(255, 60, 30, 255), width=int(U * 0.012)); g2 = gl.filter_blur = None
        sm = cv2.resize(np.asarray(gl).astype(np.float32), (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        glow = cv2.resize(cv2.GaussianBlur(sm, (0, 0), U * 0.005), (W, H)) * (1.6 + 0.4 * math.sin(lt * 9))
        bg = Image.fromarray(np.clip(np.asarray(bg).astype(np.float32) + glow, 0, 255).astype(np.uint8)); bg.alpha_composite(gl)
        ImageDraw.Draw(bg).line(seg, fill=(255, 235, 200, 255), width=max(2, int(U * 0.004)))
    return bg.convert('RGB')
def kinetic(d, txt, x, y, size, t0, lt, col):  # pop-in (scale 1.35 -> 1) with overshoot-free ease
    if lt < t0: return
    u = ease((lt - t0) / 0.2); s = int(size * (1.35 - 0.35 * u)); a = int(255 * min(1, (lt - t0) / 0.12))
    d.text((x, y), txt, font=fA(s), fill=col + (a,), anchor='mm', stroke_width=max(2, s // 22), stroke_fill=(0, 0, 0, a))
# ---------- scene frames ----------
def frame_of(k, lt, dur):
    if k == 'hook': return hook(lt)
    still, cd = SRC[k]
    if cd and os.path.isdir(cd):
        fs = sorted(f for f in os.listdir(cd) if f.endswith('.jpg'))
        rate = 24 if k == 'tbl' else 16; p = f'{cd}/{fs[min(len(fs) - 1, int(lt * rate))]}'
    else: p = still
    src = canvas(p)
    if k.startswith('p0'): src = phone(k, src, lt, dur)
    z0, z1 = CAM[k]; e = ease(lt / dur); z = z0 + (z1 - z0) * e; cw, ch = W / z, H / z
    im = src.transform((W, H), Image.AFFINE, (cw / W, 0, (src.width - cw) / 2, 0, ch / H, (src.height - ch) / 2), Image.BICUBIC)
    if k in CRACK:  # crack glow pulse: brighten saturated red pixels in rhythm
        a = np.asarray(im).astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
        sm = cv2.resize(a, (W // 3, H // 3), interpolation=cv2.INTER_AREA); m = np.clip((sm[..., 0] - np.maximum(sm[..., 1], sm[..., 2]) * 1.6 - 40) / 80, 0, 1)
        m = cv2.resize(cv2.GaussianBlur(m, (0, 0), U * 0.002), (W, H))
        pulse = 0.35 + 0.35 * math.sin(lt * 5.5); a += m[..., None] * pulse * np.array([140, 40, 20], np.float32)
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return im
def embers(d, t, k):
    if k not in CRACK: return
    for p in EMB:
        y = (p['y'] - t * p['v']) % 1.0; x = p['x'] + 0.02 * math.sin(t * 1.3 + p['ph']); r = p['r'] * U
        fl = 0.55 + 0.45 * math.sin(t * 4 + p['ph'])
        d.ellipse([x * W - r * 3, y * H - r * 3, x * W + r * 3, y * H + r * 3], fill=(255, 90, 30, int(40 * fl)))
        d.ellipse([x * W - r, y * H - r, x * W + r, y * H + r], fill=(255, 200, 120, int(200 * fl)))
def transition(tr, prev, cur, u):  # u 0..1 over the transition window
    if tr == 'whip':
        sh = int(W * 0.6 * ease(u)); k = int(W * 0.08 * math.sin(math.pi * u)) * 2 + 1
        a = np.roll(np.asarray(prev), sh, axis=1) if u < 0.5 else np.roll(np.asarray(cur), sh - int(W * 0.6), axis=1)
        a = cv2.blur(a, (k, 1)); return Image.fromarray(a)
    if tr == 'luma':  # cur appears through its own brightness (bright areas first)
        c = np.asarray(cur).astype(np.float32); l = cv2.cvtColor(np.asarray(cur), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
        m = np.clip((l - (1 - u * 1.4)) * 4, 0, 1)[..., None]; return Image.fromarray((np.asarray(prev) * (1 - m) + c * m).astype(np.uint8))
    if tr == 'dive':  # zoom into the phone, then the 3D table takes over
        z = 1 + 2.5 * ease(u); cw, ch = W / z, H / z
        p = prev.transform((W, H), Image.AFFINE, (cw / W, 0, (W - cw) / 2, 0, ch / H, (H - ch) * 0.55), Image.BICUBIC)
        return Image.blend(p, cur, ease((u - 0.4) / 0.6))
    if tr == 'fade': return Image.blend(prev, cur, u)
    return cur
TRD = {'whip': 0.22, 'luma': 0.5, 'dive': 0.45, 'fade': 0.25, 'cut': 0.0}
def chunks():
    out = []
    for t0, t1, k, l, tr in T:
        if not l: continue
        words = LINES[l].split(); cs, cur = [], []
        for w in words:
            cur.append(w)
            if len(cur) >= 4 or w[-1] in '.,?!': cs.append(' '.join(cur)); cur = []
        if cur: cs.append(' '.join(cur))
        tot = sum(len(c) for c in cs); t = t0
        for c in cs: dd = DUR[l] * len(c) / tot; out.append((t, t + dd, c)); t += dd
    return out
CAPS = chunks()
def caption(d, t):
    for a, b, c in CAPS:
        if a <= t < b:
            d.text((W / 2, H * (0.835 if V else 0.925)), c.upper().replace('TWENTY TWENTY-TWO', '2022'), font=fB(int(U * 0.068)), fill=(255, 255, 255), anchor='mm', stroke_width=int(U * 0.007), stroke_fill=(0, 0, 0)); return
def chrome(d):
    pw, ph = (int(W * 0.56), int(U * 0.105)) if V else (int(W * 0.26), int(U * 0.1))
    x0 = (W - pw) // 2 if V else int(W * 0.03); y0 = int(H * 0.89) if V else int(H * 0.86)
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], ph // 2, fill=(215, 25, 35), outline=(255, 255, 255), width=max(3, U // 400))
    d.text((x0 + pw / 2, y0 + ph * 0.36), 'SUBSCRIBE', font=fB(int(ph * 0.46)), fill=(255, 255, 255), anchor='mm')
    d.text((x0 + pw / 2, y0 + ph * 0.76), 'MORE FOOTBALL STORIES', font=fB(int(ph * 0.24)), fill=(255, 214, 10), anchor='mm')
    sg = '@somewhrightnow'; fs = fO(int(U * 0.018)); sw = d.textlength(sg, font=fs); tx1 = W - int(U * 0.03); ty = int(U * 0.03)
    d.rounded_rectangle([tx1 - sw - int(U * 0.05), ty, tx1, ty + int(U * 0.032)], int(U * 0.012), fill=(12, 13, 18))
    d.rectangle([tx1 - sw - int(U * 0.05), ty, tx1, ty + 3], fill=(255, 214, 10))
    bx = tx1 - sw - int(U * 0.04); d.rounded_rectangle([bx, ty + int(U * 0.009), bx + int(U * 0.018), ty + int(U * 0.024)], 3, fill=(215, 25, 35))
    d.text((tx1 - int(U * 0.008), ty + int(U * 0.017)), sg, font=fs, fill=(225, 226, 232), anchor='rm')
def texts(d, k, lt, dur):
    yl = H * (0.17 if V else 0.2)
    if k == 'hook':
        kinetic(d, 'MAN UNITED.', W / 2, H * (0.14 if V else 0.13), int(U * 0.13), -0.2, lt, (255, 255, 255))
        kinetic(d, '19TH.', W / 2 - U * 0.21, H * (0.82 if V else 0.86), int(U * 0.17), 0.95, lt, (255, 60, 60))
        kinetic(d, 'HOW?', W / 2 + U * 0.21, H * (0.82 if V else 0.86), int(U * 0.17), 1.5, lt, (255, 214, 10))
    if k == 'r01' and lt > dur - 2.2: kinetic(d, '"I FEEL BETRAYED."', W / 2, yl, int(U * 0.105), dur - 2.2, lt, (255, 255, 255)); kinetic(d, '— CRISTIANO RONALDO, 2022', W / 2, yl + U * 0.1, int(U * 0.045), dur - 2.0, lt, (255, 214, 10))
    if k == 'r02' and lt > 1.0: kinetic(d, 'THE RONALDO CURSE?', W / 2, yl, int(U * 0.11), 1.0, lt, (255, 60, 60))
    if k == 's04' and lt > 2.2: kinetic(d, 'WORST START IN ~100 YEARS', W / 2, yl, int(U * (0.085 if V else 0.1)), 2.2, lt, (255, 214, 10))
    if k == 'end' and lt > 0.3: kinetic(d, 'HOW FAR CAN UNITED FALL?', W / 2, yl, int(U * (0.085 if V else 0.1)), 0.3, lt, (255, 255, 255))
def scene_at(t):
    i = max([j for j in range(len(T)) if T[j][0] <= t] or [0]); return i
def raw(i, t):
    t0, t1, k, l, tr = T[i]; lt = max(0.0, t - t0); return frame_of(k, min(lt, t1 - t0), t1 - t0), lt
def frame(t):
    i = scene_at(t); t0, t1, k, l, tr = T[i]; im, lt = raw(i, t); td = TRD.get(tr, 0)
    if i > 0 and td and lt < td: im = transition(tr, raw(i - 1, T[i - 1][1] - 0.001)[0], im, lt / td)
    a = np.asarray(im).astype(np.float32)
    # shake + red flash on each notification
    if k == 'p02':
        for nt in NOTE_T:
            dt = lt - nt
            if 0 <= dt < 0.35:
                f = 1 - dt / 0.35; ox, oy = int(U * 0.012 * f * math.sin(dt * 90)), int(U * 0.008 * f * math.cos(dt * 70))
                a = np.roll(np.roll(a, ox, 1), oy, 0); a = a * (1 - 0.3 * f) + np.array([230, 20, 30], np.float32) * 0.3 * f
    # light leak at scene starts (warm, screen-like add)
    if lt < 0.6 and k not in ('hook',):
        a += LEAK * (math.sin(math.pi * lt / 0.6) * 0.35)
    a += GRAIN[int(t * FPS) % 4]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov); embers(d, t, k); texts(d, k, lt, t1 - t0)
    if k != 'hook': caption(d, t)
    chrome(d); im.alpha_composite(ov); return im.convert('RGB')
def audio():
    sr = 48000; n = int(TOTAL * sr) + sr; vo = np.zeros(n, np.float32)
    for t0, t1, k, l, tr in T:
        if not l: continue
        w, s = sf.read(f'vo/{l}.wav', dtype='float32')
        if w.ndim > 1: w = w.mean(1)
        w = np.interp(np.arange(int(len(w) * sr / s)) * s / sr, np.arange(len(w)), w).astype(np.float32); i = int((t0 + 0.08) * sr); vo[i:i + len(w)] += w[:n - i]
    raw_ = subprocess.run(['ffmpeg', '-v', 'error', '-i', '/home/user/Filmler/_music/Heartbreaking.mp3', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
    mu = np.frombuffer(raw_, np.float32)[:n]; mu = np.pad(mu, (0, n - len(mu)))
    env = np.convolve((np.abs(vo) > 0.01).astype(np.float32), np.ones(sr // 3) / (sr // 3), 'same'); duck = 1 - 0.62 * np.clip(env * 3, 0, 1)
    # impact hits: short low thump on notifications and on the crest crack (synth-free: pitched-down music transient not needed; use filtered noise burst)
    hits = [T[0][0] + 1.5] + [T[[x[2] for x in T].index('p02')][0] + nt for nt in NOTE_T]
    for h in hits:
        i = int(h * sr); L = int(0.5 * sr); tt = np.arange(L) / sr
        thump = (np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 9)).astype(np.float32) * 0.5; vo[i:i + L] += thump[:n - i]
    fe = int(TOTAL * sr); fade = np.ones(n, np.float32); fade[fe - sr:fe] = np.linspace(1, 0, sr); fade[fe:] = 0
    mix = (vo + mu * 0.24 * duck) * fade; sf.write('logs/mix2.wav', np.stack([mix, mix], 1)[:fe], sr)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'logs/mix2.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', 'logs/audio2.wav'], check=True)
if __name__ == '__main__':
    os.makedirs('logs', exist_ok=True); os.makedirs('out', exist_ok=True)
    if len(sys.argv) > 2:
        ts = [0.3, 1.2, 2.3] + [(a + b) / 2 for a, b, *_ in T[1:]]
        sw = 240 if V else 427; sh = 427 if V else 240; cols = 9
        s = Image.new('RGB', (sw * cols, sh * ((len(ts) + cols - 1) // cols)))
        for i, x in enumerate(ts): s.paste(frame(x).resize((sw, sh)), ((i % cols) * sw, (i // cols) * sh))
        s.save(f'logs/stills2_{ORI}.jpg'); print('TOTAL', TOTAL); sys.exit()
    audio()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'logs/audio2.wav', '-map', '0:v', '-map', '1:a',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-tune', 'film', '-maxrate', '24M', '-bufsize', '48M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('TOTAL', TOTAL, OUT)
