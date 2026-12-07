# bvc1 — '8 DECEMBER... NO PROBLEM' hype edit, Barcelona vs Man City (UCL, 8 Dec 2026 20:00 UTC, ESPN).
# Sources: 3 fan edits given by the user (all 3:4 or square content; their centre text + bottom watermark are covered by our own plates).
# Music: Hitman - Kevin MacLeod (incompetech.com, CC BY 4.0); drop (52.73 s) lands on the 'NO PROBLEM' switch.
import os, subprocess, sys, io, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'
fA = lambda s: ImageFont.truetype(F + 'Anton-Regular.ttf', s); fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); YEL = (253, 215, 0); RED = (215, 25, 35); SKY = (108, 171, 221); INK = (8, 8, 12)
DROP = 7.0; MUS0 = 52.73 - DROP
# (src, in, dur, content box in source px (x0,y0,x1,y1), focus-x 0..1)
C2 = (0, 240, 1080, 1680); C3 = (0, 0, 1080, 1440); C1 = (0, 0, 576, 576)
SHOTS = [('m2', 0.45, 0.55, C2, 0.50),   # Yamal
         ('m2', 1.20, 1.55, C2, 0.45),   # Raphinha
         ('m2', 3.15, 0.90, C2, 0.50),   # Pedri
         ('m1', 6.60, 0.90, C1, 0.50),   # Yamal hands on head
         ('m3', 15.0, 0.90, C3, 0.50),   # Barça attack
         ('m2', 5.00, 0.60, C2, 0.50),   # Barça player
         ('m2', 8.00, 1.60, C2, 0.50),   # Barça tunnel
         ('m2', 10.55, 0.78, C2, 0.50),  # City trophy lift   <- DROP
         ('m2', 12.05, 0.78, C2, 0.50),  # Haaland
         ('m2', 13.60, 0.78, C2, 0.50),  # Guardiola fist
         ('m1', 3.00, 0.78, C1, 0.55),   # Foden knee slide
         ('m2', 15.55, 0.78, C2, 0.50),  # Foden medal
         ('m2', 17.05, 0.78, C2, 0.50),  # Cherki
         ('m1', 0.55, 0.78, C1, 0.50),   # Haaland roar
         ('m2', 19.00, 1.50, C2, 0.50)]  # City tunnel walk + end card
T = []; t = 0
for s in SHOTS: T.append((t, t + s[2]) + s); t += s[2]
TOTAL = t + 0.9  # hold last frame under end card
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3

def extract():
    for i, (src, a, d, box, fx) in enumerate(SHOTS):
        od = f'f/{i:02d}'; os.makedirs(od, exist_ok=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', f'src/{src}.mp4', '-map', '0:v:0', '-t', f'{d + 1.0:.3f}', '-vf', f'fps={FPS}', '-q:v', '2', f'{od}/f_%03d.jpg'], check=True)
    for k, id_ in (('barca', 83), ('city', 382)):
        if not os.path.exists(f'logs/{k}.png'):
            Image.open(io.BytesIO(urllib.request.urlopen(f'https://a.espncdn.com/i/teamlogos/soccer/500/{id_}.png').read())).convert('RGBA').save(f'logs/{k}.png')

GRADE = None
def get(i, lt, box, fx):
    fs = sorted(os.listdir(f'f/{i:02d}')); k = min(len(fs) - 1, int(lt * FPS))
    im = Image.open(f'f/{i:02d}/{fs[k]}').convert('RGB').crop(box)
    w, h = im.size; cw = h * 9 / 16
    if cw > w: ch = w * 16 / 9; y0 = (h - ch) / 2; im = im.crop((0, y0, w, y0 + ch))
    else: x0 = max(0, min(w - cw, fx * w - cw / 2)); im = im.crop((x0, 0, x0 + cw, h))
    im = im.resize((W, H), Image.LANCZOS)
    if box == C1: im = im.filter(ImageFilter.UnsharpMask(3, 90, 2))
    return im

def vignette():
    y, x = np.ogrid[:H, :W]; r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    return np.clip(1 - 0.42 * np.clip(r - 0.55, 0, None) ** 1.6, 0, 1)[..., None]
VIG = vignette()
CREST = {}
def crest(k, s):
    if (k, s) not in CREST:
        im = Image.open(f'logs/{k}.png'); im.thumbnail((s, s), Image.LANCZOS); CREST[(k, s)] = im
    return CREST[(k, s)]

def plate(d, text, u, accent):
    # centre plate: covers the source edits' own centre caption (y ~0.50)
    f = fA(150); tw = d.textlength(text, font=f); pw = max(860, tw + 140); ph = 230
    x0 = (W - pw) / 2; y0 = H * 0.5 - ph / 2
    a = int(255 * u)
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 40, fill=(6, 6, 10, 255))
    d.rectangle([x0 + 70, y0 + ph - 12, x0 + 70 + (pw - 140) * u, y0 + ph - 4], fill=accent + (a,))
    d.text(((W - tw) / 2, y0 + 18), text, font=f, fill=(255, 255, 255, a))

