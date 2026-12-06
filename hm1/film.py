# hm1 WHAT IF #3 — Haaland & Mbappé (YATAY 2560x1440). GPU images/clips: gpu-hm1 (out/QC.md). VO Chatterbox (vo/), lines.json.
# Tools: text_behind cover (prep/h01_tb.jpg), c04 real scoreboard (board.py), ESPN crests (crests/), film2-style whip/luma/dive, grain, light leak,
# Anton kinetic type, cuts snapped to beats (beats.py on Five Armies). Facts: SENARYO.md (2+ sources).
# Music: 'Five Armies' Kevin MacLeod (incompetech.com) Licensed under CC BY 4.0
# usage: python3 film.py stills | python3 film.py part N K (render part N of K) | python3 film.py join K
import os, sys, json, math, subprocess, numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, Z = 2560, 1440, 30, 1.1; U = H
F = '/home/user/Filmler/fonts/'
fA = lambda s: ImageFont.truetype(F + 'Anton-Regular.ttf', s); fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL = (255, 214, 10); RED = (215, 25, 35); WH = (255, 255, 255); INK = (10, 12, 20)
G = '/home/user/gpu-hm1/out'
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
# scene -> (still, clip dir, last usable clip frame)
SRC = {'cover': ('prep/h01_tb.jpg', None, 0), 'h01': (f'{G}/up/h01.jpg', f'{G}/clips/h01', 49), 'c04': ('prep/c04.jpg', None, 0),
       'c05': (f'{G}/up/c05.jpg', f'{G}/clips/c05', 30), 'c01': (f'{G}/up/c01.jpg', f'{G}/clips/c01', 24), 'c02': (f'{G}/up/c02.jpg', f'{G}/clips/c02', 49),
       'p02': (f'{G}/up/p02.jpg', None, 0), 'p01': (f'{G}/up/p01.jpg', f'{G}/clips/p01', 10), 'p03': (f'{G}/up/p03.jpg', None, 0),
       'p04': (f'{G}/up/p04.jpg', f'{G}/clips/p04', 49), 'p05': (f'{G}/up/p05.jpg', None, 0), 'p06': (f'{G}/up/p06.jpg', None, 0), 'p07': (f'{G}/up/p07.jpg', None, 0),
       'wif': (f'{G}/up/w01.jpg', None, 0), 'w01': (f'{G}/up/w01.jpg', f'{G}/clips/w01', 16), 'w02': (f'{G}/up/w02.jpg', None, 0),
       'w03': (f'{G}/up/w03.jpg', f'{G}/clips/w03', 40), 'w04': (f'{G}/up/w04.jpg', f'{G}/clips/w04', 33), 'w05': (f'{G}/up/w05.jpg', None, 0),
       'w06': (f'{G}/up/w06.jpg', None, 0), 'x02': (f'{G}/up/x02.jpg', None, 0), 'x01': (f'{G}/up/x01.jpg', None, 0),
       'duel': (f'{G}/up/c03.jpg', None, 0), 'r01': (f'{G}/up/r01.jpg', f'{G}/clips/r01', 49), 'r02': (f'{G}/up/r02.jpg', None, 0),
       'e01': (f'{G}/up/e01.jpg', f'{G}/clips/e01', 49), 'end': ('prep/h01_tb.jpg', None, 0)}
