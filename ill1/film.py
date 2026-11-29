# ILLUSTRATED GOAL STORY: Matías Soulé 36', Roma 3-0 Monza (FT 4-0), Olimpico, 29.11.2026 (ESPN 401874769: 12' Malen, 24' + 36' Soulé, 90+1' Castro).
# 5 own FLUX.1-schnell illustrations (img/1-5.png); the X clip (@86_tia, DAZN) was only a reference for the sequence. No footage, no broadcast audio.
# Each scene: slow push/drift, white flash cut, speed lines on the shot; top plate name/min/score; info box; signature; subscribe pill. Music Kevin MacLeod + VO.
import subprocess, math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL = (253, 215, 0); NAVY = (10, 14, 32); WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (12, 13, 18); ROMA = (140, 20, 40)
# scene: (image, duration, zoom0, zoom1, dx, dy, caption)
SC = [(1, 3.0, 1.00, 1.10, 50, 0, 'SOULÉ PICKS IT UP'), (2, 2.6, 1.04, 1.14, -40, 20, 'CUTS INSIDE...'), (3, 2.8, 1.02, 1.18, 0, -40, 'LEFT FOOT. FAR CORNER.'),
      (4, 2.2, 1.10, 1.22, 0, 0, 'GOAL!'), (5, 4.4, 1.00, 1.10, 0, 30, 'HIS SECOND OF THE NIGHT')]
T0 = []; t = 0
for s in SC: T0.append(t); t += s[1]
TOTAL = t + 2.6   # end card
IMG = {}
def img(i):
    if i not in IMG:
        im = Image.open(f'img/{i}.png').convert('RGB'); im = im.resize((int(W * 1.25), int(H * 1.25)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 70, 2))
        IMG[i] = ImageEnhance.Color(im).enhance(1.08)
    return IMG[i]
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def ctext(d, y, s, f, fill, stroke=0):
    while d.textlength(s, font=f) > W - 110: f = fB(f.size - 4)
    d.text((W / 2, y), s, font=f, fill=fill, anchor='mm', stroke_width=stroke, stroke_fill=(0, 0, 0))
