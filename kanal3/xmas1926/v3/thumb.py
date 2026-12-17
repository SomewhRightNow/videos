"""v3 thumbnail 2560x1440: the recurring family lighting the candle tree (s03), shifted right; left side darkened
for big yellow words + red tag; bottom-right corner kept clear for the duration badge."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
import numpy as np
V = '/home/user/Filmler/kanal3/xmas1926'
W, H = 2560, 1440
im = Image.open(f'{V}/v3/img/s03.jpg').convert('RGB')
im = ImageEnhance.Color(im).enhance(1.08); im = ImageEnhance.Contrast(im).enhance(1.08)
big = im.resize((W, H), Image.LANCZOS)
SH = 620
canvas = big.filter(ImageFilter.GaussianBlur(30)); canvas = ImageEnhance.Brightness(canvas).enhance(0.3)
canvas.paste(big.crop((0, 0, W - SH, H)), (SH, 0))
a = np.asarray(canvas, np.float32)
x = np.arange(W)[None, :, None]
dark = np.clip(1 - (x - 300) / 1100, 0, 1) * 0.72
a = a * (1 - dark)
# candle glow lift
canvas = Image.fromarray(a.clip(0, 255).astype(np.uint8))
d = ImageDraw.Draw(canvas)
F = f'{V}/film/fonts/cond.ttf'
fb, fm = ImageFont.truetype(F, 360), ImageFont.truetype(F, 160)
def sh(xy, t, f, fill):
    for dx, dy in ((10, 12), (5, 7)): d.text((xy[0] + dx, xy[1] + dy), t, font=f, fill=(0, 0, 0))
    d.text(xy, t, font=f, fill=fill)
sh((110, 230), 'CHRISTMAS', fb, (255, 214, 40))
sh((110, 570), '1926', fb, (255, 214, 40))
tag = 'IT WAS DEADLY'; tw = d.textlength(tag, font=fm)
d.rounded_rectangle([100, 990, 100 + tw + 90, 990 + 200], 24, fill=(196, 22, 22))
d.text((145, 1008), tag, font=fm, fill=(255, 255, 255))
canvas.save('/dev/shm/xmout/thumb_v3.jpg', quality=92)
canvas.resize((1280, 720), Image.LANCZOS).save('/dev/shm/xmout/thumb_v3_small.jpg', quality=88)
