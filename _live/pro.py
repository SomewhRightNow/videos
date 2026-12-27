# PRO MAÇ ŞABLONU (kullanıcı 13.12: 'şablonda takım amblemleri olsun, daha profesyonel görünüm, profesyonel bir kanalız').
# Canlı/tribün gol klipleri için hizli.py'nin yerine. Üst plaka: takım renkleri şeridi, 'FROM THE STANDS' + lig, iki ESPN arması + isimler,
# ortada beyaz skor kutusu, altta golcü + kırmızı dakika çipi. Birden çok gol: her --goal kendi başlangıç saniyesinden itibaren görünür.
# Kullanım: python3 pro.py <link|none> <ad> --league eng.1 --home 359 --away 349 \
#             --goal "0|K. HAVERTZ|9' (PEN)|1-0" --goal "8.44|M. ØDEGAARD|52' (PEN)|2-1" [--plate-y 0] [--blur-tr] [--music ...] [--push]
# --home/--away: ESPN takım id'si ya da adı (lig listesinden bulunur). Armalar _live/crests/ içinde önbelleklenir.
import sys, os, re, json, subprocess, argparse, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ap = argparse.ArgumentParser(); ap.add_argument('url'); ap.add_argument('name')
ap.add_argument('--league', default='eng.1'); ap.add_argument('--home', required=True); ap.add_argument('--away', required=True)
ap.add_argument('--goal', action='append', required=True, help="start_sec|SCORER|MIN|H-A[|ASSIST]")
ap.add_argument('--label', default='GOAL'); ap.add_argument('--promise', default='NEVER MISS A GOAL'); ap.add_argument('--plate-y', type=int, default=0)
ap.add_argument('--plate-ext', type=int, default=0, help='extra plate height (px) to cover a tall source overlay')
ap.add_argument('--letterbox', help="'S|x|y|w|h': from S sec the vertical source is letterboxed 16:9 footage at that source rect -> crop it, lay plate+video out as a centred block")
ap.add_argument('--enhance', action='store_true', help='low-bitrate source: deblock + nlmeans + CAS sharpen')
ap.add_argument('--ss'); ap.add_argument('--to'); ap.add_argument('--music'); ap.add_argument('--music-ss', default='0')
ap.add_argument('--blur-tr', action='store_true'); ap.add_argument('--push', action='store_true')
ap.add_argument('--assist', help='assist player shown in the plate header');
ap.add_argument('--home-name'); ap.add_argument('--away-name')  # display-name override (ESPN drops diacritics: FENERBAHCE -> FENERBAHÇE)
A = ap.parse_args()
R = '/home/user/Filmler'; D = f'{R}/live/{A.name}'; os.makedirs(D, exist_ok=True); src = f'{D}/src.mp4'
CR = f'{R}/_live/crests'; os.makedirs(CR, exist_ok=True)
LEAGUES = {'afc.champions': 'AFC CHAMPIONS LEAGUE ELITE', 'eng.1': 'PREMIER LEAGUE', 'esp.1': 'LALIGA', 'ita.1': 'SERIE A', 'ger.1': 'BUNDESLIGA', 'fra.1': 'LIGUE 1', 'tur.1': 'SÜPER LIG',
           'uefa.champions': 'CHAMPIONS LEAGUE', 'uefa.europa': 'EUROPA LEAGUE', 'uefa.europa.conf': 'CONFERENCE LEAGUE', 'ksa.1': 'SAUDI PRO LEAGUE',
           'por.1': 'LIGA PORTUGAL', 'ned.1': 'EREDIVISIE', 'eng.fa': 'FA CUP', 'eng.league_cup': 'CARABAO CUP', 'fifa.world': 'WORLD CUP'}

def get(url):
    return json.loads(subprocess.run(['curl', '-s', '--compressed', url], capture_output=True, text=True).stdout)

