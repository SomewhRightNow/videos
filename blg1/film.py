# Longest Bundesliga Goals — user upload (Magical Eight short, 1080x1920 60fps, 50.6 s). RANK LADDER style, our own countdown.
# Facts: Stoppelkamp 82 m (bundesliga.com + NBC/NESN), Tzavellas 73 m & Allofs 70 m (Sportskeeda + 24ur), Diego 62 m (24ur list + bundesliga.com 'own half'),
# Bochum: distance NOT verified -> shown as 'OWN HALF'. Audio: Kevin MacLeod 'Volatile Reaction' (CC BY 4.0) instead of source sound.
import os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); YEL = (253, 215, 0); INK = (8, 8, 12); RED = (215, 25, 35); PLATE = (12, 13, 18); GREY = (150, 152, 165)
REV = {5: 0.0, 4: 9.95, 3: 18.45, 2: 29.2, 1: 39.6}              # source reveal time per row
INFO = {5: ('BOCHUM', 'OWN HALF', 'FROM HIS OWN HALF'), 4: ('DIEGO', '62 M', 'WERDER BREMEN · 2006/07'), 3: ('ALLOFS', '70 M', 'KÖLN vs LEVERKUSEN · 1986'),
        2: ('TZAVELLAS', '73 M', 'FRANKFURT AT SCHALKE · 2011'), 1: ('STOPPELKAMP', '82 M', 'PADERBORN vs HANNOVER · 2014')}
SRCX1 = {1: 730, 2: 640, 3: 540, 4: 505, 5: 570}                  # source text right edge (src px)
ROWY = {1: 1232, 2: 1300, 3: 1364, 4: 1428, 5: 1494}
CY0, CH = 298, 1322; S = W / 1080; VY = 520                       # video crop region and placement
def oy(y): return int(VY + (y - CY0) * S)
proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', 'raw.mp4', '-vf', f'fps={FPS},crop=1080:{CH}:0:{CY0},scale={W}:{int(CH * S)}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
VH = int(CH * S)
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def rank_at(t): return min(r for r in REV if REV[r] <= t)
out = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-ss', '0', '-i', '/home/user/Filmler/_music/Volatile Reaction.mp3',
                        '-map', '0:v', '-map', '1:a', '-shortest', '-ar', '48000', '-af', 'afade=t=in:d=0.2,afade=t=out:st=49.4:d=1.2,loudnorm=I=-14:TP=-1.5',
                        '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p',
                        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', 'Longest Bundesliga Goals.mp4'], stdin=subprocess.PIPE)
