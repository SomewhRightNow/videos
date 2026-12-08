# bvc1 v3 (user: 'çok kalitesiz' -> only HD sources m2+m3, no AI upscale, m3 City logo replaced by real crest)
# bvc1 v2 — '8 DECEMBER… NO PROBLEM' Barça vs City hype edit, reworked after user feedback ('kötü edit; ref edit'lerden ilham al, HD, daha çarpıcı müzik, farklı').
# Every frame Real-ESRGAN realesr-general-x4v3 (xinntao, BSD-3) on a 405x720 crop -> 1440x2560. Beat-cut on Kevin MacLeod 'Industrial Cinematic' (CC BY 4.0).
# Look: frosted-glass centre band (covers the source edits' own captions), zoom-blur cut transitions, bloom, drop = flash + RGB split + shake, B&W freeze end card.
import os, sys, io, subprocess, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
CH, CY = 1920, 360  # v7: 3:4 source frame full width
FD = '/home/user/Filmler/fonts/'
fA = lambda s: ImageFont.truetype(FD + 'Anton-Regular.ttf', s); fB = lambda s: ImageFont.truetype(FD + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(FD + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); YEL = (253, 215, 0); RED = (215, 25, 35); SKY = (120, 190, 240); BRED = (205, 18, 45)
MUSIC = '/home/user/Filmler/_music/cand/Hitman.mp3'
import json as _j
_BT = [x for x in _j.load(open('/home/user/Filmler/_music/cand/Hitman.json'))['beats'] if x >= 52.7]  # start on the drop
M0 = _BT[0]  # energy returns right after the track's break
DROP = 0.0
C2 = (0, 240, 1080, 1680); C3 = (0, 0, 1080, 1440)
# v8: Barça / City alternating (user: 'videoları karıştır'), beats per shot
SHOTS = [('m2', 0.45, 1),   # Yamal
         ('m3', 0.20, 6),   # City tunnel
         ('m2', 1.55, 3),   # Raphinha
         ('m3', 3.10, 5),   # Haaland wave
         ('m2', 3.33, 3),   # Pedri
         ('m3', 5.35, 5),   # Cherki #10
         ('m2', 5.35, 3),   # Barça
         ('m3', 7.55, 2),   # O'Reilly & Haaland
         ('m2', 7.35, 1),   # Barça player
         ('m3', 8.75, 5),   # Foden
         ('m2', 8.00, 5)]   # Barça tunnel
SEG = []; k = 0
for src, a_, nb in SHOTS:
    SEG.append((_BT[k] - M0, _BT[k + nb] - M0, src, a_, C2 if src == 'm2' else C3, 0.5)); k += nb
HOLD = 0.0; CARD = 4.0; ENDT = SEG[-1][1]; TOTAL = ENDT + CARD

def extract():
    import cv2, tempfile, glob as _g
    sys.path.insert(0, 'tools'); from decap3 import clean
    os.makedirs('f11', exist_ok=True)
    for i, s_ in enumerate(SEG):
        t0, t1, src, a, box, fx = s_[:6]; d = t1 - t0 + (HOLD if i == len(SEG) - 1 else 0) + 0.1
        if src == 'm2' and a < 13.7 < a + d: d = 13.66 - a
        if src == 'm2': d = min(d, 20.50 - a)
        w, h = box[2] - box[0], box[3] - box[1]; cw = w  # v7: full source frame, as sent
        x0 = int(max(0, min(w - cw, fx * w - cw / 2))); cx0, cx1 = box[0] + x0, box[0] + x0 + int(cw)
        od = f'f11/{i:02d}'
        if os.path.isdir(od) and os.listdir(od): continue
        os.makedirs(od, exist_ok=True); tmp = tempfile.mkdtemp(dir='logs')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', f'src/{src}.mp4', '-map', '0:v:0', '-t', f'{d:.3f}', '-vf', f'fps={FPS}', '-q:v', '1', f'{tmp}/f_%03d.jpg'], check=True)
        for fp in sorted(_g.glob(f'{tmp}/*.jpg')):
            im = cv2.imread(fp)
            im = clean(cv2.imread(fp), src, a + 0)
            im = im[box[1]:box[3], cx0:cx1]
            cv2.imwrite(f'{od}/{os.path.basename(fp)}', im, [cv2.IMWRITE_JPEG_QUALITY, 97]); os.remove(fp)
        os.rmdir(tmp)
    for k_, id_ in (('barca', 83), ('city', 382)):
        if not os.path.exists(f'logs/{k_}.png'):
            Image.open(io.BytesIO(urllib.request.urlopen(f'https://a.espncdn.com/i/teamlogos/soccer/500/{id_}.png').read())).convert('RGBA').save(f'logs/{k_}.png')

CACHE = {}
def src_frame(i, lt):
    fs = sorted(os.listdir(f'f11/{i:02d}')); k = min(len(fs) - 1, int(lt * FPS)); key = (i, k)
    if key not in CACHE:
        if len(CACHE) > 6: CACHE.clear()
        CACHE[key] = Image.open(f'f11/{i:02d}/{fs[k]}').convert('RGB').resize((W, CH), Image.LANCZOS)
    return CACHE[key]

yy, xx = np.ogrid[:H, :W]; RR = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
VIG = np.clip(1 - 0.5 * np.clip(RR - 0.5, 0, None) ** 1.5, 0, 1)[..., None].astype(np.float32)
def ease(u): u = max(0.0, min(1.0, u)); return 1 - (1 - u) ** 3
def zoomed(im, z, dx=0, dy=0):
    cw, ch = W / z, H / z; return im.crop(((W - cw) / 2 + dx, (H - ch) / 2 + dy, (W + cw) / 2 + dx, (H + ch) / 2 + dy)).resize((W, H), Image.BILINEAR)
def zoom_blur(im, amt):
    acc = np.asarray(im).astype(np.float32); n = 1
    for z in (1 + amt * 0.35, 1 + amt * 0.7, 1 + amt):
        acc += np.asarray(zoomed(im, z)).astype(np.float32); n += 1
    return Image.fromarray((acc / n).astype(np.uint8))
def rgb_split(im, px):
    r, g, b = im.split(); return Image.merge('RGB', (ImageChops.offset(r, px, 0), g, ImageChops.offset(b, -px, 0)))
CREST = {}
def crest(k, s):
    if (k, s) not in CREST: c = Image.open(f'logs/{k}.png'); c.thumbnail((s, s), Image.LANCZOS); CREST[(k, s)] = c
    return CREST[(k, s)]

BAND = (int(W * 0.5 - 430), int(H * 0.5 - 92), int(W * 0.5 + 430), int(H * 0.5 + 92))
def glow_text(ov, xy, text, font, col, glow, spacing=0):
    lay = Image.new('RGBA', ov.size); d = ImageDraw.Draw(lay); x, y = xy
    for ch in text: d.text((x, y), ch, font=font, fill=col + (255,)); x += d.textlength(ch, font=font) + spacing
    g = lay.filter(ImageFilter.GaussianBlur(16)); ga = np.asarray(g).copy(); ga[..., :3] = glow; ga[..., 3] = (ga[..., 3] * 0.9).astype(np.uint8)
    ov.alpha_composite(Image.fromarray(ga)); ov.alpha_composite(lay)
def text_w(text, font, spacing):
    d = ImageDraw.Draw(Image.new('L', (1, 1))); return sum(d.textlength(c, font=font) for c in text) + spacing * (len(text) - 1)

# ---------- v11 closing card (broadcast-style match card, own graphics only) ----------
def _bg():
    yy, xx = np.mgrid[:H, :W].astype(np.float32)
    a = np.zeros((H, W, 3), np.float32) + np.array([9, 11, 22], np.float32)
    for (cx, cy, r, col, k) in ((0.0, 0.30, 1100, (165, 0, 68), 0.55), (1.0, 0.70, 1100, (70, 150, 220), 0.45)):
        g = np.exp(-(((xx - cx * W) ** 2 + (yy - cy * H) ** 2) / (2 * r * r / 2.2)))[..., None]
        a += g * np.array(col, np.float32) * k
    a += np.random.default_rng(1).uniform(-1.5, 1.5, a.shape)  # dither: no banding after YouTube compression
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
BGCARD = _bg()
def _back(u):  # ease-out-back
    u = max(0.0, min(1.0, u)); c = 1.70158; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def _spaced(d, x, y, s_, f, fill, sp):
    for ch in s_: d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp
def _spw(d, s_, f, sp): return sum(d.textlength(c, font=f) for c in s_) + sp * (len(s_) - 1)
def card(lt):
    cv = BGCARD.copy(); ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
    def al(t0, dur=0.35): return int(255 * ease((lt - t0) / dur))
    # kicker
    f = fO(42); s_ = 'CHAMPIONS LEAGUE'; w_ = _spw(d, s_, f, 10); x0 = (W - w_) / 2; y0 = 560; a_ = al(0.0)
    _spaced(d, x0, y0, s_, f, (230, 232, 240, a_), 10)
    ln = int(150 * ease(lt / 0.5)); d.rectangle([x0 - 40 - ln, y0 + 27, x0 - 40, y0 + 30], fill=YEL + (a_,)); d.rectangle([x0 + w_ + 40, y0 + 27, x0 + w_ + 40 + ln, y0 + 30], fill=YEL + (a_,))
    # crests on glass plates
    for j, (k_, cx, name) in enumerate((('barca', 380, 'BARCELONA'), ('city', W - 380, 'MAN CITY'))):
        u = _back((lt - 0.1 - 0.08 * j) / 0.5); sc = 0.55 + 0.45 * u
        if u <= 0: continue
        r = int(225 * sc); cy = 900
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, int(16 * min(u, 1))), outline=(255, 255, 255, int(60 * min(u, 1))), width=3)
        c = crest(k_, max(10, int(330 * sc))); cc = c.copy(); cc.putalpha(c.getchannel('A').point(lambda v: int(v * min(1, u))))
        ov.alpha_composite(cc, (int(cx - c.width / 2), int(cy - c.height / 2)))
        f = fO(54); a2 = al(0.45 + 0.08 * j); w_ = _spw(d, name, f, 6); _spaced(d, cx - w_ / 2, 1160, name, f, (255, 255, 255, a2), 6)
    f = fA(120); a_ = al(0.35); s_ = 'VS'; d.text(((W - d.textlength(s_, font=f)) / 2, 830), s_, font=f, fill=YEL + (a_,))
    # date pill
    a_ = al(0.6); f = fO(46); s_ = 'TUE 8 DEC  ·  21:00 CET'; w_ = d.textlength(s_, font=f); px0 = (W - w_) / 2 - 48; py0 = 1300
    d.rounded_rectangle([px0, py0, px0 + w_ + 96, py0 + 90], 45, fill=(12, 14, 24, int(a_ * 0.9)), outline=YEL + (a_,), width=3)
    d.text((px0 + 48, py0 + 18), s_, font=f, fill=(255, 255, 255, a_))
    # WHO WINS? slides up
    u = ease((lt - 0.8) / 0.4)
    if u > 0:
        f = fA(200); s_ = 'WHO WINS?'; w_ = d.textlength(s_, font=f); y_ = 1500 + int((1 - u) * 60)
        d.text(((W - w_) / 2 + 6, y_ + 8), s_, font=f, fill=(0, 0, 0, int(120 * u))); d.text(((W - w_) / 2, y_), s_, font=f, fill=(255, 255, 255, int(255 * u)))
        ul = int(w_ * 0.6 * ease((lt - 1.0) / 0.4)); d.rectangle([(W - ul) / 2, y_ + 250, (W + ul) / 2, y_ + 258], fill=YEL + (255,))
    a_ = al(1.3); f = fO(48); s_ = 'DROP YOUR SCORE IN THE COMMENTS'; d.text(((W - d.textlength(s_, font=f)) / 2, 1800), s_, font=f, fill=YEL + (a_,))
    cv.alpha_composite(ov)
    if lt < 0.12: cv = Image.blend(cv.convert('RGB'), Image.new('RGB', (W, H), WHITE), 0.6 * (1 - lt / 0.12)).convert('RGBA')
    # signature + subscribe pill (same as the rest of the video)
    d = ImageDraw.Draw(cv)
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 30; tx0 = tx1 - sw - 70; ty0 = 22
    d.rounded_rectangle([tx0, ty0, tx1, ty0 + 52], 16, fill=(24, 25, 32)); d.rectangle([tx0 + 12, ty0, tx1 - 12, ty0 + 4], fill=YEL)
    d.rounded_rectangle([tx0 + 14, ty0 + 15, tx0 + 42, ty0 + 37], 6, fill=RED); d.polygon([(tx0 + 25, ty0 + 20), (tx0 + 25, ty0 + 32), (tx0 + 35, ty0 + 26)], fill=WHITE)
    d.text((tx0 + 52, ty0 + 11), sg, font=fs, fill=(225, 226, 232))
    w, h = 820, 150; sx = (W - w) / 2; sy = CY + CH + (H - CY - CH - h) // 2
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 75, fill=RED, outline=WHITE, width=4)
    f1 = fB(70); f2 = fB(40); s1 = 'SUBSCRIBE'; s2 = 'NEVER MISS A BIG GAME'; t1w = d.textlength(s1, font=f1); bx = sx + (w - t1w - 72) / 2; by = sy + 20
    d.ellipse([bx, by + 6, bx + 42, by + 48], fill=WHITE); d.rectangle([bx + 3, by + 28, bx + 39, by + 48], fill=WHITE); d.rectangle([bx - 4, by + 44, bx + 46, by + 51], fill=WHITE); d.ellipse([bx + 15, by + 49, bx + 27, by + 60], fill=WHITE)
    d.text((bx + 72, sy + 6), s1, font=f1, fill=WHITE); d.text((sx + (w - d.textlength(s2, font=f2)) / 2, sy + 92), s2, font=f2, fill=YEL)
    return cv.convert('RGB')

