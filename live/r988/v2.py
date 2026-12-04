# ROAD TO 1000 series template v1 (user 04.12: 55% viewed / 45% swiped -> fix the first second).
# Cold open = strongest moment (Ronaldo's celebration jump, real speed) -> white flash -> full stands clip.
# Plate: 'ROAD TO 1000' + big 'RONALDO GOAL 988' + progress bar (988/1000, 12 LEFT) + score line. Own counter = our original element.
import json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
D = '/home/user/Filmler/live/r988'; SRC = f'{D}/src.mp4'; OUT = f'{D}/r988_road1000.mp4'
N, GOAL = 988, 1000; CO = (9.5, 10.7)   # cold-open window in the source (celebration jump)
TOP, SCORE = f'RONALDO · GOAL {N}', "AL NASSR 1-0 AL QADSIAH · 61'"
W, H = 1440, 2560; w0, h0 = 576, 768; VY = 625; vh = 1585; VW = round(vh * w0 / h0 / 2) * 2; VX = (W - VW) // 2
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (12, 13, 18); GREY = (190, 192, 200)
im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
d.rounded_rectangle([24, 120, W - 24, 600], 34, fill=PLATE + (255,))
d.text((W / 2, 178), 'ROAD TO 1000 · FROM THE STANDS', font=fO(40), fill=GREY, anchor='mm')
f = fB(170)
while d.textlength(TOP, font=f) > W - 120: f = fB(f.size - 4)
d.text((W / 2, 292), TOP, font=f, fill=WHITE, anchor='mm')
bx0, bx1, by = 90, W - 330, 448   # progress bar: N of 1000
d.rounded_rectangle([bx0, by - 22, bx1, by + 22], 22, fill=(48, 50, 58))
d.rounded_rectangle([bx0, by - 22, bx0 + (bx1 - bx0) * N / GOAL, by + 22], 22, fill=RED)
d.text((bx1 + 30, by), f'{GOAL - N} LEFT', font=fB(84), fill=WHITE, anchor='lm')
d.text((W / 2, 542), SCORE, font=fB(84), fill=WHITE, anchor='mm')
sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 70; ty0 = VY + vh + 40
d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE + (230,))
d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2340
d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
f1 = fB(76); f3 = fB(48); t1, t2 = 'SUBSCRIBE', f"DON'T MISS GOAL {N + 1}"; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; byy = sy + 24
d.ellipse([bx, byy + 6, bx + 48, byy + 54], fill=WHITE); d.rectangle([bx + 3, byy + 31, bx + 45, byy + 54], fill=WHITE); d.rectangle([bx - 5, byy + 50, bx + 53, byy + 58], fill=WHITE); d.ellipse([bx + 17, byy + 56, bx + 31, byy + 68], fill=WHITE)
d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=WHITE)
im.save(f'{D}/ov_road.png')
a, b = CO; dur0 = 15.667
fc = (f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[c];[0:v]trim=0:{dur0},setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.18:color=white[m];'
      f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[ca];[0:a]atrim=0:{dur0},asetpts=PTS-STARTPTS[ma];[c][ca][m][ma]concat=n=2:v=1:a=1[v0][a0];'
      f'color=c=0x0b0c10:s={W}x{H}:r=30[bg];[v0]scale={VW}:{vh}:flags=lanczos,unsharp=5:5:0.5[v];[bg][v]overlay={VX}:{VY}:shortest=1[bb];[bb][1:v]overlay=0:0,format=yuv420p[o]')
T = (b - a) + dur0
fa = f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[ca];[0:a]atrim=0:{dur0},asetpts=PTS-STARTPTS[ma];[ca][ma]concat=n=2:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[an]'
lj = subprocess.run(['ffmpeg', '-hide_banner', '-i', SRC, '-filter_complex', fa, '-map', '[an]', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(lj[lj.rfind('{'):lj.rfind('}') + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-i', f'{D}/ov_road.png', '-filter_complex', fc + f';[a0]{ln},aresample=48000[an]', '-map', '[o]', '-map', '[an]', '-t', f'{T:.3f}',
                '-c:v', 'libx264', '-preset', 'slow', '-crf', '12', '-minrate', '20M', '-maxrate', '45M', '-bufsize', '90M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', OUT], check=True)
print('OUT', OUT, round(T, 2))
