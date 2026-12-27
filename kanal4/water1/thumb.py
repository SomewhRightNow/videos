# thumbnail: own Blender cubes (scene 'row') + NASA black hole; values rise left to right, last cell boxed
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
W, H = 2560, 1440; F = '/home/user/Filmler/fonts/'; f = lambda n, z: ImageFont.truetype(F + n, z)
im = Image.open('/dev/shm/water1/bl/row/f_0000.jpg').convert('RGB').resize((W, H), Image.LANCZOS); im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.3)).enhance(1.12).convert('RGBA')
r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '12.6', '-i', '/dev/shm/water1/src/app.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
b = Image.frombytes('RGB', (1920, 1080), r).crop((420, 120, 1500, 860)).resize((610, 418), Image.LANCZOS); m = Image.new('L', b.size, 0); ImageDraw.Draw(m).ellipse([20, 20, 600, 405], fill=255); m = m.filter(ImageFilter.GaussianBlur(34)); BX, BY = 1880, 790
dk = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(dk).rounded_rectangle([1855, 520, 2505, 1300], 40, fill=(0, 1, 4, 246)); im.alpha_composite(dk)
lay = Image.new('RGB', (W, H)); lay.paste(b, (BX, BY), m); im = Image.merge('RGBA', (*ImageChops.screen(im.convert('RGB'), lay).split(), im.split()[3]))
t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
z = 300
while d.textlength('NEVER STOP CRUSHING', font=f('BigShoulders-Bold.ttf', z)) > 2300: z -= 4
d.text((W / 2, 330), 'NEVER STOP CRUSHING', font=f('BigShoulders-Bold.ttf', z), fill=(255, 255, 255, 255), anchor='ms', stroke_width=16, stroke_fill=(0, 0, 0, 255))
for x, y, v, u, c in ((447, 560, '1', 'ATM', (150, 225, 255)), (1040, 640, '10,000', 'ATM', (255, 255, 255)), (1560, 712, '1 MILLION', 'ATM', (255, 170, 60)), (2180, 690, '???', '', (255, 90, 60))):
    d.text((x, y), v, font=f('Outfit-Bold.ttf', 150 if v == '???' else 128 if len(v) < 8 else 104), fill=c + (255,), anchor='ms', stroke_width=10, stroke_fill=(0, 0, 0, 255)); u and d.text((x, y + 74), u, font=f('Outfit-Bold.ttf', 60), fill=(215, 225, 235, 255), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, 255))
d.rounded_rectangle([1855, 520, 2505, 1300], 40, outline=(255, 110, 30, 255), width=16)
for x, y in ((770, 985), (1300, 1010), (1775, 1010)): d.polygon([(x - 40, y - 14), (x + 6, y - 14), (x + 6, y - 44), (x + 58, y), (x + 6, y + 44), (x + 6, y + 14), (x - 40, y + 14)], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255))
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(t.split()[3].filter(ImageFilter.GaussianBlur(24)).point(lambda v: int(v * .85))); im.alpha_composite(sh, (0, 10)); im.alpha_composite(t)
im.convert('RGB').resize((1280, 720), Image.LANCZOS).save('/dev/shm/water1/out/thumb_water1.jpg', quality=93); print('thumb ok')
