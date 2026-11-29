# Thuram 'Lucia' GTA celebration — news Short. Facts: Inter 4-0 Genoa 28.11.2026 (ESPN + Fotomaç), Thuram 40' 54';
# 'L' celebration + Instagram story 'Lucia' tagging Rockstar Games (433 + the story screenshot itself). Lucia = GTA VI protagonist.
# Visual: Inter official photo (inter.it, club press) in a framed card + our own cards (no Getty, no Rockstar art). VO Chatterbox; bed: Kevin MacLeod 'Cyborg Ninja' (CC BY 4.0).
import os, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); YEL = (253, 215, 0); RED = (215, 25, 35); PLATE = (12, 13, 18); GREY = (175, 178, 190); INK = (8, 8, 12); BLUE = (0, 85, 200); PINK = (236, 72, 153)
LINES = ["Marcus Thuram scored twice as Inter beat Genoa four-nil.", "After his goal, he celebrated with an L.",
         "Then he posted Lucia on Instagram, and tagged Rockstar Games.", "Lucia is the main character in GTA Six.", "Which footballer would you put in GTA? Tell us below."]
CAPL = ["Marcus Thuram scored twice as Inter beat Genoa 4-0.", "After his goal, he celebrated with an 'L'.",
        "Then he posted 'Lucia' on Instagram, and tagged Rockstar Games.", "Lucia is the main character in GTA VI.", "Which footballer would you put in GTA? Tell us below."]
DUR = [sf.info(f'audio/s{i}.wav').duration for i in range(5)]
GAP = 0.2; T = [0.3]
for d in DUR[:-1]: T.append(T[-1] + d + GAP)
TOTAL = T[-1] + DUR[-1] + 0.9
SEG = ['photo', 'L', 'story', 'lucia', 'photo2']
PH = Image.open('photos/thuram.jpg').convert('RGB')
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
BG = Image.new('RGB', (W, H), (8, 10, 18)); _d = ImageDraw.Draw(BG)
for j in range(-6, 22):  # inter stripes, dark
    x = j * 160; _d.polygon([(x, 0), (x + 80, 0), (x + 80 - 600, H), (x - 600, H)], fill=(10, 22, 60) if j % 2 else (10, 12, 20))
def photo_card(im, u, focus):
    cw, ch = 1360, 1530; s = max(cw / PH.width, ch / PH.height) * (1.0 + 0.06 * u)
    pw, ph = int(PH.width * s), int(PH.height * s); x = int(min(max(focus * pw - cw / 2, 0), pw - cw)); y = int((ph - ch) / 2)
    p = PH.resize((pw, ph), Image.LANCZOS).crop((x, y, x + cw, y + ch))
    m = Image.new('L', (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw, ch], 40, fill=255)
    im.paste(p, (40, 640), m); ImageDraw.Draw(im).rounded_rectangle([40, 640, 40 + cw, 640 + ch], 40, outline=WHITE, width=5)
