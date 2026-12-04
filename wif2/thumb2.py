# Thumbnail v2 (user 04.12: 'video fotosu kötü'): cut-out characters (rembg isnet, /dev/shm/th/<k>_cut.png),
# white outline + shadow, punchy backgrounds, Anton headline. 3 options x (YouTube 1920x1080 + IG/TikTok 1080x1920).
import math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
F = '/home/user/Filmler/fonts/'
fA = lambda s: ImageFont.truetype(F + 'Anton-Regular.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
ACC = (255, 204, 0); RED = (230, 28, 36); WHITE = (255, 255, 255); BLK = (0, 0, 0)
CUT = '/dev/shm/th/'

def cut(k, keep=1.0):  # cut-out cropped to its alpha bbox; keep = fraction of the source height to keep (drops railings etc.)
    im = Image.open(CUT + k + '_cut.png').convert('RGBA')
    if keep < 1: im = im.crop((0, 0, im.width, int(im.height * keep)))
    im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox())
    rgb = ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.18)).enhance(1.06)
    rgb.putalpha(im.getchannel('A')); return rgb

def place(bg, fig, h, cx, bottom, stroke=10, glow=(255, 255, 255)):
    s = h / fig.height; fig = fig.resize((int(fig.width * s), int(h)), Image.LANCZOS)
    x = int(cx - fig.width / 2); y = int(bottom - fig.height)
    a = fig.getchannel('A')
    sh = Image.new('RGBA', bg.size, (0, 0, 0, 0)); sh.paste(Image.new('RGBA', fig.size, (0, 0, 0, 170)), (x + 18, y + 22), a)
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(22)))
    ol = a.filter(ImageFilter.MaxFilter(stroke * 2 + 1)); g = Image.new('RGBA', bg.size, (0, 0, 0, 0))
    g.paste(Image.new('RGBA', fig.size, glow + (255,)), (x, y), ol); bg = Image.alpha_composite(bg, g)
    lay = Image.new('RGBA', bg.size, (0, 0, 0, 0)); lay.paste(fig, (x, y), a); return Image.alpha_composite(bg, lay)

def burst(W, H, cx, cy, c0, c1, rays=18):
    im = Image.new('RGB', (W, H)); px = im.load(); R = math.hypot(max(cx, W - cx), max(cy, H - cy))
    for y in range(0, H, 2):
        for x in range(0, W, 2):
            r = math.hypot(x - cx, y - cy) / R; a = math.atan2(y - cy, x - cx)
            k = min(1, r ** 0.8) * (0.86 if int((a + math.pi) / (2 * math.pi) * rays * 2) % 2 else 1.0)
            c = tuple(int(c0[i] + (c1[i] - c0[i]) * k) for i in range(3))
            for dy in (0, 1):
                for dx in (0, 1):
                    if x + dx < W and y + dy < H: px[x + dx, y + dy] = c
    return im.filter(ImageFilter.GaussianBlur(2)).convert('RGBA')

