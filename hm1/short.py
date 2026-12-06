# hm1 Shorts cut (1440x2560, ~35 s): same VO lines as the long video (SENARYO.md cut list), split-screen hook/cover first frame (no fade-in), loops to it at the end.
# usage: python short.py stills | part N K | join K | audio
import os, sys, json, math, subprocess, numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, Z = 1440, 2560, 30, 1.08
F = '/home/user/Filmler/fonts/'
fA = lambda s: ImageFont.truetype(F + 'Anton-Regular.ttf', s); fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL = (255, 214, 10); RED = (215, 25, 35); WH = (255, 255, 255); INK = (10, 12, 20)
G = '/home/user/gpu-hm1/out'
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
# scene -> (still, clip dir, last frame, focus x 0..1)
SRC = {'c04': ('prep/c04.jpg', None, 0, 0.52), 'c05': (f'{G}/up/c05.jpg', f'{G}/clips/c05', 30, 0.62), 'duel': (f'{G}/up/c03.jpg', None, 0, 0.5),
       'p01': (f'{G}/up/p01.jpg', f'{G}/clips/p01', 10, 0.5), 'w04': (f'{G}/up/w04.jpg', f'{G}/clips/w04', 33, 0.45), 'r02': (f'{G}/up/r02.jpg', None, 0, 0.52)}
PLAN = [('split', ['a01'], 0.5, None), ('c04', ['a04'], 0.3, 'whip'), ('c05', ['a06', 'a07'], 0.4, 'whip'), ('duel', ['a08', 'a09'], 0.4, 'dive'),
        ('p01', ['b01', 'b02'], 0.3, 'whip'), ('w04', ['w04'], 0.3, 'cut'), ('r02', ['r03'], 0.4, 'whip'), ('end', ['e02'], 1.3, 'whip')]
LINES = json.load(open('lines.json')); DUR = {k: sf.info(f'vo/{k}.wav').duration for k in LINES}
BEATS = json.load(open('logs/beats.json'))['beats']
T = []; t = 0.0
for k, ls, hold, tr in PLAN:
    nb = [b for b in BEATS if t - 0.05 <= b <= t + 0.3]
    if T and nb: t = nb[0]; T[-1] = T[-1][:1] + (t,) + T[-1][2:]
    st = []; tt = t + (0.05 if not T else 0.1)
    for l in ls: st.append((l, tt)); tt += DUR[l] + 0.1
    T.append((t, tt + hold, k, st, tr)); t = tt + hold
TOTAL = t + 0.2
_TI = {x[2]: x[0] for x in T}
_CR = {}
def crest(i, s):
    if (i, s) not in _CR:
        im = Image.open(f'crests/{i}.png').convert('RGBA'); im = im.crop(im.getbbox()); r = s / max(im.size)
        _CR[(i, s)] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _CR[(i, s)]
