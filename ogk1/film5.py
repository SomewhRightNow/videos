# OUTFIELD PLAYERS IN GOAL — TikTok @magicaleight_8 7646406454143945992 (720x1280, 59 s). RANK LADDER v2 (one opaque ladder panel, 3 rows).
# 5-ITEM version (user: 'bir sürü var, 3 değil') incl. UEFA clips Walker (UCL) + Kane (UEL) -> 🔴 second UEFA strike risk. Walker: ESPN + Sky (Atalanta 1-1 Man City 06.11.2019, Bravo red); Kane: Sky + UEFA.com (Spurs 5-1 Asteras 23.10.2014, Lloris red).
# Order shuffled (user 'karıştır'): #3 Tapsoba, #2 Ferdinand, #1 Giroud. Facts (2+ sources): Bundesliga.com + Bayer04.de (Dortmund 1-0 Leverkusen 06.08.2022, Hradecky red);
# Sky + Irish Times (Man Utd 0-1 Portsmouth FA Cup QF 2008, Kuszczak red, Muntari pen); ESPN + FourFourTwo (Genoa 0-1 Milan 07.10.2023, Maignan red, Giroud save).
# Audio: source has no commentary (music) -> replaced with 'Investigations' Kevin MacLeod (user: 'daha merak uyandıran') (incompetech.com) CC BY 4.0.
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); YEL = (253, 215, 0); INK = (8, 8, 12); RED = (215, 25, 35); PLATE = (12, 13, 18, 255); GREY = (150, 152, 165)
MUSIC = '/home/user/Filmler/_music/Investigations.mp3'
SEG = [('TAPSOBA', 22.3, 34.13, 'DORTMUND 1-0 LEVERKUSEN · 2022'), ('RIO FERDINAND', 0.0, 10.73, 'MAN UTD vs PORTSMOUTH · FA CUP 2008'), ('HARRY KANE', 34.17, 46.6, 'TOTTENHAM 5-1 ASTERAS · 2014'),
       ('KYLE WALKER', 10.77, 22.27, 'ATALANTA 1-1 MAN CITY · 2019'), ('GIROUD', 46.63, 58.9, 'GENOA 0-1 MILAN · 2023')]
NS = len(SEG)
ROWY = {1: 1362, 2: 1444, 3: 1534, 4: 1618, 5: 1702, 6: 1788}            # source row centres x2
SRCR = {1: 172, 2: 382, 3: 510, 4: 438, 5: 526, 6: 570}                 # source text right edge x2 + margin
SRC_ON = {5: 10.77, 4: 22.3, 3: 34.17, 2: 46.63}                         # source time each source row gets its name
PL = []; t = 0.0
for i, (nm, a, b, ctx) in enumerate(SEG): PL.append((t, t + b - a, NS - i, nm, i, ctx)); t += b - a
TOTAL = t
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def src(i, lt):
    d = f'src5/s{i}'; fs = sorted(os.listdir(d)); return Image.open(f'{d}/{fs[min(len(fs) - 1, int(lt * 30))]}').convert('RGBA')
