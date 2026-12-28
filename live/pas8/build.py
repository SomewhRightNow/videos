# Impossible passes countdown (user 28.12 link; source TikTok @magicaleight_8 7712857449853619462, 60.9 s; 🔴 PL/LaLiga/Ligue1/UCL footage) — PRO list template (me8).
# usage: build.py stills | cover | seg <A|B> <rank> | join <A|B>     A = Top 7 (no UEFA clip), B = Top 8 (with Mata, UCL)
import os, sys, subprocess, json, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = '/home/user/Filmler'; CR = f'{R}/_live/crests'; WK = '/dev/shm/pas8'; SRC = f'{WK}/src.mp4'; F = f'{R}/fonts/'
fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
W, H, FPS = 1440, 2560, 30; WHITE = (255, 255, 255); RED = (215, 25, 35); YEL = (255, 214, 10); PLATE = (11, 13, 20); INK = (12, 13, 18); GREY = (196, 199, 210); BG = (11, 12, 16)
# rank: name, sub, competition, ESPN league, id, [(first frame, last frame+1, valid top, valid bottom)], ladder label
S = {8: ('JUAN MATA', 'MAN UNITED vs WOLFSBURG · THE FLICK', 'CHAMPIONS LEAGUE 2015', 'eng.1', 360, [(1, 233, 297, 983)], 'MATA'),
     7: ('NEYMAR', 'PARIS SAINT-GERMAIN · SURROUNDED', 'PARC DES PRINCES', 'fra.1', 160, [(237, 462, 302, 977)], 'NEYMAR'),
     6: ('TRENT ALEXANDER-ARNOLD', 'LIVERPOOL at WEST HAM · FROM HIS OWN BOX', 'PREMIER LEAGUE 2024', 'eng.1', 364, [(462, 637, 297, 981), (637, 777, 320, 962)], 'TRENT'),
     5: ('ZLATKO JUNUZOVIĆ', 'SALZBURG vs LASK · WHILE FALLING', 'AUSTRIAN CUP FINAL 2021', 'aut.1', 2790, [(777, 964, 299, 980)], 'JUNUZOVIĆ'),
     4: ('GUTI', 'REAL MADRID vs SEVILLA · THE BACKHEEL', 'LALIGA 2006', 'esp.1', 86, [(964, 1196, 297, 982)], 'GUTI'),
     3: ('ANDRÉS INIESTA', 'BARCELONA · TRAPPED ON THE LINE', 'CLASSIC', 'esp.1', 83, [(1196, 1346, 297, 982)], 'INIESTA'),
     2: ('XABI ALONSO', 'LIVERPOOL at SUNDERLAND · FROM HIS OWN HALF', 'PREMIER LEAGUE 2005', 'eng.1', 364, [(1346, 1602, 295, 985)], 'X. ALONSO'),
     1: ('KEVIN DE BRUYNE', 'MAN CITY at WATFORD · ONE TOUCH', 'PREMIER LEAGUE 2016', 'eng.1', 382, [(1602, 1826, 295, 985)], 'DE BRUYNE')}
VER = {'A': [7, 6, 5, 4, 3, 2, 1], 'B': [8, 7, 6, 5, 4, 3, 2, 1]}
TAG = 'PASSES NOBODY SAW COMING'
SY0, SH = 295, 690; SC = 2; VH = SH * SC; X0, X1 = 36, W - 36; Y0 = 170; Y1 = Y0 + 500; VY = Y1 + 90
ROWY = {1: 727, 2: 768, 3: 810, 4: 853, 5: 895, 6: 935, 7: 977, 8: 1018}; SRCX = {1: 220, 2: 242, 3: 183, 4: 144, 5: 222, 6: 256, 7: 200, 8: 200}
CDUR = 18   # cover frames at the start (first frame = Shorts cover)

def get(url): return json.loads(subprocess.run(['curl', '-s', '-m', '20', '--compressed', url], capture_output=True, text=True).stdout or '{}')
def team(lg, tid):
    p = f'{CR}/{tid}.png'; cf = f'{WK}/col_{tid}.txt'
    if not os.path.exists(p):
        for kind in ('500-dark', '500'):
            subprocess.run(['curl', '-s', '-m', '20', '-o', p, f'https://a.espncdn.com/i/teamlogos/soccer/{kind}/{tid}.png'])
            try: Image.open(p).verify(); break
            except Exception: pass
    if not os.path.exists(cf):
        try: t = get(f'https://site.api.espn.com/apis/site/v2/sports/soccer/{lg}/teams/{tid}')['team']; c = t.get('color') or 'd71920'; print(tid, t['displayName'], c)
        except Exception as e: c = 'd71920'; print('no colour', tid, e)
        open(cf, 'w').write(c)
    c = open(cf).read(); return p, tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