rng = np.random.default_rng(7)
GRAIN = [cv2.resize(rng.normal(0, 2.0, (H // 2, W // 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST)[..., None] for _ in range(4)]
_x = np.linspace(0, 1, W, dtype=np.float32)[None, :]; _y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
LEAK = (np.exp(-((_x - 0.85) ** 2 + (_y - 0.1) ** 2) / 0.07)[..., None] * np.array([255, 160, 80], np.float32)).astype(np.float32)
VIGN = (1 - 0.25 * np.clip(((_x - 0.5) ** 2 + (_y - 0.5) ** 2) * 2.2, 0, 1))[..., None].astype(np.float32)
CACHE = {}
def canvas(p, fx, w=W, h=H):
    key = (p, w, h)
    if key not in CACHE:
        im = Image.open(p); im.draft('RGB', (int(w * Z * 3), int(h * Z))); im = im.convert('RGB'); iw, ih = im.size; r = w / h
        if iw / ih > r: cw = int(ih * r); x0 = int(min(max(0, fx * iw - cw / 2), iw - cw)); im = im.crop((x0, 0, x0 + cw, ih))
        else: ch = int(iw / r); im = im.crop((0, (ih - ch) // 2, iw, (ih - ch) // 2 + ch))
        CACHE[key] = im.resize((int(w * Z), int(h * Z)), Image.BICUBIC)
        if len(CACHE) > 60: CACHE.pop(next(iter(CACHE)))
    return CACHE[key]
def cam(src, z, w=W, h=H):
    cw = src.width / Z / z; ch = src.height / Z / z
    return src.transform((w, h), Image.AFFINE, (cw / w, 0, (src.width - cw) / 2, 0, ch / h, (src.height - ch) / 2), Image.BICUBIC)
def split_frame(lt, dur, slide=True):
    hh = H // 2; z = 1.0 + 0.04 * ease(lt / dur)
    a = cam(canvas(f'{G}/up/h02a.jpg', 0.5, W, hh), z, W, hh); b = cam(canvas(f'{G}/up/h02b.jpg', 0.5, W, hh), z, W, hh)
    im = Image.new('RGB', (W, H), INK); im.paste(a, (0, 0)); im.paste(b, (0, hh)); return im
def frame_of(k, lt, dur):
    if k in ('split', 'end'): return split_frame(lt, dur)
    still, cd, last, fx = SRC[k]
    p = f'{cd}/f_{min(last, 1 + int(lt * 16)):03d}.jpg' if cd else still
    im = cam(canvas(p, fx), 1.0 + 0.07 * ease(lt / dur))
    if k == 'w04':
        a = np.asarray(im).astype(np.float32); g = a.mean(2, keepdims=True); a = (a * 0.82 + g * 0.18) * np.array([1.03, 0.92, 1.12], np.float32); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if k == 'duel': im = Image.fromarray((np.asarray(im).astype(np.float32) * 0.45).astype(np.uint8))
    return im
def kinetic(d, txt, x, y, size, t0, lt, col):
    if lt < t0: return
    f = fA(size)
    while d.textlength(txt, font=f) > W * 0.92: size -= 4; f = fA(size)
    u = ease((lt - t0) / 0.2); s = int(size * (1.25 - 0.25 * u)); a = int(255 * min(1, (lt - t0) / 0.12))
    d.text((x, y), txt, font=fA(s), fill=col + (a,), anchor='mm', stroke_width=max(2, s // 20), stroke_fill=(0, 0, 0, a))
def band(ov, l1, l2, v=1.0):  # hook band across the split (cover frame)
    d = ImageDraw.Draw(ov); y = H // 2
    d.rectangle([0, y - 190, W, y + 190], fill=(10, 12, 20, int(235 * v))); d.rectangle([0, y + 184, W, y + 190], fill=YEL + (255,)); d.rectangle([0, y - 190, W, y - 184], fill=YEL + (255,))
    for txt, yy, sz, c in [(l1, y - 75, 140, WH), (l2, y + 85, 130, YEL)]:
        f = fA(sz)
        while d.textlength(txt, font=f) > W * 0.9: sz -= 4; f = fA(sz)
        d.text((W / 2, yy), txt, font=f, fill=c + (255,), anchor='mm')
    for cid, cy in [(382, H // 2 - 300), (160, H // 2 + 300)]:
        c = crest(cid, 130); ov.alpha_composite(c, (W - 60 - c.width, cy - c.height // 2))
def badge(ov, ids, lt):
    v = ease((lt - 0.15) / 0.3)
    if v <= 0: return
    d = ImageDraw.Draw(ov); s = 110; x0, y0 = 40, 150; w = 36 + len(ids) * (s + 18)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + s + 36], 30, fill=(12, 13, 20, int(200 * v)))
    for j, i in enumerate(ids): c = crest(i, s); ov.alpha_composite(c, (x0 + 18 + j * (s + 18) + (s - c.width) // 2, y0 + 18 + (s - c.height) // 2))
def duel_card(ov, lt):
    d = ImageDraw.Draw(ov); v = ease(lt / 0.35); cw, ch = 1300, 1000; x0 = (W - cw) // 2; y0 = 620 + int((1 - v) * 60)
    d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], 40, fill=(12, 13, 22, int(235 * v)), outline=YEL + (int(255 * v),), width=6)
    d.text((W / 2, y0 + 80), 'GAMES TO 50 UCL GOALS', font=fO(56), fill=YEL + (int(255 * v),), anchor='mm')
    a9 = dict(T[3][3])['a09'] - T[3][0]
    for j, (cid, nm, num, t0) in enumerate([(464, 'HAALAND', 49, 0.4), (478, 'MBAPPÉ', 79, a9)]):
        u = ease((lt - t0) / 0.5); cx = x0 + cw * (0.27 if j == 0 else 0.73)
        if u <= 0: continue
        c = crest(cid, 120); ov.alpha_composite(c, (int(cx - c.width / 2), y0 + 170))
        d.text((cx, y0 + 380), nm, font=fA(90), fill=WH + (int(255 * u),), anchor='mm')
        d.text((cx, y0 + 640), str(int(round(num * u))), font=fA(330), fill=(YEL if j == 0 else WH) + (int(255 * u),), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, int(255 * u)))
    d.text((W / 2, y0 + 600), 'VS', font=fA(90), fill=(150, 150, 165, int(255 * v)), anchor='mm')
def texts(ov, k, lt, dur, st):
    d = ImageDraw.Draw(ov); yl = 520; L = {l: s - _TI[k] for l, s in st}
    if k == 'split': band(ov, 'HAALAND & MBAPPÉ', 'NEVER TEAMMATES. YET?')
    if k == 'end': band(ov, 'HAALAND OR MBAPPÉ?', 'WHO SCORES MORE?', ease(lt / 0.3))
    if k == 'c04':
        kinetic(d, '9 GOALS. ONE GAME.', W / 2, 1720, 150, 2.0, lt, YEL); kinetic(d, 'AGE 18', W / 2, 1880, 110, 1.0, lt, WH)
    if k == 'c05':
        kinetic(d, 'WORLD CUP FINAL HAT-TRICK', W / 2, yl, 120, 0.8, lt, WH)
        kinetic(d, '...AND STILL LOST.', W / 2, yl + 150, 130, L['a07'], lt, (255, 70, 70))
        f = fO(40); txt = 'FRANCE 3–3 ARGENTINA · 2–4 PENS'; w = d.textlength(txt, font=f) + 80; fx = (W - w) / 2; fy = 1800
        d.rounded_rectangle([fx, fy, fx + w, fy + 90], 30, fill=(12, 13, 20, 215)); d.text((W / 2, fy + 45), txt, font=f, fill=WH + (255,), anchor='mm')
    if k == 'duel': duel_card(ov, lt)
    if k == 'p01': badge(ov, [86], lt); kinetic(d, '2021', W / 2, yl, 160, 0.3, lt, YEL); kinetic(d, 'BOTH.', W / 2, yl + 190, 220, L['b02'] + 0.9, lt, WH)
    if k == 'w04': badge(ov, [86], lt); kinetic(d, 'WHAT IF...?', W / 2, yl, 200, 0.1, lt, WH)
    if k == 'r02': badge(ov, [86], lt); kinetic(d, 'PÉREZ HASN’T GIVEN UP', W / 2, yl, 130, 1.4, lt, WH); kinetic(d, 'REPORTEDLY · 2026', W / 2, yl + 140, 70, 1.8, lt, YEL)
def chunks():
    out = []
    for t0, t1, k, st, tr in T:
        for l, ls in st:
            words = LINES[l].split(); cs, cur = [], []
            for w in words:
                cur.append(w)
                if len(cur) >= 3 or w[-1] in '.,?!': cs.append(' '.join(cur)); cur = []
            if cur: cs.append(' '.join(cur))
            tot = sum(len(c) + 3 for c in cs); tt = ls
            for c in cs: dd = DUR[l] * (len(c) + 3) / tot; out.append((tt, tt + dd, c)); tt += dd
    return out
CAPS = chunks()
NUM = {'twenty twenty-one': '2021', 'fifty': '50', 'forty-nine': '49', 'seventy-nine': '79', 'eighteen': '18', 'twenty-three': '23', 'Five years': '5 years', 'nine goals': '9 goals'}
def caption(d, t, k):
    if k in ('split', 'end', 'duel'): return
    for a, b, c in CAPS:
        if a <= t < b:
            for x, y in NUM.items(): c = c.replace(x, y)
            d.text((W / 2, 2120), c.upper(), font=fB(96), fill=WH, anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0)); return
def chrome(d):
    pw, ph = 760, 140; x0 = (W - pw) // 2; y0 = 2300
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], ph // 2, fill=RED, outline=WH, width=4)
    d.text((x0 + pw / 2, y0 + 50), 'SUBSCRIBE', font=fB(72), fill=WH, anchor='mm'); d.text((x0 + pw / 2, y0 + 108), 'FULL STORY ON OUR CHANNEL', font=fB(38), fill=YEL, anchor='mm')
    sg = '@somewhrightnow'; fs = fO(28); sw = d.textlength(sg, font=fs); tx1 = W - 40; ty = 70
    d.rounded_rectangle([tx1 - sw - 80, ty, tx1, ty + 54], 18, fill=(12, 13, 18)); d.rectangle([tx1 - sw - 80, ty, tx1, ty + 4], fill=YEL)
    bx = tx1 - sw - 62; d.rounded_rectangle([bx, ty + 15, bx + 30, ty + 39], 6, fill=RED); d.polygon([(bx + 11, ty + 20), (bx + 11, ty + 34), (bx + 22, ty + 27)], fill=WH)
    d.text((tx1 - 16, ty + 28), sg, font=fs, fill=(225, 226, 232), anchor='rm')
def transition(tr, prev, cur, u):
    if tr == 'whip':
        sh = int(W * 0.6 * ease(u)); kk = int(W * 0.06 * math.sin(math.pi * u)) * 2 + 1
        a = np.roll(np.asarray(prev), sh, axis=1) if u < 0.5 else np.roll(np.asarray(cur), sh - int(W * 0.6), axis=1)
        return Image.fromarray(cv2.blur(a, (kk, 1)))
    if tr == 'dive':
        z = 1 + 2.0 * ease(u); cw, ch = W / z, H / z
        p = prev.transform((W, H), Image.AFFINE, (cw / W, 0, (W - cw) / 2, 0, ch / H, (H - ch) / 2), Image.BICUBIC); return Image.blend(p, cur, ease((u - 0.4) / 0.6))
    return cur
TRD = {'whip': 0.22, 'dive': 0.45, 'cut': 0.0}
def scene_at(t): return max([j for j in range(len(T)) if T[j][0] <= t] or [0])
def raw(i, t):
    t0, t1, k, st, tr = T[i]; lt = max(0.0, t - t0); return frame_of(k, min(lt, t1 - t0), t1 - t0), lt
def frame(t):
    i = scene_at(t); t0, t1, k, st, tr = T[i]; im, lt = raw(i, t); td = TRD.get(tr) or 0
    if i > 0 and td and lt < td: im = transition(tr, raw(i - 1, T[i - 1][1] - 0.001)[0], im, lt / td)
    a = np.asarray(im).astype(np.float32) * VIGN
    if 0 < lt < 0.5 and i > 0: a += LEAK * (math.sin(math.pi * lt / 0.5) * 0.3)
    if lt < 0.06 and tr == 'cut' and i > 0: a = a * 0.6 + 255 * 0.4
    a += GRAIN[int(t * FPS) % 4]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    ov = Image.new('RGBA', (W, H)); texts(ov, k, lt, t1 - t0, st); d = ImageDraw.Draw(ov); caption(d, t, k); chrome(d)
    im.alpha_composite(ov); return im.convert('RGB')
def audio():
    sr = 48000; n = int(TOTAL * sr) + sr; vo = np.zeros(n, np.float32)
    for t0, t1, k, st, tr in T:
        for l, ls in st:
            w, s = sf.read(f'vo/{l}.wav', dtype='float32')
            if w.ndim > 1: w = w.mean(1)
            w = np.interp(np.arange(int(len(w) * sr / s)) * s / sr, np.arange(len(w)), w).astype(np.float32); i = int(ls * sr); vo[i:i + len(w)] += w[:n - i]
        if tr in ('cut', 'dive'):
            i = int(t0 * sr); L = int(0.5 * sr); tt = np.arange(L) / sr; vo[i:i + L] += ((np.sin(2 * np.pi * 52 * tt) * np.exp(-tt * 8)) * 0.45).astype(np.float32)[:n - i]
    raw_ = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '12.5', '-i', '/home/user/Filmler/_music/Five Armies.mp3', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
    mu = np.frombuffer(raw_, np.float32)[:n]; mu = np.pad(mu, (0, n - len(mu)))
    env = np.convolve((np.abs(vo) > 0.01).astype(np.float32), np.ones(sr // 3) / (sr // 3), 'same'); duck = 1 - 0.62 * np.clip(env * 3, 0, 1)
    fe = int(TOTAL * sr); fade = np.ones(n, np.float32); fade[fe - sr // 2:fe] = np.linspace(1, 0, sr // 2); fade[fe:] = 0
    mix = (vo + mu * 0.24 * duck) * fade; sf.write('logs/smix.wav', np.stack([mix, mix], 1)[:fe], sr)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'logs/smix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', 'logs/saudio.wav'], check=True); os.remove('logs/smix.wav')
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-tune', 'animation', '-maxrate', '24M', '-bufsize', '48M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']
OUT = 'out/What If Haaland and Mbappe - Shorts 9x16.mp4'
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'stills':
        ts = [0.2] + [(a + b) / 2 for a, b, *_ in T[1:]] + [T[3][0] + 6, T[4][0] + 4.5]
        sw, sh = 270, 480; s = Image.new('RGB', (sw * len(ts), sh))
        for i, x in enumerate(ts): s.paste(frame(x).resize((sw, sh)), (i * sw, 0))
        s.save('logs/sstills.jpg', quality=88); print('TOTAL', TOTAL); sys.exit()
    if cmd == 'audio': audio(); sys.exit()
    if cmd == 'part':
        N, K = int(sys.argv[2]), int(sys.argv[3]); nf = int(TOTAL * FPS); a, b = nf * N // K, nf * (N + 1) // K
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-'] + ENC + ['-threads', '1', f'logs/spart{N}.mp4'], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait(); print('part done', N); sys.exit()
    if cmd == 'join':
        K = int(sys.argv[2]); open('logs/sparts.txt', 'w').write(''.join(f"file 'spart{i}.mp4'\n" for i in range(K)))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'logs/sparts.txt', '-i', 'logs/saudio.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', OUT], check=True); print('OK', OUT, TOTAL)
