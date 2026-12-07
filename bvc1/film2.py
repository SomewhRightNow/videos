# bvc1 v2 — '8 DECEMBER… NO PROBLEM' Barça vs City hype edit, reworked after user feedback ('kötü edit; ref edit'lerden ilham al, HD, daha çarpıcı müzik, farklı').
# Every frame Real-ESRGAN realesr-general-x4v3 (xinntao, BSD-3) on a 405x720 crop -> 1440x2560. Beat-cut on Kevin MacLeod 'Industrial Cinematic' (CC BY 4.0).
# Look: frosted-glass centre band (covers the source edits' own captions), zoom-blur cut transitions, bloom, drop = flash + RGB split + shake, B&W freeze end card.
import os, sys, io, subprocess, urllib.request
import numpy as np, torch, torch.nn as nn, torch.nn.functional as Fn
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
FD = '/home/user/Filmler/fonts/'
fA = lambda s: ImageFont.truetype(FD + 'Anton-Regular.ttf', s); fB = lambda s: ImageFont.truetype(FD + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(FD + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); YEL = (253, 215, 0); RED = (215, 25, 35); SKY = (120, 190, 240); BRED = (205, 18, 45)
MUSIC = '/home/user/Filmler/_music/cand/Industrial_Cinematic.mp3'; M0 = 159.16; DROP = 166.66 - M0  # 7.50
B1 = [0, 0.92, 1.75, 2.17, 2.58, 3.41, 4.23, 5.05, 5.87, DROP]  # part-1 cuts on the track's beats
C2 = (0, 240, 1080, 1680); C3 = (0, 0, 1080, 1440); C1 = (0, 0, 576, 576)
P1 = [('m2', 1.40, C2, 0.45),   # Raphinha
      ('m2', 3.10, C2, 0.50),   # Pedri
      ('m2', 0.45, C2, 0.50),   # Yamal
      ('m1', 6.80, C1, 0.50),   # Yamal, hands on head (spans 2 cuts)
      None,
      ('m2', 5.00, C2, 0.50),   # Barça
      ('m3', 15.0, C3, 0.50),   # Barça attack
      ('m3', 19.45, C3, 0.50),  # Barça attack 2
      ('m2', 8.00, C2, 0.50)]   # Barça tunnel
Q = 0.82  # beat after the drop
P2 = [('m2', 10.80, C2, 0.50, Q),   # trophy lift  <- DROP
      ('m2', 12.05, C2, 0.50, Q),   # Haaland
      ('m1', 3.00, C1, 0.55, Q),    # Foden knee slide
      ('m2', 13.95, C2, 0.50, Q / 2),  # Guardiola fist
      ('m2', 15.55, C2, 0.50, Q),   # Foden medal
      ('m2', 17.05, C2, 0.50, Q),   # Cherki
      ('m1', 0.55, C1, 0.50, Q),    # Haaland roar
      ('m1', 1.55, C1, 0.50, Q),    # City celebration
      ('m2', 19.00, C2, 0.50, 2 * Q)]  # tunnel walk -> freeze end card
SEG = []
k = 0
while k < len(P1):
    s = P1[k]; t0 = B1[k]; j = k + 1
    while j < len(P1) and P1[j] is None: j += 1
    SEG.append((t0, B1[j] if j < len(B1) else DROP) + s); k = j
t = DROP
for s in P2: SEG.append((t, t + s[4]) + s[:4]); t += s[4]
HOLD = 1.5; TOTAL = t + HOLD; ENDT = SEG[-1][0] + 0.55

# ---------- Real-ESRGAN general x4v3 (SRVGGNetCompact, 32 convs)
class SRVGG(nn.Module):
    def __init__(s, nc=32):
        super().__init__(); s.body = nn.ModuleList([nn.Conv2d(3, 64, 3, 1, 1), nn.PReLU(64)])
        for _ in range(nc): s.body += [nn.Conv2d(64, 64, 3, 1, 1), nn.PReLU(64)]
        s.body += [nn.Conv2d(64, 48, 3, 1, 1)]; s.up = nn.PixelShuffle(4)
    def forward(s, x):
        o = x
        for m in s.body: o = m(o)
        return s.up(o) + Fn.interpolate(x, scale_factor=4, mode='nearest')
torch.set_num_threads(int(os.environ.get('TH', '4')))
NET = SRVGG(); sd = torch.load('/home/user/Filmler/_engine/tools/realesr-general-x4v3.pth', map_location='cpu'); NET.load_state_dict(sd.get('params', sd)); NET.eval()
def sr(im):
    x = torch.from_numpy(np.asarray(im).astype(np.float32) / 255).permute(2, 0, 1)[None]
    with torch.no_grad(): y = NET(x).clamp(0, 1)[0].permute(1, 2, 0).numpy()
    return Image.fromarray((y * 255 + 0.5).astype(np.uint8)).resize((W, H), Image.LANCZOS)

def extract():
    os.makedirs('f2', exist_ok=True)
    for i, s in enumerate(SEG):
        t0, t1, src, a, box, fx = s[:6]; d = t1 - t0 + (HOLD if i == len(SEG) - 1 else 0) + 0.1
        w, h = box[2] - box[0], box[3] - box[1]; cw = h * 9 / 16
        if cw > w: ch = int(w * 16 / 9); crop = f'crop={w}:{ch}:{box[0]}:{box[1] + (h - ch) // 2}'
        else: x0 = int(max(0, min(w - cw, fx * w - cw / 2))); crop = f'crop={int(cw)}:{h}:{box[0] + x0}:{box[1]}'
        od = f'f2/{i:02d}'; os.makedirs(od, exist_ok=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', f'src/{src}.mp4', '-map', '0:v:0', '-t', f'{d:.3f}', '-vf', f'fps={FPS},{crop},scale=405:720:flags=lanczos', '-q:v', '1', f'{od}/f_%03d.jpg'], check=True)
    for k_, id_ in (('barca', 83), ('city', 382)):
        if not os.path.exists(f'logs/{k_}.png'):
            Image.open(io.BytesIO(urllib.request.urlopen(f'https://a.espncdn.com/i/teamlogos/soccer/500/{id_}.png').read())).convert('RGBA').save(f'logs/{k_}.png')

CACHE = {}
def src_frame(i, lt):
    fs = sorted(os.listdir(f'f2/{i:02d}')); k = min(len(fs) - 1, int(lt * FPS)); key = (i, k)
    if key not in CACHE:
        if len(CACHE) > 6: CACHE.clear()
        CACHE[key] = sr(Image.open(f'f2/{i:02d}/{fs[k]}').convert('RGB'))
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
    hi = np.clip(a - 175, 0, None) * 1.6
    bl = np.asarray(Image.fromarray(np.clip(hi, 0, 255).astype(np.uint8)).resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)).astype(np.float32)
    a = 255 - (255 - a) * (255 - bl * 0.55) / 255
    a *= VIG
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if frz:  # end: drain to black & white
        u = ease((t - ENDT) / 0.5); im = Image.blend(im, ImageEnhance.Brightness(im.convert('L').convert('RGB')).enhance(0.55), u)
    # cut transition: zoom-blur in for 4 frames, flash on the cut
    if i > 0 and lt < 0.14 and not frz:
        im = zoom_blur(im, 0.12 * (1 - lt / 0.14))
    if DROP <= t < DROP + 0.4:  # the drop: shake + RGB split
        u = 1 - (t - DROP) / 0.4
        im = zoomed(im, 1 + 0.07 * u, 22 * u * np.sin(t * 95), 16 * u * np.cos(t * 81)); im = rgb_split(im, int(18 * u))
    elif lt < 0.1 and i > 0 and not frz:
        im = zoomed(im, 1 + 0.03 * (1 - lt / 0.1), 8 * np.sin(t * 90), 6 * np.cos(t * 70))
    im = im.convert('RGBA'); ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
    # frosted-glass band (covers the sources' centre captions, ~y 0.50)
    if not (last and t >= ENDT + 0.05):
        x0, y0, x1, y1 = BAND
        patch = im.crop(BAND).filter(ImageFilter.GaussianBlur(26)); patch = ImageEnhance.Brightness(patch).enhance(0.42)
        m = Image.new('L', patch.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, patch.size[0] - 1, patch.size[1] - 1], 46, fill=255)
        im.paste(patch, (x0, y0), m)
        d.rounded_rectangle(BAND, 46, outline=(255, 255, 255, 70), width=2)
        if not p2:
            s = '8 DECEMBER'; f = fA(120); sp = 14; vis = s
            tw = text_w(s, f, sp); glow_text(ov, ((W - tw) / 2, y0 + 12), vis, f, WHITE, BRED, sp)
        else:
            s = 'NO PROBLEM.'; f = fA(120); sp = 10; u = ease((t - DROP) / 0.18)
            tw = text_w(s, f, sp); glow_text(ov, ((W - tw) / 2, y0 + 12 + int((1 - u) * 30)), s, f, WHITE, SKY, sp)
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
    g = np.random.default_rng(int(t * 1000)).normal(0, 4.5, (H // 3, W // 3)).astype(np.float32)
    g = np.asarray(Image.fromarray(g).resize((W, H), Image.BILINEAR))[..., None]
    return Image.fromarray(np.clip(np.asarray(im).astype(np.float32) + g, 0, 255).astype(np.uint8))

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
        ts = [0.0, 0.5, 2.5, 3.0, DROP + 0.1, 9.5, 10.2, 12.4]
        ims = [frame(x).resize((270, 480)) for x in ts]; s = Image.new('RGB', (270 * len(ims), 480)); [s.paste(m, (k_ * 270, 0)) for k_, m in enumerate(ims)]; s.save('logs/stills2.jpg')
    elif cmd == 'part':  # part N K
        n, K = int(sys.argv[2]), int(sys.argv[3]); NF = int(round(TOTAL * FPS)); a_, b_ = n * NF // K, (n + 1) * NF // K
        enc(f'logs/p{n}.mp4', a_ / FPS, b_ / FPS)
    elif cmd == 'join':
        K = int(sys.argv[2]); audio(); open('logs/list.txt', 'w').write(''.join(f"file 'p{n}.mp4'\n" for n in range(K)))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'logs/list.txt', '-i', 'logs/audio2.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M',
                        '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', 'out/Barca vs City - 8 December v2.mp4'], check=True)
        print('TOTAL', TOTAL)
