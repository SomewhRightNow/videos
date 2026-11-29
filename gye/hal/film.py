# Haaland 34' (Gvardiol assist), Arsenal 0-1 Man City — same style edit. Source X @GoalsXtra 2127086621199896634. Was: Raphinha 50' header (Yamal cross), Deportivo 1-3 Barcelona — STYLE EDIT for TikTok/IG (user 29.11): mix of 4 refs
# (Off_Side B&W zoom intro, Foot Magic score card, Kickflash name chips, odeftbl dark cinematic celebration). Source: X @BarcelonaTR 2127077600870728063 (LaLiga broadcast, 1280x720).
import os, subprocess, cv2, numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); YEL = (253, 215, 0); RED = (215, 25, 35); PLATE = (12, 13, 18); BLAU = (219, 0, 7); GRANA = (108, 171, 221)
cap = cv2.VideoCapture('src.mp4'); SFPS = cap.get(cv2.CAP_PROP_FPS); SRC = []
while True:
    ok, f = cap.read()
    if not ok: break
    SRC.append(f)
def sf(t): return Image.fromarray(cv2.cvtColor(SRC[min(len(SRC) - 1, max(0, int(t * SFPS)))], cv2.COLOR_BGR2RGB))
def clean(im):  # cover source graphics: LaLiga score bug (ours replaces it), @FH4A watermark, hashtag, top-right bar
    d = ImageDraw.Draw(im)
    for box in [(520, 525, 760, 585), (1080, 620, 1240, 670), (930, 60, 1260, 110), (20, 128, 220, 170)]:
        r = im.crop(box).filter(ImageFilter.GaussianBlur(14)); im.paste(r, box[:2])
    r = im.crop((50, 25, 330, 110)).filter(ImageFilter.GaussianBlur(12)); im.paste(r, (50, 25))
    return im
