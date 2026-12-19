# The World Amazes banner v3: 5 slanted real-photo panels (NASA public domain + own AI airliner) + title. python3 banner2.py
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); F = '/home/user/Filmler/fonts'; W, H = 2560, 1440
GREEN = (46, 229, 157)
P = ['photos/iss072e159172.jpg', 'photos/iss059e002710.jpg', '../flight1/img/a11.jpg',
     'photos/Artemis_II_at_the_pad_sunset_01282026_14.jpg', 'photos/GSFC_20171208_Archive_e000909.jpg']
FOC = [(0.5, 0.88), (0.55, 0.45), (0.5, 0.45), (0.45, 0.6), (0.5, 0.5)]   # focus point per photo
n = len(P); slant = 140; pw = (W + slant) / n
B = Image.new('RGB', (W, H), (4, 6, 12))
for k, (f, (fx, fy)) in enumerate(zip(P, FOC)):
    im = Image.open(f'{D}/{f}').convert('RGB'); x0 = k * pw - slant / 2; bw = int(pw + slant + 40)
    s = max(bw / im.width, H / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    cx = int(np.clip(im.width * fx - bw / 2, 0, im.width - bw)); cy = int(np.clip(im.height * fy - H / 2, 0, im.height - H))
    tile = im.crop((cx, cy, cx + bw, cy + H))
    m = Image.new('L', (W, H), 0); md = ImageDraw.Draw(m)
    md.polygon([(x0 + slant, 0), (x0 + pw + slant, 0), (x0 + pw, H), (x0, H)], fill=255)
    layer = Image.new('RGB', (W, H)); layer.paste(tile, (int(x0 - 20), 0)); B.paste(layer, (0, 0), m)
d = ImageDraw.Draw(B)
for k in range(1, n):                                   # thin dark separators
    x0 = k * pw - slant / 2; d.line([(x0 + slant, 0), (x0, H)], fill=(4, 6, 12), width=10)
# cinematic grade: darken + vignette + central band behind the title
a = np.asarray(B, np.float32) / 255; yy, xx = np.mgrid[0:H, 0:W]
vig = 1 - 0.55 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
band = 1 - 0.5 * np.exp(-((yy - H / 2) / 210) ** 2)
a = a ** 1.08 * 0.92 * np.clip(vig, 0.25, 1)[..., None] * band[..., None]
B = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
fT = ImageFont.truetype(f'{F}/Anton-Regular.ttf', 150)
def spaced(dr, x, y, t, font, fill, sp):
    for ch in t: dr.text((x, y), ch, font=font, fill=fill); x += dr.textlength(ch, font=font) + sp
    return x
def width(dr, t, font, sp): return sum(dr.textlength(c, font=font) + sp for c in t) - sp
t1, t2, sp = 'THE WORLD ', 'AMAZES', 6; d = ImageDraw.Draw(B)
tw = width(d, t1, fT, sp) + sp + width(d, t2, fT, sp); x0 = (W - tw) / 2; ty = H / 2 - 100
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
xe = spaced(sd, x0, ty + 8, t1, fT, (0, 0, 0, 230), sp); spaced(sd, xe, ty + 8, t2, fT, (0, 0, 0, 230), sp)
B.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(B)
xe = spaced(d, x0, ty, t1, fT, (248, 249, 252), sp); xe2 = spaced(d, xe, ty, t2, fT, GREEN, sp)
ly = ty + 182; d.rectangle([x0, ly, xe2 - sp, ly + 6], fill=GREEN)        # accent rule under the title
B = B.convert('RGB'); os.makedirs(f'{D}/out', exist_ok=True); B.save(f'{D}/out/banner_v3_2560x1440.png')
Pv = B.copy(); pd = ImageDraw.Draw(Pv); sx, sy = (W - 1546) // 2, (H - 423) // 2
pd.rectangle([sx, sy, sx + 1546, sy + 423], outline=(255, 80, 80), width=4); Pv.resize((1280, 720), Image.LANCZOS).save(f'{D}/out/banner_v3_preview.jpg', quality=90)
B.crop((sx, sy, sx + 1546, sy + 423)).save(f'{D}/out/banner_v3_phone_view.jpg', quality=90)
print('ok')