# (scene, [vo lines], hold s, transition in)
PLAN = [('cover', ['a01'], 0.6, None), ('h01', ['a02'], 0.2, 'whip'), ('split', ['a03'], 0.5, 'luma'),
        ('c04', ['a04', 'a05'], 0.5, 'whip'), ('c05', ['a06', 'a07'], 0.6, 'luma'),
        ('c01', ['a08'], 0.2, 'whip'), ('c02', ['a09'], 0.6, 'whip'),
        ('p02', ['b01'], 0.3, 'luma'), ('p01', ['b02'], 0.4, 'whip'), ('p03', ['b03'], 0.2, 'whip'), ('p04', ['b04'], 0.6, 'fade'),
        ('p05', ['b05'], 0.3, 'whip'), ('p06', ['b06'], 0.2, 'whip'), ('p07', ['b07'], 0.3, 'whip'),
        ('wif', ['b08'], 1.0, 'luma'), ('w01', ['w01'], 0.2, 'cut'), ('w02', ['w02'], 0.2, 'whip'), ('w03', ['w03'], 0.3, 'cut'),
        ('w04', ['w04'], 0.3, 'whip'), ('w05', ['w05'], 0.2, 'cut'), ('w06', ['w06'], 0.5, 'luma'),
        ('x02', ['x01'], 0.2, 'whip'), ('x01', ['x02'], 0.3, 'cut'), ('split2', ['x03'], 0.3, 'luma'), ('duel', ['x04'], 0.8, 'dive'),
        ('r01', ['r01'], 0.2, 'fade'), ('r02', ['r02', 'r03'], 0.6, 'whip'), ('e01', ['e01'], 0.4, 'luma'), ('end', ['e02'], 1.6, 'whip')]
LINES = json.load(open('lines.json')); DUR = {k: sf.info(f'vo/{k}.wav').duration for k in LINES}
BEATS = json.load(open('logs/beats.json'))['beats']; GAP = 0.12
T = []; t = 0.0
for k, ls, hold, tr in PLAN:
    nb = [b for b in BEATS if t - 0.05 <= b <= t + 0.3]
    if T and nb: t = nb[0]; T[-1] = T[-1][:1] + (t,) + T[-1][2:]
    st = []; tt = t + 0.1
    for l in ls: st.append((l, tt)); tt += DUR[l] + GAP
    T.append((t, tt + hold, k, st, tr)); t = tt + hold
TOTAL = t + 0.3
PURPLE = {'wif', 'w01', 'w02', 'w03', 'w04', 'w05', 'w06', 'x02'}
CAM = {'cover': (1.0, 1.04), 'c04': (1.0, 1.1), 'p04': (1.0, 1.15), 'duel': (1.0, 1.06), 'end': (1.04, 1.0), 'wif': (1.08, 1.0), 'w06': (1.0, 1.1)}
CREST = {'c01': [382], 'p05': [382], 'p07': [382], 'c02': [160], 'p03': [160], 'h01': [86], 'p01': [86], 'p06': [86], 'r02': [86], 'e01': [86],
         'w01': [86], 'w02': [86], 'w03': [86], 'w04': [86], 'w05': [86], 'w06': [86], 'x02': [86], 'r01': [382, 86]}
CTX = {'c01': 'UEFA CHAMPIONS LEAGUE', 'c02': 'UEFA CHAMPIONS LEAGUE', 'p02': '2021', 'p03': '2022 · STAYS AT PSG', 'p05': '2022 · JOINS MAN CITY',
       'p06': '2024 · JOINS REAL MADRID', 'p07': 'LONG-TERM CITY CONTRACT', 'r02': 'REPORTEDLY · 2026', 'c05': 'WORLD CUP FINAL 2022'}
_CR = {}
def crest(i, s):
    if (i, s) not in _CR:
        im = Image.open(f'crests/{i}.png').convert('RGBA'); im = im.crop(im.getbbox()); r = s / max(im.size)
        _CR[(i, s)] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    return _CR[(i, s)]
