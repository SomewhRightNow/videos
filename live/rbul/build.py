# Ronaldo vs Al-Bulayhi (12.12 Al Nassr - Al Shabab): two stands clips. A = handshake (@WLV_S1, 0-14s), B = on-pitch face-off (Thmanyah, 0-11.3s, ad cut)
import subprocess
from PIL import Image, ImageDraw, ImageFont
R = '/home/user/Filmler'; D = f'{R}/live/rbul'; W, H = 1440, 2560; S = 4 / 3
A, B = '/dev/shm/rbul_a.mp4', '/dev/shm/rbul_b.mp4'; DA, DB = 14.0, 11.3; T = DA + DB
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
PLATE = (12, 13, 18); RED = (215, 25, 35); YEL = (255, 214, 0); WHITE = (255, 255, 255)
def fit(d, t, f0, w):
    f = fB(f0)
    while d.textlength(t, font=f) > w: f = fB(f.size - 4)
    return f
# base overlay: plate + signature + subscribe pill
im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
d.rounded_rectangle([24, 150, W - 24, 520], 34, fill=PLATE + (255,))
d.text((W / 2, 205), 'SAUDI PRO LEAGUE · TODAY', font=fO(40), fill=(190, 192, 200), anchor='mm')
t = 'RONALDO vs AL-BULAYHI'; d.text((W / 2, 335), t, font=fit(d, t, 150, W - 120), fill=WHITE, anchor='mm')
t = 'AL NASSR vs AL SHABAB'; d.text((W / 2, 455), t, font=fit(d, t, 96, W - 120), fill=WHITE, anchor='mm')
sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 70; ty0 = 540
d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE + (230,))
d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2370
d.rounded_rectangle([sx, sy, sx + pw, sy + ph], ph / 2, fill=RED)
bx, by = sx + 120, sy + 52
d.ellipse([bx - 22, by - 24, bx + 22, by + 20], fill=WHITE); d.rectangle([bx - 22, by - 2, bx + 22, by + 18], fill=WHITE); d.ellipse([bx - 7, by + 16, bx + 7, by + 30], fill=WHITE)
d.text((W / 2 + 30, sy + 56), 'SUBSCRIBE', font=fB(86), fill=WHITE, anchor='mm')
d.text((W / 2 + 30, sy + 122), "DON'T MISS GOAL 989", font=fO(34), fill=YEL, anchor='mm')
im.save(f'{D}/ov.png')
# segment bands (A band also covers @WLV_S1 + sponsor box: src (260,1375)-(790,1580))
def band(name, l1, l2):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); b = [140, 1800, W - 140, 2140]
    d.rounded_rectangle(b, 30, fill=PLATE + (255,)); d.rectangle([b[0], b[1] + 26, b[0] + 14, b[3] - 26], fill=RED)
    d.text((W / 2, b[1] + 100), l1, font=fit(d, l1, 100, b[2] - b[0] - 80), fill=WHITE, anchor='mm')
    d.text((W / 2, b[1] + 240), l2, font=fit(d, l2, 130, b[2] - b[0] - 80), fill=YEL, anchor='mm')
    im.save(f'{D}/{name}.png')
band('ba', 'BEFORE KICK-OFF…', 'THE HANDSHAKE')
band('bb', 'THEN, DURING THE GAME…', 'FACE TO FACE')
# opening hook (0-2.4s)
im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); b = [80, 900, W - 80, 1520]
d.rounded_rectangle(b, 40, fill=PLATE + (240,))
d.text((W / 2, 1030), '2024: HE GOT A RED CARD', font=fit(d, '2024: HE GOT A RED CARD', 120, b[2] - b[0] - 80), fill=WHITE, anchor='mm')
d.text((W / 2, 1190), 'FOR THIS MAN.', font=fB(150), fill=WHITE, anchor='mm')
d.text((W / 2, 1380), 'TODAY THEY MET AGAIN', font=fit(d, 'TODAY THEY MET AGAIN', 130, b[2] - b[0] - 80), fill=YEL, anchor='mm')
im.save(f'{D}/hook.png')
sc = f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,fps=30,hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.8:5:5:0.0,eq=contrast=1.04:saturation=1.08'
vf = (f'[0:v]trim=0:{DA},setpts=PTS-STARTPTS,{sc}[va];[1:v]trim=0:{DB},setpts=PTS-STARTPTS,{sc}[vb];'
      f'[0:a]atrim=0:{DA},asetpts=PTS-STARTPTS,aresample=48000[aa];[1:a]atrim=0:{DB},asetpts=PTS-STARTPTS,aresample=48000[ab];'
      f'[va][aa][vb][ab]concat=n=2:v=1:a=1[v][a];'
      f"[v][2:v]overlay=0:0[o1];[o1][3:v]overlay=0:0:enable='lt(t,{DA})'[o2];[o2][4:v]overlay=0:0:enable='gte(t,{DA})'[o3];"
      f"[o3][5:v]overlay=0:0:enable='lt(t,2.4)'[o4];color=white:s={W}x{H}:d={T}[wf];[o4][wf]overlay=0:0:enable='between(t,{DA},{DA + 0.07})',format=yuv420p[o];"
      f'[a]loudnorm=I=-14:TP=-1.5:LRA=11[ao]')
out = f'{D}/rbul.mp4'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', A, '-i', B, '-i', f'{D}/ov.png', '-i', f'{D}/ba.png', '-i', f'{D}/bb.png', '-i', f'{D}/hook.png',
                '-filter_complex', vf, '-map', '[o]', '-map', '[ao]', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', '-t', str(T),
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-maxrate', '45M', '-bufsize', '90M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-movflags', '+faststart', out], check=True)
print(subprocess.run(['python3', f'{R}/_refs/ffmpeg-skill/scripts/check.py', out, '--platform', 'youtube-shorts'], capture_output=True, text=True).stdout[-300:])
for t in (1, 6, 12, 16, 22): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', out, '-frames:v', '1', '-vf', 'scale=320:-1', f'/dev/shm/rb{t}.jpg'])
