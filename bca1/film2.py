# BIG GAMES match-night news short v2 (pro): real ESPN photos (Getty/ESPN), real LaLiga table + crests (ESPN API), calm narrator.
import os, sys, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL = (255, 214, 10); WHITE = (255, 255, 255); RED = (215, 25, 35); NAVY = (9, 14, 34); BAR = (165, 0, 68); ATM = (203, 53, 36); GREY = (190, 194, 206)
D = []; t = 0.15
for i in range(6):
    a, sr = sf.read(f'vo/{i}.wav'); nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 300): nz[-1] + 900]; sf.write(f'vo/{i}t.wav', a, sr)
    D.append((t, len(a) / sr)); t += len(a) / sr + 0.12
TOTAL = t + 1.0
PH = {k: Image.open(f'ph/{k}.jpg').convert('RGB') for k in ('r1743259', 'r1750215', 'r1749840', 'r1743329', 'r1752386', 'r1754394')}
LOGO = {k: Image.open(f'ph/logo_{k}.png').convert('RGBA') for k in (83, 1068, 86, 244, 243)}
SC = ['r1743259', 'r1750215', 'r1749840', 'r1743329', 'r1752386', 'r1754394']
PW, PHH, PY = 1440, 1060, 420          # photo panel
BG = Image.new('RGB', (W, H), NAVY)
bd = ImageDraw.Draw(BG)
for y in range(H): bd.line([(0, y), (W, y)], fill=(int(9 + 10 * y / H), int(14 + 6 * y / H), int(34 + 20 * y / H)))
for x in range(-H, W, 46): bd.line([(x, 0), (x + H, H)], fill=(16, 22, 48), width=2)
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def logo(k, s): l = LOGO[k].copy(); l.thumbnail((s, s), Image.LANCZOS); return l
def panel(k, u):
    im = PH[k]; z = 1.0 + 0.08 * u; cw, ch = im.width / z, im.height / z; cx = (im.width - cw) * (0.5 + 0.1 * (u - 0.5)); cy = (im.height - ch) / 2
    return ImageEnhance.Contrast(im.crop((int(cx), int(cy), int(cx + cw), int(cy + ch))).resize((PW, PHH), Image.BICUBIC)).enhance(1.05)
def ctext(d, xy, s, f, col, anchor='mm', stroke=0):
    d.text(xy, s, font=f, fill=col, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0))
def header(im, d):
    d.rectangle([0, 0, W, 400], fill=(6, 9, 24)); d.rectangle([0, 396, W, 404], fill=YEL)
    d.rounded_rectangle([70, 92, 470, 160], 14, fill=RED); ctext(d, (270, 126), 'BIG GAMES · TONIGHT', fO(34), WHITE)
    l = logo(83, 150); im.paste(l, (90, 195), l); l2 = logo(1068, 150); im.paste(l2, (W - 90 - l2.width, 195), l2)
    d.text((W / 2 - 60, 275), 'BARÇA', font=fB(110), fill=WHITE, anchor='rm'); d.text((W / 2 + 60, 275), 'ATLÉTICO', font=fB(110), fill=WHITE, anchor='lm')
    d.rounded_rectangle([W / 2 - 36, 240, W / 2 + 36, 310], 12, fill=YEL); ctext(d, (W / 2, 275), 'VS', fB(56), NAVY)
    ctext(d, (W - 70, 126), '21:30 CET · CAMP NOU', fO(32), GREY, 'rm')
def footer(d):
    sg = '@somewhrightnow'; fs = fO(28); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 76; ty0 = PY + PHH + 18
    d.rounded_rectangle([tx0, ty0, tx1, ty0 + 58], 18, fill=(6, 9, 24)); d.rounded_rectangle([tx0 + 16, ty0 + 17, tx0 + 48, ty0 + 41], 7, fill=RED)
    d.polygon([(tx0 + 28, ty0 + 22), (tx0 + 28, ty0 + 36), (tx0 + 39, ty0 + 29)], fill=WHITE); d.text((tx0 + 58, ty0 + 12), sg, font=fs, fill=(225, 226, 232))
    w, h = 760, 130; sx = (W - w) / 2; sy = 2390
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 65, fill=RED, outline=WHITE, width=4)
    ctext(d, (W / 2, sy + 44), 'SUBSCRIBE', fB(64), WHITE); ctext(d, (W / 2, sy + 100), 'NEVER MISS A BIG GAME', fB(40), YEL)
