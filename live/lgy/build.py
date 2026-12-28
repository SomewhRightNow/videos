# Arda Güler v Elche (14.03.2026, 4-1, 89') = LALIGA EA SPORTS Goal of the Season 2025/26. Style edit, 1440x2560, 25 fps, original Turkish commentary + English subtitles.
# source: TikTok @ajansspor 7617254907095092487 (1080p LaLiga highlights), 280-347 s. usage: build.py audio | part i n | join | still t.. | cover
import os, sys, subprocess, json, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/user/Filmler'; CR = f'{R}/_live/crests'; WK = '/dev/shm/lgy'; SRC = f'{WK}/c/7617254907095092487.mp4'; F = f'{R}/fonts/'
fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', int(s)); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', int(s))
W, H, FPS = 1440, 2560, 25; WHITE = (255, 255, 255); RED = (215, 25, 35); YEL = (255, 214, 10); PLATE = (11, 13, 20); INK = (12, 13, 18); GREY = (196, 199, 210); BG = (11, 12, 16)
VY, VH = 520, 1800
# scene: (name, source start, length s, layout, x0 keys [(src t, x0)])   layout 'v' = 4:5 crop following the play, 'w' = wide crop (1300 px) on blurred fill
SC = [('coach', 346.20, 1.52, 'v', [(346.2, 610), (346.5, 592), (346.85, 560), (347.7, 520)]),
      ('aerial', 322.44, 1.80, 'w', [(322.4, 60), (323.6, 60)]),
      ('live', 280.60, 7.36, 'v', [(280.6, 312), (281.2, 390), (281.6, 490), (282.0, 600), (282.4, 660), (282.65, 610), (283.0, 440), (283.45, 312), (288, 312)]),
      ('arda', 288.04, 2.48, 'v', [(288.0, 690), (288.5, 620), (289.0, 545), (289.5, 510), (290.0, 540), (290.6, 460)]),
      ('fans', 293.00, 1.48, 'v', [(293.0, 600), (293.35, 560), (293.8, 560), (294.6, 600)]),
      ('valv', 301.52, 1.44, 'v', [(301.5, 496), (303, 496)]),
      ('mega', 295.20, 1.48, 'v', [(295.2, 500), (296.7, 540)]),
      ('behind', 338.52, 7.44, 'v', [(338.5, 420), (338.8, 450), (339.2, 410), (339.6, 340), (340.0, 480), (340.4, 740), (341.2, 750), (341.6, 710), (342.0, 600), (342.4, 490), (342.8, 400), (343.2, 345), (343.6, 350), (344.0, 390), (344.4, 430), (344.8, 490), (345.2, 480), (346, 440)]),
      ('sign', 306.20, 2.76, 'w', [(306.2, 312), (306.6, 330), (307.0, 620), (307.5, 480), (308.0, 440), (309, 450)]),
      ('run', 309.00, 2.96, 'v', [(309.0, 690), (309.5, 500), (310.0, 312), (310.5, 312), (311.0, 330), (311.5, 400), (312, 420)])]
AUD = [(321.93, 1.52), (323.72, 1.80), (280.60, 7.36 + 2.48 + 1.48 + 1.44 + 1.48), (298.40, 7.44), (306.20, 2.76 + 2.96)]
N = [round(s[2] * FPS) for s in SC]; ST = np.cumsum([0] + N); TOT = int(ST[-1])
ATA = {}; t = 0
for s, L in AUD: ATA[s] = t; t += L
def at(src):                                     # source audio time -> output time
    for s, L in AUD:
        if s <= src < s + L: return ATA[s] + src - s
    raise ValueError(src)
SUB = [(at(322.02), at(323.40), 'OH MY GOODNESS!', 0), (at(323.86), at(325.45), 'LOOK AT THIS!', 1),
       (at(280.64), at(282.35), 'ARDA INTERCEPTS…', 0), (at(283.05), at(285.62), "ARDA… THE KEEPER'S|OFF HIS LINE…", 0), (at(285.74), at(287.3), 'ARDA!!!', 1),
       (at(290.85), at(292.7), 'ARDA! UNBELIEVABLE!', 1), (at(293.28), at(294.82), 'WHAT HAVE YOU DONE,|ARDA?!', 1),
       (at(300.42), at(302.45), "“NO, HE WON'T SHOOT|FROM THERE,” WE SAID…", 0), (at(302.95), at(303.92), 'FORGET SHOOTING…', 0), (at(303.96), at(305.8), 'HE SCORED IT!', 1),
       (at(306.28), at(308.9), '“DIAMOND BOY ARDA,|LOVE FROM ISTANBUL”', 1)]
