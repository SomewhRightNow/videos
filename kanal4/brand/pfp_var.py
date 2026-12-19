# 4 W-monogram profile photo variants. python3 pfp_var.py -> out/pfp_V1..V4_800.png + out/pfp_variants_sheet.jpg
import math, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import earth as E
D = E.D; S = 800; F = '/home/user/Filmler/fonts'; G = (46, 229, 157)
def font(sz, w='Bold'): f = ImageFont.truetype(f'{F}/Cinzel-VF.ttf', sz); f.set_variation_by_name(w); return f
def wmask(sz, dy=0, w='Bold'):
    m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).text((S / 2, S / 2 + dy), 'W', font=font(sz, w), fill=255, anchor='mm'); return m
def metal(top=(255, 255, 255), bot=(165, 178, 196), a=0.2, b=0.75):
    g = np.linspace(0, 1, S)[:, None]; t, bo = np.array(top), np.array(bot)
    return Image.fromarray(np.repeat((t + (bo - t) * np.clip((g - a) / (b - a), 0, 1))[:, None, :], S, 1).astype(np.uint8))
def shadow(img, m, r=14, k=0.8): img.paste((0, 0, 0), (0, 0), m.filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * k)))

# V1: the W is cut out of the photoreal Earth (Earth seen THROUGH the letter), thin silver outline, deep navy bg
bg = Image.new('RGB', (S, S), (6, 10, 20)); v1 = bg.convert('RGBA')
earth = E.render(S, S, 400, 380, 330, 20, 15, sun=(-0.6, 0.35, 0.72), lights=2.0, atmo=0.0)
m = wmask(560, -10); shadow(v1, m, 18, 0.9)
v1.paste(earth, (0, 0), m)
edge = m.filter(ImageFilter.MaxFilter(7)); ring = Image.fromarray((np.asarray(edge, 'f') - np.asarray(m, 'f')).clip(0, 255).astype(np.uint8))
v1.paste((215, 222, 232), (0, 0), ring)
ImageDraw.Draw(v1).line([(290, 690), (510, 690)], fill=G, width=8)
v1.convert('RGB').save(f'{D}/out/pfp_V1_800.png')

# V2: premium badge — thin double silver circle, metallic W, green arc segment like an orbit, starfield
v2 = E.stars(S, S, 140, seed=21).convert('RGBA'); d = ImageDraw.Draw(v2)
for r, w, c in ((352, 5, (200, 208, 220)), (330, 2, (120, 130, 145))): d.ellipse([400 - r, 400 - r, 400 + r, 400 + r], outline=c, width=w)
d.arc([400 - 352, 400 - 352, 400 + 352, 400 + 352], 200, 290, fill=G, width=10)
m = wmask(470, -6); shadow(v2, m); v2.paste(metal(), (0, 0), m)
v2.convert('RGB').save(f'{D}/out/pfp_V2_800.png')

# V3: W standing on the Earth's horizon at sunrise — sun bursts between the strokes
v3 = E.stars(S, S, 150, seed=33)
pl = E.render(S, S, 400, 620 + 1100, 1100, -60, 20, sun=(0.0, 0.55, -0.83), lights=1.5, atmo=0.02, exposure=1.2)
v3 = E.screen(v3, pl)
gl = Image.new('RGB', (S, S), 0); gd = ImageDraw.Draw(gl)
for r, c in ((330, 40), (170, 110), (70, 230)): gd.ellipse([400 - r * 1.6, 610 - r * 0.45, 400 + r * 1.6, 610 + r * 0.45], fill=(c, int(c * 0.9), int(c * 0.7)))
v3 = E.screen(v3, gl.filter(ImageFilter.GaussianBlur(40))).convert('RGBA')
m = wmask(470, -60); shadow(v3, m); v3.paste(metal(), (0, 0), m)
v3.convert('RGB').save(f'{D}/out/pfp_V3_800.png')

# V4: modern flat — brand-green field, dark navy W, white orbit dot; reads at any size
v4 = Image.new('RGBA', (S, S), G + (255,)); d = ImageDraw.Draw(v4)
m = wmask(500, -10); v4.paste((8, 14, 28), (0, 0), m)
R = Image.new('RGBA', (S * 4, S * 4), (0, 0, 0, 0)); rd = ImageDraw.Draw(R); c = S * 2
rd.ellipse([c - 1340, c - 330, c + 1340, c + 330], outline=(8, 14, 28, 255), width=40)
x, y = c + 1340 * math.cos(math.radians(-25)), c + 330 * math.sin(math.radians(-25)); rd.ellipse([x - 70, y - 70, x + 70, y + 70], fill=(255, 255, 255, 255))
R = R.rotate(-14, resample=Image.BICUBIC, center=(c, c)).resize((S, S), Image.LANCZOS)
cut = m.copy(); ImageDraw.Draw(cut).rectangle([0, S // 2 + 10, S, S], fill=0)
Ra = np.asarray(R).copy(); Ra[..., 3] = (Ra[..., 3] * (1 - np.asarray(cut.filter(ImageFilter.MaxFilter(15)), 'f') / 255)).astype(np.uint8)
v4.alpha_composite(Image.fromarray(Ra)); v4.convert('RGB').save(f'{D}/out/pfp_V4_800.png')

# contact sheet with YouTube-style circle crops + numbers
sheet = Image.new('RGB', (4 * 420 + 20, 470), (245, 246, 248)); sd = ImageDraw.Draw(sheet); fl = ImageFont.truetype(f'{F}/Outfit-Bold.ttf', 34)
cm = Image.new('L', (400, 400), 0); ImageDraw.Draw(cm).ellipse([0, 0, 400, 400], fill=255)
for k in range(4):
    im = Image.open(f'{D}/out/pfp_V{k + 1}_800.png').resize((400, 400), Image.LANCZOS); sheet.paste(im, (20 + k * 420, 20), cm)
    sd.text((220 + k * 420, 445), f'V{k + 1}', font=fl, fill=(30, 30, 40), anchor='mm')
sheet.save(f'{D}/out/pfp_variants_sheet.jpg', quality=92); print('ok')
