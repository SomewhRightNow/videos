# main thumbnail (rule 27.12: a cover asks a question and never shows the answer): glass of water | the SAME water as a black burning cube
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, os
W, H = 2560, 1440; F = '/home/user/Filmler/fonts/'; f = lambda n, z: ImageFont.truetype(F + n, z); B = '/dev/shm/water1/bl/'
fr = lambda d, i: Image.open(f'{B}{d}/{sorted(os.listdir(B + d))[i]}').convert('RGB')
def grade(im, sat, con, br=1.0): return ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(sat)).enhance(con)).enhance(br)
# right: cube, pushed down so the headline has air above it
c = grade(fr('black', 6).resize((2150, 1209), Image.LANCZOS), 1.45, 1.18, 1.18); im = Image.new('RGB', (W, H), (6, 6, 9)); CX, CY = 640, 340
top = c.crop((0, 0, 2150, 6)).resize((2150, CY + 2)); im.paste(top.filter(ImageFilter.GaussianBlur(30)), (CX, 0)); im.paste(c, (CX, CY))
# left: glass panel with slanted edge
g = grade(fr('glass', 4).resize((2560, 1440), Image.LANCZOS), 1.35, 1.12, 1.35).resize((2300, 1294), Image.LANCZOS); GX = -290 - 180; GY = 230
left = Image.new('RGB', (W, H), (8, 60, 100)); left.paste(g.crop((0, 0, 2300, 4)).resize((2300, GY + 2)), (GX, 0)); left.paste(g, (GX, GY))
m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([(0, 0), (1120, 0), (900, H), (0, H)], fill=255); im.paste(left, (0, 0), m)
im = im.convert('RGBA'); t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(t); d.line([(1120, -10), (900, H + 10)], fill=(255, 255, 255, 255), width=16)
d.text((70, 320), 'WATER', font=f('BigShoulders-Bold.ttf', 282), fill=(255, 255, 255, 255), anchor='ls', stroke_width=16, stroke_fill=(0, 0, 0, 255))
d.text((1185, 320), 'STILL WATER', font=f('BigShoulders-Bold.ttf', 282), fill=(255, 214, 40, 255), anchor='ls', stroke_width=16, stroke_fill=(0, 0, 0, 255))
# squeeze arrow crossing the divide
ax, ay = 1010, 860; d.polygon([(ax - 190, ay - 62), (ax + 40, ay - 62), (ax + 40, ay - 150), (ax + 220, ay), (ax + 40, ay + 150), (ax + 40, ay + 62), (ax - 190, ay + 62)], fill=(255, 214, 40, 255), outline=(0, 0, 0, 255), width=12)
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(t.split()[3].filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .85))); im.alpha_composite(sh, (0, 12)); im.alpha_composite(t)
im.convert('RGB').resize((1280, 720), Image.LANCZOS).save('/dev/shm/water1/out/thumb_water1_A.jpg', quality=93); print('A ok')
