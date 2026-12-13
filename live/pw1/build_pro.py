# POWER SHOTS countdown in the PRO template (kullanıcı 13.12 'şablonu değiş bizim şablona döndür').
# PRO plate per clip: scorer-team colour strip, red 'POWER SHOT' chip + league, ESPN crest, big name + team, white rank box (#1 yellow),
# bottom row ball icon + tagline; plate + square video as one centred block, signature tab, red SUBSCRIBE pill.
# Only the scoring team's crest is shown (opponent not verifiable for every clip). Source + cuts identical to build.py.
import subprocess, json, os, math
from PIL import Image, ImageDraw, ImageFont
T = '/dev/shm/tt3'; R = '/home/user/Filmler'; CR = f'{R}/_live/crests'; os.makedirs(CR, exist_ok=True)
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
W, H = 1440, 2560; WHITE = (255, 255, 255); RED = (215, 25, 35); YEL = (255, 214, 10); PLATE = (11, 13, 20); INK = (12, 13, 18); GREY = (196, 199, 210)
# rank, name, team line, ESPN league, ESPN team id, src start, src end, tagline
SEG = [(5, 'ATLÉTICO', 'AT THE BERNABÉU', 'esp.1', 1068, 12.25, 17.15, 'THE KEEPER HAD NO CHANCE'),
       (4, 'P. JAGIELKA', 'EVERTON', 'eng.1', 368, 50.05, 57.45, 'A DEFENDER DID THIS'),
       (3, 'V. WANYAMA', 'TOTTENHAM', 'eng.1', 367, 0.45, 9.05, 'WHAT A STRIKE'),
       (2, 'F. VALVERDE', 'REAL MADRID', 'esp.1', 86, 32.45, 41.45, 'PURE POWER'),
       (1, 'W. ROONEY', 'MANCHESTER UNITED', 'eng.1', 360, 23.75, 32.35, 'THE VOLLEY EVERYONE REMEMBERS')]
LEAGUE = {'esp.1': 'LALIGA', 'eng.1': 'PREMIER LEAGUE'}
MUSIC, MSS = f'{R}/_music/cand/Volatile_Reaction.mp3', '0'
X0, X1 = 36, W - 36; VH = 1452; Y0 = (2330 - (500 + 90 + VH)) // 2; Y1 = Y0 + 500; VY = Y1 + 90

def get(url): return json.loads(subprocess.run(['curl', '-s', '--compressed', url], capture_output=True, text=True).stdout)

def team(lg, tid):
    p = f'{CR}/{tid}.png'
    if not os.path.exists(p):
        for kind in ('500-dark', '500'):
            subprocess.run(['curl', '-s', '-o', p, f'https://a.espncdn.com/i/teamlogos/soccer/{kind}/{tid}.png'])
            try: Image.open(p).verify(); break
            except Exception: pass
    try: c = get(f'https://site.api.espn.com/apis/site/v2/sports/soccer/{lg}/teams/{tid}')['team'].get('color') or 'd71920'
    except Exception: c = 'd71920'
    return p, tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))

def crest(p, size):
    c = Image.open(p).convert('RGBA'); c.thumbnail((size, size), Image.LANCZOS)
    out = Image.new('RGBA', (size, size)); out.paste(c, ((size - c.width) // 2, (size - c.height) // 2), c); return out

def fit(d, text, fn, size, maxw):
    f = fn(size)
    while d.textlength(text, font=f) > maxw and size > 20: size -= 2; f = fn(size)
    return f

def ov(rank, name, sub, lg, tid, tag, path):
    cp, col = team(lg, tid)
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rounded_rectangle([X0, Y0 + 10, X1, Y1 + 14], 30, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(14)))
    d.rounded_rectangle([X0, Y0, X1, Y1], 30, fill=PLATE + (255,))
    st = Image.new('RGBA', (W, H)); ImageDraw.Draw(st).rectangle([X0, Y0, X1, Y0 + 9], fill=col + (255,))
    mask = Image.new('L', (W, H)); ImageDraw.Draw(mask).rounded_rectangle([X0, Y0, X1, Y1], 30, fill=255)
    im.paste(st, (0, 0), Image.composite(st, Image.new('RGBA', (W, H)), mask).split()[3])
    # header: red chip + league
    lab = 'POWER SHOT'; fl = fO(32); lw = d.textlength(lab, font=fl)
    d.rounded_rectangle([X0 + 36, Y0 + 34, X0 + 36 + lw + 76, Y0 + 88], 27, fill=RED)
    d.ellipse([X0 + 56, Y0 + 52, X0 + 74, Y0 + 70], fill=WHITE); d.text((X0 + 88, Y0 + 61), lab, font=fl, fill=WHITE, anchor='lm')
    d.text((X1 - 40, Y0 + 61), LEAGUE[lg], font=fO(32), fill=GREY, anchor='rm')
    d.line([X0 + 36, Y0 + 116, X1 - 36, Y0 + 116], fill=(255, 255, 255, 34), width=2)
    # middle: crest | name + team | rank box
    cy = Y0 + 240; cs = 170
    im.alpha_composite(crest(cp, cs), (X0 + 60, cy - cs // 2))
    bw, bh = 250, 170; bx1 = X1 - 50; bx0 = bx1 - bw; by0 = cy - bh / 2
    d.rounded_rectangle([bx0, by0, bx1, by0 + bh], 24, fill=YEL if rank == 1 else WHITE)
    d.text(((bx0 + bx1) / 2, cy + 4), f'#{rank}', font=fB(150), fill=INK, anchor='mm')
    nx0 = X0 + 60 + cs + 40; nmax = bx0 - 40 - nx0
    fn = fit(d, name, fB, 128, nmax); d.text((nx0, cy - 22), name, font=fn, fill=WHITE, anchor='lm')
    d.text((nx0 + 4, cy + 62), sub, font=fit(d, sub, fO, 38, nmax), fill=GREY, anchor='lm')
    # bottom row: ball icon + tagline
    gy0, gy1 = Y1 - 128, Y1 - 34
    d.rounded_rectangle([X0 + 36, gy0, X1 - 36, gy1], 22, fill=(25, 28, 40))
    ft = fit(d, tag, fB, 70, 900); tw = d.textlength(tag, font=ft); gx = W / 2 - (62 + 24 + tw) / 2; gcy = (gy0 + gy1) / 2
    d.ellipse([gx, gcy - 31, gx + 62, gcy + 31], fill=WHITE); pc = (gx + 31, gcy)
    d.polygon([(pc[0] + 13 * math.cos(math.radians(a)), pc[1] + 13 * math.sin(math.radians(a))) for a in range(-90, 270, 72)], fill=INK)
    for a in range(-90, 270, 72):
        x, y = pc[0] + 13 * math.cos(math.radians(a)), pc[1] + 13 * math.sin(math.radians(a)); d.line([x, y, pc[0] + 29 * math.cos(math.radians(a)), pc[1] + 29 * math.sin(math.radians(a))], fill=INK, width=4)
    d.text((gx + 86, gcy + 2), tag, font=ft, fill=YEL if rank == 1 else WHITE, anchor='lm')
    # signature tab
    sg = '@somewhrightnow'; fsg = fO(26); sgw = d.textlength(sg, font=fsg); tx1 = X1 - 28; tx0 = tx1 - sgw - 70; ty0 = Y1 + 22
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE + (235,))
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 6), sg, font=fsg, fill=(225, 226, 232))
    # subscribe pill
    pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2370; t2 = 'MORE TOP LISTS DAILY'
    d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1 = 'SUBSCRIBE'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=WHITE)
    im.save(path)

