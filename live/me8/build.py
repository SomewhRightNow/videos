# Arda Güler top 7 (user 26.12 'kurgula'; source TikTok @magicaleight_8 7714684677302357255; 🔴 UCL/LaLiga/EURO) — PRO list template (chop1/build.py).
# Source video area 720x690 (src y 295-985) -> 1440x1380; our ladder covers the source list; music Kevin MacLeod 'Mechanolith'.
import os, subprocess, json, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
R = '/home/user/Filmler'; CR = f'{R}/_live/crests'
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
W, H, FPS = 1440, 2560, 30; WHITE = (255, 255, 255); RED = (215, 25, 35); YEL = (255, 214, 10); PLATE = (11, 13, 20); INK = (12, 13, 18); GREY = (196, 199, 210)
SRCF = '/dev/shm/me8/f'; N = len(os.listdir(SRCF))
# rank, name, team line, competition, ESPN league, ESPN team id, src start, src end
SEG = [(7, 'ARDA GÜLER', 'at BAYERN MUNICH · FREE KICK', 'CHAMPIONS LEAGUE', 'uefa.champions', 86, 0.0, 8.5),
       (6, 'ARDA GÜLER', 'REAL MADRID vs PSV · BACKHEEL ASSIST', 'CHAMPIONS LEAGUE', 'uefa.champions', 86, 8.5, 17.4),
       (5, 'ARDA GÜLER', 'REAL MADRID · THE SPECTACULAR ONE', 'REAL MADRID', 'esp.1', 86, 17.4, 25.5),
       (4, 'ARDA GÜLER', 'REAL MADRID · THE VISIONARY PASS', 'REAL MADRID', 'esp.1', 86, 25.5, 34.0),
       (3, 'ARDA GÜLER', 'TÜRKIYE vs GEORGIA', 'EURO 2024', 'uefa.euro', 465, 34.0, 40.6),
       (2, 'ARDA GÜLER', 'TÜRKIYE · THE BANGER', 'TÜRKIYE', 'uefa.euro', 465, 40.6, 48.6),
       (1, 'ARDA GÜLER', 'REAL MADRID vs ELCHE · FROM HIS OWN HALF', 'LALIGA', 'esp.1', 86, 48.6, N / 30 - 0.04)]
LAB = {7: 'VS BAYERN', 6: 'BACKHEEL', 5: 'SPECTACULAR', 4: 'VISION', 3: 'VS GEORGIA', 2: 'BANGER', 1: 'VS ELCHE'}
TAG = 'WAIT FOR #1…'; TAG1 = 'THIS IS WHY YOU WAITED'
SY0, SH = 295, 690                      # source video area (720 x 690)
SC = W / 720; VH = int(SH * SC); X0, X1 = 36, W - 36; Y0 = (2330 - (500 + 90 + VH)) // 2; Y1 = Y0 + 500; VY = Y1 + 90
ROWY = {1: 725, 2: 767, 3: 810, 4: 852, 5: 894, 6: 934, 7: 977}   # source list rows (src y)
SRCX = {1: 200, 2: 186, 3: 234, 4: 290, 5: 262, 6: 310, 7: 232}   # source list text right edge (src x)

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

def plate(rank, name, sub, comp, lg, tid):
    cp, col = team(lg, tid)
    if sum(col) > 700 or sum(col) < 60: col = RED      # white / black team colours -> red strip
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rounded_rectangle([X0, Y0 + 10, X1, Y1 + 14], 30, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(im)
    d.rounded_rectangle([X0, Y0, X1, Y1], 30, fill=PLATE + (255,))
    st = Image.new('RGBA', (W, H)); ImageDraw.Draw(st).rectangle([X0, Y0, X1, Y0 + 9], fill=col + (255,))
    mask = Image.new('L', (W, H)); ImageDraw.Draw(mask).rounded_rectangle([X0, Y0, X1, Y1], 30, fill=255)
    im.paste(st, (0, 0), Image.composite(st, Image.new('RGBA', (W, H)), mask).split()[3]); d = ImageDraw.Draw(im)
    lab = 'MAGIC'; fl = fO(32); lw = d.textlength(lab, font=fl)
    d.rounded_rectangle([X0 + 36, Y0 + 34, X0 + 36 + lw + 76, Y0 + 88], 27, fill=RED)
    d.ellipse([X0 + 56, Y0 + 52, X0 + 74, Y0 + 70], fill=WHITE); d.text((X0 + 88, Y0 + 61), lab, font=fl, fill=WHITE, anchor='lm')
    d.text((X1 - 40, Y0 + 61), comp, font=fO(32), fill=GREY, anchor='rm')
    d.line([X0 + 36, Y0 + 116, X1 - 36, Y0 + 116], fill=(255, 255, 255, 34), width=2)
    cy = Y0 + 240; cs = 170
    im.alpha_composite(crest(cp, cs), (X0 + 60, cy - cs // 2)); d = ImageDraw.Draw(im)
    bw, bh = 250, 170; bx1 = X1 - 50; bx0 = bx1 - bw; by0 = cy - bh / 2
    d.rounded_rectangle([bx0, by0, bx1, by0 + bh], 24, fill=YEL if rank == 1 else WHITE)
    d.text(((bx0 + bx1) / 2, cy + 4), f'#{rank}', font=fB(150), fill=INK, anchor='mm')
    nx0 = X0 + 60 + cs + 40; nmax = bx0 - 40 - nx0
    d.text((nx0, cy - 22), name, font=fit(d, name, fB, 128, nmax), fill=WHITE, anchor='lm')
    d.text((nx0 + 4, cy + 62), sub, font=fit(d, sub, fO, 38, nmax), fill=GREY, anchor='lm')
    gy0, gy1 = Y1 - 128, Y1 - 34
    d.rounded_rectangle([X0 + 36, gy0, X1 - 36, gy1], 22, fill=(25, 28, 40))
    tg = TAG1 if rank == 1 else TAG; ft = fit(d, tg, fB, 70, 1000); tw = d.textlength(tg, font=ft); gx = W / 2 - (62 + 24 + tw) / 2; gcy = (gy0 + gy1) / 2
    d.ellipse([gx, gcy - 31, gx + 62, gcy + 31], fill=WHITE); pc = (gx + 31, gcy)
    d.polygon([(pc[0] + 13 * math.cos(math.radians(a)), pc[1] + 13 * math.sin(math.radians(a))) for a in range(-90, 270, 72)], fill=INK)
    for a in range(-90, 270, 72):
        x, y = pc[0] + 13 * math.cos(math.radians(a)), pc[1] + 13 * math.sin(math.radians(a)); d.line([x, y, pc[0] + 29 * math.cos(math.radians(a)), pc[1] + 29 * math.sin(math.radians(a))], fill=INK, width=4)
    d.text((gx + 86, gcy + 2), tg, font=ft, fill=YEL if rank == 1 else WHITE, anchor='lm')
    sg = '@somewhrightnow'; fsg = fO(26); sgw = d.textlength(sg, font=fsg); tx1 = X1 - 28; tx0 = tx1 - sgw - 70; ty0 = Y1 + 22
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE + (235,))
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 6), sg, font=fsg, fill=(225, 226, 232))
    pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2370; t2 = 'MORE TOP LISTS DAILY'
    d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1 = 'SUBSCRIBE'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=YEL)
    return im
