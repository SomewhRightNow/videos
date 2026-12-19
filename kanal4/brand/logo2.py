# Logo v3: photoreal Earth + green orbit ring passing behind (top) and in front (bottom). python3 logo2.py
import math, os
from PIL import Image, ImageDraw, ImageFilter
import earth as E                                        # reuses render()/stars()/screen()
D = E.D; S = 800; ss = 4; G = (46, 229, 157)
bg = E.stars(S, S, 220, seed=5)
planet = E.render(S, S, 400, 400, 262, 22, 22, sun=(-0.75, 0.25, 0.62), lights=2.0, atmo=0.05)
base = E.screen(bg, planet).convert('RGBA')
def ring(front):
    L = Image.new('RGBA', (S * ss, S * ss), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = S * ss / 2
    rx, ry, w = 372 * ss, 92 * ss, 13 * ss
    box = [c - rx, c - ry, c + rx, c + ry]
    d.arc(box, 0, 180, fill=G + (255,), width=w) if front else d.arc(box, 180, 360, fill=G + (150,), width=w)
    if front:                                            # small satellite dot on the front arc
        a = math.radians(38); x, y = c + rx * math.cos(a), c + ry * math.sin(a); r = 20 * ss
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 255))
    L = L.rotate(18, resample=Image.BICUBIC, center=(c, c)).resize((S, S), Image.LANCZOS)
    glow = L.filter(ImageFilter.GaussianBlur(10)); out = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    out.alpha_composite(glow); out.alpha_composite(L); return out
# back half first (hidden by the planet), then planet disc on top, then front half
img = Image.alpha_composite(E.screen(bg, Image.new('RGB', (S, S))).convert('RGBA'), ring(False))
disc = Image.new('L', (S, S), 0); ImageDraw.Draw(disc).ellipse([400 - 262, 400 - 262, 400 + 262, 400 + 262], fill=255)
img.paste(base, (0, 0), Image.composite(Image.new('L', (S, S), 255), Image.new('L', (S, S), 0), disc).filter(ImageFilter.GaussianBlur(1)))
# atmosphere glow outside the disc from the base render, screened over
img = Image.fromarray(__import__('numpy').maximum(__import__('numpy').asarray(img.convert('RGB')), __import__('numpy').asarray(base.convert('RGB')) * (1 - __import__('numpy').asarray(disc, 'f')[..., None] / 255) ).astype('uint8')).convert('RGBA')
img = Image.alpha_composite(img, ring(False).point(lambda v: 0) if False else img) if False else img
img.alpha_composite(ring(True))
img.convert('RGB').save(f'{D}/out/logo_v3_800.png')
# circle preview as YouTube shows it
m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).ellipse([0, 0, S, S], fill=255)
pv = Image.new('RGB', (S, S), (255, 255, 255)); pv.paste(img.convert('RGB'), (0, 0), m); pv.resize((200, 200), Image.LANCZOS).save(f'{D}/out/logo_v3_circle_preview.png')
print('ok')