GOAL_T = at(286.05); STRIKE_T = at(282.44)
def interp(keys, x):                             # smooth monotone interpolation
    xs, ys = zip(*keys)
    if x <= xs[0]: return ys[0]
    if x >= xs[-1]: return ys[-1]
    i = max(k for k in range(len(xs)) if xs[k] <= x); u = (x - xs[i]) / (xs[i + 1] - xs[i]); u = u * u * (3 - 2 * u); return ys[i] + (ys[i + 1] - ys[i]) * u
ease = lambda u: 1 - (1 - min(1, max(0, u))) ** 3

def crest(tid, size):
    p = f'{CR}/{tid}.png'
    if not os.path.exists(p):
        for kind in ('500-dark', '500'):
            subprocess.run(['curl', '-s', '-m', '20', '-o', p, f'https://a.espncdn.com/i/teamlogos/soccer/{kind}/{tid}.png'])
            try: Image.open(p).verify(); break
            except Exception: pass
    c = Image.open(p).convert('RGBA'); c.thumbnail((size, size), Image.LANCZOS); out = Image.new('RGBA', (size, size)); out.paste(c, ((size - c.width) // 2, (size - c.height) // 2), c); return out
def fit(d, text, fn, size, maxw):
    while d.textlength(text, font=fn(size)) > maxw and size > 20: size -= 2
    return fn(size)
def chrome(after):                               # static layer: plate, signature, subscribe pill. after = goal has gone in
    im = Image.new('RGBA', (W, H)); X0, X1, Y0, Y1 = 36, W - 36, 78, 452; sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rounded_rectangle([X0, Y0 + 8, X1, Y1 + 12], 30, fill=(0, 0, 0, 160)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im)
    tw = 330; d.rounded_rectangle([X1 - 28 - tw, Y1 - 20, X1 - 28, Y1 + 50], 20, fill=PLATE + (255,)); d.rounded_rectangle([X0, Y0, X1, Y1], 30, fill=PLATE + (255,))
    m = Image.new('L', (W, H)); ImageDraw.Draw(m).rounded_rectangle([X0, Y0, X1, Y1], 30, fill=255); c = Image.new('L', (W, H)); c.paste(m.crop((0, Y0, W // 2, Y0 + 12)), (0, Y0)); im.paste(Image.new('RGBA', (W, H), (254, 190, 16, 255)), (0, 0), c)
    c = Image.new('L', (W, H)); c.paste(m.crop((W // 2, Y0, W, Y0 + 12)), (W // 2, Y0)); im.paste(Image.new('RGBA', (W, H), (0, 122, 61, 255)), (0, 0), c); d = ImageDraw.Draw(im)
    lab = 'GOAL OF THE SEASON'; fl = fO(32); lw = d.textlength(lab, font=fl); d.rounded_rectangle([X0 + 34, Y0 + 32, X0 + 34 + lw + 74, Y0 + 86], 27, fill=RED); d.ellipse([X0 + 54, Y0 + 50, X0 + 72, Y0 + 68], fill=WHITE); d.text((X0 + 86, Y0 + 59), lab, font=fl, fill=WHITE, anchor='lm')
    d.text((X1 - 38, Y0 + 59), 'LALIGA 2025/26', font=fO(32), fill=GREY, anchor='rm'); d.line([X0 + 34, Y0 + 106, X1 - 34, Y0 + 106], fill=(48, 51, 62), width=2)
    cy = Y0 + 188; im.alpha_composite(crest(86, 132), (X0 + 40, cy - 66)); im.alpha_composite(crest(3751, 132), (X1 - 172, cy - 66)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, cy - 64, W / 2 + 150, cy + 64], 24, fill=YEL if after else WHITE); d.text((W / 2, cy + 3), '4-1' if after else '3-1', font=fB(126), fill=INK, anchor='mm')
    d.text((X0 + 186, cy + 2), 'REAL MADRID', font=fit(d, 'REAL MADRID', fB, 74, W / 2 - 150 - 26 - X0 - 186), fill=WHITE, anchor='lm'); d.text((X1 - 196, cy + 2), 'ELCHE', font=fit(d, 'REAL MADRID', fB, 74, W / 2 - 150 - 26 - X0 - 186), fill=WHITE, anchor='rm')
    gy0, gy1 = Y1 - 102, Y1 - 26; d.rounded_rectangle([X0 + 34, gy0, X1 - 34, gy1], 20, fill=(25, 28, 40)); g = (gy0 + gy1) / 2
    if after:
        t1 = 'ARDA GÜLER'; f1 = fB(62); w1 = d.textlength(t1, font=f1); x = W / 2 - (50 + 20 + w1 + 24 + 104) / 2; pc = (x + 25, g); d.ellipse([x, g - 25, x + 50, g + 25], fill=WHITE); pt = lambda r, a: (pc[0] + r * math.cos(math.radians(a)), pc[1] + r * math.sin(math.radians(a)))
        d.polygon([pt(10, a) for a in range(-90, 270, 72)], fill=INK)
        for a in range(-90, 270, 72): d.line([pt(10, a), pt(23, a)], fill=INK, width=3)
        d.text((x + 70, g + 2), t1, font=f1, fill=WHITE, anchor='lm'); x2 = x + 70 + w1 + 24; d.rounded_rectangle([x2, g - 27, x2 + 104, g + 27], 14, fill=RED); d.text((x2 + 52, g + 2), "89'", font=fB(50), fill=WHITE, anchor='mm')
    else: d.text((W / 2, g + 2), 'WATCH THE DISTANCE', font=fB(60), fill=WHITE, anchor='mm')
    tx = X1 - 28 - tw; d.rounded_rectangle([tx + 18, Y1 + 9, tx + 48, Y1 + 31], 7, fill=RED); d.polygon([(tx + 29, Y1 + 14), (tx + 29, Y1 + 26), (tx + 39, Y1 + 20)], fill=WHITE); d.text((tx + 60, Y1 + 20), '@somewhrightnow', font=fO(26), fill=(225, 226, 232), anchor='lm')
    pw, ph = 860, 152; sx = (W - pw) / 2; sy = 2364; d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 76, fill=RED, outline=WHITE, width=4); f1 = fB(74); f3 = fB(46); t1 = 'SUBSCRIBE'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; by = sy + 22
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 5), t1, font=f1, fill=WHITE); t2 = 'NEVER MISS A GOAL'; d.text((W / 2, sy + 118), t2, font=f3, fill=YEL, anchor='mm'); return im
def subtitle(text, hot, k):                      # k = pop-in progress
    lines = text.split('|'); s = 128 if len(lines) == 1 else 112; im = Image.new('RGBA', (W, 420)); d = ImageDraw.Draw(im); f = fB(s)
    f = fB(min(s, *[fit(d, l, fB, s, W - 150).size for l in lines])); lh = f.size * 1.06; y = 400 - lh * len(lines) + lh / 2
    for l in lines: d.text((W / 2, y), l, font=f, fill=YEL if hot else WHITE, anchor='mm', stroke_width=11, stroke_fill=INK); y += lh
    if k < 1: z = .86 + .14 * k; q = im.resize((int(W * z), int(420 * z)), Image.BILINEAR); im = Image.new('RGBA', (W, 420)); im.paste(q, ((W - q.width) // 2, 420 - q.height))
    return im
CC = None
def cctag():                                     # small source tag for the subtitles
    im = Image.new('RGBA', (W, 60)); d = ImageDraw.Draw(im); t = 'TURKISH TV COMMENTARY'; f = fO(26); w = d.textlength(t, font=f); d.rounded_rectangle([W / 2 - w / 2 - 22, 6, W / 2 + w / 2 + 22, 50], 14, fill=(11, 13, 20, 215)); d.text((W / 2, 28), t, font=f, fill=GREY, anchor='mm'); return im
def track():                                     # Arda in the live wide shot: hand keys refined with the white-shirt centroid
    keys = [(280.6, 734, 360), (280.8, 741, 361), (281.0, 762, 377), (281.2, 791, 379), (281.4, 835, 393), (281.6, 901, 393), (281.8, 972, 394), (282.0, 1038, 394), (282.2, 1090, 394), (282.4, 1134, 403), (282.6, 1177, 405), (282.8, 1207, 394), (283.0, 1290, 387)]
    return [(k[0], k[1]) for k in keys], [(k[0], k[2]) for k in keys]
TX, TY = track(); lin = lambda keys, x: float(np.interp(x, [k[0] for k in keys], [k[1] for k in keys]))
def dashed(d, p, q, u, col, wd, on=34, off=22):
    L = math.dist(p, q) * u; a = 0; n = lambda s: (p[0] + (q[0] - p[0]) * s / math.dist(p, q), p[1] + (q[1] - p[1]) * s / math.dist(p, q))
    while a < L: b = min(L, a + on); d.line([n(a), n(b)], fill=col, width=wd); a += on + off
    return n(L)
ARD, GOL = (1152, 437), (96, 205)                # aerial, frame 323.12: Arda / goal in source px
def picture(si, src_t, img, local):              # source frame (1920x1080 BGR) -> 1440x1800 RGB PIL
    name, s0, L, lay, keys = SC[si]; x0 = interp(keys, src_t)
    if lay == 'v':
        M = np.float32([[1800 / 1080, 0, -x0 * 1800 / 1080], [0, 1800 / 1080, 0]]); o = cv2.warpAffine(img, M, (W, VH), flags=cv2.INTER_CUBIC)
    else:
        cw = 1300; k = W / cw; h = round(1080 * k); o = cv2.warpAffine(img, np.float32([[k, 0, -x0 * k], [0, k, 0]]), (W, h), flags=cv2.INTER_CUBIC)
        small = cv2.resize(img[:, 420:1284], (108, 135), interpolation=cv2.INTER_AREA); bg = cv2.resize(cv2.GaussianBlur(small, (0, 0), 5), (W, VH), interpolation=cv2.INTER_CUBIC); bg = (bg * .34).astype(np.uint8); y = 110 if name != 'aerial' else 420; bg[y:y + h] = o; o = bg
    b = cv2.GaussianBlur(o, (0, 0), 1.6); o = cv2.addWeighted(o, 1.45, b, -.45, 0); return Image.fromarray(cv2.cvtColor(o, cv2.COLOR_BGR2RGB))
def grade(im, sat=1.10, con=1.06):
    a = np.asarray(im).astype(np.float32); g = a.mean(2, keepdims=True); a = g + (a - g) * sat; a = (a - 118) * con + 118; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def scene_fx(si, src_t, local, pic):             # graphics inside the video window
    name = SC[si][0]; d = ImageDraw.Draw(pic, 'RGBA')
    if name == 'aerial':
        k = W / 1300; P = lambda p: ((p[0] - 60) * k, 420 + p[1] * k); a = P(ARD); g = P(GOL); u = ease((local - .62) / .75)
        x, y = P((95, 55)); d.rounded_rectangle([x - 8, y - 60, x + 246, y + 118], 18, fill=PLATE + (255,)); d.text((x + 119, y + 28), 'GOAL', font=fB(100), fill=WHITE, anchor='mm')
        if local > .5:
            r = 62 + 26 * (1 - ease((local - .5) / .3))
            for gg, c in ((20, INK), (11, YEL)): d.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], outline=c, width=gg)
            if u > 0:
                dx, dy = g[0] - a[0], g[1] - a[1]; q = math.hypot(dx, dy); p = (a[0] + dx / q * 76, a[1] + dy / q * 76); e = (g[0] - dx / q * 86, g[1] - dy / q * 86); dashed(d, p, e, u, INK, 24); t = dashed(d, p, e, u, YEL, 13); an = math.atan2(dy, dx)
                for gg, c in ((12, INK), (0, YEL)): d.polygon([(t[0] + (36 + gg) * math.cos(an), t[1] + (36 + gg) * math.sin(an))] + [(t[0] + (46 + gg) * math.cos(an + s * 2.4), t[1] + (46 + gg) * math.sin(an + s * 2.4)) for s in (1, -1)], fill=c)
        d.text((W / 2, 130), 'HE SHOT FROM', font=fB(190), fill=WHITE, anchor='mm', stroke_width=12, stroke_fill=INK); d.text((W / 2, 312), 'HERE?!', font=fB(230), fill=YEL, anchor='mm', stroke_width=14, stroke_fill=INK)
    if name == 'live':
        x0 = interp(SC[si][4], src_t); k = VH / 1080
        if src_t < 282.95:
            x = (lin(TX, src_t - .08) - x0) * k; y = lin(TY, src_t - .08) * k; al = int(255 * min(1, (282.95 - src_t) / .2)); d.ellipse([x - 62, y + 32, x + 62, y + 74], outline=YEL + (al,), width=8)
            f = fB(54); t = 'ARDA GÜLER'; w = d.textlength(t, font=f); ty = y - 150; d.rounded_rectangle([x - w / 2 - 20, ty - 36, x + w / 2 + 20, ty + 36], 12, fill=YEL + (al,)); d.text((x, ty + 1), t, font=f, fill=INK + (al,), anchor='mm'); d.polygon([(x - 14, ty + 35), (x + 14, ty + 35), (x, ty + 56)], fill=YEL + (al,))
        ph = (src_t - 282.44) / (286.05 - 282.44)
        if ph > 0:                                # ball travelling from Arda to goal, official distance
            al = int(255 * min(1, ph * 14)); u = min(1, ph); X0, X1, y = 150, W - 150, 1130; d.rounded_rectangle([70, y - 122, W - 70, y + 62], 30, fill=(11, 13, 20, int(al * .86))); d.text((X0 - 30, y - 74), 'ARDA', font=fB(56), fill=WHITE + (al,), anchor='lm'); d.text((X1 + 30, y - 74), 'GOAL', font=fB(56), fill=WHITE + (al,), anchor='rm'); d.text((W / 2, y - 74), '65+ METRES', font=fB(72), fill=YEL + (al,), anchor='mm')
            d.line([X0, y, X1, y], fill=(80, 84, 98, al), width=12); d.line([X0, y, X0 + (X1 - X0) * u, y], fill=YEL + (al,), width=12); bx = X0 + (X1 - X0) * u; by = y; d.ellipse([bx - 25, by - 25, bx + 25, by + 25], fill=WHITE + (al,), outline=INK + (al,), width=4)
            for a in range(0, 360, 72): an = math.radians(a + ph * 900); d.ellipse([bx + 13 * math.cos(an) - 4, by + 13 * math.sin(an) - 4, bx + 13 * math.cos(an) + 4, by + 13 * math.sin(an) + 4], fill=INK + (al,))
    if name == 'run' and local > .55:
        u = ease((local - .55) / .35); y = 1180 + (1 - u) * 90; al = int(255 * u); d.rounded_rectangle([60, y, W - 60, y + 430], 34, fill=(11, 13, 20, int(al * .90))); d.rectangle([96, y + 34, 108, y + 396], fill=YEL + (al,))
        d.text((146, y + 84), 'OFFICIAL · LALIGA 2025/26', font=fO(42), fill=GREY + (al,), anchor='lm'); d.text((146, y + 200), 'GOAL OF THE SEASON', font=fit(d, 'GOAL OF THE SEASON', fB, 176, W - 260), fill=YEL + (al,), anchor='lm'); d.text((146, y + 338), 'ARDA GÜLER · 65+ METRES', font=fit(d, 'ARDA GÜLER · 65+ METRES', fB, 104, W - 260), fill=WHITE + (al,), anchor='lm')
    return pic
CH = {}
def compose(n, img):
    si = int(np.searchsorted(ST, n, 'right') - 1); local = (n - ST[si]) / FPS; name, s0, L, lay, keys = SC[si]; T = n / FPS; src_t = s0 + local
    if name == 'aerial': src_t = min(src_t, 323.12)
    pic = scene_fx(si, src_t, local, grade(picture(si, src_t, img, local)))
    fl = max(0, 1 - (n - ST[si]) / 4) if si not in (0,) else 0
    if name == 'live' and 0 <= T - STRIKE_T < .12: fl = .5
    if fl > 0: pic = Image.blend(pic, Image.new('RGB', pic.size, WHITE), fl * .62)
    im = Image.new('RGB', (W, H), BG); im.paste(pic, (0, VY)); after = T >= GOAL_T
    if name in ('coach', 'aerial'): after = False
    if after not in CH: CH[after] = chrome(after)
    if after and 0 <= T - GOAL_T < .2: im.paste(Image.new('RGB', (W, 460), (90, 76, 10)), (0, 40))
    im.paste(CH[after], (0, 0), CH[after])
    for a, b, t, hot in SUB:
        if a <= T < b: s = subtitle(t, hot, ease((T - a) / .12)); im.paste(s, (0, 1700 - 0), s); c = cctag(); im.paste(c, (0, 2126), c)
    return im
def srcframes(idx):                              # decode the exact source frames needed (25 fps, frame = round(t*25))
    out = {}; lo, hi = min(idx), max(idx); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{lo / 25 - .001 if lo else 0:.3f}', '-i', SRC, '-frames:v', str(hi - lo + 1), '-vf', 'scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=bgr24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE); need = set(idx)
    for i in range(lo, hi + 1):
        b = p.stdout.read(1920 * 1080 * 3)
        if len(b) < 1920 * 1080 * 3: break
        if i in need: out[i] = np.frombuffer(b, np.uint8).reshape(1080, 1920, 3)
    p.wait(); return out
def sidx(n):
    si = int(np.searchsorted(ST, n, 'right') - 1); t = SC[si][1] + (n - ST[si]) / FPS
    if SC[si][0] == 'aerial': t = min(t, 323.12)
    return si, round(t * 25)
def frames(rng):
    by = {}
    for n in rng: si, k = sidx(n); by.setdefault(si, []).append((n, k))
    for si, L in by.items():
        fr = srcframes([k for _, k in L])
        for n, k in L: yield n, compose(n, fr[k])
def cover(which, out):
    im = Image.new('RGB', (W, H), BG)
    if which == 1:
        k = round(346.92 * 25); fr = srcframes([k])[k]; x0, z = 470, 1080 / 1080; h = 2000; s = h / 1080; o = cv2.warpAffine(fr, np.float32([[s, 0, -(975 - W / s / 2) * s], [0, s, 0]]), (W, h), flags=cv2.INTER_CUBIC); b = cv2.GaussianBlur(o, (0, 0), 2); o = cv2.addWeighted(o, 1.6, b, -.6, 0)
        p = grade(Image.fromarray(cv2.cvtColor(o, cv2.COLOR_BGR2RGB)), 1.12, 1.14); im.paste(p, (0, 560)); g = Image.new('L', (1, 420)); [g.putpixel((0, y), int(255 * (1 - y / 420) ** 1.3)) for y in range(420)]; im.paste(Image.new('RGB', (W, 420), BG), (0, 560), g.resize((W, 420)))
        d = ImageDraw.Draw(im); d.text((W / 2, 235), 'WHAT DID HE', font=fit(d, 'WHAT DID HE', fB, 340, W - 110), fill=WHITE, anchor='mm', stroke_width=18, stroke_fill=INK); d.text((W / 2, 545), 'JUST SEE?!', font=fit(d, 'JUST SEE?!', fB, 380, W - 110), fill=YEL, anchor='mm', stroke_width=20, stroke_fill=INK)
    else:
        k = round(323.12 * 25); fr = srcframes([k])[k]; x0 = 50
        s = 1.2; o = cv2.warpAffine(fr, np.float32([[s, 0, -x0 * s], [0, s, 0]]), (W, 1296), flags=cv2.INTER_CUBIC); b = cv2.GaussianBlur(o, (0, 0), 1.8); o = cv2.addWeighted(o, 1.5, b, -.5, 0)
        im.paste(grade(Image.fromarray(cv2.cvtColor(o, cv2.COLOR_BGR2RGB)), 1.18, 1.14), (0, 800)); im.paste(Image.new('RGB', (W, 464), (24, 44, 6)), (0, 2096)); d = ImageDraw.Draw(im); d.rectangle([0, 790, W, 800], fill=YEL); d.rectangle([0, 2096, W, 2106], fill=YEL)
        P = lambda p: ((p[0] - x0) * s, 800 + p[1] * s); a = P(ARD); g = P(GOL); r = 92; x, y = P((95, 55)); d.rounded_rectangle([x - 14, y - 62, x + 262, y + 134], 20, fill=PLATE); d.text((x + 124, y + 38), 'GOAL', font=fB(120), fill=WHITE, anchor='mm')
        for gg, c in ((28, INK), (17, YEL)): d.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], outline=c, width=gg)
        dx, dy = g[0] - a[0], g[1] - a[1]; q = math.hypot(dx, dy); p = (a[0] + dx / q * 116, a[1] + dy / q * 116); e = (g[0] - dx / q * 104, g[1] - dy / q * 104); dashed(d, p, e, 1, INK, 38, 50, 30); u = dashed(d, p, e, 1, YEL, 22, 50, 30); an = math.atan2(dy, dx)
        for gg, c in ((16, INK), (0, YEL)): d.polygon([(u[0] + (56 + gg) * math.cos(an), u[1] + (56 + gg) * math.sin(an))] + [(u[0] + (74 + gg) * math.cos(an + z * 2.4), u[1] + (74 + gg) * math.sin(an + z * 2.4)) for z in (1, -1)], fill=c)
        d.text((W / 2, 230), 'HE SHOT', font=fit(d, 'HE SHOT', fB, 330, W - 110), fill=WHITE, anchor='mm', stroke_width=18, stroke_fill=INK); d.text((W / 2, 560), 'FROM HERE?!', font=fit(d, 'FROM HERE?!', fB, 400, W - 100), fill=YEL, anchor='mm', stroke_width=20, stroke_fill=INK)
    d = ImageDraw.Draw(im); f = fO(34); sg = '@somewhrightnow'; w = d.textlength(sg, font=f); yy = 2330; d.rounded_rectangle([W / 2 - w / 2 - 60, yy - 34, W / 2 + w / 2 + 34, yy + 34], 26, fill=PLATE); d.rounded_rectangle([W / 2 - w / 2 - 38, yy - 14, W / 2 - w / 2 - 2, yy + 14], 8, fill=RED); d.polygon([(W / 2 - w / 2 - 25, yy - 8), (W / 2 - w / 2 - 25, yy + 8), (W / 2 - w / 2 - 12, yy)], fill=WHITE); d.text((W / 2 - w / 2 + 12, yy), sg, font=f, fill=(225, 226, 232), anchor='lm'); im.save(out, quality=95)
CDUR = 12                                         # cover frames replacing the first frames of the coach shot
if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'cover': cover(1, f'{WK}/kapak_ana.jpg'); cover(2, f'{WK}/kapak_alternatif.jpg')
    if c == 'info': print(TOT, TOT / 25, [(SC[i][0], ST[i] / 25) for i in range(len(SC))], sum(x[1] for x in AUD), 'goal', GOAL_T); print([(round(a, 2), round(b, 2), t) for a, b, t, _ in SUB])
    if c == 'still':
        for x in sys.argv[2:]:
            for n, im in frames([round(float(x) * 25)]): im.save(f'{WK}/an/st_{x}.png')
    if c == 'part':
        i, n = int(sys.argv[2]), int(sys.argv[3]); a, b = TOT * i // n, TOT * (i + 1) // n; cov = Image.open(f'{WK}/kapak_ana.jpg').convert('RGB') if a < CDUR else None
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '25', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-g', '50', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-threads', '1', f'{WK}/p_{i}_{n}.mp4'], stdin=subprocess.PIPE)
        for k, im in frames(range(a, b)): p.stdin.write((cov if k < CDUR else im).tobytes())
        p.stdin.close(); p.wait()
    if c == 'audio':
        f = ''.join(f'[0:a]atrim={s}:{s + L},asetpts=PTS-STARTPTS,afade=t=in:d=0.025,afade=t=out:st={L - .03}:d=0.03[a{i}];' for i, (s, L) in enumerate(AUD)) + ''.join(f'[a{i}]' for i in range(len(AUD))) + f'concat=n={len(AUD)}:v=0:a=1,aresample=48000,afade=t=out:st={TOT / 25 - .5}:d=0.5[o]'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-filter_complex', f, '-map', '[o]', '-ac', '2', f'{WK}/raw.wav'], check=True)
        L = subprocess.run(['ffmpeg', '-i', f'{WK}/raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(L[L.rindex('{'):]); print(j['input_i'], j['input_tp'], j['input_lra'])
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{WK}/raw.wav', '-af', f"volume={-14 - float(j['input_i']) + .4}dB,alimiter=limit=0.80:attack=4:release=60:level=false,aresample=48000", f'{WK}/a.wav'], check=True)
    if c == 'join':
        n = int(sys.argv[2]); open(f'{WK}/l.txt', 'w').write(''.join(f"file '{WK}/p_{i}_{n}.mp4'\n" for i in range(n))); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{WK}/l.txt', '-i', f'{WK}/a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-t', f'{TOT / 25}', '-movflags', '+faststart', f'{WK}/out.mp4'], check=True)
