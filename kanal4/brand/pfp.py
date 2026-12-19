# Profile photo option B: metallic Cinzel "W" monogram inside a green orbit ring, over the photoreal Earth's night limb.
import math, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import earth as E
D = E.D; S = 800; ss = 4; G = (46, 229, 157); F = '/home/user/Filmler/fonts'
bg = E.stars(S, S, 160, seed=9)
planet = E.render(S, S, 400, 640 + 900, 1000, -55, 20, sun=(0.55, 0.45, -0.70), lights=1.6, atmo=0.018, exposure=1.15).filter(ImageFilter.GaussianBlur(1.2))
img = E.screen(bg, planet).convert('RGBA')
# W monogram with metallic gradient
f = ImageFont.truetype(f'{F}/Cinzel-VF.ttf', 430); f.set_variation_by_name('Bold')
m = Image.new('L', (S, S), 0); md = ImageDraw.Draw(m); md.text((S / 2, S / 2 - 40), 'W', font=f, fill=255, anchor='mm')
g = np.linspace(0, 1, S)[:, None]; top, bot = np.array([255, 255, 255]), np.array([170, 182, 200])
grad = Image.fromarray(np.repeat((top + (bot - top) * np.clip((g - 0.25) / 0.5, 0, 1))[:, None, :], S, 1).astype(np.uint8))
sh = m.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.8)); img.paste((0, 0, 0), (0, 0), sh)
img.paste(grad, (0, 0), m)
# green orbit ring: back half behind the letter is skipped (letter is flat), draw full tilted ring with a gap under the letter strokes
R = Image.new('RGBA', (S * ss, S * ss), (0, 0, 0, 0)); rd = ImageDraw.Draw(R); c = S * ss / 2
rx, ry, w = 350 * ss, 96 * ss, 12 * ss; rd.ellipse([c - rx, c - ry + 10 * ss, c + rx, c + ry + 10 * ss], outline=G + (255,), width=w)
a = math.radians(-30); x, y = c + rx * math.cos(a), c + 10 * ss + ry * math.sin(a); r = 19 * ss
rd.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 255))
R = R.rotate(-14, resample=Image.BICUBIC, center=(c, c)).resize((S, S), Image.LANCZOS)
# ring passes BEHIND the W on its upper arc: hide ring pixels covered by the letter in the top half
cut = m.copy(); ImageDraw.Draw(cut).rectangle([0, S // 2 + 10, S, S], fill=0)
Ra = np.asarray(R).copy(); Ra[..., 3] = (Ra[..., 3] * (1 - np.asarray(cut, 'f') / 255)).astype(np.uint8); R = Image.fromarray(Ra)
img.alpha_composite(R.filter(ImageFilter.GaussianBlur(8))); img.alpha_composite(R)
img.convert('RGB').save(f'{D}/out/pfp_B_800.png')
print('ok')
