# Neuer expects to retire at end of 2026/27 — news Short with REAL footage from Neuer's own TikTok (@manuelneuer, low risk).
# Facts: 433 (29.11) + Sky.de / Blick / Sport1 (July 2026 'sieht stark danach aus, dass ich aufhöre'); ended Germany career after 2026 WC (Volksstimme/Blick); WC 2014 winner.
# VO Chatterbox; bed Kevin MacLeod 'Take a Chance' (CC BY 4.0) + clip ambience low.
import os, subprocess, numpy as np, soundfile as sf, cv2
from PIL import ImageFilter
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); YEL = (253, 215, 0); RED = (215, 25, 35); PLATE = (12, 13, 18); GREY = (175, 178, 190)
CAPL = ["Man United have scored only 14 Premier League goals all season. Yamal has already matched that.", "90 seconds. That's all Lamine Yamal needed against Deportivo.", "Dani Olmo let the ball run through his legs, and Yamal finished it.",
        "It's his 63rd goal for Barcelona, a place in the club's all-time top 50.",
        "How many will he score this season? Tell us below."]
DUR = [sf.info(f'audio/s{i}.wav').duration for i in range(5)]
GAP = 0.2; T = [0.3]
for d in DUR[:-1]: T.append(T[-1] + d + GAP)
TOTAL = T[-1] + DUR[-1] + 0.9
COR = Image.open('photos/cor.jpg').convert('RGB'); DRI = Image.open('photos/dri.jpg').convert('RGB')
P = {'winna': Image.open('photos/winna_ed.jpg').convert('RGB'), 'cor': COR, 'run': DRI.crop((0, 0, 819, 682)), 'kiss': DRI.crop((819, 1366, 1638, 2048)), 'five': DRI.crop((0, 1366, 819, 2048))}
SEG = [('winna', 0.5), ('cor', 0.45), ('run', 0.5), ('kiss', 0.5), ('five', 0.5)]
CHIP = ['THIS SEASON', "DEPORTIVO 0-1 BARCELONA · 2'", "ASSIST: OLMO'S DUMMY", '63 GOALS FOR BARÇA', '']
_bg = {}
def clip_frame(name, u):
    im = P[name]
    if name not in _bg:
        s = max(W / im.width, H / im.height); b = im.resize((int(im.width * s), int(im.height * s))).filter(ImageFilter.GaussianBlur(40))
        x = (b.width - W) // 2; y = (b.height - H) // 2; _bg[name] = Image.blend(b.crop((x, y, x + W, y + H)), Image.new('RGB', (W, H), (0, 0, 0)), 0.45)
    bg = _bg[name].copy(); sc = min(1360 / im.width, 1560 / im.height) * (1.0 + 0.04 * u); p = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    if p.width > 1360 or p.height > 1560:
        cx, cy = (p.width - min(p.width, 1360)) // 2, (p.height - min(p.height, 1560)) // 2; p = p.crop((cx, cy, cx + min(p.width, 1360), cy + min(p.height, 1560)))
    m = Image.new('L', p.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, p.width, p.height], 36, fill=255)
    x0 = (W - p.width) // 2; y0 = 640 + (1560 - p.height) // 2; bg.paste(p, (x0, y0), m); ImageDraw.Draw(bg).rounded_rectangle([x0, y0, x0 + p.width, y0 + p.height], 36, outline=WHITE, width=5); return bg
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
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
    lt = t - (T[i] - 0.15 if i else 0); name, _ = SEG[i]; t1 = (T[i + 1] - 0.15) if i < 4 else TOTAL
    im = clip_frame(name, lt / max(0.1, t1 - (T[i] - 0.15 if i else 0))).convert('RGBA'); ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
    px0, py0, px1, py1 = 24, 130, 1416, 520
    d.rounded_rectangle([px0 + 6, py0 + 10, px1 + 6, py1 + 10], 34, fill=(0, 0, 0, 110)); d.rounded_rectangle([px0, py0, px1, py1], 34, fill=PLATE + (255,)); d.rectangle([px0 + 40, py1 - 6, px1 - 40, py1], fill=YEL)
    fc = fO(34); cw = d.textlength('MILESTONE', font=fc) + 44
    d.rounded_rectangle([px0 + 40, py0 + 30, px0 + 40 + cw, py0 + 84], 12, fill=RED); d.text((px0 + 62, py0 + 36), 'MILESTONE', font=fc, fill=WHITE)
    d.text((px0 + 60 + cw, py0 + 38), 'LALIGA  ·  FC BARCELONA', font=fO(32), fill=GREY)
    d.text((px0 + 40, py0 + 232), "YAMAL HAS ALREADY", font=fB(160), fill=WHITE, anchor='ls'); d.text((px0 + 40, py0 + 370), 'MATCHED MAN UNITED', font=fB(128), fill=YEL, anchor='ls')
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = px1 - 40; tx0 = tx1 - sw - 70; ty0 = py1 - 4
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE); d.rectangle([tx0, ty0 - 6, tx1, ty0], fill=YEL)
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    if CHIP[i] and lt > 0.25:
        v = ease((lt - 0.25) / 0.3); fcp = fO(40); cwp = d.textlength(CHIP[i], font=fcp) + 60
        d.rounded_rectangle([px0 + 40, py1 + 20, px0 + 40 + cwp, py1 + 90], 35, fill=YEL + (int(240 * v),)); d.text((px0 + 40 + cwp / 2, py1 + 55), CHIP[i], font=fcp, fill=(8, 8, 12, int(255 * v)), anchor='mm')
    w2, h2 = 900, 150; sx = (W - w2) / 2; sy = 2380
    d.rounded_rectangle([sx, sy, sx + w2, sy + h2], 75, fill=RED, outline=WHITE, width=4)
    f1 = fB(72); f3 = fB(44); t1_, t2_ = 'SUBSCRIBE', 'DAILY FOOTBALL NEWS'; t1w = d.textlength(t1_, font=f1); bx = sx + (w2 - t1w - 76) / 2; by = sy + 20
    d.ellipse([bx, by + 6, bx + 46, by + 52], fill=WHITE); d.rectangle([bx + 3, by + 30, bx + 43, by + 52], fill=WHITE); d.rectangle([bx - 5, by + 48, bx + 51, by + 56], fill=WHITE); d.ellipse([bx + 16, by + 54, bx + 30, by + 66], fill=WHITE)
    d.text((bx + 76, sy + 4), t1_, font=f1, fill=WHITE); d.text((sx + (w2 - d.textlength(t2_, font=f3)) / 2, sy + 86), t2_, font=f3, fill=YEL)
    for a, b, c in CAPS:
        if a <= t < b: d.text((W / 2, 2240), c.upper(), font=fB(96), fill=WHITE, anchor='mm', stroke_width=9, stroke_fill=(0, 0, 0)); break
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
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'logs/vo_raw.wav', '-i', '/home/user/Filmler/_music/Take a Chance.mp3', '-filter_complex',
                    f'[0:a]loudnorm=I=-15:TP=-2,aresample=48000,aformat=channel_layouts=stereo[v];[1:a]atrim=0:{TOTAL:.2f},volume=0.14,afade=t=out:st={TOTAL - 1:.2f}:d=1,aresample=48000,aformat=channel_layouts=stereo[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5',
                    '-ar', '48000', 'logs/audio.wav'], check=True)
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        ts = [T[0] + 0.8, T[1] + 0.8, T[2] + 0.8, T[3] + 0.8, T[4] + 1.0]
        s = Image.new('RGB', (360 * 5, 640)); [s.paste(frame(x).resize((360, 640)), (j * 360, 0)) for j, x in enumerate(ts)]; s.save('logs/stills.jpg'); sys.exit()
    audio()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'logs/audio.wav', '-map', '0:v', '-map', '1:a', '-shortest',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', 'Yamal 90 Seconds.mp4'], stdin=subprocess.PIPE)
    for f in range(int(TOTAL * FPS)): p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', round(TOTAL, 1))