def chrome(d, t, score):
    for y in range(0, 640): d.line([(0, y), (W, y)], fill=(6, 8, 16, int(225 * min(1, (640 - y) / 300))))
    fc = fO(38); lab = 'SERIE A  ·  OLIMPICO'; cw = d.textlength(lab, font=fc) + 48
    d.rounded_rectangle([(W - cw) / 2, 140, (W + cw) / 2, 202], 14, fill=ROMA); d.text((W / 2, 171), lab, font=fc, fill=WHITE, anchor='mm')
    ctext(d, 320, "MATÍAS SOULÉ · 36'", fB(150), WHITE); ctext(d, 430, score, fB(86), YEL)
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 70; ty0 = 520
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE); d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED)
    d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE); d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    w, h = 900, 160; sx = (W - w) / 2; sy = 2370
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1, t2 = 'SUBSCRIBE', 'NEVER MISS A GOAL'; t1w = d.textlength(t1, font=f1); bx = sx + (w - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (w - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=YEL)
def infobox(d, l1, l2, b, y=1760):
    f1, f2 = fO(50), fB(140); w = max(d.textlength(l1, font=f1), d.textlength(l2, font=f2)) + 110; x = W - 60 + int((1 - b) * (w + 120))
    d.rounded_rectangle([x - w, y, x, y + 290], 38, fill=YEL); d.rounded_rectangle([x - w + 10, y + 10, x - 10, y + 280], 30, fill=NAVY)
    d.text((x - w / 2, y + 78), l1, font=f1, fill=WHITE, anchor='mm'); d.text((x - w / 2, y + 192), l2, font=f2, fill=YEL, anchor='mm')
def frame(t):
    if t < TOTAL - 2.6:
        k = max(j for j, s in enumerate(SC) if T0[j] <= t); i, dur, z0, z1, dx, dy, cap = SC[k]; u = (t - T0[k]) / dur; e = ease(u * 0.9 + 0.1 * u)
        src = img(i); z = z0 + (z1 - z0) * e; cw, ch = W * 1.25 / z, H * 1.25 / z
        cx = (src.width - cw) / 2 + dx * e; cy = (src.height - ch) / 2 + dy * e
        im = src.crop((int(cx), int(cy), int(cx + cw), int(cy + ch))).resize((W, H), Image.LANCZOS)
        if i == 4: im = ImageEnhance.Brightness(im).enhance(1.0 + 0.12 * max(0, math.sin(t * 22)) * (1 - u))
        lt = t - T0[k]
        if lt < 0.18 and k > 0: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.75 * (1 - lt / 0.18))
        ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
        if i == 3:  # speed lines on the strike
            for a in range(0, 360, 9):
                r0 = 520 + 90 * math.sin(a * 7.1 + t * 30); x0 = W / 2 + r0 * math.cos(math.radians(a)); y0 = 1350 + r0 * math.sin(math.radians(a))
                d.line([(x0, y0), (W / 2 + 1800 * math.cos(math.radians(a)), 1350 + 1800 * math.sin(math.radians(a)))], fill=(255, 255, 255, 45), width=3)
        score = 'ROMA 3-0 MONZA' if k >= 3 else 'ROMA 2-0 MONZA'
        chrome(d, t, score)
        a = ease(lt / 0.3); f = fB(120 if i != 4 else 230); s = cap
        d.text((W / 2, 2190 if i != 4 else 1300), s, font=f, fill=WHITE + (int(255 * a),), anchor='mm', stroke_width=7, stroke_fill=(0, 0, 0, int(255 * a)))
        if i == 5 and lt > 1.0: infobox(d, 'SOULÉ TONIGHT', '2 GOALS', ease((lt - 1.0) / 0.45))
        im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    else:  # end card on the last image, darkened
        lt = t - (TOTAL - 2.6); src = img(5); im = src.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14)); im = ImageEnhance.Brightness(im).enhance(0.35)
        ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov); chrome(d, t, 'FULL TIME · ROMA 4-0 MONZA')
        a = ease(lt / 0.4); d.text((W / 2, 1150), 'FULL TIME', font=fB(130), fill=(200, 202, 212, int(255 * a)), anchor='mm')
        d.text((W / 2, 1330), 'ROMA 4-0 MONZA', font=fB(190), fill=WHITE + (int(255 * a),), anchor='mm')
        d.text((W / 2, 1500), "MALEN 12' · SOULÉ 24', 36' · CASTRO 90+1'", font=fB(64), fill=YEL + (int(255 * a),), anchor='mm')
        im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    if t > TOTAL - 0.4: im = Image.eval(im, lambda v, q=(TOTAL - t) / 0.4: int(v * max(0, q)))
    return im
if __name__ == '__main__':
    if len(sys.argv) > 1:
        ts = [1.5, 4.0, 6.8, 9.0, 12.0, TOTAL - 1.2]; s = Image.new('RGB', (270 * len(ts), 480)); [s.paste(frame(x).resize((270, 480)), (j * 270, 0)) for j, x in enumerate(ts)]; s.save('logs/stills.jpg'); sys.exit()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', 'logs/video.mp4'], stdin=subprocess.PIPE)
    for n in range(int(TOTAL * FPS)): p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close(); p.wait()
    VO = {1: 0.2, 2: 3.1, 3: 5.7, 4: 8.6, 5: 10.9, 6: TOTAL - 2.5}
    ins = ['-i', 'logs/video.mp4', '-ss', '30', '-i', '/home/user/Filmler/_music/Cut and Run.mp3'] + sum([['-i', f'vo/{k}.wav'] for k in VO if os.path.exists(f'vo/{k}.wav')], [])
    ks = [k for k in VO if os.path.exists(f'vo/{k}.wav')]
    fc = f'[1:a]atrim=0:{TOTAL},volume=0.22,afade=t=out:st={TOTAL - 1.0}:d=1.0[m];' + ''.join(f'[{j + 2}:a]adelay={int(VO[k] * 1000)}:all=1[v{j}];' for j, k in enumerate(ks))
    fc += '[m]' + ''.join(f'[v{j}]' for j in range(len(ks))) + f'amix=inputs={len(ks) + 1}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                    '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-t', str(TOTAL), '-movflags', '+faststart', 'out/Soule Illustrated.mp4'], check=True)
    print('done', TOTAL)
