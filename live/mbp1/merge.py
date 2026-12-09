# Arsenal 0-2 Real Madrid (09.12.2026 UCL): two stands clips (TekkerzFoot) merged, Deniz Gül template.
# Per-clip top plate (scorer + running score); own SCORERS card covers the source's fixed watermark + sponsor sticker.
import json, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
R = '/home/user/Filmler'; T = '/dev/shm/mbp1'
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (12, 13, 18); W, H = 1440, 2560
CLIPS = [('s1.mp4', "MBAPPÉ · 2'", 'ARSENAL 0-1 REAL MADRID', [("2'", 'MBAPPÉ')]),
         ('s2.mp4', "DIOMANDE · 4'", 'ARSENAL 0-2 REAL MADRID', [("2'", 'MBAPPÉ'), ("4'", 'DIOMANDE')])]
PROMISE = 'NEVER MISS A GOAL'

def overlay(top, bottom, scorers, path):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([24, 150, W - 24, 520], 34, fill=PLATE + (235,))
    d.text((W / 2, 205), 'FROM THE STANDS', font=fO(40), fill=(190, 192, 200), anchor='mm')
    f = fB(160)
    while d.textlength(top, font=f) > W - 120: f = fB(f.size - 4)
    d.text((W / 2, 335), top, font=f, fill=WHITE, anchor='mm')
    f2 = fB(96)
    while d.textlength(bottom, font=f2) > W - 120: f2 = fB(f2.size - 4)
    d.text((W / 2, 455), bottom, font=f2, fill=WHITE, anchor='mm')
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 70; ty0 = 540
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE + (230,))
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    # SCORERS card over the source watermark (x 440-890, y 1890-2010) + sponsor sticker (x 496-896, y 2106-2210)
    cx0, cy0, cx1, cy1 = 420, 1866, 920, 2234
    d.rounded_rectangle([cx0, cy0, cx1, cy1], 30, fill=PLATE + (255,), outline=RED, width=4)
    d.text(((cx0 + cx1) / 2, cy0 + 44), 'REAL MADRID GOALS', font=fO(32), fill=(190, 192, 200), anchor='mm')
    d.line([cx0 + 40, cy0 + 80, cx1 - 40, cy0 + 80], fill=RED, width=3)
    n3 = len(scorers) > 2; sp, y0, fs_, r_ = (72, 124, 58, 18) if n3 else (96, 140, 74, 22)
    for i, (mn, nm) in enumerate(scorers):
        y = cy0 + y0 + i * sp
        d.ellipse([cx0 + 44, y - r_, cx0 + 44 + 2 * r_, y + r_], fill=WHITE)            # ball dot
        d.text((cx0 + 106, y), mn, font=fB(fs_), fill=RED, anchor='lm')
        d.text((cx0 + 206, y), nm, font=fB(min(64, fs_)), fill=WHITE, anchor='lm')
    d.text(((cx0 + cx1) / 2, cy1 - 34), 'EMIRATES STADIUM', font=fO(28), fill=(150, 152, 160), anchor='mm')
    pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2370
    d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1 = 'SUBSCRIBE'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(PROMISE, font=f3)) / 2, sy + 96), PROMISE, font=f3, fill=(255, 214, 10))
    im.save(path)

durs = []
for i, (src, top, bot, sc) in enumerate(CLIPS):
    overlay(top, bot, sc, f'{T}/ov{i}.png')
    durs.append(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{T}/{src}'], capture_output=True, text=True).stdout))
X = 0.3; off = durs[0] - X; total = durs[0] + durs[1] - X
base = ',scale=1440:2560:force_original_aspect_ratio=increase:flags=lanczos,crop=1440:2560,setsar=1,fps=60,hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.8:5:5:0.0,eq=contrast=1.04:saturation=1.08'
vg = (f'[0:v]settb=AVTB{base}[a0];[a0][2:v]overlay=0:0[va];[1:v]settb=AVTB{base}[b0];[b0][3:v]overlay=0:0[vb];'
      f'[va][vb]xfade=transition=fadewhite:duration={X}:offset={off:.3f},format=yuv420p[o];'
      f'[0:a]aresample=48000[x0];[1:a]aresample=48000[x1];[x0][x1]acrossfade=d={X}[am]')
ins = ['-i', f'{T}/s1.mp4', '-i', f'{T}/s2.mp4', '-i', f'{T}/ov0.png', '-i', f'{T}/ov1.png']
lj = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{T}/s1.mp4', '-i', f'{T}/s2.mp4', '-filter_complex',
                     f'[0:a]aresample=48000[x0];[1:a]aresample=48000[x1];[x0][x1]acrossfade=d={X},loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[a]',
                     '-map', '[a]', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(lj[lj.rfind('{'):lj.rfind('}') + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
out = f'{T}/mbp1.mp4'
subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', vg + f';[am]{ln}[ao]', '-map', '[o]', '-map', '[ao]', '-ar', '48000',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-maxrate', '45M', '-bufsize', '90M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', out], check=True)
print('total', round(total, 2))