PLATES = [plate(s[0], s[1], s[2], s[3], s[4], s[5]) for s in SEG]
PL = []; t = 0.0
for i, s in enumerate(SEG): PL.append((t, t + s[7] - s[6], i)); t += s[7] - s[6]
TOTAL = t
BG = Image.new('RGB', (W, H), (11, 12, 16))
def src_has(row, st): return any(s[0] == row and st >= s[6] - 0.05 for s in SEG)
def frame(t):
    t0, t1, i = [p for p in PL if p[0] <= t][-1]; lt = t - t0; s = SEG[i]; st = s[6] + lt; rk = s[0]
    k = min(N, max(1, int(round(st * 30)) + 1))
    sim = Image.open(f'{SRCF}/f_{k:04d}.jpg').convert('RGB').crop((0, SY0, 720, SY0 + SH))
    bb = (662, 0, 720, 76); sim.paste(sim.crop(bb).filter(ImageFilter.GaussianBlur(7)), bb[:2])     # top-right broadcaster logo
    sim = sim.resize((W, VH), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    im = BG.copy(); im.paste(sim, (0, VY)); im = im.convert('RGBA'); im.alpha_composite(PLATES[i]); d = ImageDraw.Draw(im)
    # compact rank ladder over the source's in-video list
    for rr in range(1, 8):
        y = VY + int((ROWY[rr] - SY0) * SC); cur = rr == rk; ours = rr >= rk
        if ours:
            label = LAB[rr]; fl = fB(56); w = max(int(SRCX[rr] * SC) + 34, 110 + d.textlength(label, font=fl) + 40)
            d.rounded_rectangle([12, y - 42, 12 + w, y + 42], 30, fill=YEL + (255,) if cur else PLATE + (255,))
            d.text((40, y - 34), str(rr), font=fB(60), fill=INK if cur else YEL); d.text((110, y - 30), label, font=fl, fill=INK if cur else WHITE)
        else:
            w = int(SRCX[rr] * SC) + 34 if src_has(rr, st) else 220
            d.rounded_rectangle([12, y - 42, w, y + 42], 30, fill=PLATE + (255,)); d.text((40, y - 34), str(rr), font=fB(60), fill=GREY); d.text((92, y - 30), '· · ·', font=fB(52), fill=(80, 82, 95))
    im = im.convert('RGB')
    if lt < 0.18 and t0 > 0:   # white flash into each clip
        a = 0.55 * (1 - lt / 0.18); wv = Image.new('RGB', (W, VH), WHITE); reg = im.crop((0, VY, W, VY + VH)); im.paste(Image.blend(reg, wv, a), (0, VY))
    return im
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        ims = [frame(p[0] + 1.2).resize((270, 480)) for p in PL]
        sh = Image.new('RGB', (270 * len(PL), 480)); [sh.paste(im, (j * 270, 0)) for j, im in enumerate(ims)]; sh.save('/dev/shm/me8/stills.jpg'); sys.exit()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{R}/_music/cand/Mechanolith.mp3', '-t', f'{TOTAL:.3f}', '-af', f'apad,atrim=0:{TOTAL:.3f},afade=t=out:st={TOTAL - 1.6:.2f}:d=1.6,loudnorm=I=-14:TP=-1.5', '-ar', '48000', '/dev/shm/me8/audio.wav'], check=True)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', '/dev/shm/me8/audio.wav', '-map', '0:v', '-map', '1:a',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', '/dev/shm/me8/arda.mp4'], stdin=subprocess.PIPE)
    for j in range(int(TOTAL * FPS)): p.stdin.write(frame(j / FPS).tobytes())
    p.stdin.close(); p.wait(); print('TOTAL', TOTAL)