GOAL_T = 4.0; PLAY_END = 4.45; INTRO = 1.5; END_HOLD = 1.6
SRC_DUR = len(SRC) / SFPS
TL = []  # (kind, src_t)
for i in range(int(INTRO * FPS)): TL.append(('intro', 4.5 + i / FPS * 0.2))
for i in range(int(PLAY_END * FPS)): TL.append(('play', i / FPS))
for i in range(int((SRC_DUR - PLAY_END) * FPS)): TL.append(('cele', PLAY_END + i / FPS))
for i in range(int(END_HOLD * FPS)): TL.append(('end', SRC_DUR - 0.05))
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
BGC = {}
def place(im, k, zoom=1.0, grade=None, fx=0.5, maxh=None, fy=0.5):
    im = clean(im)
    if grade == 'bw': im = ImageOps.grayscale(im).convert('RGB'); im = ImageEnhance.Contrast(im).enhance(1.35)
    if grade == 'dark': im = ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.8)).enhance(0.82); im = ImageEnhance.Contrast(im).enhance(1.15)
    bg = im.resize((W, int(W * im.height / im.width))).resize((int(H * im.width / im.height), H)).filter(ImageFilter.GaussianBlur(45))
    x = (bg.width - W) // 2; bg = ImageEnhance.Brightness(bg.crop((x, 0, x + W, H))).enhance(0.45)
    vw = int(W * zoom); vh = int(vw * im.height / im.width); v = im.resize((vw, vh), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    cx, cy = int((vw - W) * fx), 0
    cy = 0
    if maxh and vh > maxh: cy = int((vh - maxh) * fy); vh = maxh
    v = v.crop((cx, cy, cx + W, cy + vh)); vy = 1340 - vh // 2; bg.paste(v, (0, vy)); place.cy = cy; return bg, vy, vh
def scorecard(d, score, pop):
    y0 = 560; d.rounded_rectangle([90, y0, W - 90, y0 + 170], 30, fill=PLATE + (240,)); d.rectangle([90, y0, 112, y0 + 170], fill=BLAU); d.rectangle([W - 112, y0, W - 90, y0 + 170], fill=GRANA)
    d.text((150, y0 + 85), 'ARSENAL', font=fB(74), fill=WHITE, anchor='lm'); d.text((W - 150, y0 + 85), 'MAN CITY', font=fB(74), fill=WHITE, anchor='rm')
    d.text((W / 2, y0 + 88), score, font=fB(int(120 * pop)), fill=YEL, anchor='mm')
RK = [(4.0, 455, 318), (4.2, 462, 312), (4.5, 480, 302), (4.8, 510, 306), (5.1, 560, 296), (5.4, 595, 300), (5.7, 595, 282)]
def zf(st):
    u = min(1, max(0, (st - 2.8) / 0.8)); u = u * u * (3 - 2 * u); return 1.3 + 0.35 * u, 0.3 - 0.15 * u
def _old(st):
    if st < 2.0: return 1.7, 0.55
    u = min(1, max(0, (st - 3.6) / 0.6)) if st < 5.9 else max(0, 1 - (st - 5.9) / 0.5); u = u * u * (3 - 2 * u)
    return 1.3 + 0.45 * u, 0.3 - 0.08 * u
def rpos(st):
    for (t0, x0, y0), (t1, x1, y1) in zip(RK, RK[1:]):
        if t0 <= st <= t1: u = (st - t0) / (t1 - t0); return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
    return None
def tag(d, X, Y, name, a=255):
    f = fB(56); w = d.textlength(name, font=f); x0 = int(min(max(20, X - w / 2 - 22), W - w - 64)); y0 = int(Y - 150)
    d.rounded_rectangle([x0, y0, x0 + w + 44, y0 + 70], 14, fill=YEL + (a,), outline=(8, 8, 12, a), width=3); d.text((x0 + 22 + w / 2, y0 + 35), name, font=f, fill=(8, 8, 12, a), anchor='mm')
    d.polygon([(X - 16, y0 + 68), (X + 16, y0 + 68), (X, y0 + 94)], fill=YEL + (a,))
def chip(d, x, y, text, col=YEL, a=255):
    f = fB(58); w = d.textlength(text, font=f) + 50; d.rounded_rectangle([x - w / 2, y - 40, x + w / 2, y + 40], 16, fill=col + (a,), outline=(8, 8, 12, a), width=3)
    d.text((x, y), text, font=f, fill=(8, 8, 12, a), anchor='mm')
def chrome(img, t):
    d = ImageDraw.Draw(img, 'RGBA')
    px0, py0, px1, py1 = 24, 130, 1416, 470
    d.rounded_rectangle([px0, py0, px1, py1], 34, fill=PLATE + (250,)); d.rectangle([px0 + 40, py1 - 6, px1 - 40, py1], fill=YEL)
    d.rounded_rectangle([px0 + 40, py0 + 28, px0 + 40 + d.textlength('PREMIER LEAGUE', font=fO(34)) + 44, py0 + 82], 12, fill=RED); d.text((px0 + 62, py0 + 34), 'PREMIER LEAGUE', font=fO(34), fill=WHITE)
    d.text((px0 + 40, py0 + 205), 'HAALAND STRIKES', font=fB(125), fill=WHITE, anchor='ls'); d.text((px0 + 40, py0 + 318), 'AT THE EMIRATES', font=fB(110), fill=YEL, anchor='ls')
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = px1 - 40; tx0 = tx1 - sw - 70; ty0 = py1 - 4
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE); d.rectangle([tx0, ty0 - 6, tx1, ty0], fill=YEL)
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    w2, h2 = 900, 150; sx = (W - w2) / 2; sy = 2380
    d.rounded_rectangle([sx, sy, sx + w2, sy + h2], 75, fill=RED, outline=WHITE, width=4)
    f1 = fB(72); f3 = fB(44); t1w = d.textlength('SUBSCRIBE', font=f1); bx = sx + (w2 - t1w - 76) / 2; by = sy + 20
    d.ellipse([bx, by + 6, bx + 46, by + 52], fill=WHITE); d.rectangle([bx + 3, by + 30, bx + 43, by + 52], fill=WHITE); d.rectangle([bx - 5, by + 48, bx + 51, by + 56], fill=WHITE); d.ellipse([bx + 16, by + 54, bx + 30, by + 66], fill=WHITE)
    d.text((bx + 76, sy + 4), 'SUBSCRIBE', font=f1, fill=WHITE); d.text((W / 2, sy + 108), 'NEVER MISS A GOAL', font=f3, fill=YEL, anchor='mm')