def frame(t):
    seg = [s for s in T if s[0] <= t][-1] if t < T[-1][1] else T[-1]
    i = T.index(seg); t0, t1, src, a, d, box, fx = seg; lt = min(t - t0, d - 0.04)
    im = get(i, lt, box, fx)
    # grade: contrast + slight teal shadows / warm skin, part 2 brighter
    im = ImageEnhance.Contrast(im).enhance(1.12); im = ImageEnhance.Color(im).enhance(1.08 if t >= DROP else 0.88)
    arr = np.asarray(im).astype(np.float32) * VIG
    if t < DROP: arr *= 0.92
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    # drop: punch-in shake for 0.35 s
    if DROP <= t < DROP + 0.35:
        z = 1.06 - 0.06 * ease((t - DROP) / 0.35); sx = int(14 * np.sin(t * 90)); sy = int(10 * np.cos(t * 77))
        cw, ch = W / z, H / z; im = im.crop(((W - cw) / 2 + sx, (H - ch) / 2 + sy, (W + cw) / 2 + sx, (H + ch) / 2 + sy)).resize((W, H), Image.BILINEAR)
    im = im.convert('RGBA'); ov = Image.new('RGBA', (W, H)); dr = ImageDraw.Draw(ov)
    end = t >= T[-1][0] + 0.4
    if not end:
        if t < DROP: plate(dr, '8 DECEMBER', 1.0, (205, 18, 45))
        else: plate(dr, 'NO PROBLEM.', 0.35 + 0.65 * ease((t - DROP) / 0.2), SKY)
    else:
        # end card: crests + VS + kickoff (covers centre caption too)
        u = ease((t - T[-1][0] - 0.4) / 0.4)
        pw, ph = 1240, 560; x0 = (W - pw) / 2; y0 = H * 0.5 - ph / 2
        dr.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], 46, fill=(6, 6, 10, 255))
        dr.rectangle([x0 + 80, y0 + ph - 14, x0 + pw - 80, y0 + ph - 6], fill=YEL + (int(255 * u),))
        f = fA(120); s = 'BARÇA  vs  CITY'; tw = dr.textlength(s, font=f); dr.text(((W - tw) / 2, y0 + 220), s, font=f, fill=(255, 255, 255, int(255 * u)))
        f2 = fO(46); s2 = 'CHAMPIONS LEAGUE · 8 DEC · 21:00 CET'; tw2 = dr.textlength(s2, font=f2); dr.text(((W - tw2) / 2, y0 + 400), s2, font=f2, fill=YEL + (int(255 * u),))
        f3 = fO(40); s3 = 'WHO WINS?'; tw3 = dr.textlength(s3, font=f3); dr.text(((W - tw3) / 2, y0 + 470), s3, font=f3, fill=(200, 202, 210, int(255 * u)))
        sl = int((1 - u) * 160)
        for k, cx in (('barca', W / 2 - 330 - sl), ('city', W / 2 + 330 + sl)):
            c = crest(k, 190); ov.alpha_composite(c, (int(cx - c.width / 2), int(y0 + 30)))
        dr.text((W / 2 - dr.textlength('VS', font=fA(90)) / 2, y0 + 50), 'VS', font=fA(90), fill=YEL + (int(255 * u),))
    # subscribe pill (covers the source edits' bottom watermark, y ~0.90)
    w, h = 860, 170; sx = (W - w) / 2; sy = int(H * 0.9) - h // 2
    dr.rounded_rectangle([sx, sy, sx + w, sy + h], 85, fill=RED + (255,), outline=WHITE + (255,), width=4)
    f1 = fB(78); f2 = fB(46); s1 = 'SUBSCRIBE'; s2 = 'NEVER MISS A BIG GAME'; t1w = dr.textlength(s1, font=f1); bx = sx + (w - t1w - 80) / 2; by = sy + 24
    dr.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); dr.rectangle([bx + 3, by + 32, bx + 45, by + 54], fill=WHITE); dr.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); dr.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    dr.text((bx + 80, sy + 8), s1, font=f1, fill=WHITE); dr.text((sx + (w - dr.textlength(s2, font=f2)) / 2, sy + 102), s2, font=f2, fill=YEL)
    # channel signature tab (top right)
    sg = '@somewhrightnow'; fs = fO(28); sw = dr.textlength(sg, font=fs); tx1 = W - 40; tx0 = tx1 - sw - 76; ty0 = 150
    dr.rounded_rectangle([tx0, ty0, tx1, ty0 + 62], 20, fill=(12, 13, 18, 230)); dr.rectangle([tx0 + 14, ty0, tx1 - 14, ty0 + 5], fill=YEL + (255,))
    dr.rounded_rectangle([tx0 + 16, ty0 + 18, tx0 + 48, ty0 + 42], 7, fill=RED + (255,)); dr.polygon([(tx0 + 28, ty0 + 23), (tx0 + 28, ty0 + 37), (tx0 + 39, ty0 + 30)], fill=WHITE + (255,))
    dr.text((tx0 + 58, ty0 + 14), sg, font=fs, fill=(225, 226, 232, 255))
    im = Image.alpha_composite(im, ov).convert('RGB')
    # cut flash + opening fade-in from (not) black: first frame already shows Yamal (IG cover)
    lcut = t - seg[0]
    if 0 < seg[0] and lcut < 0.06: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.55 if abs(seg[0] - DROP) < 0.01 else 0.25)
    # grain
    g = np.random.default_rng(int(t * 1000)).normal(0, 5, (H // 4, W // 4)).astype(np.float32)
    g = np.asarray(Image.fromarray(g).resize((W, H)))[..., None]
    return Image.fromarray(np.clip(np.asarray(im).astype(np.float32) + g, 0, 255).astype(np.uint8))

def audio():
    fc = (f'[0:a]atrim={MUS0:.3f}:{MUS0 + TOTAL:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.25,afade=t=out:st={TOTAL - 0.9:.3f}:d=0.9,'
          'loudnorm=I=-14:TP=-1.5[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'src/hitman.mp3', '-filter_complex', fc, '-map', '[a]', '-ar', '48000', 'logs/audio.wav'], check=True)

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd in ('extract', 'all'): extract()
    if cmd == 'stills':
        ts = [0.0, 3.0, 4.0, 7.0, 10.0, T[-1][0] + 0.2, T[-1][0] + 0.5, TOTAL - 0.05]
        ims = [frame(x).resize((270, 480)) for x in ts]; s = Image.new('RGB', (270 * len(ims), 480)); [s.paste(m, (k * 270, 0)) for k, m in enumerate(ims)]; s.save('logs/stills.jpg'); sys.exit()
    if cmd == 'all':
        audio()
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'logs/audio.wav', '-map', '0:v', '-map', '1:a',
                              '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                              '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', 'out/Barca vs City - 8 December.mp4'], stdin=subprocess.PIPE)
        for k in range(int(TOTAL * FPS)): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); print('TOTAL', TOTAL)