i = 0; prev = None
while True:
    buf = proc.stdout.read(W * VH * 3)
    if len(buf) < W * VH * 3: break
    t = i / FPS; rk = rank_at(t); lt = t - REV[rk]
    v = Image.frombytes('RGB', (W, VH), buf)
    bx = (W - int(W * 0.08), 0, W, int(VH * 0.11)); v.paste(v.crop(bx).filter(ImageFilter.GaussianBlur(18)), bx[:2])   # top-right broadcaster logo blur
    im = Image.new('RGB', (W, H), (8, 10, 16)); im.paste(v, (0, VY))
    if lt < 0.12 and rk != 5: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.4 * (1 - lt / 0.12))
    d = ImageDraw.Draw(im, 'RGBA')
    # title plate
    px0, py0, px1, py1 = 30, 120, W - 30, 500
    d.rounded_rectangle([px0 + 6, py0 + 10, px1 + 6, py1 + 10], 34, fill=(0, 0, 0, 90)); d.rounded_rectangle([px0, py0, px1, py1], 34, fill=PLATE); d.rectangle([px0 + 40, py1 - 8, px1 - 40, py1], fill=YEL)
    parts = [('LONGEST ', WHITE), ('BUNDESLIGA GOALS', YEL), (' EVER', WHITE)]; f = fB(100)
    tw = sum(d.textlength(a, font=f) for a, _ in parts); x = (W - tw) / 2
    for a, c in parts: d.text((x, py0 + 18), a, font=f, fill=c); x += d.textlength(a, font=f)
    d.line([(px0 + 60, py0 + 140), (px1 - 60, py0 + 140)], fill=(60, 62, 75), width=2)
    u = ease(lt / 0.3); nm, dist, ctx = INFO[rk]; bs = 140; bxx = px0 + 44; byy = py0 + 172
    d.rounded_rectangle([bxx, byy, bxx + bs, byy + bs], 24, fill=RED if rk == 1 else YEL)
    fr = fB(124); d.text((bxx + bs / 2, byy + bs / 2 - 4), str(rk), font=fr, fill=WHITE if rk == 1 else INK, anchor='mm')
    fd = fB(150); dw = d.textlength(dist, font=fd)
    fn = fB(140)
    while d.textlength(nm, font=fn) > px1 - bxx - bs - dw - 120: fn = fB(fn.size - 4)
    d.text((bxx + bs + 34 + int((1 - u) * 50), byy + bs / 2), nm, font=fn, fill=WHITE + (int(255 * u),), anchor='lm')
    d.text((px1 - 44, byy + bs / 2), dist, font=fd, fill=YEL + (int(255 * u),), anchor='rm')
    # context flag
    if lt > 0.35:
        k = ease((lt - 0.35) / 0.3); fc = fO(38); cw = d.textlength(ctx, font=fc) + 56; cx = px0 + 40
        d.rounded_rectangle([cx, py1 + 16, cx + cw, py1 + 82], 33, fill=YEL + (int(240 * k),)); d.text((cx + cw / 2, py1 + 49), ctx, font=fc, fill=INK + (int(255 * k),), anchor='mm')
    # signature tab (plate bottom-right)
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = px1 - 40; tx0 = tx1 - sw - 76; ty0 = py1 - 2
    # ladder: covers the source list rows
    for r in range(1, 6):
        y = oy(ROWY[r]); shown = REV[r] <= t; cur = r == rk
        if shown:
            nm_r, dist_r, _ = INFO[r]; label = f'{nm_r} · {dist_r}'; fl = fB(64); w = max(int(SRCX1[r] * S) + 40, 130 + d.textlength(label, font=fl) + 50)
            d.rounded_rectangle([40, y - 44, 40 + w, y + 44], 32, fill=YEL if cur else PLATE)
            d.text((86, y), str(r), font=fB(70), fill=INK if cur else YEL, anchor='mm'); d.text((140, y), label, font=fl, fill=INK if cur else WHITE, anchor='lm')
        else:
            d.rounded_rectangle([40, y - 44, 260, y + 44], 32, fill=PLATE); d.text((86, y), str(r), font=fB(70), fill=GREY, anchor='mm'); d.text((130, y - 6), '· · ·', font=fB(56), fill=(80, 82, 95), anchor='lm')
    # signature (between video and pill, right)
    d.rounded_rectangle([tx0, ty0, tx1, ty0 + 60], 20, fill=PLATE); d.rectangle([tx0, ty0, tx1, ty0 + 6], fill=YEL)
    d.rounded_rectangle([tx0 + 16, ty0 + 18, tx0 + 50, ty0 + 42], 7, fill=RED); d.polygon([(tx0 + 28, ty0 + 22), (tx0 + 28, ty0 + 38), (tx0 + 41, ty0 + 30)], fill=WHITE)
    d.text((tx0 + 62, ty0 + 31), sg, font=fs, fill=(225, 226, 232), anchor='lm')
    # subscribe pill (covers MAGICAL EIGHT area below video)
    pw, ph = 940, 160; ppx = (W - pw) / 2; ppy = 2340
    d.rounded_rectangle([ppx, ppy, ppx + pw, ppy + ph], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(78); t1w = d.textlength('SUBSCRIBE', font=f1); bx0 = ppx + (pw - t1w - 84) / 2; by0 = ppy + 24
    d.ellipse([bx0, by0 + 6, bx0 + 48, by0 + 54], fill=WHITE); d.rectangle([bx0 + 3, by0 + 31, bx0 + 45, by0 + 54], fill=WHITE); d.rectangle([bx0 - 5, by0 + 50, bx0 + 53, by0 + 58], fill=WHITE); d.ellipse([bx0 + 17, by0 + 56, bx0 + 31, by0 + 68], fill=WHITE)
    d.text((bx0 + 84, ppy + 6), 'SUBSCRIBE', font=f1, fill=WHITE); d.text((W / 2, ppy + 122), 'MORE TOP LISTS DAILY', font=fB(48), fill=YEL, anchor='mm')
    out.stdin.write(im.tobytes()); i += 1
    if i == int(45 * FPS): im.save('preview.jpg', quality=85)
out.stdin.close(); out.wait(); print('done', i / FPS)
