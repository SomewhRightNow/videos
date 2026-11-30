# ON THIS DAY 30.11.2022: Szczęsny saves Messi's penalty, Poland 0-2 Argentina (World Cup, Stadium 974). Source TikTok @football_game1990
# (FIFA broadcast fan edit, 720x1280 letterboxed -> content 720x960 at y=160). Source audio = 'Demons' (Imagine Dragons) -> REPLACED with
# Kevin MacLeod 'Cut and Run' (CC BY 4.0). Top-right of the content blurred (house rule). Risk 🔴 FIFA broadcast.
import subprocess
from PIL import Image, ImageDraw, ImageFont
W, H = 1440, 2560; VY = 470; VH = 1920
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); YEL = (253, 215, 0); RED = (215, 25, 35); PLATE = (12, 13, 18)
im = Image.new('RGBA', (W, H), (10, 10, 14, 255)); d = ImageDraw.Draw(im); im.paste((0, 0, 0, 0), (0, VY, W, VY + VH))
d.text((W / 2, 110), 'ON THIS DAY  ·  30 NOV 2022  ·  4 YEARS AGO TODAY', font=fO(36), fill=(190, 192, 200), anchor='mm')
def c(y, s, f, fill):
    while d.textlength(s, font=f) > W - 90: f = fB(f.size - 4)
    d.text((W / 2, y), s, font=f, fill=fill, anchor='mm')
c(240, "SZCZĘSNY SAVES MESSI'S PENALTY", fB(132), WHITE); c(370, 'POLAND 0-2 ARGENTINA  ·  WORLD CUP 2022', fB(70), WHITE)
sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 70; ty0 = VY + 30
d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE)
d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
w, h = 900, 160; sx = (W - w) / 2; sy = 2370
d.rounded_rectangle([sx, sy, sx + w, sy + h], 80, fill=RED, outline=WHITE, width=4)
f1 = fB(76); f3 = fB(48); t1, t2 = 'SUBSCRIBE', 'A NEW CLASSIC EVERY DAY'; t1w = d.textlength(t1, font=f1); bx = sx + (w - t1w - 80) / 2; by = sy + 24
d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (w - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=WHITE)
im.save('logs/ov.png')
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'src/tt.mp4'], capture_output=True, text=True).stdout)
bw, bh = int(720 * 0.08), int(960 * 0.11)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'src/tt.mp4', '-ss', '62', '-i', '/home/user/Filmler/_music/Cut and Run.mp3', '-i', 'logs/ov.png', '-filter_complex',
    f'[0:v]crop=720:960:0:160,split[a][b];[b]crop={bw}:{bh}:{720 - bw}:0,boxblur=10[bl];[a][bl]overlay={720 - bw}:0,fps=30,scale={W}:{VH}:flags=lanczos,pad={W}:{H}:0:{VY}[v];[v][2:v]overlay=0:0,format=yuv420p[o];'
    f'[1:a]atrim=0:{dur:.2f},afade=t=in:d=0.2,afade=t=out:st={dur - 0.8:.2f}:d=0.8,loudnorm=I=-14:TP=-1.5:LRA=11[au]',
    '-map', '[o]', '-map', '[au]', '-ar', '48000', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', 'out/OTD Szczesny Messi.mp4'], check=True)
print('done')
