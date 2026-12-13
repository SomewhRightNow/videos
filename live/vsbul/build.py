# 'EVERYONE vs AL-BULAYHI' (user 13.12 'attığımı yap'; source TikTok @misterfoot02 edit, user accepted risk):
# their top caption ('OTHER VS AL BULAYHI' / 'RONALDO VS AL BULAYHI' + broadcast clocks) under our opaque plate; skull emoji (51.6-52.95s) under our chip; their song replaced by Kevin MacLeod 'Investigations'.
import subprocess
from PIL import Image, ImageDraw, ImageFont
R = '/home/user/Filmler'; D = f'{R}/live/vsbul'; SRC = '/dev/shm/ts/tt.mp4'; MUS = f'{R}/_music/Investigations.mp3'
W, H = 1440, 2560; VW, VH, VY = 1440, 1920, 330; S = VW / 1080; T = 59.0
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
PLATE = (12, 13, 18); RED = (215, 25, 35); YEL = (255, 214, 0); WHITE = (255, 255, 255)
def fit(d, t, f0, w):
    f = fB(f0)
    while d.textlength(t, font=f) > w: f = fB(f.size - 4)
    return f
im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
d.rounded_rectangle([24, 150, W - 24, 565], 34, fill=PLATE + (255,))
d.text((W / 2, 205), 'WORLD CUP · CLUB WORLD CUP · SAUDI PRO LEAGUE', font=fO(36), fill=(190, 192, 200), anchor='mm')
t = 'EVERYONE vs AL-BULAYHI'; d.text((W / 2, 340), t, font=fit(d, t, 160, W - 120), fill=WHITE, anchor='mm')
t = 'MESSI · SON · LEWANDOWSKI · RONALDO'; d.text((W / 2, 475), t, font=fit(d, t, 84, W - 120), fill=YEL, anchor='mm')
sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 70; ty0 = 585
d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE + (230,))
d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2370
d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
f1 = fB(76); f3 = fB(48); t1, t2 = 'SUBSCRIBE', 'NEVER MISS A MOMENT'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; byy = sy + 24
d.ellipse([bx, byy + 6, bx + 48, byy + 54], fill=WHITE); d.rectangle([bx + 3, byy + 31, bx + 45, byy + 54], fill=WHITE); d.rectangle([bx - 5, byy + 50, bx + 53, byy + 58], fill=WHITE); d.ellipse([bx + 17, byy + 56, bx + 31, byy + 68], fill=WHITE)
d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=YEL)
im.save(f'{D}/ov.png')
im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)   # chip over their skull emoji, src (390,975)-(645,1275)
b = [int(370 * S), VY + int(960 * S), int(665 * S), VY + int(1290 * S)]
d.rounded_rectangle(b, 28, fill=PLATE + (255,)); d.rectangle([b[0], b[1] + 20, b[0] + 12, b[3] - 20], fill=RED)
cx = (b[0] + b[2]) / 2; d.text((cx, b[1] + 130), 'ZIYECH', font=fB(110), fill=WHITE, anchor='mm'); d.text((cx, b[1] + 290), 'vs AL-BULAYHI', font=fit(d, 'vs AL-BULAYHI', 90, b[2] - b[0] - 40), fill=YEL, anchor='mm')
im.save(f'{D}/chip.png')
vf = (f'color=c=0x0b0c10:s={W}x{H}:r=30:d={T}[bg];[0:v]trim=0:{T},setpts=PTS-STARTPTS,fps=30,scale={VW}:{VH}:flags=lanczos,unsharp=5:5:0.4[v];[bg][v]overlay=0:{VY}[b];'
      f"[b][1:v]overlay=0:0[c];[c][2:v]overlay=0:0:enable='between(t,51.6,52.96)',format=yuv420p[o];"
      f'[3:a]atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=out:st={T - 1.5}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]')
out = f'{D}/vsbul.mp4'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-i', f'{D}/ov.png', '-i', f'{D}/chip.png', '-i', MUS, '-filter_complex', vf, '-map', '[o]', '-map', '[a]', '-t', str(T),
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-maxrate', '40M', '-bufsize', '80M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out], check=True)
print(subprocess.run(['python3', f'{R}/_refs/ffmpeg-skill/scripts/check.py', out, '--platform', 'youtube-shorts'], capture_output=True, text=True).stdout[-260:])
for t in (1, 20, 45, 52, 56): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', out, '-frames:v', '1', '-vf', 'scale=300:-1', f'/dev/shm/ts/q{t}.jpg'])
