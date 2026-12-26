# YouTube thumbnail 1280x720 (rendered 2x): rocket on crawler, giant "1 MPH", red label. Bottom-right kept clear for the duration badge.
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W, H = 2560, 1440; F = '/home/user/Filmler/fonts/'
r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '216', '-i', '/dev/shm/crawl1/src/broll.mp4', '-frames:v', '1', '-vf', f'scale={W}:{H}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
im = Image.frombytes('RGB', (W, H), r); im = ImageEnhance.Color(im).enhance(1.35); im = ImageEnhance.Contrast(im).enhance(1.12); im = ImageEnhance.Brightness(im).enhance(1.08)
bg = im.resize((int(W * 1.32), int(H * 1.32)), Image.LANCZOS); im = bg.crop((0, 190, W, 190 + H))   # scale up + crop left-aligned: rocket moves right of the text
im = im.convert('RGBA'); g = Image.new('L', (W, 1)); g.putdata([int(150 * max(0, 1 - x / 1300)) for x in range(W)]); im.alpha_composite(Image.merge('RGBA', (*[Image.new('L', (W, H), v) for v in (4, 8, 18)], g.resize((W, H)))))
f = lambda n, z: ImageFont.truetype(F + n, z); t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
d.text((90, 600), '1 MPH', font=f('BigShoulders-Bold.ttf', 560), fill=(255, 200, 24, 255), anchor='ls', stroke_width=26, stroke_fill=(0, 0, 0, 255))
d.text((100, 815), 'TO THE MOON?', font=f('BigShoulders-Bold.ttf', 230), fill=(255, 255, 255, 255), anchor='ls', stroke_width=18, stroke_fill=(0, 0, 0, 255))
d.rounded_rectangle([90, 890, 980, 1050], 26, fill=(222, 28, 36, 255)); d.text((535, 970), 'BUILT IN 1965', font=f('Outfit-Bold.ttf', 104), fill=(255, 255, 255, 255), anchor='mm')
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(t.split()[3].filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .8))); im.alpha_composite(sh, (0, 12)); im.alpha_composite(t)
im.convert('RGB').resize((1280, 720), Image.LANCZOS).save('out/thumb_crawl1.jpg', quality=93); print('thumb ok')