def scene(i, u, lt):
    im = BG.copy(); d = ImageDraw.Draw(im, 'RGBA'); k = SEG[i]
    if k == 'photo':
        photo_card(im, u, 0.62)
        a = ease(lt / 0.3); d.rounded_rectangle([140, 1960, W - 140, 2120], 34, fill=PLATE + (int(245 * a),)); d.rectangle([140, 1960, 160, 2120], fill=BLUE + (int(255 * a),))
        d.text((200, 2040), 'INTER', font=fB(92), fill=WHITE + (int(255 * a),), anchor='lm'); d.text((W - 200, 2040), 'GENOA', font=fB(92), fill=WHITE + (int(255 * a),), anchor='rm')
        d.text((W / 2, 2044), '4 - 0', font=fB(140), fill=YEL + (int(255 * a),), anchor='mm')
    elif k == 'photo2':
        photo_card(im, u, 0.86)
    elif k == 'L':
        s = 1 + 0.25 * (1 - ease(lt / 0.35)); f = fB(int(1100 * s))
        d.text((W / 2, 1350), 'L', font=f, fill=YEL, anchor='mm', stroke_width=14, stroke_fill=INK)
        d.text((W / 2, 1980), 'THE CELEBRATION', font=fB(130), fill=WHITE, anchor='mm')
        d.text((W / 2, 2110), "40' & 54' · TWO GOALS", font=fO(52), fill=GREY, anchor='mm')
    elif k == 'story':  # our own 'story' mock: plain shapes, no screenshots
        x0, y0, x1, y1 = 260, 680, W - 260, 2160; dy = int(80 * (1 - ease(lt / 0.35)))
        d.rounded_rectangle([x0, y0 + dy, x1, y1 + dy], 50, fill=(22, 24, 34), outline=(70, 72, 90), width=4)
        d.rectangle([x0 + 40, y0 + 40 + dy, x1 - 40, y0 + 48 + dy], fill=(90, 92, 110)); d.rectangle([x0 + 40, y0 + 40 + dy, x0 + 300, y0 + 48 + dy], fill=WHITE)
        d.ellipse([x0 + 40, y0 + 80 + dy, x0 + 140, y0 + 180 + dy], fill=BLUE); d.text((x0 + 90, y0 + 130 + dy), 'MT', font=fB(52), fill=WHITE, anchor='mm')
        d.text((x0 + 165, y0 + 130 + dy), 'thuram', font=fO(54), fill=WHITE, anchor='lm')
        d.ellipse([x0 + 365, y0 + 110 + dy, x0 + 405, y0 + 150 + dy], fill=(56, 151, 240)); d.text((x0 + 385, y0 + 130 + dy), '✓', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26), fill=WHITE, anchor='mm')
        if lt > 0.3:
            d.text((W / 2, 1300 + dy), 'Lucia', font=fO(230), fill=WHITE, anchor='mm')
            hx, hy, r = W / 2, 1560 + dy, 70  # heart
            d.ellipse([hx - 2 * r + 10, hy - r, hx + 10, hy + r - 20], fill=RED); d.ellipse([hx - 10, hy - r, hx + 2 * r - 10, hy + r - 20], fill=RED)
            d.polygon([(hx - 2 * r + 14, hy + 10), (hx + 2 * r - 14, hy + 10), (hx, hy + 2 * r)], fill=RED)
        if lt > 1.6:
            tg = '@rockstargames'; ft = fO(64); tw = d.textlength(tg, font=ft); v = ease((lt - 1.6) / 0.25)
            d.rounded_rectangle([W / 2 - tw / 2 - 30, 1880 + dy, W / 2 + tw / 2 + 30, 1990 + dy], 22, fill=(255, 255, 255, int(235 * v))); d.text((W / 2, 1935 + dy), tg, font=ft, fill=INK + (int(255 * v),), anchor='mm')
    elif k == 'lucia':
        d.text((W / 2, 1180), 'LUCIA', font=fB(420), fill=PINK, anchor='mm', stroke_width=10, stroke_fill=INK)
        v = ease(lt / 0.3); d.rounded_rectangle([W / 2 - 520, 1470, W / 2 + 520, 1620], 30, fill=YEL + (int(255 * v),)); d.text((W / 2, 1545), 'GTA VI · MAIN CHARACTER', font=fB(96), fill=INK + (int(255 * v),), anchor='mm')
        d.text((W / 2, 1760), 'THURAM IS A FAN', font=fB(120), fill=WHITE, anchor='mm')
    return im
def chunks():
    out = []
    for i, ts in enumerate(T):
        words = CAPL[i].split(); cs, cur = [], []
        for w in words:
            cur.append(w)
            if len(cur) >= 3 or w[-1] in '.,?!': cs.append(' '.join(cur)); cur = []
        if cur: cs.append(' '.join(cur))
        tot = sum(len(c) for c in cs); t = ts
        for c in cs: dd = DUR[i] * len(c) / tot; out.append((t, t + dd, c)); t += dd
    return out