def frame(i):
    kind, st = TL[i]; t = i / FPS
    if kind == 'intro':
        u = i / (INTRO * FPS); img, vy, vh = place(sf(st), kind, zoom=1.35 + 0.2 * u, grade='bw'); img = img.convert('RGBA'); d = ImageDraw.Draw(img, 'RGBA')
        s = 1 + 0.4 * math.exp(-u * 6); fz = fB(int(300 * s)); d.text((W / 2, 1900), 'HAALAND', font=fz, fill=WHITE + (int(255 * min(1, u * 4)),), anchor='mm', stroke_width=10, stroke_fill=(0, 0, 0))
        d.text((W / 2, 2120), 'WATCH THIS', font=fO(56), fill=YEL + (int(255 * min(1, max(0, u * 3 - 0.6))),), anchor='mm')
        if u > 0.88: img = Image.alpha_composite(img, Image.new('RGBA', (W, H), (255, 255, 255, int(255 * (u - 0.88) / 0.12))))
    elif kind == 'play':
        zz, ff = zf(st); img, vy, vh = place(sf(st), kind, zoom=zz, fx=ff, maxh=1053, fy=0.42); img = img.convert('RGBA'); d = ImageDraw.Draw(img, 'RGBA')
        g = st - GOAL_T; score = '0 - 1' if g >= 0 else '0 - 0'; pop = 1 + 0.5 * math.exp(-g * 5) if g >= 0 else 1
        scorecard(d, score, pop)

        if st < GOAL_T: chip(d, W / 2, vy + vh + 70, 'GVARDIOL ASSIST · HAALAND FINISH', a=int(255 * ease(st / 0.25)))
        rp = None
        if rp and st >= 2.0 and st <= 5.7:
            zx = zz * W / 1280; cx0 = int((1280 * zx - W) * ff); tag(d, rp[0] * zx - cx0, vy + rp[1] * zx - place.cy, 'RAPHINHA', a=int(255 * ease((st - 4.2) / 0.2)))
        if 0 <= g < 0.12: img = Image.alpha_composite(img, Image.new('RGBA', (W, H), (255, 255, 255, 140)))
        if g >= 0:
            gg = g; a = int(255 * min(1, gg * 6)); s = 1 + 0.35 * math.exp(-gg * 7); word = Image.new('RGBA', (1400, 520)); wd = ImageDraw.Draw(word)
            wd.text((700, 260), 'GOAL', font=fB(int(380 * s)), fill=(255, 255, 255, a), anchor='mm', stroke_width=22, stroke_fill=(5, 7, 11, int(a * 0.9)))
            img.alpha_composite(word.rotate(4, resample=Image.BICUBIC), (20, vy + vh - 40))
    elif kind == 'cele':
        u = (st - PLAY_END) / max(0.1, SRC_DUR - PLAY_END); img, vy, vh = place(sf(st), kind, zoom=1.45 + 0.1 * u, grade='dark'); img = img.convert('RGBA'); d = ImageDraw.Draw(img, 'RGBA')
        scorecard(d, '0 - 1', 1)
        n = st - PLAY_END; a = int(255 * min(1, n * 4)); dx = int(-80 * (1 - ease(n * 3)))
        d.rounded_rectangle([80 + dx, 1960, W - 80 + dx, 2230], 28, fill=PLATE + (int(a * 0.95),)); d.rectangle([80 + dx, 1960, 100 + dx, 2230], fill=GRANA + (a,))
        d.text((140 + dx, 2055), 'ERLING HAALAND', font=fB(130), fill=WHITE + (a,), anchor='lm'); d.text((140 + dx, 2170), "34'  ·  RIGHT FOOT  ·  ASSIST: GVARDIOL", font=fO(44), fill=YEL + (a,), anchor='lm')
    else:
        img, vy, vh = place(sf(st), 'cele', zoom=1.55, grade='dark'); img = img.convert('RGBA'); d = ImageDraw.Draw(img, 'RGBA'); scorecard(d, '0 - 1', 1)
        img = Image.alpha_composite(img, Image.new('RGBA', (W, H), (0, 0, 0, 90))); d = ImageDraw.Draw(img, 'RGBA')
        d.text((W / 2, 1500), 'CITY LEAD', font=fB(200), fill=WHITE, anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0)); d.text((W / 2, 1720), 'ARSENAL 0-1 MAN CITY', font=fB(110), fill=YEL, anchor='mm')
    chrome(img, t); return img.convert('RGB')
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        idx = [10, int((INTRO + 1.0) * FPS), int((INTRO + 3.0) * FPS), int((INTRO + 3.7) * FPS), int((INTRO + 4.3) * FPS), len(TL) - 5]
        s = Image.new('RGB', (300 * len(idx), 534)); [s.paste(frame(k).resize((300, 534)), (j * 300, 0)) for j, k in enumerate(idx)]; s.save('stills.jpg'); sys.exit()
    total = len(TL) / FPS
    # audio: intro silence-ish (celebration sound low), then original audio from 0, end tail
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'src.mp4', '-filter_complex',
                    f'[0:a]atrim=4.45:4.8,asetpts=N/SR/TB,volume=0.6[a0];[0:a]asetpts=N/SR/TB[a1];anullsrc=r=48000:cl=stereo,atrim=0:{END_HOLD}[a2];[a0][a1][a2]concat=n=3:v=0:a=1,aresample=48000,loudnorm=I=-14:TP=-1.5[a]',
                    '-map', '[a]', '-ar', '48000', 'audio.wav'], check=True)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'warning', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'audio.wav', '-map', '0:v', '-map', '1:a', '-shortest',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', 'Haaland Edit.mp4'], stdin=subprocess.PIPE)
    for k in range(len(TL)): p.stdin.write(frame(k).tobytes())
    p.stdin.close(); p.wait(); print('done', round(total, 1))
