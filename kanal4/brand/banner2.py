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
band = (1 - 0.66 * np.exp(-((yy - H / 2) / 230) ** 2)) * (1 - 0.25 * np.exp(-((xx - W / 2) / 700) ** 2))
a = a ** 1.08 * 0.92 * np.clip(vig, 0.25, 1)[..., None] * band[..., None]
B = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
# ---- typography lockup: small tracked sans "THE WORLD" between rules + big Roman serif "AMAZES" with metallic gradient
fA = ImageFont.truetype(f'{F}/Cinzel-VF.ttf', 172); fA.set_variation_by_name('Bold')
fW = ImageFont.truetype(f'{F}/Montserrat-VF.ttf', 40); fW.set_variation_by_name('Medium')
def tracked(t, font, sp):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); ws = [d0.textlength(c, font=font) for c in t]
    return ws, sum(ws) + sp * (len(t) - 1)
def text_mask(t, font, sp):
    ws, tw = tracked(t, font, sp); asc, desc = font.getmetrics(); m = Image.new('L', (int(tw) + 4, asc + desc), 0); md = ImageDraw.Draw(m); x = 0
    for c, w in zip(t, ws): md.text((x, 0), c, font=font, fill=255); x += w + sp
    return m.crop(m.getbbox())
mA = text_mask('AMAZES', fA, 26); mW = text_mask('THE WORLD', fW, 22)
cxm = W / 2; yA = int(H / 2 - mA.height / 2 + 34); yW = yA - 34 - mW.height
# soft shadow
sh = Image.new('L', (W, H), 0); sh.paste(mA, (int(cxm - mA.width / 2), yA + 10)); sh.paste(mW, (int(cxm - mW.width / 2), yW + 6))
B.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.85)))
# metallic gradient for AMAZES
g = np.linspace(0, 1, mA.height)[:, None]
top, mid, bot = np.array([255, 255, 255]), np.array([226, 232, 240]), np.array([168, 180, 198])
grad = np.where(g < 0.55, top + (mid - top) * (g / 0.55)[..., None].squeeze(-1)[..., None] if False else top + (mid - top) * (g / 0.55), mid + (bot - mid) * ((g - 0.55) / 0.45))
gradimg = Image.fromarray(np.repeat(grad[:, None, :], mA.width, 1).astype(np.uint8))
B.paste(gradimg, (int(cxm - mA.width / 2), yA), mA)
d = ImageDraw.Draw(B)
B.paste((222, 228, 236), (int(cxm - mW.width / 2), yW), mW)
# green rules either side of THE WORLD + thin rule under AMAZES
ry = yW + mW.height // 2; gap = 40; L = 170
d.line([(cxm - mW.width / 2 - gap - L, ry), (cxm - mW.width / 2 - gap, ry)], fill=GREEN, width=4)
d.line([(cxm + mW.width / 2 + gap, ry), (cxm + mW.width / 2 + gap + L, ry)], fill=GREEN, width=4)
uy = yA + mA.height + 34; d.line([(cxm - 60, uy), (cxm + 60, uy)], fill=GREEN, width=5)
B = B.convert('RGB'); os.makedirs(f'{D}/out', exist_ok=True); B.save(f'{D}/out/banner_v3_2560x1440.png')
Pv = B.copy(); pd = ImageDraw.Draw(Pv); sx, sy = (W - 1546) // 2, (H - 423) // 2
pd.rectangle([sx, sy, sx + 1546, sy + 423], outline=(255, 80, 80), width=4); Pv.resize((1280, 720), Image.LANCZOS).save(f'{D}/out/banner_v3_preview.jpg', quality=90)
B.crop((sx, sy, sx + 1546, sy + 423)).save(f'{D}/out/banner_v3_phone_view.jpg', quality=90)
print('ok')