CAPS = chunks()
def frame(t):
    i = max(j for j in range(5) if T[j] - 0.15 <= t) if t >= T[0] - 0.15 else 0
    t0 = T[i] - 0.15; t1 = T[i + 1] - 0.15 if i < 4 else TOTAL; lt = t - t0
    im = scene(i, lt / (t1 - t0), lt).convert('RGBA'); ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
    px0, py0, px1, py1 = 24, 130, 1416, 520
    d.rounded_rectangle([px0 + 6, py0 + 10, px1 + 6, py1 + 10], 34, fill=(0, 0, 0, 110)); d.rounded_rectangle([px0, py0, px1, py1], 34, fill=PLATE + (255,)); d.rectangle([px0 + 40, py1 - 6, px1 - 40, py1], fill=YEL)
    fc = fO(34); cw = d.textlength('VIRAL', font=fc) + 44
    d.rounded_rectangle([px0 + 40, py0 + 30, px0 + 40 + cw, py0 + 84], 12, fill=RED); d.text((px0 + 62, py0 + 36), 'VIRAL', font=fc, fill=WHITE)
    d.text((px0 + 60 + cw, py0 + 38), 'SERIE A  ·  INTER', font=fO(32), fill=GREY)
    d.text((px0 + 40, py0 + 232), 'THURAM, WE NEED', font=fB(160), fill=WHITE, anchor='ls'); d.text((px0 + 40, py0 + 370), 'TO TALK ABOUT LUCIA', font=fB(128), fill=YEL, anchor='ls')
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = px1 - 40; tx0 = tx1 - sw - 70; ty0 = py1 - 4
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE); d.rectangle([tx0, ty0 - 6, tx1, ty0], fill=YEL)
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    w2, h2 = 900, 150; sx = (W - w2) / 2; sy = 2380
    d.rounded_rectangle([sx, sy, sx + w2, sy + h2], 75, fill=RED, outline=WHITE, width=4)
    f1 = fB(72); f3 = fB(44); t1_, t2_ = 'SUBSCRIBE', 'DAILY FOOTBALL STORIES'; t1w = d.textlength(t1_, font=f1); bx = sx + (w2 - t1w - 76) / 2; by = sy + 20
    d.ellipse([bx, by + 6, bx + 46, by + 52], fill=WHITE); d.rectangle([bx + 3, by + 30, bx + 43, by + 52], fill=WHITE); d.rectangle([bx - 5, by + 48, bx + 51, by + 56], fill=WHITE); d.ellipse([bx + 16, by + 54, bx + 30, by + 66], fill=WHITE)
    d.text((bx + 76, sy + 4), t1_, font=f1, fill=WHITE); d.text((sx + (w2 - d.textlength(t2_, font=f3)) / 2, sy + 86), t2_, font=f3, fill=YEL)
    for a, b, c in CAPS:
        if a <= t < b: d.text((W / 2, 2260), c.upper(), font=fB(96), fill=WHITE, anchor='mm', stroke_width=9, stroke_fill=(0, 0, 0)); break
    im = Image.alpha_composite(im, ov).convert('RGB')
    if i and 0 <= lt < 0.1: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.4)
    return im
def audio():
    sr = 48000; n = int(TOTAL * sr) + sr; vo = np.zeros(n, np.float32)
    for i, ts in enumerate(T):
        w, s = sf.read(f'audio/s{i}.wav', dtype='float32'); w = w if w.ndim == 1 else w.mean(1)
        if s != sr: w = np.interp(np.arange(int(len(w) * sr / s)) * s / sr, np.arange(len(w)), w).astype(np.float32)
        k = int(ts * sr); vo[k:k + len(w)] += w[:max(0, n - k)]
    sf.write('logs/vo_raw.wav', vo[:int(TOTAL * sr)], sr)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'logs/vo_raw.wav', '-ss', '2', '-i', '/home/user/Filmler/_music/Cyborg Ninja.mp3', '-filter_complex',
                    f'[0:a]loudnorm=I=-15:TP=-2,aresample=48000,aformat=channel_layouts=stereo[v];[1:a]atrim=0:{TOTAL:.2f},volume=0.13,afade=t=out:st={TOTAL - 1:.2f}:d=1,aresample=48000,aformat=channel_layouts=stereo[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5',
                    '-ar', '48000', 'logs/audio.wav'], check=True)
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        ts = [T[0] + 0.8, T[1] + 0.8, T[2] + 2.5, T[3] + 0.8, T[4] + 1.0]
        s = Image.new('RGB', (360 * 5, 640)); [s.paste(frame(x).resize((360, 640)), (j * 360, 0)) for j, x in enumerate(ts)]; s.save('logs/stills.jpg'); sys.exit()
    audio()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'logs/audio.wav', '-map', '0:v', '-map', '1:a', '-shortest',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', 'Thuram Lucia.mp4'], stdin=subprocess.PIPE)
    for f in range(int(TOTAL * FPS)): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', round(TOTAL, 1))
