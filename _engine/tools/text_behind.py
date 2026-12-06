# 'Text behind subject' cover/hook frame (ref: X @AIwithkhan GAME ON poster, _refs/xq/LESSONS.md):
# background -> giant text -> cut-out subject (rembg) on top -> small secondary lines.
# usage: python text_behind.py in.jpg out.jpg "BIG TEXT" [--sub "LINE 1|LINE 2"] [--color fff3e0] [--y 0.30] [--size 0.30]
import sys, argparse, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from rembg import remove, new_session
ap = argparse.ArgumentParser(); ap.add_argument('inp'); ap.add_argument('out'); ap.add_argument('text')
ap.add_argument('--sub', default=''); ap.add_argument('--color', default='fff3e0'); ap.add_argument('--y', type=float, default=0.30); ap.add_argument('--size', type=float, default=0.30)
ap.add_argument('--model', default='isnet-general-use')
A = ap.parse_args()
im = Image.open(A.inp).convert('RGB'); W, H = im.size
cut = remove(im, session=new_session(A.model))  # RGBA subject
col = tuple(int(A.color[i:i + 2], 16) for i in (0, 2, 4))
F = '/home/user/Filmler/fonts/Anton-Regular.ttf'
lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
lines = A.text.split('|'); fs = int(min(W, H) * A.size)
f = ImageFont.truetype(F, fs)
while max(d.textlength(l, font=f) for l in lines) > W * 0.94: fs -= 4; f = ImageFont.truetype(F, fs)
y = H * A.y
for l in lines: d.text((W / 2, y), l, font=f, fill=col + (255,), anchor='mm'); y += fs * 0.95
shadow = lay.filter(ImageFilter.GaussianBlur(fs * 0.04))
out = im.convert('RGBA'); out.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 0))); out.alpha_composite(shadow.point(lambda v: v // 3) if False else lay)
# subject back on top, with a soft contact shadow
a = cut.getchannel('A').filter(ImageFilter.GaussianBlur(2)); sub = cut.copy(); sub.putalpha(a)
out.alpha_composite(sub)
if A.sub:
    fs2 = int(min(W, H) * 0.045); f2 = ImageFont.truetype('/home/user/Filmler/fonts/Outfit-Bold.ttf', fs2); d2 = ImageDraw.Draw(out); yy = H * 0.62
    for l in A.sub.split('|'): d2.text((W * 0.80, yy), l, font=f2, fill=(255, 255, 255, 255), anchor='lm'); yy += fs2 * 1.3
out.convert('RGB').save(A.out, quality=92); print('ok', A.out)
