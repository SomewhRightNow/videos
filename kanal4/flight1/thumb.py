# YouTube thumbnail 2560x1440 (upload as 1280x720 too): hero cutaway + 2-3 words big + amber number
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FD = '/home/user/Filmler/fonts'; W, H = 2560, 1440
src = sys.argv[1] if len(sys.argv) > 1 else 'img/a01.jpg'
im = Image.open(src).convert('RGB'); sc = max(W / im.width, H / im.height)
im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS).crop((0, 0, W, H))
im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.15)).enhance(1.12)
g = Image.new('L', (W, H)); gd = ImageDraw.Draw(g)
for x in range(W): gd.line([(x, 0), (x, H)], fill=int(max(0, 215 - x / W * 520)))
im = Image.composite(Image.new('RGB', (W, H), (4, 8, 16)), im, g)
d = ImageDraw.Draw(im)
def st(xy, t, f, fill):
    sh = Image.new('L', (W, H)); ImageDraw.Draw(sh).text(xy, t, font=f, fill=255)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.85)))
    d.text(xy, t, font=f, fill=fill)
st((110, 180), 'PILOTS SLEEP', ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', 250), (255, 255, 255))
st((110, 450), 'UP HERE', ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', 250), (255, 178, 32))
d.rounded_rectangle([110, 1150, 720, 1290], 22, fill=(214, 28, 36))
d.text((415, 1220), '18.5 HOURS', font=ImageFont.truetype(f'{FD}/GeistMono-Bold.ttf', 76), fill=(255, 255, 255), anchor='mm')
im.save('out/thumb.jpg', quality=92); im.resize((1280, 720), Image.LANCZOS).save('out/thumb_1280.jpg', quality=92)
print('ok')
