"""YouTube thumbnail 2560x1440 for Christmas 1926: real LoC photo (child under the candle tree, 1926),
warm grade, big yellow words, red tag; bottom-right corner left clear for the duration badge."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageOps
import numpy as np
P = '/home/user/Filmler/kanal3/xmas1926/film'
OUT = '/dev/shm/xmout/thumb.jpg'
W, H = 2560, 1440
src = Image.open(f'{P}/assets/photos/P01.jpg').convert('L')
src = ImageOps.autocontrast(src, cutoff=1)
# warm duotone
a = np.asarray(src, np.float32) / 255
sh, li = np.array([22, 14, 8]), np.array([255, 226, 170])
rgb = (sh + (li - sh) * a[..., None]).clip(0, 255).astype(np.uint8)
im = Image.fromarray(rgb)
# photo on the right, full height
ph = im.resize((int(im.width * H / im.height), H), Image.LANCZOS)
bg = im.resize((W, int(im.height * W / im.width)), Image.LANCZOS).crop((0, 300, W, 300 + H)).filter(ImageFilter.GaussianBlur(40))
bg = ImageEnhance.Brightness(bg).enhance(0.35)
canvas = bg.copy()
px = W - ph.width + 120
canvas.paste(ph, (px, 0))
# fade the photo's left edge into the background
mask = Image.new('L', (W, H), 0); md = ImageDraw.Draw(mask)
for i in range(420):
    md.line([(px + i, 0), (px + i, H)], fill=int(255 * i / 420))
md.rectangle([px + 420, 0, W, H], fill=255)
canvas = Image.composite(canvas, bg, mask)
# candle glow accents near the tree top
glow = Image.new('RGB', (W, H), (0, 0, 0)); gd = ImageDraw.Draw(glow)
for (x, y) in [(px + 420, 260), (px + 700, 180), (px + 980, 330), (px + 560, 520), (px + 860, 600)]:
    gd.ellipse([x - 60, y - 60, x + 60, y + 60], fill=(255, 170, 60))
glow = glow.filter(ImageFilter.GaussianBlur(60))
canvas = Image.fromarray(np.clip(np.asarray(canvas, np.int32) + np.asarray(glow, np.int32) * 0.55, 0, 255).astype(np.uint8))
d = ImageDraw.Draw(canvas)
f_big = ImageFont.truetype(f'{P}/fonts/cond.ttf', 380)
f_mid = ImageFont.truetype(f'{P}/fonts/cond.ttf', 170)
def shadow_text(xy, txt, font, fill):
    x, y = xy
    for dx, dy in ((10, 12), (6, 8)):
        d.text((x + dx, y + dy), txt, font=font, fill=(0, 0, 0))
    d.text((x, y), txt, font=font, fill=fill)
shadow_text((110, 250), 'CHRISTMAS', f_big, (255, 214, 40))
shadow_text((110, 600), '1926', f_big, (255, 214, 40))
# red tag
tag = 'IT WAS DEADLY'
tw = d.textlength(tag, font=f_mid)
d.rounded_rectangle([100, 1010, 100 + tw + 90, 1010 + 210], 24, fill=(196, 22, 22))
d.text((145, 1030), tag, font=f_mid, fill=(255, 255, 255))
canvas.save(OUT, quality=92)
canvas.resize((1280, 720), Image.LANCZOS).save('/dev/shm/xmout/thumb_small.jpg', quality=88)
print(OUT)