hk = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(hk)
d.rectangle([0, VY + 300, W, VY + 780], fill=(8, 9, 12, 225))
d.text((W / 2, VY + 430), 'POWER SHOTS.', font=fB(210), fill=WHITE, anchor='mm'); d.text((W / 2, VY + 650), 'NO CHANCE.', font=fB(210), fill=YEL, anchor='mm')
hk.save(f'{T}/hook_pro.png')
ins = []; g = ''; n = len(SEG)
for i, s in enumerate(SEG):
    ov(s[0], s[1], s[2], s[3], s[4], s[7], f'{T}/pov{i}.png'); ins += ['-ss', str(s[5]), '-t', f'{s[6] - s[5]:.2f}', '-i', f'{T}/tt.mp4']
for i in range(n): ins += ['-i', f'{T}/pov{i}.png']
ins += ['-i', f'{T}/hook_pro.png']
for i, s in enumerate(SEG):
    r, a, b = s[0], s[5], s[6]; bw, bh = (0.17, 0.155) if r == 5 else (0.08, 0.11)  # #5: LALIGA bug is wider than the usual logo box
    g += (f'color=c=0x0b0c10:s={W}x{H}:r=30:d={b - a:.2f}[bg{i}];'
          f'[{i}:v]fps=30,crop=720:726:0:277,' + ('delogo=x=262:y=342:w=196:h=46,' if r == 3 else '') + f'split[s{i}][t{i}];[t{i}]crop=iw*{bw}:ih*{bh}:iw*{1 - bw:.2f}:0,gblur=sigma=18[bl{i}];[s{i}][bl{i}]overlay=main_w*{1 - bw:.2f}:0,'
          f'scale={W}:{VH}:flags=lanczos,unsharp=5:5:0.5,setsar=1[v{i}];[bg{i}][v{i}]overlay=0:{VY}:shortest=1[c{i}];[c{i}][{n + i}:v]overlay=0:0,'
          + ('' if i == 0 else 'fade=t=in:st=0:d=0.18:color=white,') + f'format=yuv420p,setpts=PTS-STARTPTS[o{i}];')
g += ''.join(f'[o{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[vc];[vc][{2 * n}:v]overlay=0:0:enable=\'lt(t,2.3)\'[v]'
tot = sum(s[6] - s[5] for s in SEG)
lj = subprocess.run(['ffmpeg', '-hide_banner', '-ss', MSS, '-t', f'{tot:.2f}', '-i', MUSIC, '-af', f'afade=t=out:st={tot - 1.5:.2f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(lj[lj.rfind('{'):lj.rfind('}') + 1])
ln = f"afade=t=out:st={tot - 1.5:.2f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
out = f'{R}/live/pw1/Power Shots - PRO.mp4'
subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-ss', MSS, '-t', f'{tot:.2f}', '-i', MUSIC, '-filter_complex', g + f';[{2 * n + 1}:a]{ln}[a]', '-map', '[v]', '-map', '[a]', '-ar', '48000',
                '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-minrate', '20M', '-maxrate', '45M', '-bufsize', '90M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', out], check=True)
print('total', round(tot, 2), out)
