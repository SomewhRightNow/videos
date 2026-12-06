# c04: fill the blank glowing scoreboard with the real score (Norway 12-0 Honduras, U20 World Cup 2019, Haaland 9 goals); people stay in front (rembg human matte).
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from rembg import remove, new_session
F = '/home/user/Filmler/fonts/'
im = Image.open('/home/user/gpu-hm1/out/up/c04.jpg').convert('RGB'); im = im.resize((2560, 1472), Image.LANCZOS); W, H = im.size
import cv2
a = np.asarray(im).copy(); hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV)
g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(np.int16); med = cv2.medianBlur(a, 41)
shirt = (med[..., 0] > 85) & (med[..., 1] < 65) & (med[..., 2] < 75)
m = (((g - cv2.medianBlur(g.astype(np.uint8), 41)) > 18) & shirt).astype(np.uint8); m[:int(0.55 * H)] = 0
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
for j in range(1, n):
    if st[j, 4] > 2500 or st[j, 4] < 25: m[lab == j] = 0
m = cv2.dilate(m, np.ones((7, 7), np.uint8))
im = Image.fromarray(cv2.inpaint(a, m * 255, 9, cv2.INPAINT_TELEA)); Image.fromarray(m * 255).save('/home/user/Filmler/hm1/prep/swoosh_mask.png')
cut = remove(im, session=new_session('u2net_human_seg'))
x0, y0, x1, y1 = int(0.345 * W), int(0.165 * H), int(0.687 * W), int(0.47 * H); cy1 = int(0.35 * H)
lay = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(lay)
d.rounded_rectangle([x0, y0, x1, y1], 18, fill=(10, 14, 30, 255), outline=(255, 236, 200, 255), width=10)
bw = x1 - x0; bh = cy1 - y0
fA = lambda s: ImageFont.truetype(F + 'Anton-Regular.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
d.text((x0 + bw / 2, y0 + bh * 0.14), 'U-20 WORLD CUP · 2019', font=fO(int(bh * 0.13)), fill=(255, 214, 10, 255), anchor='mm')
fl = int(bh * 0.28)
for k, (tid, nm, xx) in enumerate([(464, 'NORWAY', 0.2), (215, 'HONDURAS', 0.8)]):
    f = Image.open(f'/home/user/Filmler/hm1/crests/{tid}.png').convert('RGBA'); bb = f.getbbox(); f = f.crop(bb); f = f.resize((int(fl * f.width / f.height), fl), Image.LANCZOS)
    lay.alpha_composite(f, (int(x0 + bw * xx - f.width / 2), int(y0 + bh * 0.3)))
    d.text((x0 + bw * xx, y0 + bh * 0.8), nm, font=fA(int(bh * 0.14)), fill=(235, 238, 245, 255), anchor='mm')
d.text((x0 + bw / 2, y0 + bh * 0.56), '12–0', font=fA(int(bh * 0.5)), fill=(255, 255, 255, 255), anchor='mm')
glow = lay.filter(ImageFilter.GaussianBlur(20)); out = im.convert('RGBA'); out.alpha_composite(Image.eval(glow, lambda v: v // 2)); out.alpha_composite(lay)
a = cut.getchannel('A').filter(ImageFilter.GaussianBlur(1.5)); cut.putalpha(a); out.alpha_composite(cut)
out.convert('RGB').save('/home/user/Filmler/hm1/prep/c04.jpg', quality=94); out.convert('RGB').resize((1280, 736)).save('/home/user/Filmler/hm1/prep/c04_s.jpg')
