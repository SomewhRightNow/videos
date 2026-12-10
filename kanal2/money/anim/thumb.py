# Finance Riddle #1 thumbnails from the GPU stills: big 2-3 word hook, red tag, faces/objects open, bottom-right empty.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = '/home/user/Filmler/fonts/'; A = '/dev/shm/gma/out/up/'; O = '/dev/shm/ma/thumb/'
W, H = 2560, 1440
fA = lambda s: ImageFont.truetype(F + 'Anton-Regular.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL, RED = (255, 214, 0), (226, 30, 40)

def base(k, scale, cx, cy):
    im = Image.open(A + k + '.jpg').convert('RGB')
    im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    x, y = int(cx * im.width - W / 2), int(cy * im.height - H / 2)
    x = max(0, min(x, im.width - W)); y = max(0, min(y, im.height - H))
    im = im.crop((x, y, x + W, y + H))
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.15)).enhance(1.08)
    return im

def shifted(k, scale, dx, dy=0):
    im = Image.open(A + k + '.jpg').convert('RGB')
    im = im.resize((int(W * scale), int(im.height * W * scale / im.width)), Image.LANCZOS)
    c = Image.new('RGB', (W, H), (5, 6, 10))
    fill = im.resize((W, H)).filter(ImageFilter.GaussianBlur(60))
    c.paste(ImageEnhance.Brightness(fill).enhance(0.45), (0, 0))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rectangle([140, 140, im.width - 140, im.height - 140], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(70))
    c.paste(im, (dx + (W - im.width) // 2, dy + (H - im.height) // 2), m)
    return ImageEnhance.Contrast(ImageEnhance.Color(c).enhance(1.15)).enhance(1.08)

def shade(im, side):
    g = Image.new('L', (W, 1))
    for x in range(W):
        f = x / W if side == 'left' else 1 - x / W
        g.putpixel((x, 0), int(235 * max(0, 1 - f / 0.55) ** 1.4))
    g = g.resize((W, H)); black = Image.new('RGB', (W, H), (5, 6, 10))
    return Image.composite(black, im, g)

def text(d, xy, s, f, fill, anchor='la'):
    x, y = xy
    d.text((x + 10, y + 12), s, font=f, fill=(0, 0, 0), anchor=anchor)
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=10, stroke_fill=(0, 0, 0))

def tag(d, x, y, s, size=88):
    f = fO(size); b = d.textbbox((0, 0), s, font=f)
    d.rounded_rectangle([x, y, x + b[2] - b[0] + 70, y + b[3] - b[1] + 50], 18, fill=RED)
    d.text((x + 35 - b[0], y + 25 - b[1]), s, font=f, fill='white')

def save(im, name):
    im.save(O + name + '.jpg', quality=93)
    im.resize((1280, 720), Image.LANCZOS).save(O + name + '_1280.jpg', quality=92)

# 1) Anna + money from thin air
im = shade(shifted('s25', 1.08, 520, 10), 'left'); d = ImageDraw.Draw(im)
tag(d, 110, 150, 'BANKS DO THIS')
text(d, (100, 330), 'MONEY FROM', fA(215), 'white')
text(d, (100, 590), 'NOTHING?', fA(300), YEL)
save(im, 'thumb1')
# 2) Earth in chains
im = shade(shifted('s01', 0.86, -640, 0), 'right'); d = ImageDraw.Draw(im)
tag(d, 1440, 170, "EVERYONE'S IN DEBT", 78)
text(d, (1430, 330), '$365', fA(300), YEL)
text(d, (1430, 640), 'TRILLION', fA(200), YEL)
text(d, (1430, 880), 'WHO HAS IT?', fA(160), 'white')
save(im, 'thumb2')