def team(q):
    if not str(q).isdigit():
        ts = get(f'https://site.api.espn.com/apis/site/v2/sports/soccer/{A.league}/teams')['sports'][0]['leagues'][0]['teams']
        hit = [t['team'] for t in ts if q.lower() in (t['team']['displayName'] + ' ' + t['team']['shortDisplayName'] + ' ' + t['team']['abbreviation']).lower()]
        if not hit: sys.exit(f'takım bulunamadı: {q}')
        q = hit[0]['id']
    t = get(f'https://site.api.espn.com/apis/site/v2/sports/soccer/{A.league}/teams/{q}')['team']
    p = f'{CR}/{q}.png'
    if not os.path.exists(p):
        for kind in ('500-dark', '500'):
            subprocess.run(['curl', '-s', '-o', p, f'https://a.espncdn.com/i/teamlogos/soccer/{kind}/{q}.png'])
            try: Image.open(p).verify(); break
            except Exception: pass
    col = tuple(int((t.get('color') or 'd71920')[i:i + 2], 16) for i in (0, 2, 4))
    return dict(name=t['shortDisplayName'].upper(), abbr=t['abbreviation'], color=col, crest=p)

FIX = {'FENERBAHCE': 'FENERBAHÇE', 'BESIKTAS': 'BEŞİKTAŞ', 'BASAKSEHIR': 'BAŞAKŞEHİR', 'GOZTEPE': 'GÖZTEPE', 'CAYKUR RIZESPOR': 'ÇAYKUR RİZESPOR', 'GENCLERBIRLIGI': 'GENÇLERBİRLİĞİ', 'ATLETICO MADRID': 'ATLÉTICO MADRID'}
H_, A_ = team(A.home), team(A.away)
for t, o in ((H_, A.home_name), (A_, A.away_name)): t['name'] = (o or FIX.get(t['name'], t['name'])).upper()
if not os.path.exists(src):
    m = re.search(r'(?:x|twitter)\.com/.+/status/(\d+)', A.url)
    if m:
        # 27.12: yt-dlp (girişsiz) X'i yeniden indiriyor (8/8 link); eski syndication yolu 19.12'den beri 403. İkisi de olmazsa: _live/x_al.py (ev bilgisayarı)
        if subprocess.run(['yt-dlp', '-q', '--no-warnings', '--no-playlist', '-f', 'best[ext=mp4]/best', '-o', src, A.url]).returncode or not os.path.exists(src):
            subprocess.run(['python3', f'{R}/_engine/tools/x_find.py', D, m.group(1)], check=True); os.rename(f'{D}/{m.group(1)}.mp4', src)
    else:
        # YouTube (27.12): girişsiz çoğu zaman iner; 'not a bot' çıkarsa AŞMA -> kullanıcıdan X/TikTok linki iste. 'mp4/best' YouTube'da 360p verirdi.
        yt = re.search(r'youtu\.?be', A.url); fmt = ['-f', 'bv*[height<=2560]+ba/b', '--merge-output-format', 'mp4'] if yt else ['-f', 'mp4/best']
        if subprocess.run(['yt-dlp', '-q', '--no-warnings', '--no-playlist', *fmt, '-o', src, A.url]).returncode: sys.exit('İNDİRİLEMEDİ' + (' (YouTube bot kontrolü): aynı klibin X/TikTok linkini iste' if yt else ''))
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'json', src], capture_output=True, text=True).stdout)['streams'][0]
w0, h0 = pr['width'], pr['height']; W, H = 1440, 2560
rot = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream_side_data=rotation', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip()
if rot and abs(int(float(rot.split(',')[0] or 0))) % 180 == 90: w0, h0 = h0, w0   # phone video stored rotated: ffmpeg auto-rotates on decode
vertical = h0 / w0 > 1.5
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (11, 13, 20); INK = (12, 13, 18); GREY = (196, 199, 210)
X0, X1 = 36, W - 36; Y0 = 110 + A.plate_y; E = A.plate_ext; Y1 = Y0 + 500 + E
if h0 / w0 <= 1.5 and not A.plate_y:   # horizontal/square source: plate + video as one block, centred above the subscribe pill (no big empty band)
    _vh = min(round(W * h0 / w0 / 2) * 2, 2330 - 680); Y0 = max(110, (2330 - (500 + E + 90 + _vh)) // 2); Y1 = Y0 + 500 + E
# video placement (horizontal / square sources sit under the plate on a dark background)
vh = H if vertical else round(W * h0 / w0 / 2) * 2; VY = 0 if vertical else Y1 + 90
VW, VX = W, 0
if not vertical and VY + vh > 2330:
    vh = 2330 - VY; VW = round(vh * w0 / h0 / 2) * 2; VX = (W - VW) // 2

LB = None
if A.letterbox and vertical:
    _s, _x, _y, _w, _h = A.letterbox.split('|'); LB = dict(s=float(_s), x=int(_x), y=int(_y), w=int(_w), h=int(_h))
    LB['vh'] = round(W * LB['h'] / LB['w'] / 2) * 2; LB['Y0'] = max(110, (2330 - (500 + E + 90 + LB['vh'])) // 2); LB['VY'] = LB['Y0'] + 500 + E + 90
BASE_Y0 = Y0

def fit(text, font_fn, size, maxw, d):
    f = font_fn(size)
    while d.textlength(text, font=f) > maxw and size > 20: size -= 2; f = font_fn(size)
    return f

def crest(p, size):
    c = Image.open(p).convert('RGBA'); c.thumbnail((size, size), Image.LANCZOS)
    out = Image.new('RGBA', (size, size)); out.paste(c, ((size - c.width) // 2, (size - c.height) // 2), c); return out

def overlay(scorer, minute, score, path, assist=None):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    # plate with soft shadow
    sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rounded_rectangle([X0, Y0 + 10, X1, Y1 + 14], 30, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d.rounded_rectangle([X0, Y0, X1, Y1], 30, fill=PLATE + (255,))
    # team-colour strip on the top edge (home | away), clipped to the plate's rounded corners
    strip = Image.new('RGBA', (W, H)); sd = ImageDraw.Draw(strip)
    sd.rectangle([X0, Y0, W // 2, Y0 + 9], fill=H_['color'] + (255,)); sd.rectangle([W // 2, Y0, X1, Y0 + 9], fill=A_['color'] + (255,))
    mask = Image.new('L', (W, H)); ImageDraw.Draw(mask).rounded_rectangle([X0, Y0, X1, Y1], 30, fill=255)
    im.paste(strip, (0, 0), Image.composite(strip, Image.new('RGBA', (W, H)), mask).split()[3])
    d = ImageDraw.Draw(im)
    # header: red live-style label left, competition right
    fl = fO(30); lab = A.label.upper(); lw = d.textlength(lab, font=fl)
    d.rounded_rectangle([X0 + 36, Y0 + 34, X0 + 36 + lw + 76, Y0 + 88], 27, fill=RED)
    d.ellipse([X0 + 56, Y0 + 52, X0 + 74, Y0 + 70], fill=WHITE)
    d.text((X0 + 88, Y0 + 61), lab, font=fl, fill=WHITE, anchor='lm')
    d.text((X1 - 40, Y0 + 61), LEAGUES.get(A.league, A.league.upper()), font=fO(32), fill=GREY, anchor='rm')
    if assist:
        fa = fO(30); at = 'ASSIST  ' + assist.upper()
        d.text((W / 2, Y0 + 61), at, font=fa, fill=(245, 200, 66), anchor='mm')
    d.line([X0 + 36, Y0 + 116, X1 - 36, Y0 + 116], fill=(255, 255, 255, 34), width=2)
    # scoreboard: crest + name | score box | crest + name
    cy = Y0 + 228 + E // 2; cs = 150 + E // 4
    for t, cx in ((H_, X0 + 230), (A_, X1 - 230)):
        im.alpha_composite(crest(t['crest'], cs), (int(cx - cs / 2), cy - cs // 2 - 22))
        fn = fit(t['name'], fO, 38 + E // 30, 360, d); d.text((cx, cy + 82 + E // 8), t['name'], font=fn, fill=WHITE, anchor='mm')
    bw, bh = 330, 156; bx0 = W / 2 - bw / 2; by0 = cy - bh / 2 - 6
    d.rounded_rectangle([bx0, by0, bx0 + bw, by0 + bh], 24, fill=WHITE)
    fs = fB(138); my = by0 + bh / 2 + 2
    if score.strip().upper() == 'VS':   # skill clip: score at that moment unknown -> no invented score
        d.text((W / 2, my), 'VS', font=fs, fill=RED, anchor='mm')
    else:
        hs, as_ = score.split('-')
        d.text((W / 2 - 78, my), hs.strip(), font=fs, fill=INK, anchor='mm'); d.text((W / 2 + 78, my), as_.strip(), font=fs, fill=INK, anchor='mm')
        d.rounded_rectangle([W / 2 - 16, my - 6, W / 2 + 16, my + 6], 3, fill=RED)
    # goal row: ball icon + scorer + red minute chip
    gy0, gy1 = Y1 - 128, Y1 - 34
    d.rounded_rectangle([X0 + 36, gy0, X1 - 36, gy1], 22, fill=(25, 28, 40))
    fsn = fit(scorer, fB, 82, 760, d); fm = fB(58)
    sw = d.textlength(scorer, font=fsn); mw = d.textlength(minute, font=fm) + 44; gw = 62 + 24 + sw + 30 + mw; gx = W / 2 - gw / 2; gcy = (gy0 + gy1) / 2
    d.ellipse([gx, gcy - 31, gx + 62, gcy + 31], fill=WHITE)
    pc = (gx + 31, gcy); import math
    d.polygon([(pc[0] + 13 * math.cos(math.radians(a)), pc[1] + 13 * math.sin(math.radians(a))) for a in range(-90, 270, 72)], fill=INK)
    for a in range(-90, 270, 72):
        x, y = pc[0] + 13 * math.cos(math.radians(a)), pc[1] + 13 * math.sin(math.radians(a)); d.line([x, y, pc[0] + 29 * math.cos(math.radians(a)), pc[1] + 29 * math.sin(math.radians(a))], fill=INK, width=4)
    d.text((gx + 86, gcy + 2), scorer, font=fsn, fill=WHITE, anchor='lm')
    mx = gx + 86 + sw + 30; d.rounded_rectangle([mx, gcy - 34, mx + mw, gcy + 34], 17, fill=RED)
    d.text((mx + mw / 2, gcy + 2), minute, font=fm, fill=WHITE, anchor='mm')
    # channel signature tab under the plate (right)
    sg = '@somewhrightnow'; fsg = fO(26); sgw = d.textlength(sg, font=fsg); tx1 = X1 - 28; tx0 = tx1 - sgw - 70; ty0 = Y1 + 22
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE + (235,))
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 6), sg, font=fsg, fill=(225, 226, 232))
    # subscribe pill (bell + SUBSCRIBE + promise)
    pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2370
    d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1 = 'SUBSCRIBE'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(A.promise, font=f3)) / 2, sy + 96), A.promise, font=f3, fill=WHITE)
    im.save(path)

goals = [g.split('|') for g in A.goal]; starts = [float(g[0]) for g in goals]
segs = []   # (start, end, overlay png)
for i, g in enumerate(goals):
    a, b = starts[i], (starts[i + 1] if i + 1 < len(goals) else 1e9)
    parts = [(a, b, BASE_Y0)] if not LB or b <= LB['s'] else ([(a, b, LB['Y0'])] if a >= LB['s'] else [(a, LB['s'], BASE_Y0), (LB['s'], b, LB['Y0'])])
    for j, (pa, pb, py) in enumerate(parts):
        Y0, Y1 = py, py + 500 + E; pth = f'{D}/ov{i}{"abc"[j]}.png'; overlay(g[1].upper(), g[2], g[3], pth, g[4] if len(g) > 4 else (A.assist if len(goals) == 1 else None)); segs.append((pa, pb, pth))
trim = (['-ss', A.ss] if A.ss else []) + (['-to', A.to] if A.to else [])
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
ain = [*trim, '-i', src] if not A.music else ['-ss', A.music_ss, '-t', str(dur), '-i', A.music]
pre = '' if not A.music else f'afade=t=in:d=0.3,afade=t=out:st={max(0, dur - 1.5):.2f}:d=1.5,'
lj = subprocess.run(['ffmpeg', '-hide_banner', *ain, '-af', pre + 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(lj[lj.rfind('{'):lj.rfind('}') + 1])
if mj['input_i'] == '-inf': sys.exit('SOURCE IS SILENT -> rerun with --music (Kevin MacLeod, CC BY credit)')
ln = pre + f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
PRE = 'deblock=filter=weak:block=4,nlmeans=s=1.6:p=5:r=9,' if A.enhance else ''
POST = ',cas=0.6,eq=contrast=1.05:saturation=1.1' if A.enhance else ',hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.8:5:5:0.0,eq=contrast=1.04:saturation=1.08'
VCH = f'{PRE}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1{POST}'
if vertical and LB:
    vf = (f"[0:v]split[pa][pb];[pa]trim=end={LB['s']},setpts=PTS-STARTPTS,{VCH}[va];"
          f"[pb]trim=start={LB['s']},setpts=PTS-STARTPTS,crop={LB['w']}:{LB['h']}:{LB['x']}:{LB['y']},{PRE}scale={W}:{LB['vh']}:flags=lanczos,setsar=1{POST}[vb0];"
          f"color=c=0x0b0c10:s={W}x{H}:r=30[bg2];[bg2][vb0]overlay=0:{LB['VY']}:shortest=1[vb];[va][vb]concat=n=2:v=1:a=0[b0];")
elif vertical:
    vf = f'[0:v]{VCH}[b0];'
else:
    vf = (f'color=c=0x0b0c10:s={W}x{H}:r=30[bg];' + ('[0:v]split[s0][s1];[s1]crop=iw*0.08:ih*0.11:iw*0.92:0,gblur=sigma=18[bl];[s0][bl]overlay=main_w*0.92:0[src];[src]' if A.blur_tr else '[0:v]')
          + f'scale={VW}:{vh}:flags=lanczos,unsharp=5:5:0.5[v];[bg][v]overlay={VX}:{VY}:shortest=1[b0];')
for i, (a, b, _) in enumerate(segs):
    vf += f"[b{i}][{i + 1}:v]overlay=0:0:enable='between(t,{a},{b - 0.001})'[b{i + 1}];"
vf += f'[b{len(segs)}]format=yuv420p[o]'
ins = sum([['-i', pth] for _, _, pth in segs], [])
out = f'{D}/{A.name}.mp4'
mus = ['-ss', A.music_ss, '-i', A.music] if A.music else []
amap = ['-map', f'{len(segs) + 1}:a'] if A.music else ['-map', '0:a']
subprocess.run(['ffmpeg', '-y', '-v', 'error', *trim, '-i', src, *ins, *mus, '-filter_complex', vf, '-map', '[o]', *amap, '-af', ln, '-t', str(dur), '-ar', '48000',
                '-c:v', 'libx264', '-preset', 'slow', '-crf', '12', '-minrate', '20M', '-maxrate', '45M', '-bufsize', '90M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', out], check=True)
chk = subprocess.run(['python3', f'{R}/_refs/ffmpeg-skill/scripts/check.py', out, '--platform', 'youtube-shorts'], capture_output=True, text=True).stdout
print('\n'.join(l for l in chk.splitlines() if 'FAIL' in l or 'checks' in l or 'loudness' in l))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(starts[0] + 1.5), '-i', out, '-frames:v', '1', '-vf', 'scale=540:-1', f'{D}/preview.jpg'])
if A.push:
    T = f'/tmp/up-{A.name}'; subprocess.run(['rm', '-rf', T]); os.makedirs(T)
    fn = f'{A.name}.mp4'; subprocess.run(['cp', out, f'{T}/{fn}'], check=True)
    remote = subprocess.run(['git', '-C', '/home/user/videos', 'remote', 'get-url', 'origin'], capture_output=True, text=True).stdout.strip()
    for c in (['git', 'init', '-q', '-b', f'up-{A.name}'], ['git', 'add', '.'], ['git', '-c', 'user.name=Somewhere Right Now', '-c', 'user.email=noreply@anthropic.com', 'commit', '-qm', f'Upload: {A.name}'],
              ['git', 'remote', 'add', 'origin', remote]):
        subprocess.run(c, cwd=T, check=True)
    for _ in range(4):
        if subprocess.run(['git', 'push', '-q', '-f', 'origin', f'up-{A.name}'], cwd=T, capture_output=True).returncode == 0: break
    print(f'RAW https://raw.githubusercontent.com/SomewhRightNow/videos/up-{A.name}/{fn}')
print('OUT', out)
