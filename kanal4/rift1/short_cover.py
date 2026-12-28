# covers for the sunken-island Short (1080x1920 jpg): main = first frame of the video; alternative = before / now split
import os, sys, subprocess, numpy as np
os.environ['PREVIEW'] = 'x'; import short as S
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
O = '/tmp/claude-0/s/785881050587/scratchpad/riftshort'; os.makedirs(O, exist_ok=True)
def fr(c, t): r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', f'{S.SRCD}/s_{c}.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; return np.frombuffer(r, np.uint8).reshape(2560, 1440, 3)
Image.fromarray(S.compose(fr('swallow', 0), 0.)).resize((1080, 1920), Image.LANCZOS).save(f'{O}/kapak_ana.jpg', quality=93)
a = Image.fromarray(fr('rewind', 3.8)); b = ImageEnhance.Brightness(Image.fromarray(fr('dark', 1.2))).enhance(.95)
im = Image.new('RGBA', (1440, 2560)); im.paste(a.crop((0, 560, 1440, 1840)), (0, 0)); im.paste(b.crop((0, 620, 1440, 1900)), (0, 1280)); d = ImageDraw.Draw(im); d.rectangle([0, 1272, 1440, 1288], fill=(255, 178, 32, 255))
o = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(o)
for tx, y, z, col in (('BEFORE', 250, 210, S.W3), ('NOW', 1560, 210, S.W3), ('900 M DOWN', 2230, S.fit('900 M DOWN', 250), S.AMBER)): d.text((720, y), tx, font=S.FB(z), fill=col + (255,), anchor='ms', stroke_width=13, stroke_fill=(0, 0, 0, 255))
im.alpha_composite(S.shadow(o)); im.convert('RGB').resize((1080, 1920), Image.LANCZOS).save(f'{O}/kapak_alternatif.jpg', quality=93); print('covers ok')