rng = np.random.default_rng(7)
GRAIN = [cv2.resize(rng.normal(0, 2.0, (H // 2, W // 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST)[..., None] for _ in range(4)]
_x = np.linspace(0, 1, W, dtype=np.float32)[None, :]; _y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
LEAK = (np.exp(-((_x - 0.88) ** 2 + (_y - 0.12) ** 2) / 0.07)[..., None] * np.array([255, 160, 80], np.float32)).astype(np.float32)
VIGN = (1 - 0.28 * np.clip(((_x - 0.5) ** 2 + (_y - 0.5) ** 2) * 2.2, 0, 1))[..., None].astype(np.float32)
CACHE = {}
def canvas(p):
    if p not in CACHE:
        im = Image.open(p); im.draft('RGB', (int(W * Z), int(H * Z))); im = im.convert('RGB'); w, h = im.size; r = W / H
        if w / h > r: cw = int(h * r); im = im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h))
        else: ch = int(w / r); im = im.crop((0, (h - ch) // 2, w, (h - ch) // 2 + ch))
        CACHE[p] = im.resize((int(W * Z), int(H * Z)), Image.BICUBIC)
        if len(CACHE) > 60: CACHE.pop(next(iter(CACHE)))
    return CACHE[p]
def cam(src, z):
    cw, ch = W / z * Z / Z, H / z
    cw = src.width / Z / z; ch = src.height / Z / z
    return src.transform((W, H), Image.AFFINE, (cw / W, 0, (src.width - cw) / 2, 0, ch / H, (src.height - ch) / 2), Image.BICUBIC)
def split_frame(lt, dur):
    a = cam(canvas(f'{G}/up/h02a.jpg'), 1.0 + 0.05 * ease(lt / dur)); b = cam(canvas(f'{G}/up/h02b.jpg'), 1.0 + 0.05 * ease(lt / dur))
    o = ease(lt / 0.45)  # halves slide in from the sides
    im = Image.new('RGB', (W, H), INK); hw = W // 2
    im.paste(a.crop((W // 4, 0, W // 4 + hw, H)), (int(-hw * (1 - o)), 0)); im.paste(b.crop((W // 4, 0, W // 4 + hw, H)), (hw + int(hw * (1 - o)), 0))
    d = ImageDraw.Draw(im); d.line([(hw, 0), (hw, H)], fill=(255, 245, 220), width=6)
    return im
def frame_of(k, lt, dur):
    if k in ('split', 'split2'): return split_frame(lt, dur)
    still, cd, last = SRC[k]
    p = f'{cd}/f_{min(last, 1 + int(lt * 16)):03d}.jpg' if cd else still
    z0, z1 = CAM.get(k, (1.0, 1.06)); im = cam(canvas(p), z0 + (z1 - z0) * ease(lt / dur))
    if k in PURPLE:  # 'what if' universe tint
        a = np.asarray(im).astype(np.float32); g = a.mean(2, keepdims=True)
        a = a * 0.82 + g * 0.18; a *= np.array([1.03, 0.92, 1.12], np.float32); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if k == 'duel':
        a = np.asarray(im).astype(np.float32) * 0.45; im = Image.fromarray(a.astype(np.uint8))
    return im
def kinetic(d, txt, x, y, size, t0, lt, col, anchor='mm'):
    if lt < t0: return
    u = ease((lt - t0) / 0.2); s = int(size * (1.3 - 0.3 * u)); a = int(255 * min(1, (lt - t0) / 0.12))
    d.text((x, y), txt, font=fA(s), fill=col + (a,), anchor=anchor, stroke_width=max(2, s // 20), stroke_fill=(0, 0, 0, a))
def chip(d, txt, x, y, lt, col=YEL, fg=INK, size=40):
    v = ease((lt - 0.3) / 0.3)
    if v <= 0: return
    f = fO(size); w = d.textlength(txt, font=f) + 56
    d.rounded_rectangle([x, y, x + w, y + size * 1.7], int(size * 0.85), fill=col + (int(240 * v),)); d.text((x + 28, y + size * 0.85), txt, font=f, fill=fg + (int(255 * v),), anchor='lm')
def badge(ov, ids, lt):  # corner crest badge (top-left)
    v = ease((lt - 0.15) / 0.3)
    if v <= 0: return
    d = ImageDraw.Draw(ov); s = 120; x0, y0 = 46, 44; w = 40 + len(ids) * (s + 20)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + s + 40], 34, fill=(12, 13, 20, int(200 * v)))
    for j, i in enumerate(ids):
        c = crest(i, s).copy(); c.putalpha(Image.eval(c.getchannel('A'), lambda q: int(q * v))); ov.alpha_composite(c, (x0 + 20 + j * (s + 20) + (s - c.width) // 2, y0 + 20 + (s - c.height) // 2))
def nameband(ov, x, y, name, cid, lt, t0):
    v = ease((lt - t0) / 0.35)
    if v <= 0: return
    d = ImageDraw.Draw(ov); f = fA(92); tw = d.textlength(name, font=f); s = 110; w = tw + s + 90; xs = x - int((1 - v) * 80)
    d.rectangle([xs, y, xs + w, y + 140], fill=(10, 12, 20, int(225 * v))); d.rectangle([xs, y + 134, xs + w, y + 140], fill=YEL + (int(255 * v),))
    c = crest(cid, s); ov.alpha_composite(c, (int(xs + 24 + (s - c.width) / 2), int(y + 15 + (s - c.height) / 2)))
    d.text((xs + s + 54, y + 70), name, font=f, fill=WH + (int(255 * v),), anchor='lm')
def duel_card(ov, lt, dur):
    d = ImageDraw.Draw(ov); v = ease(lt / 0.35); cw, ch = 1700, 760; x0 = (W - cw) // 2; y0 = 250 + int((1 - v) * 60)
    d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], 40, fill=(12, 13, 22, int(235 * v)), outline=YEL + (int(255 * v),), width=6)
    d.text((W / 2, y0 + 70), 'GAMES TO 50 CHAMPIONS LEAGUE GOALS', font=fO(50), fill=YEL + (int(255 * v),), anchor='mm')
    for j, (cid, nm, num, t0) in enumerate([(464, 'HAALAND', 49, 0.2), (478, 'MBAPPÉ', 79, 0.9)]):
        u = ease((lt - t0) / 0.5); cx = x0 + cw * (0.27 if j == 0 else 0.73)
        if u <= 0: continue
        c = crest(cid, 120); ov.alpha_composite(c, (int(cx - c.width / 2), y0 + 140))
        d.text((cx, y0 + 330), nm, font=fA(84), fill=WH + (int(255 * u),), anchor='mm')
        d.text((cx, y0 + 530), str(int(round(num * u))), font=fA(300), fill=(YEL if j == 0 else WH) + (int(255 * u),), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, int(255 * u)))
    d.text((W / 2, y0 + 470), 'VS', font=fA(90), fill=(150, 150, 165, int(255 * v)), anchor='mm')
def texts(ov, k, lt, dur, st):
    d = ImageDraw.Draw(ov); yl = H * 0.15
    L = {l: s for l, s in st}
    if k == 'cover': kinetic(d, 'HAALAND & MBAPPÉ. SAME SHIRT.', W / 2, H * 0.80, 96, 0.5, lt, YEL)
    if k in ('split', 'split2'):
        if k == 'split': nameband(ov, 60, H - 330, 'ERLING HAALAND', 382, lt, 0.5); nameband(ov, W // 2 + 60, H - 330, 'KYLIAN MBAPPÉ', 160, lt, 0.8)
        else: kinetic(d, 'BOTH WANT THE BALL.', W / 2, yl, 150, 0.4, lt, WH)
    if k == 'c04': kinetic(d, '9 GOALS. ONE GAME.', W / 2, H * 0.62, 150, L['a04'] - T_of(k) + 2.4, lt, YEL)
    if k == 'c05':
        kinetic(d, 'HAT-TRICK IN A WORLD CUP FINAL', W / 2, yl, 120, 1.2, lt, WH)
        if lt > L['a07'] - T_of(k): kinetic(d, '...AND STILL LOST.', W / 2, yl + 150, 130, L['a07'] - T_of(k), lt, (255, 70, 70))
        fx = 46; fy = 44; f = fO(42); txt = 'FRANCE 3–3 ARGENTINA · 2–4 PENS'
        v = ease((lt - 0.2) / 0.3); w = d.textlength(txt, font=f) + 300
        d.rounded_rectangle([fx, fy, fx + w, fy + 110], 30, fill=(12, 13, 20, int(210 * v)))
        for j, cid in enumerate([478, 202]):
            c = crest(cid, 78); ov.alpha_composite(c, (int(fx + 22 + j * (w - 144)), int(fy + 55 - c.height // 2)))
        d.text((fx + w / 2, fy + 55), txt, font=f, fill=WH + (int(255 * v),), anchor='mm')
    if k == 'c01': kinetic(d, '50 GOALS · 49 GAMES', W / 2, yl, 150, 1.6, lt, YEL); chip(d, 'FASTEST EVER', W / 2 - 170, yl + 110, lt - 2.0)
    if k == 'c02':
        kinetic(d, '50 GOALS · 79 GAMES', W / 2, yl, 150, 1.2, lt, WH)
        a9 = L['a09'] - T_of(k)
    if k == 'p01': kinetic(d, 'BOTH.', W / 2, yl, 200, 1.2, lt, WH)
    if k == 'p04': kinetic(d, 'DOOR CLOSED.', W / 2, H * 0.5, 170, 0.5, lt, WH)
    if k == 'wif':
        v = ease(lt / 0.5); d.rectangle([0, int(H * 0.5), W, int(H * 0.74)], fill=(20, 8, 40, int(200 * v)))
        c = crest(86, 260); c2 = c.copy(); c2.putalpha(Image.eval(c.getchannel('A'), lambda q: int(q * v)))
        ov.alpha_composite(c2, (int(W * 0.3) - c.width // 2, int(H * 0.62) - c.height // 2))
        kinetic(d, 'WHAT IF...?', W * 0.56, H * 0.62, 230, 0.35, lt, WH)
    if k in PURPLE and k != 'wif': chip(d, 'WHAT IF · ALTERNATE REALITY', 46, H - 150, lt, col=(120, 60, 200), fg=WH, size=36)
    if k == 'w03': kinetic(d, 'MBAPPÉ TO HAALAND', W / 2, yl, 130, 0.6, lt, WH)
    if k == 'w06': kinetic(d, 'TROPHY ROOM: FULL.', W / 2, yl, 130, 1.0, lt, YEL)
    if k == 'x01': kinetic(d, 'SPACE  vs  THE BOX', W / 2, yl, 140, 0.5, lt, WH)
    if k == 'x02': kinetic(d, 'WOULD IT WORK?', W / 2, yl, 160, 0.3, lt, WH)
    if k == 'duel': duel_card(ov, lt, dur); kinetic(d, 'ONLY ONE TAKES THE LAST SHOT.', W / 2, H * 0.83, 100, 2.6, lt, YEL)
    if k == 'r02':
        r3 = L['r03'] - T_of(k)
        if lt > r3 + 1.2: kinetic(d, 'PÉREZ HASN’T GIVEN UP.', W / 2, yl, 140, r3 + 1.2, lt, WH)
    if k == 'end': kinetic(d, 'WHO SCORES MORE?', W / 2, H * 0.80, 150, 0.4, lt, YEL)
    if k in CREST: badge(ov, CREST[k], lt)
    if k in CTX and k not in ('c05',): chip(d, CTX[k], 46 + (len(CREST.get(k, [])) * 140 + 70 if k in CREST else 0), 78, lt)
_TI = {x[2]: x[0] for x in T}
def T_of(k): return _TI[k]
def chunks():
    out = []
    for t0, t1, k, st, tr in T:
        for l, ls in st:
            words = LINES[l].split(); cs, cur = [], []
            for w in words:
                cur.append(w)
                if len(cur) >= 5 or w[-1] in '.,?!': cs.append(' '.join(cur)); cur = []
            if cur: cs.append(' '.join(cur))
            tot = sum(len(c) + 3 for c in cs); tt = ls
            for c in cs: dd = DUR[l] * (len(c) + 3) / tot; out.append((tt, tt + dd, c)); tt += dd
    return out
CAPS = chunks()
NUM = {'twenty twenty-one': '2021', 'twelve-nil': '12-0', 'fifty': '50', 'forty-nine': '49', 'seventy-nine': '79', 'eighteen': '18', 'twenty-three': '23',
       'Forty-nine': '49', 'Seventy-nine': '79', 'Five years': '5 years', 'nine goals': '9 goals'}
def caption(d, t, k):
    if k in ('cover', 'end', 'duel'): return
    for a, b, c in CAPS:
        if a <= t < b:
            for x, y in NUM.items(): c = c.replace(x, y)
            d.text((W / 2, H * 0.915), c.upper(), font=fB(78), fill=WH, anchor='mm', stroke_width=7, stroke_fill=(0, 0, 0)); return
def chrome(d):
    pw, ph = 560, 120; x0 = W - pw - 46; y0 = H - ph - 40
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], ph // 2, fill=RED, outline=WH, width=4)
    d.text((x0 + pw / 2, y0 + 44), 'SUBSCRIBE', font=fB(62), fill=WH, anchor='mm'); d.text((x0 + pw / 2, y0 + 92), 'WHAT IF #4 IS COMING', font=fB(32), fill=YEL, anchor='mm')
    sg = '@somewhrightnow'; fs = fO(28); sw = d.textlength(sg, font=fs); tx1 = W - 46; ty = 44
    d.rounded_rectangle([tx1 - sw - 80, ty, tx1, ty + 54], 18, fill=(12, 13, 18)); d.rectangle([tx1 - sw - 80, ty, tx1, ty + 4], fill=YEL)
    bx = tx1 - sw - 62; d.rounded_rectangle([bx, ty + 15, bx + 30, ty + 39], 6, fill=RED); d.polygon([(bx + 11, ty + 20), (bx + 11, ty + 34), (bx + 22, ty + 27)], fill=WH)
    d.text((tx1 - 16, ty + 28), sg, font=fs, fill=(225, 226, 232), anchor='rm')
def transition(tr, prev, cur, u):
    if tr == 'whip':
        sh = int(W * 0.6 * ease(u)); kk = int(W * 0.06 * math.sin(math.pi * u)) * 2 + 1
        a = np.roll(np.asarray(prev), sh, axis=1) if u < 0.5 else np.roll(np.asarray(cur), sh - int(W * 0.6), axis=1)
        return Image.fromarray(cv2.blur(a, (kk, 1)))
    if tr == 'luma':
        c = np.asarray(cur).astype(np.float32); l = cv2.cvtColor(np.asarray(cur), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
        m = np.clip((l - (1 - u * 1.4)) * 4, 0, 1)[..., None]; return Image.fromarray((np.asarray(prev) * (1 - m) + c * m).astype(np.uint8))
    if tr == 'dive':
        z = 1 + 2.0 * ease(u); cw, ch = W / z, H / z
        p = prev.transform((W, H), Image.AFFINE, (cw / W, 0, (W - cw) / 2, 0, ch / H, (H - ch) / 2), Image.BICUBIC); return Image.blend(p, cur, ease((u - 0.4) / 0.6))
    if tr == 'fade': return Image.blend(prev, cur, u)
    return cur
TRD = {'whip': 0.22, 'luma': 0.45, 'dive': 0.45, 'fade': 0.3, 'cut': 0.0}
def scene_at(t): return max([j for j in range(len(T)) if T[j][0] <= t] or [0])
def raw(i, t):
    t0, t1, k, st, tr = T[i]; lt = max(0.0, t - t0); return frame_of(k, min(lt, t1 - t0), t1 - t0), lt
def frame(t):
    i = scene_at(t); t0, t1, k, st, tr = T[i]; im, lt = raw(i, t); td = TRD.get(tr) or 0
    if i > 0 and td and lt < td: im = transition(tr, raw(i - 1, T[i - 1][1] - 0.001)[0], im, lt / td)
    a = np.asarray(im).astype(np.float32) * VIGN
    if 0 < lt < 0.5 and i > 0: a += LEAK * (math.sin(math.pi * lt / 0.5) * 0.3)
    if lt < 0.06 and tr == 'cut' and i > 0: a = a * 0.6 + 255 * 0.4  # beat flash on hard cuts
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
    raw_ = subprocess.run(['ffmpeg', '-v', 'error', '-i', '/home/user/Filmler/_music/Five Armies.mp3', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
    mu = np.frombuffer(raw_, np.float32)[:n]; mu = np.pad(mu, (0, n - len(mu)))
    env = np.convolve((np.abs(vo) > 0.01).astype(np.float32), np.ones(sr // 3) / (sr // 3), 'same'); duck = 1 - 0.65 * np.clip(env * 3, 0, 1)
    for t0, t1, k, st, tr in T:  # low impact hit on hard cuts and big reveals
        if tr in ('cut', 'dive') or k in ('wif', 'c04'):
            i = int(t0 * sr); L = int(0.5 * sr); tt = np.arange(L) / sr; vo[i:i + L] += ((np.sin(2 * np.pi * 52 * tt) * np.exp(-tt * 8)) * 0.45).astype(np.float32)[:n - i]
    fe = int(TOTAL * sr); fade = np.ones(n, np.float32); fade[fe - sr:fe] = np.linspace(1, 0, sr); fade[fe:] = 0
    mix = (vo + mu * 0.22 * duck) * fade; sf.write('logs/mix.wav', np.stack([mix, mix], 1)[:fe], sr)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'logs/mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', 'logs/audio.wav'], check=True)
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-tune', 'animation', '-maxrate', '24M', '-bufsize', '48M', '-pix_fmt', 'yuv420p',
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']
OUT = 'out/What If Haaland and Mbappe - 16x9.mp4'
if __name__ == '__main__':
    os.makedirs('logs', exist_ok=True); os.makedirs('out', exist_ok=True); cmd = sys.argv[1]
    if cmd == 'stills':
        ts = [0.3, 1.5] + [(a + b) / 2 for a, b, *_ in T[1:]] + [T[3][0] + 3.5, T[4][0] + 5.5, T[6][0] + 4.5, T[24][0] + 3.5]
        sw, sh = 480, 270; cols = 6; s = Image.new('RGB', (sw * cols, sh * ((len(ts) + cols - 1) // cols)))
        for i, x in enumerate(ts): s.paste(frame(x).resize((sw, sh)), ((i % cols) * sw, (i // cols) * sh))
        s.save('logs/stills.jpg', quality=88); print('TOTAL', TOTAL); sys.exit()
    if cmd == 'one': frame(float(sys.argv[2])).save('logs/one.jpg', quality=90); sys.exit()
    if cmd == 'audio': audio(); sys.exit()
    if cmd == 'part':
        N, K = int(sys.argv[2]), int(sys.argv[3]); nf = int(TOTAL * FPS); a, b = nf * N // K, nf * (N + 1) // K
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-'] + ENC + ['-threads', '1', f'logs/part{N}.mp4'], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait(); print('part done', N); sys.exit()
    if cmd == 'join':
        K = int(sys.argv[2]); open('logs/parts.txt', 'w').write(''.join(f"file 'part{i}.mp4'\n" for i in range(K)))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'logs/parts.txt', '-i', 'logs/audio.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', OUT], check=True); print('OK', OUT, TOTAL)
