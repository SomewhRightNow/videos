# YouTube thumbnail (1920x1080) + IG/TikTok cover (1080x1920). User 04.12: new cover, grab attention.
# 16:9: s04 still (same black kit, backs 10 + 7 = 'teammates' without words) + 'SAME TEAM?!' + red 'IT COULD HAPPEN'.
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
ACC = (255, 196, 0); RED = (226, 30, 38); WHITE = (255, 255, 255)
def punch(im):
    im = ImageEnhance.Color(im).enhance(1.15); im = ImageEnhance.Contrast(im).enhance(1.08); return im
def stroke_text(d, xy, txt, f, fill, sw, anchor='la'):
    d.text(xy, txt, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))
def yt():   # s05b: both faces, same black kit; text over the chests (bottom), faces clear
    W, H = 1920, 1080; im = Image.open('hd/up/s05b.jpg').convert('RGB'); w, h = im.size
    cw = w; ch = int(w * H / W)
    im = punch(im.crop((0, 0, cw, ch)).resize((W, H), Image.LANCZOS))
    g = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(g)
    for y in range(H): gd.line([(0, y), (W, y)], fill=int(215 * max(0, (y - H * 0.5) / (H * 0.5)) ** 1.3))
    im = Image.composite(Image.new('RGB', (W, H), (6, 6, 10)), im, g).convert('RGBA')
    t = 'SAME TEAM?!'; f = fB(300); d = ImageDraw.Draw(im)
    tw = d.textlength(t, font=f); x = (W - tw) / 2; y = 700
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x + 8, y + 16), t, font=f, fill=(0, 0, 0, 210))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
    d.text((x, y), t, font=f, fill=ACC, stroke_width=10, stroke_fill=(0, 0, 0))
    f2 = fO(60); t2 = 'IT COULD HAPPEN'; t2w = d.textlength(t2, font=f2); bx = 64; by = 64
    d.rounded_rectangle([bx, by, bx + t2w + 72, by + 98], 16, fill=RED); d.text((bx + 36 + t2w / 2, by + 50), t2, font=f2, fill=WHITE, anchor='mm')
    im.convert('RGB').save('out/thumb_youtube.jpg', quality=92); print('yt ok')
def vert():
    import short
    short.frame(0.0).resize((1080, 1920), Image.LANCZOS).save('out/cover_ig_tiktok.jpg', quality=93); print('vert ok')
if __name__ == '__main__': yt(); vert()
