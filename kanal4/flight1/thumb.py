# YouTube thumbnail 2560x1440 (upload as 1280x720 too): hero cutaway + 2-3 words big + amber number
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FD = '/home/user/Filmler/fonts'; W, H = 2560, 1440
src = sys.argv[1] if len(sys.argv) > 1 else 'img/a01.jpg'
im = Image.open(src).convert('RGB'); sc = max(W / im.width, H / im.height)
im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS).crop((0, 0, W, H))
im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.15)).enhance(1.12)
g = Image.new('L', (W, H)); gd = ImageDraw.Draw(g)
for y in range(H): gd.line([(0, y), (W, y)], fill=int(max(0, min(235, (y - H * 0.55) / (H * 0.45) * 300))))
im = Image.composite(Image.new('RGB', (W, H), (4, 8, 16)), im, g)
d = ImageDraw.Draw(im)
def st(xy, t, f, fill):
    sh = Image.new('L', (W, H)); ImageDraw.Draw(sh).text(xy, t, font=f, fill=255)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.85)))
    d.text(xy, t, font=f, fill=fill)
# amber box around the hidden bunks + arrow from the words
d.rounded_rectangle([700, 330, 1500, 620], 26, outline=(255, 178, 32), width=12)
st((110, 960), 'PILOTS SLEEP', ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', 210), (255, 255, 255))
st((110, 1170), 'UP HERE', ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', 210), (255, 178, 32))
d.line([(1010, 1230), (1560, 1230), (1560, 700)], fill=(255, 178, 32), width=16, joint='curve')
d.polygon([(1510, 720), (1610, 720), (1560, 630)], fill=(255, 178, 32))
d.rounded_rectangle([110, 90, 720, 230], 22, fill=(214, 28, 36))
d.text((415, 160), '18.5 HOURS', font=ImageFont.truetype(f'{FD}/GeistMono-Bold.ttf', 76), fill=(255, 255, 255), anchor='mm')
im.save('out/thumb.jpg', quality=92); im.resize((1280, 720), Image.LANCZOS).save('out/thumb_1280.jpg', quality=92)
print('ok')