def frame(t):
    t0, t1, rk, nm, si, ctx = [p for p in PL if p[0] <= t][-1]; lt = t - t0
    im = src(si, lt); ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov); u = ease(lt / 0.3)
    # title plate (covers the source title, src y~100-245)
    px0, py0, px1, py1 = 24, 180, 1416, 510
    d.rounded_rectangle([px0 + 6, py0 + 10, px1 + 6, py1 + 10], 34, fill=(0, 0, 0, 90)); d.rounded_rectangle([px0, py0, px1, py1], 34, fill=PLATE); d.rectangle([px0 + 40, py1 - 6, px1 - 40, py1], fill=YEL + (255,))
    parts = [('OUTFIELD PLAYERS ', WHITE), ('IN GOAL', YEL)]; f = fB(96)
    tw = sum(d.textlength(a, font=f) for a, _ in parts); x = (W - tw) / 2
    for a, c in parts: d.text((x, py0 + 12), a, font=f, fill=c + (255,)); x += d.textlength(a, font=f)
    d.line([(px0 + 60, py0 + 126), (px1 - 60, py0 + 126)], fill=(60, 62, 75, 255), width=2)
    bs = 118; bx = px0 + 40; by = py0 + 150
    d.rounded_rectangle([bx, by, bx + bs, by + bs], 22, fill=RED if rk == 1 else YEL)
    fr = fB(104); rs = str(rk); d.text((bx + (bs - d.textlength(rs, font=fr)) / 2, by - 2), rs, font=fr, fill=WHITE if rk == 1 else INK)
    fn = fB(112)
    while d.textlength(nm, font=fn) > px1 - bx - bs - 70: fn = fB(fn.size - 4)
    d.text((bx + bs + 32 + int((1 - u) * 40), by - 2), nm, font=fn, fill=(255, 255, 255, int(255 * u)))
    if lt > 0.35:
        v = ease((lt - 0.35) / 0.3); fc = fO(34); cw = d.textlength(ctx, font=fc) + 50; cx = (W - cw) / 2
        d.rounded_rectangle([cx, py1 + 14, cx + cw, py1 + 74], 30, fill=(253, 215, 0, int(235 * v))); d.text((cx + 25, py1 + 24), ctx, font=fc, fill=INK + (int(255 * v),))
    # rank ladder v3 (user 03.12 'tablo ekranı kaplıyor'): slim pills exactly on the source rows; pill only where the source has text or our rank is open, tiny chip otherwise
    st = SEG[si][1] + lt
    for row in range(1, 7):
        y = ROWY[row]; rk_row = row - 1; ours = rk_row >= 1 and rk_row >= rk; cur = rk_row == rk
        has = row == 6 or (row in SRC_ON and st >= SRC_ON[row])
        if ours:
            lab = SEG[NS - rk_row][0]; fl = fB(54); w = max(SRCR[row], 104 + d.textlength(lab, font=fl) + 34)
            d.rounded_rectangle([10, y - 39, 10 + w, y + 39], 26, fill=(253, 215, 0, 255) if cur else PLATE)
            d.text((34, y - 33), str(rk_row), font=fB(60), fill=INK if cur else YEL); d.text((96, y - 29), lab, font=fl, fill=INK if cur else WHITE)
        elif has:
            d.rounded_rectangle([10, y - 39, SRCR[row], y + 39], 26, fill=PLATE); d.text((34, y - 33), str(rk_row) if rk_row else '', font=fB(60), fill=GREY); d.text((96, y - 29), '? ? ?', font=fB(54), fill=(90, 92, 105))
        else:
            d.rounded_rectangle([10, y - 39, 172, y + 39], 26, fill=PLATE); d.text((34, y - 33), str(rk_row) if rk_row else '', font=fB(60), fill=GREY)
    # subscribe pill (covers MAGICAL EIGHT watermark, out y~2250-2300)
    w, h = 760, 150; sx = (W - w) // 2; sy = 2200
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 75, fill=RED + (245,), outline=WHITE + (255,), width=4)
    f1 = fB(70); f2 = fB(44); s1 = 'SUBSCRIBE'; s2 = 'MORE TOP LISTS DAILY'; t1w = d.textlength(s1, font=f1); bx2 = (W - t1w - 76) / 2; by2 = sy + 22
    d.ellipse([bx2, by2 + 6, bx2 + 46, by2 + 52], fill=WHITE); d.rectangle([bx2 + 3, by2 + 30, bx2 + 43, by2 + 52], fill=WHITE); d.rectangle([bx2 - 5, by2 + 48, bx2 + 51, by2 + 56], fill=WHITE); d.ellipse([bx2 + 16, by2 + 54, bx2 + 30, by2 + 66], fill=WHITE)
    d.text((bx2 + 76, sy + 6), s1, font=f1, fill=WHITE); d.text(((W - d.textlength(s2, font=f2)) / 2, sy + 90), s2, font=f2, fill=YEL)
    # channel signature tab under the plate
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = px1 - 40; tx0 = tx1 - sw - 70; ty0 = py1 - 4
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE); d.rectangle([tx0, ty0 - 6, tx1, ty0], fill=YEL + (255,))
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED + (255,)); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE + (255,))
    d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232, 255))
    im = Image.alpha_composite(im, ov).convert('RGB')
    if lt < 0.07 and t0 > 0: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.35)
    return im
if __name__ == '__main__':
    if sys.argv[1:] == ['prep']:   # upscale + clean each used segment once (lanczos, light denoise/sharpen)
        for i, (nm, a, b, ctx) in enumerate(SEG):
            os.makedirs(f'src5/s{i}', exist_ok=True)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', 'src/tt.mp4', '-vf', f'scale={W}:{H}:flags=lanczos,hqdn3d=1.5:1.5:3:3,unsharp=5:5:0.8:5:5:0.0,eq=contrast=1.04:saturation=1.08',
                            '-q:v', '2', f'src5/s{i}/f_%04d.jpg'], check=True)
        sys.exit()
    if sys.argv[1:] == ['stills']:
        s = Image.new('RGB', (360 * NS, 640)); [s.paste(frame(p[0] + 1.5).resize((360, 640)), (i * 360, 0)) for i, p in enumerate(PL)]; s.save('logs/stills5.jpg'); sys.exit()
    fc = f'[1:a]atrim=0:{TOTAL},afade=t=in:d=0.3,afade=t=out:st={TOTAL - 1.5}:d=1.5,loudnorm=I=-14:TP=-1.5[a]'
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', MUSIC, '-filter_complex', fc, '-map', '0:v', '-map', '[a]',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '12', '-minrate', '20M', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', 'out/Outfield Players In Goal - Top 5.mp4'], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('TOTAL', round(TOTAL, 2))
