# Thumbnail: REALITY (Messi kisses the trophy) | WHAT IF (Messi alone on the grass, violet), huge 'WHAT IF?!' — curiosity, no spoiler beyond the premise
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
W, H = 2560, 1440; F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s)
YEL = (255, 214, 10)
def half(p, fx, fy, z):
    im = Image.open(p).convert('RGB'); bw, bh = W // 2 + 40, H
    s = max(bw / im.width, bh / im.height) * z; im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    cx = min(max(0, int(fx * im.width - bw / 2)), im.width - bw); cy = min(max(0, int(fy * im.height - bh / 2)), im.height - bh)
    return ImageEnhance.Color(im.crop((cx, cy, cx + bw, cy + bh))).enhance(1.2)
c = Image.new('RGB', (W, H))
c.paste(half('hd/up/s13.jpg', 0.5, 0.42, 1.35), (0, 0))
r = half('hd/up/s09.jpg', 0.5, 0.5, 1.45); r = Image.blend(r, Image.new('RGB', r.size, (90, 30, 170)), 0.35); c.paste(r, (W // 2 - 40, 0))
d = ImageDraw.Draw(c)
d.polygon([(W // 2 - 30, 0), (W // 2 + 30, 0), (W // 2 - 10, H), (W // 2 - 70, H)], fill=(255, 255, 255))
for x, t, col in ((60, 'REALITY', (20, 20, 28)), (W - 60, 'WHAT IF...', (110, 40, 190))):
    f = fB(110); tw = d.textlength(t, font=f); x0 = x if x < W / 2 else x - tw - 60
    d.rounded_rectangle([x0, 60, x0 + tw + 60, 210], 30, fill=col); d.text((x0 + 30, 70), t, font=f, fill='white')
t = 'ONE SHOT.'; f = fB(300); tw = d.textlength(t, font=f); x = (W - tw) / 2; y = H - 400
d.text((x + 12, y + 14), t, font=f, fill=(0, 0, 0)); d.text((x, y), t, font=f, fill=YEL, stroke_width=16, stroke_fill=(0, 0, 0))
c.save('out/thumbnail.jpg', quality=92); c.resize((1280, 720), Image.LANCZOS).save('out/thumbnail_1280.jpg', quality=92)
