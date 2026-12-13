# POWER SHOTS countdown (11.12): src = TikTok @vozzy.10 '99 power shoot' (720x1280, content 720x726 at y=277). UCL clips (PSG@Anderlecht) skipped; creator text '+99 power shoot.' delogo'd.
# Our template: dark Shorts canvas, square video centre, top plate with #rank badge + name, signature, SUBSCRIBE pill. Music: Kevin MacLeod (source audio is a song).
import subprocess
from PIL import Image, ImageDraw, ImageFont
T = '/dev/shm/tt3'; R = '/home/user/Filmler'
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
W, H = 1440, 2560; WHITE = (255, 255, 255); RED = (215, 25, 35); YEL = (255, 214, 10); PLATE = (12, 13, 18)
SEG = [(5, 'ATLÉTICO', 12.25, 17.15), (4, 'JAGIELKA', 50.05, 57.45), (3, 'WANYAMA', 0.45, 9.05), (2, 'VALVERDE', 32.45, 41.45), (1, 'ROONEY', 23.75, 32.35)]
LINE = {5: 'THE KEEPER HAD NO CHANCE', 4: 'A DEFENDER DID THIS', 3: 'WHAT A STRIKE', 2: 'PURE POWER', 1: 'THE VOLLEY EVERYONE REMEMBERS'}
MUSIC, MSS = f'{R}/_music/cand/Volatile_Reaction.mp3', '0'
def ov(rank, name, path):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([24, 150, W - 24, 520], 34, fill=PLATE + (255,))
    d.text((W / 2, 210), 'POWER SHOTS', font=fO(42), fill=(190, 192, 200), anchor='mm')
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
    d.text((W / 2, 2160), LINE[rank], font=fB(96), fill=YEL if rank == 1 else WHITE, anchor='mm')
    pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2370
    d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1, t2 = 'SUBSCRIBE', 'MORE TOP LISTS DAILY'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=YEL)
    im.save(path)
hk = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(hk)
d.rectangle([0, 1020, W, 1500], fill=(8, 9, 12, 225))
d.text((W / 2, 1150), 'POWER SHOTS.', font=fB(210), fill=WHITE, anchor='mm'); d.text((W / 2, 1370), 'NO CHANCE.', font=fB(210), fill=YEL, anchor='mm')
hk.save(f'{T}/hook.png')
ins = []; g = ''; n = len(SEG)
for i, (r, nm, a, b) in enumerate(SEG):
    ov(r, nm, f'{T}/ov{i}.png'); ins += ['-ss', str(a), '-t', f'{b - a:.2f}', '-i', f'{T}/tt.mp4']
for i in range(n): ins += ['-i', f'{T}/ov{i}.png']
ins += ['-i', f'{T}/hook.png']
for i, (r, nm, a, b) in enumerate(SEG):
    g += (f'color=c=0x0b0c10:s={W}x{H}:r=30:d={b - a:.2f}[bg{i}];'
          f'[{i}:v]fps=30,crop=720:726:0:277,' + ('delogo=x=262:y=342:w=196:h=46,' if r == 3 else '') + f'split[s{i}][t{i}];[t{i}]crop=iw*0.08:ih*0.11:iw*0.92:0,gblur=sigma=18[bl{i}];[s{i}][bl{i}]overlay=main_w*0.92:0,'
          f'scale=1440:1452:flags=lanczos,unsharp=5:5:0.5,setsar=1[v{i}];[bg{i}][v{i}]overlay=0:620:shortest=1[c{i}];[c{i}][{n + i}:v]overlay=0:0,'
          + ('' if i == 0 else 'fade=t=in:st=0:d=0.18:color=white,') + f'format=yuv420p,setpts=PTS-STARTPTS[o{i}];')
g += ''.join(f'[o{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[vc];[vc][{2 * n}:v]overlay=0:0:enable=\'lt(t,2.3)\'[v]'
tot = sum(b - a for _, _, a, b in SEG)
lj = subprocess.run(['ffmpeg', '-hide_banner', '-ss', MSS, '-t', f'{tot:.2f}', '-i', MUSIC, '-af', f'afade=t=out:st={tot - 1.5:.2f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
import json; mj = json.loads(lj[lj.rfind('{'):lj.rfind('}') + 1])
ln = f"afade=t=out:st={tot - 1.5:.2f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-ss', MSS, '-t', f'{tot:.2f}', '-i', MUSIC, '-filter_complex', g + f';[{2 * n + 1}:a]{ln}[a]', '-map', '[v]', '-map', '[a]', '-ar', '48000',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-maxrate', '45M', '-bufsize', '90M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', f'{T}/pw1.mp4'], check=True)
print('total', round(tot, 2))
