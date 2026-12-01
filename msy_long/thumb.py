# Thumbnail (Zelva formula: 2-3 huge words + big faces, split 2007 | 2026, curiosity, no spoiler of the result)
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H = 2560, 1440; F = '/home/user/Filmler/fonts/'
fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s)
YEL = (255, 214, 10); RED = (215, 25, 35)
def panel(p, box, focus):  # crop around focus (fx, fy in 0..1) to fill box
    im = Image.open(p).convert('RGB'); bw, bh = box[2] - box[0], box[3] - box[1]
    s = max(bw / im.width, bh / im.height) * (1.05 if 's09' in p else 1.25); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    cx = min(max(0, int(focus[0] * im.width - bw / 2)), im.width - bw); cy = min(max(0, int(focus[1] * im.height - bh / 2)), im.height - bh)
    return ImageEnhance.Color(im.crop((cx, cy, cx + bw, cy + bh))).enhance(1.15)
c = Image.new('RGB', (W, H))
c.paste(panel('up/s09.png', (0, 0, 1300, H), (0.42, 0.55)), (0, 0))
c.paste(panel('up/s14.png', (1260, 0, W, H), (0.5, 0.42)), (1260, 0))
d = ImageDraw.Draw(c)
d.polygon([(1240, 0), (1320, 0), (1300, H), (1220, H)], fill=(255, 255, 255))           # slanted white divider
for x, t in ((70, '2007'), (W - 70, '2026')):                                               # year chips
    f = fB(150); tw = d.textlength(t, font=f); x0 = x if x < W / 2 else x - tw - 60
    d.rounded_rectangle([x0, 60, x0 + tw + 60, 250], 30, fill=RED if t == '2026' else (20, 20, 28)); d.text((x0 + 30, 66), t, font=f, fill='white')
t = 'SAME BABY?!'; f = fB(330)                                                               # 2 huge words at the bottom
tw = d.textlength(t, font=f); x = (W - tw) / 2; y = H - 420
d.text((x + 10, y + 14), t, font=f, fill=(0, 0, 0)); d.text((x, y), t, font=f, fill=YEL, stroke_width=16, stroke_fill=(0, 0, 0))
c.save('out/thumbnail.jpg', quality=92); c.resize((1280, 720), Image.LANCZOS).save('out/thumbnail_1280.jpg', quality=92)