def crest(p, size):
    c = Image.open(p).convert('RGBA'); c.thumbnail((size, size), Image.LANCZOS)
    out = Image.new('RGBA', (size, size)); out.paste(c, ((size - c.width) // 2, (size - c.height) // 2), c); return out
def fit(d, text, fn, size, maxw):
    f = fn(size)
    while d.textlength(text, font=f) > maxw and size > 20: size -= 2; f = fn(size)
    return f
def signature(d):
    sg = '@somewhrightnow'; fsg = fO(26); sgw = d.textlength(sg, font=fsg); tx1 = X1 - 28; tx0 = tx1 - sgw - 70; ty0 = Y1 + 22
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE + (255,))
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 6), sg, font=fsg, fill=(225, 226, 232))
def subscribe(d):
    pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2374; t2 = 'MORE TOP LISTS DAILY'
    d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1 = 'SUBSCRIBE'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=YEL)
def overlay(ver, rank):
    name, sub, comp, lg, tid = S[rank][:5]; cp, col = team(lg, tid)
    if sum(col) > 700 or sum(col) < 60: col = RED
    im = Image.new('RGBA', (W, H)); sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rounded_rectangle([X0, Y0 + 10, X1, Y1 + 14], 30, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(im); d.rounded_rectangle([X0, Y0, X1, Y1], 30, fill=PLATE + (255,))
    mask = Image.new('L', (W, H)); ImageDraw.Draw(mask).rounded_rectangle([X0, Y0, X1, Y1], 30, fill=255)
    cut = Image.new('L', (W, H)); cut.paste(mask.crop((0, Y0, W, Y0 + 12)), (0, Y0)); im.paste(Image.new('RGBA', (W, H), col + (255,)), (0, 0), cut); d = ImageDraw.Draw(im)
    lab = 'ASSIST' if False else 'PASS'; fl = fO(32); lw = d.textlength(lab, font=fl)
    d.rounded_rectangle([X0 + 36, Y0 + 34, X0 + 36 + lw + 76, Y0 + 88], 27, fill=RED)
    d.ellipse([X0 + 56, Y0 + 52, X0 + 74, Y0 + 70], fill=WHITE); d.text((X0 + 88, Y0 + 61), lab, font=fl, fill=WHITE, anchor='lm')
    d.text((X1 - 40, Y0 + 61), comp, font=fO(32), fill=GREY, anchor='rm'); d.line([X0 + 36, Y0 + 116, X1 - 36, Y0 + 116], fill=(48, 51, 62), width=2)
    cy = Y0 + 240; cs = 170; im.alpha_composite(crest(cp, cs), (X0 + 60, cy - cs // 2)); d = ImageDraw.Draw(im)
    bw, bh = 250, 170; bx1 = X1 - 50; bx0 = bx1 - bw; by0 = cy - bh / 2
    d.rounded_rectangle([bx0, by0, bx1, by0 + bh], 24, fill=YEL if rank == 1 else WHITE); d.text(((bx0 + bx1) / 2, cy + 4), f'#{rank}', font=fB(150), fill=INK, anchor='mm')
    nx0 = X0 + 60 + cs + 40; nmax = bx0 - 40 - nx0
    d.text((nx0, cy - 22), name, font=fit(d, name, fB, 128, nmax), fill=WHITE, anchor='lm'); d.text((nx0 + 4, cy + 62), sub, font=fit(d, sub, fO, 38, nmax), fill=GREY, anchor='lm')
    gy0, gy1 = Y1 - 128, Y1 - 34; d.rounded_rectangle([X0 + 36, gy0, X1 - 36, gy1], 22, fill=(25, 28, 40))
    ft = fit(d, TAG, fB, 70, 1000); tw = d.textlength(TAG, font=ft); gx = W / 2 - (62 + 24 + tw) / 2; gcy = (gy0 + gy1) / 2; pc = (gx + 31, gcy)
    d.ellipse([gx, gcy - 31, gx + 62, gcy + 31], fill=WHITE); pt = lambda r, a: (pc[0] + r * math.cos(math.radians(a)), pc[1] + r * math.sin(math.radians(a)))
    d.polygon([pt(13, a) for a in range(-90, 270, 72)], fill=INK)
    for a in range(-90, 270, 72): d.line([pt(13, a), pt(29, a)], fill=INK, width=4)
    d.text((gx + 86, gcy + 2), TAG, font=ft, fill=YEL if rank == 1 else WHITE, anchor='lm')
    signature(d); subscribe(d)
    rows = sorted(VER[ver])           # compact ladder, flush to the left edge, covers the source's in-video list
    for rr in range(1, len(rows) + 1):
        y = VY + int((ROWY[rr] - SY0) * SC); cur = rr == rank; ours = rr >= rank; hh = 43
        if ours:
            fl = fB(56); w = max(int(SRCX[rr] * SC) + 34, 110 + d.textlength(S[rr][6], font=fl) + 40)
            d.rounded_rectangle([-40, y - hh, 12 + w, y + hh], 30, fill=(YEL if cur else PLATE) + (255,))
            d.text((40, y - 34), str(rr), font=fB(60), fill=INK if cur else YEL); d.text((110, y - 30), S[rr][6], font=fl, fill=INK if cur else WHITE)
        else:
            d.rounded_rectangle([-40, y - hh, 232, y + hh], 30, fill=PLATE + (255,)); d.text((40, y - 34), str(rr), font=fB(60), fill=GREY); d.text((92, y - 30), '· · ·', font=fB(52), fill=(80, 82, 95))
    return im
def srcframe(k):
    p = f'{WK}/k_{k}.png'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-vf', f'select=eq(n\\,{k - 1}),format=rgb24', '-frames:v', '1', p], check=True); return Image.open(p).convert('RGB')
ENC = ['-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-threads', '2']
def vf(rank, part):
    a, b, top, bot = S[rank][5][part]
    f = f'[0:v]trim=start_frame={a - 1}:end_frame={b - 1},setpts=N/30/TB,format=gbrp,crop=720:{SH}:0:{SY0},setsar=1'
    if rank == 2: f += ',split[m][c];[c]crop=112:58:606:10,gblur=sigma=9[cb];[m][cb]overlay=606:10'       # LFC TV logo
    elif rank != 5: f += ',split[m][c];[c]crop=58:76:662:0,gblur=sigma=7[cb];[m][cb]overlay=662:0'
    f += f',scale={W}:{VH}:flags=lanczos,unsharp=5:5:0.6:5:5:0'
    if top > SY0: f += f',drawbox=0:0:{W}:{(top - SY0) * SC}:0x0B0C10:fill'
    if bot < SY0 + SH: f += f',drawbox=0:{(bot - SY0) * SC}:{W}:{(SY0 + SH - bot) * SC}:0x0B0C10:fill'
    f += f'[v];color=0x0B0C10:s={W}x{H}:r=30,format=gbrp[bg];[bg][v]overlay=0:{VY}:shortest=1:format=gbrp[x]'
    if part == 0: f += f';color=white:s={W}x{VH}:r=30:d=0.2,format=rgba,colorchannelmixer=aa=0.55,fade=t=out:st=0:d=0.18:alpha=1[w];[x][w]overlay=0:{VY}:eof_action=pass:format=gbrp[x]'
    return f + ';[x][1:v]overlay=0:0:format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]'
def render(ver, rank, part, out, one=None):
    a, b = S[rank][5][part][:2]; png = f'{WK}/ov_{ver}{rank}_{os.getpid()}.png'; overlay(ver, rank).save(png, compress_level=1)
    inp = ['-i', SRC, '-loop', '1', '-framerate', '30', '-i', png]
    if one is not None: subprocess.run(['ffmpeg', '-y', '-v', 'error', *inp, '-filter_complex', vf(rank, part), '-map', '[o]', '-vf' if False else '-ss', str(one), '-frames:v', '1', out], check=True)
    else: subprocess.run(['ffmpeg', '-y', '-v', 'error', *inp, '-filter_complex', vf(rank, part), '-map', '[o]', '-frames:v', str(b - a), *ENC, out], check=True)
    os.remove(png)

def arrow(im, pts, col=YEL, wd=16, dash=(46, 30)):
    d = ImageDraw.Draw(im); P = []
    for i in range(401):
        t = i / 400; x = (1 - t) ** 2 * pts[0][0] + 2 * (1 - t) * t * pts[1][0] + t * t * pts[2][0]; y = (1 - t) ** 2 * pts[0][1] + 2 * (1 - t) * t * pts[1][1] + t * t * pts[2][1]; P.append((x, y))
    L = 0; seg = []
    for p, q in zip(P, P[1:]):
        if L % sum(dash) < dash[0]: d.line([p, q], fill=INK, width=wd + 12); seg.append((p, q))
        L += math.dist(p, q)
    for p, q in seg: d.line([p, q], fill=col, width=wd); d.ellipse([q[0] - wd / 2, q[1] - wd / 2, q[0] + wd / 2, q[1] + wd / 2], fill=col)
    ang = math.atan2(P[-1][1] - P[-14][1], P[-1][0] - P[-14][0]); tip = P[-1]
    for g, c in ((14, INK), (0, col)):
        d.polygon([(tip[0] + (34 + g) * math.cos(ang), tip[1] + (34 + g) * math.sin(ang))] + [(tip[0] + (62 + g) * math.cos(ang + s * 2.45), tip[1] + (62 + g) * math.sin(ang + s * 2.45)) for s in (1, -1)], fill=c)
def ctext(im, cx, y, t, size, col, maxw=W - 90):
    d = ImageDraw.Draw(im); f = fit(d, t, fB, size, maxw); d.text((cx, y), t, font=f, fill=col, anchor='mm', stroke_width=16, stroke_fill=INK)
def cover(which, out):
    if which == 1: k, top, bot = 822, 299, 980; l1, l2 = 'WHERE IS HE', 'PASSING?!'
    else: k, top, bot = 391, 302, 977; l1, l2 = '5 AGAINST 1.', 'NOW WHAT?'
    fr = srcframe(k).crop((0, top, 720, bot)); fr = fr.resize((W * 1, int(fr.height * 2)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 90, 2)); from PIL import ImageEnhance as E
    fr = E.Contrast(E.Color(fr).enhance(1.15)).enhance(1.08); im = Image.new('RGB', (W, H), BG)
    bgk = fr.resize((int(fr.width * H / fr.height), H)).crop(((int(fr.width * H / fr.height) - W) // 2, 0, (int(fr.width * H / fr.height) - W) // 2 + W, H)).filter(ImageFilter.GaussianBlur(40)); im.paste(Image.blend(bgk, Image.new('RGB', (W, H), BG), .72))
    vy = 760; im.paste(fr, (0, vy)); im = im.convert('RGBA'); d = ImageDraw.Draw(im); d.rectangle([0, vy - 10, W, vy], fill=YEL); d.rectangle([0, vy + fr.height, W, vy + fr.height + 10], fill=YEL)
    q = lambda x, y: (x * 2, vy + (y - top) * 2)            # source px -> cover px
    bx = [40, vy + (700 - top) * 2, 545, vy + (979 - top) * 2]                                              # box over the source list
    d.rounded_rectangle([bx[0] + 8, bx[1] + 12, bx[2] + 8, bx[3] - 8], 40, fill=(0, 0, 0, 140)); d.rounded_rectangle([0, bx[1] + 6, bx[2], vy + fr.height], 40, fill=PLATE + (255,), outline=(255, 122, 0), width=12)
    d.text((bx[2] / 2, (bx[1] + vy + fr.height) / 2 + 6), '???', font=fB(330), fill=YEL, anchor='mm')
    cx, cy, r = (409, 805, 74) if which == 1 else (565, 571, 52); c = q(cx, cy); r *= 2
    for g, col in ((22, INK), (14, YEL)): d.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], outline=col, width=g)
    if which == 1: arrow(im, [(c[0] - r - 10, c[1] - 70), (300, c[1] - 420), (272, bx[1] - 66)])
    else: arrow(im, [(c[0] - r - 24, c[1] + 20), (330, c[1] - 40), (272, bx[1] - 66)])
    ctext(im, W / 2, 285, l1, 300, WHITE); ctext(im, W / 2, 560, l2, 330, YEL)
    f = fO(34); sg = '@somewhrightnow'; d = ImageDraw.Draw(im); w = d.textlength(sg, font=f); yy = 2300
    d.rounded_rectangle([W / 2 - w / 2 - 60, yy - 34, W / 2 + w / 2 + 34, yy + 34], 26, fill=PLATE + (255,)); d.rounded_rectangle([W / 2 - w / 2 - 38, yy - 14, W / 2 - w / 2 - 2, yy + 14], 8, fill=RED)
    d.polygon([(W / 2 - w / 2 - 25, yy - 8), (W / 2 - w / 2 - 25, yy + 8), (W / 2 - w / 2 - 12, yy)], fill=WHITE); d.text((W / 2 - w / 2 + 12, yy), sg, font=f, fill=(225, 226, 232), anchor='lm')
    im.convert('RGB').save(out, quality=95)
if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'cover': cover(1, f'{WK}/kapak_ana.jpg'); cover(2, f'{WK}/kapak_alternatif.jpg')
    if c == 'still': render(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], float(sys.argv[6]))
    if c == 'seg':
        for r in sys.argv[3].split(','):
            for p in range(len(S[int(r)][5])): render(sys.argv[2], int(r), p, f'{WK}/seg_{sys.argv[2]}_{r}_{p}.mp4')
    if c == 'coverseg': subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', '30', '-i', f'{WK}/kapak_ana.jpg', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1', '-frames:v', str(CDUR), *ENC, f'{WK}/seg_cover.mp4'], check=True)
    if c == 'dur': print({v: (CDUR + sum(b - a for r in rs for a, b, *_ in S[r][5])) / 30 for v, rs in VER.items()})