def info(im, d, i, u):
    a = ease(u * 2.5); y0 = PY + PHH + 110; x0 = 70 - int((1 - a) * 600)
    if i == 0:
        ctext(d, (x0, y0 + 40), '1ST vs 2ND', fB(200), YEL, 'lm'); ctext(d, (x0, y0 + 200), 'THE TITLE RACE, TONIGHT', fB(90), WHITE, 'lm')
    elif i == 1:
        ctext(d, (x0, y0 + 10), 'ATLÉTICO AT CAMP NOU (LALIGA)', fO(46), GREY, 'lm'); ctext(d, (x0, y0 + 190), f'{int(20 * ease(u * 2))} YEARS', fB(250), YEL, 'lm'); ctext(d, (x0, y0 + 360), 'WITHOUT A WIN', fB(110), WHITE, 'lm')
    elif i == 2:
        ctext(d, (x0, y0 + 10), 'LAST ATLÉTICO WIN AT CAMP NOU', fO(46), GREY, 'lm'); ctext(d, (x0, y0 + 150), '5 FEB 2006', fB(170), YEL, 'lm')
        ctext(d, (x0, y0 + 300), 'BARÇA 1-3 ATLÉTICO', fB(110), WHITE, 'lm'); ctext(d, (x0, y0 + 420), 'TORRES ×2 · AGED 21', fB(80), (255, 150, 130), 'lm')
    elif i == 3:
        ctext(d, (x0, y0 + 10), 'FIRST MEETING · 8 NOV 2026', fO(46), GREY, 'lm'); ctext(d, (x0, y0 + 160), 'ATLÉTICO 1-2 BARÇA', fB(160), WHITE, 'lm'); ctext(d, (x0, y0 + 310), 'FERMÍN LÓPEZ ×2', fB(100), YEL, 'lm')
    elif i == 4:   # real table (ESPN, 14 games)
        rows = [(83, 'Barcelona', 14, '+40', 39), (1068, 'Atlético Madrid', 14, '+17', 34), (86, 'Real Madrid', 14, '+21', 33), (244, 'Real Betis', 14, '+4', 27), (243, 'Sevilla', 14, '0', 22)]
        ty = y0 - 40; d.rounded_rectangle([60, ty, W - 60, ty + 70], 14, fill=(6, 9, 24)); ctext(d, (100, ty + 35), 'LALIGA TABLE', fO(36), YEL, 'lm')
        for txt, x in (('P', 940), ('GD', 1090), ('PTS', 1280)): ctext(d, (x, ty + 35), txt, fO(32), GREY)
        for j, (k, n, p, gd, pts) in enumerate(rows):
            if u * 6 < j * 0.6: break
            y = ty + 80 + j * 120; hi = j < 2; d.rounded_rectangle([60, y, W - 60, y + 110], 14, fill=(BAR if j == 0 else ATM) if hi else (20, 26, 52))
            ctext(d, (110, y + 55), str(j + 1), fB(70), WHITE); l = logo(k, 84); im.paste(l, (160, y + 13), l)
            ctext(d, (270, y + 55), n.upper(), fB(70), WHITE, 'lm'); ctext(d, (940, y + 55), str(p), fB(64), WHITE); ctext(d, (1090, y + 55), gd, fB(64), WHITE); ctext(d, (1280, y + 55), str(pts), fB(80), YEL)
    else:
        ctext(d, (x0, y0 + 40), 'WHO TAKES IT?', fB(200), YEL, 'lm'); ctext(d, (x0, y0 + 210), 'DROP YOUR SCORE BELOW', fB(90), WHITE, 'lm')
def frame(tt):
    i = max(k for k in range(6) if D[k][0] <= tt) if tt >= D[0][0] else 0; dur = (D[i + 1][0] if i < 5 else TOTAL) - D[i][0]; u = min(1, max(0, (tt - D[i][0]) / dur))
    im = BG.copy(); d = ImageDraw.Draw(im)
    p = panel(SC[i], u); sl = int((1 - ease((tt - D[i][0]) / 0.35)) * W) if i > 0 else 0
    im.paste(p, (sl, PY)); d.rectangle([0, PY + PHH - 6, W, PY + PHH], fill=YEL)
    if i == 4: im.paste(Image.blend(im.crop((0, PY, W, PY + PHH)), Image.new('RGB', (W, PHH), NAVY), 0.15), (0, PY))
    header(im, d); info(im, d, i, u); footer(d)
    return im
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        s = Image.new('RGB', (360 * 6, 640)); [s.paste(frame(D[k][0] + D[k][1] * 0.7).resize((360, 640)), (k * 360, 0)) for k in range(6)]; s.save('logs/v2.jpg'); sys.exit()
    if sys.argv[1] == 'part':
        k, n = int(sys.argv[2]), int(sys.argv[3]); N = int(TOTAL * FPS); a, b = N * k // n, N * (k + 1) // n
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', f'logs/q{k}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); sys.exit()
    open('logs/q.txt', 'w').write(''.join(f"file 'q{k}.mp4'\n" for k in range(4)))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'logs/q.txt', '-c', 'copy', 'logs/v2.mp4'], check=True)
    ins = ['-i', 'logs/v2.mp4', '-i', '/home/user/Filmler/_music/Heroic Age.mp3'] + sum([['-i', f'vo/{i}t.wav'] for i in range(6)], [])
    fc = f'[1:a]atrim=0:{TOTAL},volume=0.13,afade=t=out:st={TOTAL - 1}:d=1[m];' + ''.join(f'[{i + 2}:a]adelay={int(D[i][0] * 1000)}:all=1[v{i}];' for i in range(6))
    fc += '[m]' + ''.join(f'[v{i}]' for i in range(6)) + 'amix=inputs=7:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(TOTAL), '-movflags', '+faststart', 'out/Barca vs Atletico Tonight v2.mp4'], check=True)
    print(round(TOTAL, 1))