def rivals_bg(W, H):  # left: Barça stripes, right: Real white/gold, diagonal split: rivals behind, same shirt in front
    l = Image.new('RGB', (W, H)); d = ImageDraw.Draw(l); sw = W // 14
    for i in range(0, 16): d.rectangle([i * sw, 0, i * sw + sw, H], fill=(0, 77, 152) if i % 2 == 0 else (165, 0, 68))
    r = Image.new('RGB', (W, H), (238, 238, 242)); dr = ImageDraw.Draw(r)
    for i in range(0, W + H, 90): dr.line([(i, 0), (i - H, H)], fill=(226, 226, 232), width=30)
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([(W * 0.56, 0), (W, 0), (W, H), (W * 0.44, H)], fill=255)
    im = Image.composite(r, l, m); d = ImageDraw.Draw(im)
    d.line([(W * 0.56, 0), (W * 0.44, H)], fill=ACC, width=max(10, W // 120))
    im = im.filter(ImageFilter.GaussianBlur(3)); v = Image.new('L', (W, H), 0)
    ImageDraw.Draw(v).ellipse([-W * 0.3, -H * 0.3, W * 1.3, H * 1.3], fill=255)
    im = Image.composite(im, Image.new('RGB', (W, H), (10, 10, 16)), v.filter(ImageFilter.GaussianBlur(W // 8)))
    return im.convert('RGBA')

def stadium_bg(k, W, H):
    im = Image.open(f'hd/up/{k}.jpg').convert('RGB'); s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1)); x = (im.width - W) // 2; y = (im.height - H) // 2
    im = im.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(14)); im = ImageEnhance.Brightness(im).enhance(0.7)
    return ImageEnhance.Color(im).enhance(1.3).convert('RGBA')

def headline(im, lines, x, y, size, anchor_center=False, gap=0.92):
    d = ImageDraw.Draw(im)
    for txt, col in lines:
        f = fA(size); w = d.textlength(txt, font=f); xx = x - w / 2 if anchor_center else x
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xx + 10, y + 14), txt, font=f, fill=(0, 0, 0, 200))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(8))); d = ImageDraw.Draw(im)
        d.text((xx, y), txt, font=f, fill=col, stroke_width=max(6, size // 26), stroke_fill=BLK); y += size * gap
    return im, y

def tag(im, txt, x, y, size, center=False):
    d = ImageDraw.Draw(im); f = fO(size); w = d.textlength(txt, font=f); px = size * 0.55
    x0 = x - (w / 2 + px) if center else x
    d.rounded_rectangle([x0, y, x0 + w + 2 * px, y + size * 1.6], size * 0.28, fill=RED, outline=WHITE, width=4)
    d.text((x0 + px + w / 2, y + size * 0.8), txt, font=f, fill=WHITE, anchor='mm'); return im

def A(vert=False):   # trophy parade, gold burst
    W, H = (1080, 1920) if vert else (1920, 1080)
    bg = burst(W, H, W * (0.5 if vert else 0.66), H * (0.42 if vert else 0.45), (255, 236, 150), (196, 52, 0))
    fig = cut('s10b', keep=0.80)
    if vert:
        fh = min(H * 0.56, fig.height * W * 1.04 / fig.width); im = place(bg, fig, fh, W * 0.5, H); im, y = headline(im, [('SAME', WHITE), ('TEAM?!', ACC)], W / 2, 170, 300, True)
        return tag(im, 'IT COULD HAPPEN', W / 2, y + 40, 50, center=True)
    fw = fig.width * H * 0.92 / fig.height; im = place(bg, fig, H * 0.92, W + 40 - fw / 2, H + 10)
    im, y = headline(im, [('SAME', WHITE), ('TEAM?!', ACC)], 56, 40, 215)
    return tag(im, 'IT COULD HAPPEN', 60, y + 36, 44)

def B(vert=False):   # rival colours behind, same black shirt in front
    W, H = (1080, 1920) if vert else (1920, 1080)
    bg = rivals_bg(W, H); fig = cut('s05b', keep=0.92)
    if vert:
        im = place(bg, fig, H * 0.62, W * 0.5, H * 0.80, stroke=9); im, _ = headline(im, [('SAME TEAM?!', ACC)], W / 2, 1460, 190, True)
        return tag(im, 'IT COULD HAPPEN', W / 2, 160, 52, center=True)
    im = place(bg, fig, H * 1.12, W * 0.5, H * 1.10)
    im, _ = headline(im, [('SAME TEAM?!', ACC)], W / 2, H - 330, 250, True)
    return tag(im, 'IT COULD HAPPEN', 60, 50, 52)

def C(vert=False):   # face-off with the ball, blurred stadium, gold outline
    W, H = (1080, 1920) if vert else (1920, 1080)
    bg = stadium_bg('s06b', W, H); fig = cut('s06b')
    if vert:
        fh = min(H * 0.60, fig.height * W * 1.04 / fig.width); im = place(bg, fig, fh, W * 0.5, H, stroke=9, glow=ACC); im, y = headline(im, [('SAME', WHITE), ('TEAM?!', ACC)], W / 2, 170, 300, True)
        return tag(im, 'IT COULD HAPPEN', W / 2, y + 40, 50, center=True)
    fw = fig.width * H * 0.95 / fig.height; im = place(bg, fig, H * 0.95, W + 30 - fw / 2, H + 6, glow=ACC)
    im, y = headline(im, [('SAME', WHITE), ('TEAM?!', ACC)], 44, 40, 200)
    return tag(im, 'IT COULD HAPPEN', 48, y + 30, 42)

if __name__ == '__main__':
    out = {}
    for n, fn in (('A', A), ('B', B), ('C', C)):
        for v in (False, True):
            im = fn(v).convert('RGB'); p = f'/dev/shm/th/{n}_{"v" if v else "h"}.jpg'; im.save(p, quality=93); out[(n, v)] = im
    sheet = Image.new('RGB', (3 * 960 + 3 * 304, 540), (20, 20, 20))
    for i, n in enumerate('ABC'):
        sheet.paste(out[(n, False)].resize((960, 540)), (i * 960, 0))
        sheet.paste(out[(n, True)].resize((304, 540)), (3 * 960 + i * 304, 0))
    sheet.save('/dev/shm/th/sheet.jpg', quality=90); print('ok')