def frame(t):
    seg = [s for s in SEG if s[0] <= t][-1]; i = SEG.index(seg); t0, t1 = seg[:2]; lt = t - t0
    last = i == len(SEG) - 1; frz = last and t >= ENDT
    im = src_frame(i, (ENDT - t0) if frz else lt)
    p2 = t >= DROP
    # grade
    im = ImageEnhance.Contrast(im).enhance(1.14)
    im = ImageEnhance.Color(im).enhance(1.12 if p2 else 0.72)
    a = np.asarray(im).astype(np.float32)
    if not p2: a = a * np.array([0.9, 0.98, 1.06], np.float32) * 0.9   # cold, nervous
    else: a = a * np.array([1.0, 1.01, 1.05], np.float32)
    # bloom on highlights
    a = a
    a *= VIG
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if frz:  # end: drain to black & white
        u = ease((t - ENDT) / 0.5); im = Image.blend(im, ImageEnhance.Brightness(im.convert('L').convert('RGB')).enhance(0.55), u)
    # cut transition: zoom-blur in for 4 frames, flash on the cut
    if i > 0 and lt < 0.14 and not frz:
        pass  # v4: no zoom blur (user: 'bulanıklık var')
    if DROP <= t < DROP + 0.4:  # the drop: shake + RGB split
        u = 1 - (t - DROP) / 0.4
        pass  # v4: no shake / RGB split
    elif lt < 0.1 and i > 0 and not frz:
        pass  # v4: no punch zoom (resampling softens)
    im = im.convert('RGBA'); ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
    # no centre caption (user 07.12). Small top-left chip; end card at the freeze.
    if not (last and t >= ENDT + 0.05):
        f = fO(34); s_ = 'UCL  ·  8 DEC'; tw = d.textlength(s_, font=f); cx0, cy0 = 40, 150
        d.rounded_rectangle([cx0, cy0, cx0 + tw + 56, cy0 + 62], 20, fill=(12, 13, 18, 210)); d.rectangle([cx0 + 14, cy0, cx0 + tw + 42, cy0 + 5], fill=(SKY if p2 else BRED) + (255,))
        d.text((cx0 + 28, cy0 + 11), s_, font=f, fill=(235, 236, 240, 255))
    else:
        u = ease((t - ENDT - 0.05) / 0.45); sl = int((1 - u) * 260)
        for k_, cx in (('barca', W / 2 - 300 - sl), ('city', W / 2 + 300 + sl)):
            c = crest(k_, 260); cc = c.copy(); cc.putalpha(c.getchannel('A').point(lambda v: int(v * u))); ov.alpha_composite(cc, (int(cx - c.width / 2), int(H * 0.5 - 380)))
        f = fA(96); glow_text(ov, ((W - text_w('VS', f, 0)) / 2, H * 0.5 - 330), 'VS', f, YEL, (120, 90, 0))
        f = fA(150); s = 'BARÇA vs CITY'; glow_text(ov, ((W - text_w(s, f, 6)) / 2, H * 0.5 - 60), s, f, WHITE, (90, 140, 220), 6)
        f = fO(50); s = 'CHAMPIONS LEAGUE  ·  8 DEC  ·  21:00 CET'; d.text(((W - d.textlength(s, font=f)) / 2, H * 0.5 + 150), s, font=f, fill=YEL + (int(255 * u),))
        f = fA(110); s = 'WHO WINS?'; glow_text(ov, ((W - text_w(s, f, 8)) / 2, H * 0.5 + 250), s, f, WHITE, BRED, 8)
    # subscribe pill (covers the sources' bottom watermark ~y 0.90)
    w, h = 860, 168; sx = (W - w) / 2; sy = int(H * 0.9) - h // 2
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 84, fill=RED + (255,), outline=WHITE + (255,), width=4)
    f1 = fB(78); f2 = fB(46); s1 = 'SUBSCRIBE'; s2 = 'NEVER MISS A BIG GAME'; t1w = d.textlength(s1, font=f1); bx = sx + (w - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 32, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 8), s1, font=f1, fill=WHITE); d.text((sx + (w - d.textlength(s2, font=f2)) / 2, sy + 102), s2, font=f2, fill=YEL)
    sg = '@somewhrightnow'; fs = fO(28); sw = d.textlength(sg, font=fs); tx1 = W - 40; tx0 = tx1 - sw - 76; ty0 = 150
    d.rounded_rectangle([tx0, ty0, tx1, ty0 + 62], 20, fill=(12, 13, 18, 210)); d.rectangle([tx0 + 14, ty0, tx1 - 14, ty0 + 5], fill=YEL + (255,))
    d.rounded_rectangle([tx0 + 16, ty0 + 18, tx0 + 48, ty0 + 42], 7, fill=RED + (255,)); d.polygon([(tx0 + 28, ty0 + 23), (tx0 + 28, ty0 + 37), (tx0 + 39, ty0 + 30)], fill=WHITE + (255,))
    d.text((tx0 + 58, ty0 + 14), sg, font=fs, fill=(225, 226, 232, 255))
    im = Image.alpha_composite(im, ov).convert('RGB')
    if i > 0 and lt < 0.07 and not frz: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.55 if abs(t0 - DROP) < 0.01 else 0.22)
    g = np.random.default_rng(int(t * 1000)).normal(0, 1.2, (H // 3, W // 3)).astype(np.float32)
    g = np.asarray(Image.fromarray(g).resize((W, H), Image.BILINEAR))[..., None]
    return Image.fromarray(np.clip(np.asarray(im).astype(np.float32) + g, 0, 255).astype(np.uint8))

BG = (9, 10, 14)
def frame(t):  # v7: source pixels untouched; our graphics only in the bands
    cv = Image.new('RGBA', (W, H), BG + (255,))
    if t < ENDT:
        seg = [s for s in SEG if s[0] <= t][-1]; i = SEG.index(seg); cv.paste(src_frame(i, t - seg[0]), (0, CY))
    else:
        return card(t - ENDT)
    d = ImageDraw.Draw(cv)
    for k_, cx in (('barca', W / 2 - 470), ('city', W / 2 + 470)):
        c = crest(k_, 150); cv.alpha_composite(c, (int(cx - c.width / 2), 190 - c.height // 2))
    f = fA(104); s_ = 'BARÇA vs CITY'; d.text(((W - d.textlength(s_, font=f)) / 2, 128), s_, font=f, fill=WHITE)
    f = fO(40); s_ = 'CHAMPIONS LEAGUE  ·  TONIGHT 21:00 CET'; d.text(((W - d.textlength(s_, font=f)) / 2, 262), s_, font=f, fill=YEL)
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 30; tx0 = tx1 - sw - 70; ty0 = 22
    d.rounded_rectangle([tx0, ty0, tx1, ty0 + 52], 16, fill=(24, 25, 32)); d.rectangle([tx0 + 12, ty0, tx1 - 12, ty0 + 4], fill=YEL)
    d.rounded_rectangle([tx0 + 14, ty0 + 15, tx0 + 42, ty0 + 37], 6, fill=RED); d.polygon([(tx0 + 25, ty0 + 20), (tx0 + 25, ty0 + 32), (tx0 + 35, ty0 + 26)], fill=WHITE)
    d.text((tx0 + 52, ty0 + 11), sg, font=fs, fill=(225, 226, 232))
    w, h = 820, 150; sx = (W - w) / 2; sy = CY + CH + (H - CY - CH - h) // 2
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 75, fill=RED, outline=WHITE, width=4)
    f1 = fB(70); f2 = fB(40); s1 = 'SUBSCRIBE'; s2 = 'WHO WINS? NEVER MISS A BIG GAME'; t1w = d.textlength(s1, font=f1); bx = sx + (w - t1w - 72) / 2; by = sy + 20
    d.ellipse([bx, by + 6, bx + 42, by + 48], fill=WHITE); d.rectangle([bx + 3, by + 28, bx + 39, by + 48], fill=WHITE); d.rectangle([bx - 4, by + 44, bx + 46, by + 51], fill=WHITE); d.ellipse([bx + 15, by + 49, bx + 27, by + 60], fill=WHITE)
    d.text((bx + 72, sy + 6), s1, font=f1, fill=WHITE); d.text((sx + (w - d.textlength(s2, font=f2)) / 2, sy + 92), s2, font=f2, fill=YEL)
    return cv.convert('RGB')

def audio():
    fc = (f'[0:a]atrim={M0:.3f}:{M0 + TOTAL:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={TOTAL - 1.2:.3f}:d=1.2,loudnorm=I=-14:TP=-1.5[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', MUSIC, '-filter_complex', fc, '-map', '[a]', '-ar', '48000', 'logs/audio2.wav'], check=True)

def enc(out, t0, t1):
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for k_ in range(int(round(t0 * FPS)), int(round(t1 * FPS))): p.stdin.write(frame(k_ / FPS).tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'extract': extract()
    elif cmd == 'stills':
        ts = [0.0, 1.5, 3.0, 5.0, DROP + 0.1, DROP + 1.2, DROP + 4.5, DROP + 6.2, TOTAL - 0.1]
        ims = [frame(x).resize((270, 480)) for x in ts]; s = Image.new('RGB', (270 * len(ims), 480)); [s.paste(m, (k_ * 270, 0)) for k_, m in enumerate(ims)]; s.save('logs/stills10b.jpg')
    elif cmd == 'part':  # part N K
        n, K = int(sys.argv[2]), int(sys.argv[3]); NF = int(round(TOTAL * FPS)); a_, b_ = n * NF // K, (n + 1) * NF // K
        enc(f'logs/p{n}.mp4', a_ / FPS, b_ / FPS)
    elif cmd == 'join':
        K = int(sys.argv[2]); audio(); open('logs/list.txt', 'w').write(''.join(f"file 'p{n}.mp4'\n" for n in range(K)))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'logs/list.txt', '-i', 'logs/audio2.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M',
                        '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', 'out/Barca vs City - 8 December v11.mp4'], check=True)
        print('TOTAL', TOTAL)
