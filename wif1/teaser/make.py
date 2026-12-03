# 26 s teaser of the vertical What If #1: hook up to "France champions again", then end card pointing to the full video.
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
SRC = '../out/What If Kolo Muani Scored.mp4'; CUT = 23.45; CARD = 3.0
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '23.0', '-i', SRC, '-frames:v', '1', 'last.png'], check=True)
im = Image.open('last.png').convert('RGB').filter(ImageFilter.GaussianBlur(18)); im = ImageEnhance.Brightness(im).enhance(0.35)
d = ImageDraw.Draw(im); W = im.width; YEL = (255, 214, 0); WH = (255, 255, 255)
d.rounded_rectangle([W / 2 - 300, 760, W / 2 + 300, 850], 20, fill=(124, 58, 237)); d.text((W / 2, 805), 'WHAT IF...?', font=fB(80), fill=WH, anchor='mm')
d.text((W / 2, 1010), 'AND MESSI?', font=fB(200), fill=WH, anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0))
d.text((W / 2, 1230), 'WATCH THE', font=fB(150), fill=WH, anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0))
d.text((W / 2, 1400), 'FULL VIDEO', font=fB(170), fill=YEL, anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0))
d.text((W / 2, 1590), 'tap the link below  ↓', font=fO(64), fill=WH, anchor='mm')
d.text((W / 2, 1700), '@somewhrightnow', font=fO(56), fill=(220, 220, 228), anchor='mm')
im.save('card.png')
fc = (f"[0:v]trim=0:{CUT},setpts=PTS-STARTPTS[a];[1:v]loop=-1:1:0,trim=0:{CARD},setpts=PTS-STARTPTS,fps=30,format=yuv420p,"
      f"fade=in:0:6[b];[a][b]concat=n=2:v=1:a=0[v];[0:a]atrim=0:{CUT + CARD},afade=t=out:st={CUT + 0.6}:d={CARD - 0.6},loudnorm=I=-14:TP=-1.5[au]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-i', 'card.png', '-filter_complex', fc, '-map', '[v]', '-map', '[au]', '-r', '30',
                '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-crf', '12', '-minrate', '20M', '-maxrate', '45M', '-bufsize', '60M',
                '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k',
                '-movflags', '+faststart', '../out/What If Kolo Muani - Teaser 26s.mp4'], check=True)
