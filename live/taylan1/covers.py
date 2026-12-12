# Taylan Özgün (433 repost of Tivibu Spor): cover 433's own caption (0-4.6s) and Zlatan photo inset (13.1-15.3s) with our own graphics
import subprocess
from PIL import Image, ImageDraw, ImageFont
R = '/home/user/Filmler'; D = f'{R}/live/taylan1'; W, H = 1440, 2560; S = 4 / 3
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
PLATE = (12, 13, 18); RED = (215, 25, 35); YEL = (255, 214, 0); WHITE = (255, 255, 255)
def box(x0, y0, x1, y1, pad=14): return [int(x0 * S) - pad, int(y0 * S) - pad, int(x1 * S) + pad, int(y1 * S) + pad]
# cover 1: 433 caption box src (110,1475)-(970,1670)
im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); b = [100, 1610, W - 100, 2330]
d.rounded_rectangle(b, 36, fill=PLATE + (255,)); d.rectangle([b[0], b[1] + 30, b[0] + 16, b[3] - 30], fill=RED)
cx = W / 2
d.text((cx, b[1] + 110), 'WAIT… IS THAT', font=fB(110), fill=WHITE, anchor='mm')
d.text((cx, b[1] + 330), 'ZLATAN?!', font=fB(330), fill=YEL, anchor='mm')
d.text((cx, b[1] + 580), "IN TURKEY'S 3RD TIER 😳"[:-2], font=fB(110), fill=WHITE, anchor='mm')
im.save(f'{D}/c1.png')
# cover 2: Zlatan photo inset src (188,1314)-(891,1731)
im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); b = box(188, 1314, 891, 1731)
d.rounded_rectangle(b, 30, fill=PLATE + (255,)); cx = (b[0] + b[2]) / 2
t = 'REPLAY'; f = fO(40); tw = d.textlength(t, font=f)
d.rounded_rectangle([cx - tw / 2 - 26, b[1] + 50, cx + tw / 2 + 26, b[1] + 118], 16, fill=RED); d.text((cx, b[1] + 84), t, font=f, fill=WHITE, anchor='mm')
d.text((cx, b[1] + 250), 'OVERHEAD KICK', font=fB(150), fill=YEL, anchor='mm')
d.text((cx, b[1] + 400), 'FROM OUTSIDE THE BOX', font=fB(96), fill=WHITE, anchor='mm')
im.save(f'{D}/c2.png')
vf = (f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.8:5:5:0.0,eq=contrast=1.04:saturation=1.08[v];'
      f"[v][1:v]overlay=0:0[a];[a][2:v]overlay=0:0:enable='lt(t,4.62)'[b];[b][3:v]overlay=0:0:enable='between(t,13.08,15.32)',format=yuv420p[o]")
out = f'{D}/taylan1_v2.mp4'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{D}/src.mp4', '-i', f'{D}/ov.png', '-i', f'{D}/c1.png', '-i', f'{D}/c2.png',
                '-filter_complex', vf, '-map', '[o]', '-map', '0:a', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k',
                '-c:v', 'libx264', '-preset', 'slow', '-crf', '12', '-minrate', '20M', '-maxrate', '45M', '-bufsize', '90M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-movflags', '+faststart', out], check=True)
print(subprocess.run(['python3', f'{R}/_refs/ffmpeg-skill/scripts/check.py', out, '--platform', 'youtube-shorts'], capture_output=True, text=True).stdout[-400:])
for t in (2, 9, 14, 17): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', out, '-frames:v', '1', '-vf', 'scale=360:-1', f'/dev/shm/t433/v{t}.jpg'])
