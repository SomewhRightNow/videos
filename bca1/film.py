# BIG GAMES news short: Barcelona vs Atlético tonight (02.12.2026, 21:30 CET, Spotify Camp Nou). Facts: ESPN table (BAR 39, ATM 34, 14 games);
# last Atlético league win at Camp Nou 5 Feb 2006 3-1, Torres 2 (Goal ES x2, beIN). Visuals: own graphics + own drawings. Music Heroic Age (Kevin MacLeod).
import os, sys, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL = (255, 214, 10); WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (12, 13, 18); BAR = (165, 0, 68); BLU = (0, 77, 152); ATM = (203, 53, 36)
D = []; t = 0.2
for i in range(6):
    a, sr = sf.read(f'vo/{i}.wav'); nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 300): nz[-1] + 900]; sf.write(f'vo/{i}t.wav', a, sr)
    D.append((t, len(a) / sr)); t += len(a) / sr + 0.15
TOTAL = t + 0.6
BG = Image.open('/home/user/Filmler/msy_long/up/s22.png').convert('RGB')
def bg(tt):  # slow push on our own stadium-night drawing, darkened
    z = 1.0 + 0.06 * tt / TOTAL; ch = BG.height / z; cw = ch * W / H; cx = (BG.width - cw) / 2; cy = (BG.height - ch) / 2
    im = BG.crop((int(cx), int(cy), int(cx + cw), int(cy + ch))).resize((W, H), Image.BICUBIC)
    return Image.blend(im, Image.new('RGB', (W, H), (8, 10, 24)), 0.55)
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def ctext(d, y, s, f, col, stroke=10):
    while d.textlength(s, font=f) > W - 100: f = fB(f.size - 6)
    d.text((W / 2, y), s, font=f, fill=col, anchor='mm', stroke_width=stroke, stroke_fill=(0, 0, 0))
def chrome(d):
    lab = 'BIG GAMES · TONIGHT'; fb = fO(40); bw = d.textlength(lab, font=fb) + 50
    d.rounded_rectangle([(W - bw) / 2, 140, (W + bw) / 2, 212], 18, fill=RED); d.text((W / 2, 176), lab, font=fb, fill=WHITE, anchor='mm')
    sg = '@somewhrightnow'; fs = fO(28); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 76; ty0 = 250
    d.rounded_rectangle([tx0, ty0 - 18, tx1, ty0 + 48], 20, fill=PLATE); d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 48, ty0 + 34], 7, fill=RED)
    d.polygon([(tx0 + 28, ty0 + 15), (tx0 + 28, ty0 + 29), (tx0 + 39, ty0 + 22)], fill=WHITE); d.text((tx0 + 58, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    w, h = 760, 130; sx = (W - w) / 2; sy = 2400
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 65, fill=RED, outline=WHITE, width=4)
    d.text((W / 2, sy + 44), 'SUBSCRIBE', font=fB(64), fill=WHITE, anchor='mm'); d.text((W / 2, sy + 100), 'NEVER MISS A BIG GAME', font=fB(40), fill=YEL, anchor='mm')
def scene(d, i, u):
    a = ease(u * 3)
    if i == 0:
        ctext(d, 900, 'ATLÉTICO HAVE NOT WON', fB(120), WHITE); ctext(d, 1180, f'{int(20 * a)}', fB(520), YEL, 14); ctext(d, 1480, 'YEARS AT CAMP NOU', fB(130), WHITE)
    elif i == 1:
        ctext(d, 900, 'LAST TIME', fB(120), (200, 200, 210)); ctext(d, 1110, '5 FEB 2006', fB(210), YEL); ctext(d, 1330, 'BARÇA 1-3 ATLÉTICO', fB(130), WHITE); ctext(d, 1480, 'TORRES ×2', fB(110), (255, 140, 120))
    elif i == 2:
        ctext(d, 1000, '1st', fB(300), YEL); ctext(d, 1220, 'vs', fB(120), WHITE); ctext(d, 1420, '2nd', fB(300), YEL)
    elif i in (3, 4):
        y0 = 880
        for j, (club, pts, col) in enumerate((('BARCELONA', 39, BAR), ('ATLÉTICO', 34, ATM))):
            y = y0 + j * 260; x = W / 2 - 560 + int((1 - a) * 300) * (1 if j else -1)
            d.rounded_rectangle([x, y, x + 1120, y + 210], 30, fill=col)
            d.text((x + 60, y + 105), f'{j + 1}  {club}', font=fB(110), fill=WHITE, anchor='lm'); d.text((x + 1060, y + 105), f'{pts}', font=fB(130), fill=YEL, anchor='rm')
        if i == 4:
            ctext(d, 1520, 'WIN  →  +8', fB(130), (120, 220, 255)); ctext(d, 1680, 'LOSE  →  +2', fB(130), (255, 140, 120))
    else:
        ctext(d, 980, 'WHO WINS', fB(220), WHITE); ctext(d, 1200, 'TONIGHT?', fB(220), YEL); ctext(d, 1440, '21:30 CET · SPOTIFY CAMP NOU', fB(80), (220, 222, 230), 6)
def frame(tt):
    im = bg(tt); d = ImageDraw.Draw(im); i = max(k for k in range(6) if D[k][0] <= tt + 0.01) if tt >= D[0][0] else 0
    u = (tt - D[i][0]) / D[i][1]; scene(d, i, u); chrome(d)
    if 0 < tt - D[i][0] < 0.12 and i > 0: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.5 * (1 - (tt - D[i][0]) / 0.12))
    return im
if __name__ == '__main__':
    if sys.argv[1] == 'part':
        k, n = int(sys.argv[2]), int(sys.argv[3]); N = int(TOTAL * FPS); a, b = N * k // n, N * (k + 1) // n
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', f'logs/p{k}.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait()
    else:
        open('logs/p.txt', 'w').write(''.join(f"file 'p{k}.mp4'\n" for k in range(4)))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'logs/p.txt', '-c', 'copy', 'logs/v.mp4'], check=True)
        ins = ['-i', 'logs/v.mp4', '-i', '/home/user/Filmler/_music/Heroic Age.mp3'] + sum([['-i', f'vo/{i}t.wav'] for i in range(6)], [])
        fc = f'[1:a]atrim=0:{TOTAL},volume=0.18,afade=t=out:st={TOTAL - 1}:d=1[m];' + ''.join(f'[{i + 2}:a]adelay={int(D[i][0] * 1000)}:all=1[v{i}];' for i in range(6))
        fc += '[m]' + ''.join(f'[v{i}]' for i in range(6)) + 'amix=inputs=7:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]'
        subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(TOTAL), '-movflags', '+faststart', 'out/Barca vs Atletico Tonight.mp4'], check=True)
        print(round(TOTAL, 1))
