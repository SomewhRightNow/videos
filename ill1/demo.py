# ILLUSTRATED MATCH CARD demo: FLUX still (our own, ref2/test/flux1.png) -> slow push-in + drift, pulsing floodlight glow, flash,
# yellow-framed stat box (style of X @emrahc_ card), title, signature, subscribe pill. Facts: ESPN 401878753 at 44' (34' Haaland, 40' Havertz).
import subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H, FPS, T = 1440, 2560, 30, 8.0
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL = (253, 215, 0); NAVY = (10, 14, 32); WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (12, 13, 18)
src = Image.open('/home/user/Filmler/ref2/test/flux1.png').convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
big = src.resize((int(W * 1.18), int(H * 1.18)), Image.LANCZOS)
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def box(d, x, y, l1, l2, a):
    f1, f2 = fO(54), fB(150); w = max(d.textlength(l1, font=f1), d.textlength(l2, font=f2)) + 110
    d.rounded_rectangle([x - w, y, x, y + 300], 38, fill=YEL); d.rounded_rectangle([x - w + 10, y + 10, x - 10, y + 290], 30, fill=NAVY)
    d.text((x - w / 2, y + 80), l1, font=f1, fill=WHITE, anchor='mm'); d.text((x - w / 2, y + 200), l2, font=f2, fill=YEL, anchor='mm')
def frame(t):
    u = t / T; z = 1.0 + 0.16 * u; cw, ch = W / z, H / z; cx = (big.width - cw * 1.18) / 2 + 40 * u; cy = (big.height - ch * 1.18) / 2 - 60 * u
    im = big.crop((int(cx), int(cy), int(cx + cw * 1.18), int(cy + ch * 1.18))).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(1.0 + 0.05 * math.sin(t * 9))
    if t < 0.25: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.6 * (1 - t / 0.25))
    ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
    for y in range(0, 700): d.line([(0, y), (W, y)], fill=(6, 8, 16, int(230 * min(1, (700 - y) / 320))))
    fc = fO(38); lab = 'LIVE · PREMIER LEAGUE'; cw2 = d.textlength(lab, font=fc) + 48
    d.rounded_rectangle([(W - cw2) / 2, 150, (W + cw2) / 2, 212], 14, fill=RED); d.text((W / 2, 181), lab, font=fc, fill=WHITE, anchor='mm')
    a = ease((t - 0.3) / 0.5); d.text((W / 2, 340 + (1 - a) * 40), 'ARSENAL 1-1 MAN CITY', font=fB(140), fill=WHITE + (int(255 * a),), anchor='mm')
    d.text((W / 2, 450), "34' HAALAND  ·  40' HAVERTZ", font=fB(74), fill=YEL + (int(255 * a),), anchor='mm')
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 70; ty0 = 540
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE); d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED)
    d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE); d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    if t > 2.0:
        b = ease((t - 2.0) / 0.45); box(d, W - 60 + int((1 - b) * 700), 1720, 'HALF-TIME AT THE EMIRATES', 'ALL SQUARE', b)
    w, h = 900, 160; sx = (W - w) / 2; sy = 2370
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1, t2 = 'SUBSCRIBE', 'NEVER MISS A GOAL'; t1w = d.textlength(t1, font=f1); bx = sx + (w - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (w - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=YEL)
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17',
                      '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', 'out/demo.mp4'], stdin=subprocess.PIPE)
for i in range(int(T * FPS)): p.stdin.write(frame(i / FPS).tobytes())
p.stdin.close(); p.wait(); frame(4.0).save('logs/f.jpg'); print('ok')
