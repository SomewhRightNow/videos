# Thumbnail "18 HOURS": giant number + green unit (O Mundo Surpreende style) over the plane above Earth, + sleeping-pilot inset (curiosity)
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
import sys
LANG = sys.argv[1] if len(sys.argv) > 1 else 'en'
TX = {'en': ('HOURS', 'NO LANDING', 'CAPTAIN · ASLEEP', "WHO'S FLYING?", ''), 'tr': ('SAAT', 'İNİŞ YOK', 'KAPTAN · UYUYOR', 'UÇAĞI KİM UÇURUYOR?', '_tr')}[LANG]
FD = '/home/user/Filmler/fonts'; W, H = 2560, 1440; GREEN = (46, 229, 157); YEL = (255, 206, 32)
def cover(p, w, h, fx=0.5, fy=0.5):
    im = Image.open(p).convert('RGB'); s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s + .5), int(im.height * s + .5)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))
bg = cover('hd/out/clips/a11/f_020.jpg', W, H, 0.5, 0.5)
bg = ImageEnhance.Contrast(ImageEnhance.Color(bg).enhance(1.2)).enhance(1.1)
a = np.asarray(bg, np.float32) / 255; xx = np.linspace(0, 1, W)[None, :]
shade = 0.32 + 0.68 * np.clip((xx - 0.30) / 0.45, 0, 1)            # darker left for the number
a = a * shade[..., None]; bg = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
im = bg.convert('RGBA'); d = ImageDraw.Draw(im)
def shadow_text(xy, t, f, fill, blur=22, op=0.9, anchor='la'):
    sh = Image.new('L', (W, H)); ImageDraw.Draw(sh).text((xy[0] + 8, xy[1] + 12), t, font=f, fill=255, anchor=anchor)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op)))
    ImageDraw.Draw(im).text(xy, t, font=f, fill=fill, anchor=anchor)
fN = ImageFont.truetype(f'{FD}/Anton-Regular.ttf', 1020)
fU = ImageFont.truetype(f'{FD}/Anton-Regular.ttf', 250)
fS = ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', 104)
x0, base = 110, 1290
shadow_text((x0, base), '18', fN, (255, 255, 255), anchor='ls')
nb = d.textbbox((x0, base), '18', font=fN, anchor='ls'); ux = nb[2] + 40
shadow_text((ux, base - 330), TX[0], fU, GREEN, anchor='ls')
nbx = d.textbbox((ux + 8, base - 160), TX[1], font=fS, anchor='ls'); d.rounded_rectangle([nbx[0] - 22, nbx[1] - 20, nbx[2] + 22, nbx[3] + 22], 18, fill=(214, 28, 36)); d.text((ux + 8, base - 160), TX[1], font=fS, fill=(255, 255, 255), anchor='ls')
# inset: sleeping pilot in green corner frame (top-right), question under it; bottom-right stays empty for the duration badge
iw, ih = 780, 520; ix, iy = W - iw - 110, 110
pil = cover('hd/out/clips/a02/f_040.jpg', iw, ih, 0.38, 0.45)
im.paste(pil, (ix, iy)); d = ImageDraw.Draw(im)
L, t, o = 90, 12, 20
for cx, cy, sx, sy in [(ix - o, iy - o, 1, 1), (ix + iw + o, iy - o, -1, 1), (ix - o, iy + ih + o, 1, -1), (ix + iw + o, iy + ih + o, -1, -1)]:
    d.line([(cx, cy), (cx + sx * L, cy)], fill=GREEN, width=t)
    d.line([(cx, cy), (cx, cy + sy * L)], fill=GREEN, width=t)
d.rounded_rectangle([ix + 24, iy + 24, ix + 24 + 330, iy + 24 + 74], 14, fill=(10, 14, 20))
d.text((ix + 24 + 165, iy + 24 + 37), TX[2], font=ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', 38), fill=(255, 255, 255), anchor='mm')
shadow_text((ix + iw / 2, iy + ih + 150), TX[3], ImageFont.truetype(f'{FD}/Anton-Regular.ttf', 150), YEL, anchor='ms')
im = im.convert('RGB'); im.save(f'out/thumb18{TX[4]}.jpg', quality=93); im.resize((1280, 720), Image.LANCZOS).save(f'out/thumb18{TX[4]}_1280.jpg', quality=93)
print('ok')
