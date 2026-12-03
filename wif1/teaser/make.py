# ~30 s SUMMARY of the vertical What If #1 (key lines across the whole story) + end card pointing to the full video.
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
SRC = '../out/What If Kolo Muani Scored.mp4'; CARD = 3.0
# (start, end) of lines s01 s02 s04 s06 s07 s08 s09 from lines.json
SEG = [(0.0, 5.41), (5.41, 8.56), (9.27, 12.34), (16.24, 18.26), (18.26, 23.54), (26.72, 31.66), (36.54, 40.78), (45.23, 48.89)]
CUT = sum(b - a for a, b in SEG)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '48.5', '-i', SRC, '-frames:v', '1', 'last.png'], check=True)
im = Image.open('last.png').convert('RGB').filter(ImageFilter.GaussianBlur(18)); im = ImageEnhance.Brightness(im).enhance(0.35)
d = ImageDraw.Draw(im); W = im.width; YEL = (255, 214, 0); WH = (255, 255, 255)
d.rounded_rectangle([W / 2 - 300, 760, W / 2 + 300, 850], 20, fill=(124, 58, 237)); d.text((W / 2, 805), 'WHAT IF...?', font=fB(80), fill=WH, anchor='mm')
d.text((W / 2, 1010), 'THE FULL STORY', font=fB(150), fill=WH, anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0))
d.text((W / 2, 1230), 'IS ON', font=fB(150), fill=WH, anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0))
d.text((W / 2, 1400), 'OUR CHANNEL', font=fB(170), fill=YEL, anchor='mm', stroke_width=8, stroke_fill=(0, 0, 0))
d.text((W / 2, 1590), 'tap the link below  ↓', font=fO(64), fill=WH, anchor='mm')
d.text((W / 2, 1700), '@somewhrightnow', font=fO(56), fill=(220, 220, 228), anchor='mm')
im.save('card.png')
v = ''.join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={b-a-0.05}:d=0.05[a{i}];" for i, (a, b) in enumerate(SEG))
n = len(SEG)
fc = (v + f"[1:v]loop=-1:1:0,trim=0:{CARD},setpts=PTS-STARTPTS,fps=30,format=yuv420p,fade=in:0:6[vc];"
      f"[0:a]atrim=48.89,asetpts=PTS-STARTPTS,apad,atrim=0:{CARD},afade=t=out:st=0.6:d={CARD - 0.6}[ac];"
      + ''.join(f"[v{i}][a{i}]" for i in range(n)) + f"[vc][ac]concat=n={n + 1}:v=1:a=1[v][a0];[a0]loudnorm=I=-14:TP=-1.5[au]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-i', 'card.png', '-filter_complex', fc, '-map', '[v]', '-map', '[au]', '-r', '30',
                '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-crf', '12', '-minrate', '20M', '-maxrate', '45M', '-bufsize', '60M',
                '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k',
                '-movflags', '+faststart', '../out/What If Kolo Muani - Summary.mp4'], check=True)
