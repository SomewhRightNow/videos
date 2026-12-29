# LAMINE YAMAL IS BACK IN TRAINING (kullanıcı 29.12: 'bunu yap aynı başlıkla'). X @pitchreplay 2137947201452339380, telefon çekimi (Estadi Johan Cruyff, halka açık idman).
# Tek armalı haber plakası + klip TAMAMI (orijinal ses, -14 LUFS) + altta sıradaki maç şeridi. python3 build.py [onizleme]
import os, sys, json, subprocess, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P); R = '/home/user/Filmler'; T = '/dev/shm/yam2'; os.makedirs(T, exist_ok=True)
W, H = 1440, 2560; F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (11, 13, 20); GREY = (196, 199, 210); BLAU = (0, 77, 152); GRANA = (165, 0, 68)
X0, X1 = 36, W - 36; PH, VH, NH, G = 470, 810, 250, 64
Y0 = 110 + (2330 - 110 - (PH + VH + NH + 2 * G + 20)) // 2; Y1 = Y0 + PH; VY = Y1 + G + 20; NY = VY + VH + G
def crest(i, s):
    p = f'{R}/_live/crests/{i}.png'
    if not os.path.exists(p): subprocess.run(['curl', '-s', '-o', p, f'https://a.espncdn.com/i/teamlogos/soccer/500-dark/{i}.png'], check=True)
    c = Image.open(p).convert('RGBA'); c = c.crop(c.getbbox()); c.thumbnail((s, s), Image.LANCZOS); o = Image.new('RGBA', (s, s)); o.paste(c, ((s - c.width) // 2, (s - c.height) // 2), c); return o
def card(im, y0, y1):
    sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rounded_rectangle([X0, y0 + 10, X1, y1 + 14], 30, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).rounded_rectangle([X0, y0, X1, y1], 30, fill=PLATE + (255,))
im = Image.new('RGBA', (W, H)); card(im, Y0, Y1)
st = Image.new('RGBA', (W, H)); sd = ImageDraw.Draw(st); n = 10
for k in range(n): sd.rectangle([X0 + k * (X1 - X0) / n, Y0, X0 + (k + 1) * (X1 - X0) / n, Y0 + 10], fill=(BLAU if k % 2 else GRANA) + (255,))
m = Image.new('L', (W, H)); ImageDraw.Draw(m).rounded_rectangle([X0, Y0, X1, Y1], 30, fill=255); im.paste(st, (0, 0), Image.composite(st, Image.new('RGBA', (W, H)), m).split()[3])
d = ImageDraw.Draw(im); fl = fO(30); lab = 'TEAM NEWS'; lw = d.textlength(lab, font=fl)
d.rounded_rectangle([X0 + 36, Y0 + 34, X0 + 112 + lw, Y0 + 88], 27, fill=RED); d.ellipse([X0 + 56, Y0 + 52, X0 + 74, Y0 + 70], fill=WHITE); d.text((X0 + 88, Y0 + 61), lab, font=fl, fill=WHITE, anchor='lm')
d.text((X1 - 40, Y0 + 61), 'FC BARCELONA · 29 DEC', font=fO(32), fill=GREY, anchor='rm'); d.line([X0 + 36, Y0 + 116, X1 - 36, Y0 + 116], fill=(255, 255, 255, 34), width=2)
im.alpha_composite(crest(83, 250), (X0 + 52, Y0 + 116 + (PH - 116 - 250) // 2)); tx = X0 + 350; mw = X1 - 44 - tx
def fit(s, f, z):
    while d.textlength(s, font=f(z)) > mw: z -= 2
    return f(z)
f1 = fit('LAMINE YAMAL', fB, 210); f2 = fit('IS BACK IN TRAINING', fB, 130); cy = Y0 + 116 + (PH - 116) / 2
d.text((tx, cy - 62), 'LAMINE YAMAL', font=f1, fill=WHITE, anchor='lm'); d.text((tx + 3, cy + 88), 'IS BACK IN TRAINING', font=f2, fill=WHITE, anchor='lm')
sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); a1 = X1 - 28; a0 = a1 - sw - 70; ty = Y1 + 2
d.rounded_rectangle([a0, ty - 20, a1, ty + 46], 20, fill=PLATE + (255,)); d.rounded_rectangle([a0 + 16, ty + 10, a0 + 46, ty + 32], 7, fill=RED); d.polygon([(a0 + 27, ty + 15), (a0 + 27, ty + 27), (a0 + 37, ty + 21)], fill=WHITE); d.text((a0 + 56, ty + 6), sg, font=fs, fill=(225, 226, 232))
card(im, NY, NY + NH); d = ImageDraw.Draw(im); c = NY + NH / 2   # sıradaki maç
d.text((X0 + 48, c - 44), 'NEXT GAME', font=fO(34), fill=GREY, anchor='lm'); d.text((X0 + 48, c + 28), 'SAT 2 JAN', font=fB(92), fill=WHITE, anchor='lm')
d.line([X0 + 440, NY + 44, X0 + 440, NY + NH - 44], fill=(255, 255, 255, 40), width=2)
xa, xb = X0 + 600, X1 - 160; [(im.alpha_composite(crest(i, 140), (int(x - 70), int(c - 92))), ImageDraw.Draw(im).text((x, c + 80), t, font=fO(32), fill=WHITE, anchor='mm')) for i, x, t in ((88, xa, 'ESPANYOL'), (83, xb, 'BARCELONA'))]
d = ImageDraw.Draw(im); mx = (xa + xb) / 2; d.rounded_rectangle([mx - 82, c - 62, mx + 82, c + 32], 20, fill=WHITE); d.text((mx, c - 13), 'VS', font=fB(84), fill=RED, anchor='mm')
pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2370; d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
g1, g3 = fB(76), fB(48); tw = d.textlength('SUBSCRIBE', font=g1); bx = sx + (pw - tw - 80) / 2; by = sy + 24; pr = 'NEVER MISS A GOAL'
d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
d.text((bx + 80, sy + 6), 'SUBSCRIBE', font=g1, fill=WHITE); d.text((W / 2, sy + 122), pr, font=g3, fill=WHITE, anchor='mm'); im.save(f'{T}/ov.png')
VF = (f"[0:v]setpts=PTS-STARTPTS,deblock=filter=weak:block=4,nlmeans=s=1.4:p=5:r=9,scale={W}:{VH}:flags=lanczos,setsar=1,cas=0.55,eq=contrast=1.03:saturation=1.06[v];color=c=0x0b0c10:s={W}x{H}:r=30[bg];[bg][v]overlay=0:{VY}:shortest=1[b];[b][1:v]overlay=0:0,format=yuv420p[o]")
if 'onizleme' in sys.argv:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '4.6', '-i', 'src.mp4', '-i', f'{T}/ov.png', '-filter_complex', VF, '-map', '[o]', '-frames:v', '1', f'{T}/on.png'], check=True); sys.exit()
lj = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'src.mp4', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; q = json.loads(lj[lj.rfind('{'):lj.rfind('}') + 1])
AF = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']}:linear=true,aresample=48000"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'src.mp4', '-loop', '1', '-i', f'{T}/ov.png', '-filter_complex', VF, '-map', '[o]', '-map', '0:a', '-af', AF, '-shortest', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p',
                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-g', '60', '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', f'{T}/yam2.mp4'], check=True)
