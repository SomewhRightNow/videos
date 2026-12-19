# The World Amazes — logo (800x800) + YouTube banner (2560x1440). python3 brand.py
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); F = '/home/user/Filmler/fonts'
NAVY, NAVY2, WHITE, GREEN = (9, 18, 36), (18, 34, 64), (245, 247, 250), (46, 229, 157)
os.makedirs(f'{D}/out', exist_ok=True)

def globe(size, ss=4, lw=0.035, orbit=True):
    """Globe line icon with a green orbit, drawn supersampled on transparent bg."""
    S = size * ss; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c, r = S / 2, S * 0.36; w = max(2, int(S * lw)); t = max(1, int(w * 0.45))
    for k in (0.33, 0.72):                       # meridians (ellipses)
        d.ellipse([c - r * k, c - r, c + r * k, c + r], outline=WHITE + (200,), width=t)
    d.line([c, c - r, c, c + r], fill=WHITE + (200,), width=t)
    for y in (-0.5, 0, 0.5):                      # parallels
        hw = r * math.sqrt(1 - y * y); d.line([c - hw, c + y * r, c + hw, c + y * r], fill=WHITE + (200,), width=t)
    d.ellipse([c - r, c - r, c + r, c + r], outline=WHITE + (255,), width=w)
    if orbit:                                     # tilted green orbit, front half over the globe
        o = Image.new('RGBA', (S, S), (0, 0, 0, 0)); od = ImageDraw.Draw(o)
        rx, ry = r * 1.32, r * 0.42
        od.ellipse([c - rx, c - ry, c + rx, c + ry], outline=GREEN + (255,), width=int(w * 0.9))
        o = o.rotate(-22, resample=Image.BICUBIC, center=(c, c))
        im.alpha_composite(o)
        a = math.radians(-22); px, py = c + rx * math.cos(math.radians(-35)), c + ry * math.sin(math.radians(-35))
        qx = c + (px - c) * math.cos(-a) - (py - c) * math.sin(-a); qy = c + (px - c) * math.sin(-a) + (py - c) * math.cos(-a)
        rr = w * 1.5; d2 = ImageDraw.Draw(im); d2.ellipse([qx - rr, qy - rr, qx + rr, qy + rr], fill=GREEN + (255,))
    return im.resize((size, size), Image.LANCZOS)

def radial_bg(w, h, cx, cy, rad):
    bg = Image.new('RGB', (w, h), NAVY); g = Image.new('L', (w, h), 0); gd = ImageDraw.Draw(g)
    for i in range(40, 0, -1):
        rr = rad * i / 40; gd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=int(255 * (1 - i / 40) ** 1.6))
    return Image.composite(Image.new('RGB', (w, h), NAVY2), bg, g.filter(ImageFilter.GaussianBlur(rad * 0.05)))

# ---- logo 800x800 (YouTube shows it as a circle)
L = radial_bg(800, 800, 400, 400, 520).convert('RGBA')
L.alpha_composite(globe(640), (80, 80))
L.convert('RGB').save(f'{D}/out/logo_800.png'); L.convert('RGB').resize((256, 256), Image.LANCZOS).save(f'{D}/out/logo_256_preview.png')

# ---- banner 2560x1440 (safe area centre 1546x423 for all devices)
W, H = 2560, 1440; B = radial_bg(W, H, W * 0.5, H * 0.5, 1300).convert('RGBA'); bd = ImageDraw.Draw(B)
random.seed(7)
for _ in range(500):                              # faint stars
    x, y = random.randrange(W), random.randrange(H); a = random.randint(30, 120); s = random.choice((1, 1, 2))
    bd.ellipse([x, y, x + s, y + s], fill=(255, 255, 255, a))
B.alpha_composite(globe(300), (561, 570))         # icon left of the title, inside the safe area
fT = ImageFont.truetype(f'{F}/Anton-Regular.ttf', 150); fS = ImageFont.truetype(f'{F}/Outfit-Bold.ttf', 44)
x0, ty = 884, 600
bd.text((x0, ty), 'THE WORLD ', font=fT, fill=WHITE)
bd.text((x0 + bd.textlength('THE WORLD ', font=fT), ty), 'AMAZES', font=fT, fill=GREEN)
bd.text((x0 + 4, ty + 200), 'The planet is stranger than you think.', font=fS, fill=(200, 210, 225))
B.convert('RGB').save(f'{D}/out/banner_2560x1440.png')
# preview with safe area marked
P = B.copy(); pd = ImageDraw.Draw(P); sx, sy = (W - 1546) // 2, (H - 423) // 2
pd.rectangle([sx, sy, sx + 1546, sy + 423], outline=(255, 80, 80, 255), width=4)
P.convert('RGB').resize((1280, 720), Image.LANCZOS).save(f'{D}/out/banner_preview_safe.jpg', quality=90)
print('ok')
