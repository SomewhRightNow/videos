# RARE MOMENTS countdown (12.12): src = TikTok @galinho.fc 7239738980051307803 (1080x1440). User: 'hepsini karıştır, sıkıntı yok' -> includes UEL clips (risk on user). Watermarks delogo'd; credit in description.
# Our template: dark Shorts canvas, square video centre, top plate with #rank badge + name, signature, SUBSCRIBE pill. Music: Kevin MacLeod (source audio is a song).
import subprocess
from PIL import Image, ImageDraw, ImageFont
T = '/dev/shm/gf'; R = '/home/user/Filmler'
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
W, H = 1440, 2560; WHITE = (255, 255, 255); RED = (215, 25, 35); YEL = (255, 214, 10); PLATE = (12, 13, 18)
SEG = [(5, 'SNOW GAME', 11.0, 14.55), (4, 'EUROPA LEAGUE', 20.65, 23.45), (3, 'SUNDAY LEAGUE', 0.0, 5.45), (2, 'HARRY KANE', 14.95, 20.35), (1, 'LAMELA', 5.65, 10.55)]
LINE = {5: 'THE SNOW STOPPED THE BALL', 4: 'WATCH THE BALL', 3: 'HE REALLY TRIED THIS', 2: 'A STRIKER… IN GOAL', 1: 'RABONA IN THE NORTH LONDON DERBY'}
MUSIC, MSS = f'{R}/_music/Impact Moderato.mp3', '0'
def ov(rank, name, path):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([24, 150, W - 24, 520], 34, fill=PLATE + (255,))
    d.text((W / 2, 210), 'RARE MOMENTS IN FOOTBALL', font=fO(42), fill=(190, 192, 200), anchor='mm')
    d.rounded_rectangle([70, 270, 290, 490], 28, fill=YEL if rank == 1 else RED)
    d.text((180, 382), f'#{rank}', font=fB(150), fill=(12, 13, 18) if rank == 1 else WHITE, anchor='mm')
    f = fB(170)
    while d.textlength(name, font=f) > W - 420: f = fB(f.size - 4)
    d.text((330, 382), name, font=f, fill=WHITE, anchor='lm')
    d.line([330, 470, W - 80, 470], fill=YEL, width=6)
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 70; ty0 = 540
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE + (230,))
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    d.text((W / 2, 2215), LINE[rank], font=fB(96 if len(LINE[rank]) < 26 else 82), fill=YEL if rank == 1 else WHITE, anchor='mm')
    pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2370
    d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1, t2 = 'SUBSCRIBE', 'MORE TOP LISTS DAILY'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=YEL)
    im.save(path)
hk = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(hk)
d.rectangle([0, 1020, W, 1500], fill=(8, 9, 12, 225))
d.text((W / 2, 1150), "YOU WON’T SEE", font=fB(210), fill=WHITE, anchor='mm'); d.text((W / 2, 1370), 'THIS TWICE.', font=fB(210), fill=YEL, anchor='mm')
hk.save(f'{T}/hook.png')
ins = []; g = ''; n = len(SEG)
for i, (r, nm, a, b) in enumerate(SEG):
    ov(r, nm, f'{T}/ov{i}.png'); ins += ['-ss', str(a), '-t', f'{b - a:.2f}', '-i', f'{T}/tt.mp4']
for i in range(n): ins += ['-i', f'{T}/ov{i}.png']
ins += ['-i', f'{T}/hook.png']
for i, (r, nm, a, b) in enumerate(SEG):
    g += (f'color=c=0x0b0c10:s={W}x{H}:r=30:d={b - a:.2f}[bg{i}];'
          f'[{i}:v]fps=30,delogo=x=80:y=968:w=158:h=58,delogo=x=952:y=282:w=86:h=80,split[s{i}][t{i}];[t{i}]crop=iw*0.08:ih*0.11:iw*0.92:0,gblur=sigma=18[bl{i}];[s{i}][bl{i}]overlay=main_w*0.92:0,'
          f'scale=1095:1460:flags=lanczos,unsharp=5:5:0.5,setsar=1[v{i}];[bg{i}][v{i}]overlay=172:640:shortest=1[c{i}];[c{i}][{n + i}:v]overlay=0:0,'
          + ('' if i == 0 else 'fade=t=in:st=0:d=0.18:color=white,') + f'format=yuv420p,setpts=PTS-STARTPTS[o{i}];')
g += ''.join(f'[o{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[vc];[vc][{2 * n}:v]overlay=0:0:enable=\'lt(t,2.3)\'[v]'
tot = sum(b - a for _, _, a, b in SEG)
lj = subprocess.run(['ffmpeg', '-hide_banner', '-ss', MSS, '-t', f'{tot:.2f}', '-i', MUSIC, '-af', f'afade=t=out:st={tot - 1.5:.2f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
import json; mj = json.loads(lj[lj.rfind('{'):lj.rfind('}') + 1])
ln = f"afade=t=out:st={tot - 1.5:.2f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-ss', MSS, '-t', f'{tot:.2f}', '-i', MUSIC, '-filter_complex', g + f';[{2 * n + 1}:a]{ln}[a]', '-map', '[v]', '-map', '[a]', '-ar', '48000',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-maxrate', '45M', '-bufsize', '90M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', f'{T}/rm1.mp4'], check=True)
print('total', round(tot, 2))
