# Insane Diagonal Passes — TikTok @magicaleight_8 (vt.tiktok.com/ZSGJ1gU1r, 720x1280, 51 s) ALL clips, original audio, SHUFFLED countdown (kullanıcı 'karıştır hd yap'), RANK LADDER + signature, 1440p + light unsharp.
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); YEL = (253, 215, 0); INK = (8, 8, 12); RED = (215, 25, 35); PLATE = (12, 13, 18, 255); GREY = (150, 152, 165)
N = len(os.listdir('src/f'))
CL = {'TRENT A': (0.0, 6.6, ''), 'POGBA': (6.6, 13.75, ''), 'RAKITIĆ': (13.75, 20.7, ''), 'MODRIĆ': (20.7, 26.467, ''),
      'ZIYECH': (26.467, 33.167, ''), 'DE BRUYNE': (33.167, 39.55, ''), 'TRENT B': (39.55, 46.833, ''), 'BECKHAM': (46.833, N / 30 - 0.04, '')}
SRC_ROW = {'TRENT A': 8, 'POGBA': 7, 'RAKITIĆ': 6, 'MODRIĆ': 5, 'ZIYECH': 4, 'DE BRUYNE': 3, 'TRENT B': 2, 'BECKHAM': 1}
ORDER = ['MODRIĆ', 'POGBA', 'TRENT B', 'RAKITIĆ', 'DE BRUYNE', 'ZIYECH', 'TRENT A', 'BECKHAM']   # karıştırılmış geri sayım (#8 -> #1)
LBL = {'TRENT A': 'ALEXANDER-ARNOLD', 'TRENT B': 'ALEXANDER-ARNOLD'}
NR = 8
SRCX = {1: 206, 2: 247, 3: 220, 4: 174, 5: 179, 6: 180, 7: 169, 8: 247}
def srcw(row): return int(SRCX[row] * 2 + 34)
ROWY = {1: 683, 2: 723, 3: 766, 4: 810, 5: 853, 6: 895, 7: 937, 8: 979}
PL = []; t = 0.0
for i, nm in enumerate(ORDER):
    a, b, ctx = CL[nm]; PL.append((t, t + b - a, NR - i, nm, a, ctx)); t += b - a
TOTAL = t
def ease(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def src_has(row, st): return any(SRC_ROW[n] == row and st >= CL[n][0] - 0.05 for n in CL)
def frame(t):
    t0, t1, rk, nm, sa, ctx = [p for p in PL if p[0] <= t][-1]; lt = t - t0; st = sa + lt; nm = LBL.get(nm, nm)
    k = min(N, max(1, int(round(st * 30)) + 1))
    im = Image.open(f'src/f/f_{k:04d}.jpg').convert('RGB'); bb = (662, 297, 720, 377); im.paste(im.crop(bb).filter(ImageFilter.GaussianBlur(9)), bb[:2]); im = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2)).convert('RGBA')
    ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov)
    # --- title plate (covers source title, src x120-620 y160-242 -> out 240-1240, 320-484)
    u = ease(lt / 0.3)
    px0, py0, px1, py1 = 24, 236, 1416, 566
    d.rounded_rectangle([px0 + 6, py0 + 10, px1 + 6, py1 + 10], 34, fill=(0, 0, 0, 90)); d.rounded_rectangle([px0, py0, px1, py1], 34, fill=PLATE); d.rectangle([px0 + 40, py1 - 6, px1 - 40, py1], fill=YEL + (255,))
    parts = [('INSANE ', WHITE), ('DIAGONAL PASSES', YEL), (' IN FOOTBALL', WHITE)]; f = fB(92)
    while sum(d.textlength(a, font=f) for a, _ in parts) > px1 - px0 - 70: f = fB(f.size - 2)
    tw = sum(d.textlength(a, font=f) for a, _ in parts); x = (W - tw) / 2
    for a, c in parts: d.text((x, py0 + 14), a, font=f, fill=c + (255,)); x += d.textlength(a, font=f)
    d.line([(px0 + 60, py0 + 124), (px1 - 60, py0 + 124)], fill=(60, 62, 75, 255), width=2)
    bs = 118; bx = px0 + 40; by = py0 + 150
    d.rounded_rectangle([bx, by, bx + bs, by + bs], 22, fill=RED if rk == 1 else YEL)
    fr = fB(104); rs = str(rk); d.text((bx + (bs - d.textlength(rs, font=fr)) / 2, by - 2), rs, font=fr, fill=WHITE if rk == 1 else INK)
    fn = fB(112)
    while d.textlength(nm, font=fn) > px1 - bx - bs - 70: fn = fB(fn.size - 4)
    d.text((bx + bs + 32 + int((1 - u) * 40), by - 2), nm, font=fn, fill=(255, 255, 255, int(255 * u)))
    # --- context flag (slides in under the plate)
    if ctx and lt > 0.35:
        v = ease((lt - 0.35) / 0.3); fc = fO(34); cw = d.textlength(ctx, font=fc) + 50; cx = (W - cw) / 2
        d.rounded_rectangle([cx, py1 + 14, cx + cw, py1 + 74], 30, fill=(253, 215, 0, int(235 * v))); d.text((cx + 25, py1 + 24), ctx, font=fc, fill=INK + (int(255 * v),))
    # --- rank ladder: one slim pill per row, only where needed
    for rr in range(1, NR + 1):
        row = rr; y = ROWY[row] * 2; ours = rr >= rk; cur = rr == rk; need = src_has(row, st)
        if ours:
            label = LBL.get(ORDER[NR - rr], ORDER[NR - rr]); fl = fB(56); tw = d.textlength(label, font=fl); w = max(srcw(row), 110 + tw + 40)
            d.rounded_rectangle([12, y - 42, 12 + w, y + 42], 30, fill=(253, 215, 0, 255) if cur else PLATE)
            d.text((40, y - 34), str(rr), font=fB(60), fill=INK if cur else YEL); d.text((110, y - 30), label, font=fl, fill=INK if cur else WHITE)
        elif need:
            d.rounded_rectangle([12, y - 42, srcw(row), y + 42], 30, fill=PLATE); d.text((40, y - 34), str(rr), font=fB(60), fill=GREY); d.text((110, y - 30), '· · ·', font=fB(52), fill=(80, 82, 95))
        else:
            d.rounded_rectangle([12, y - 42, 200, y + 42], 30, fill=PLATE); d.text((40, y - 34), str(rr), font=fB(60), fill=GREY); d.text((92, y - 30), '· · ·', font=fB(52), fill=(80, 82, 95))
    # --- subscribe (covers MAGICAL EIGHT watermark ~ out y 2260-2300)
    w, h = 800, 150; sx = 320; sy = 2195
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 75, fill=RED + (255,), outline=WHITE + (255,), width=4)
    f1 = fB(70); f2 = fB(44); s1 = 'SUBSCRIBE'; s2 = 'MORE TOP LISTS DAILY'; t1w = d.textlength(s1, font=f1); bx2 = sx + (w - t1w - 76) / 2; by2 = sy + 22
    d.ellipse([bx2, by2 + 6, bx2 + 46, by2 + 52], fill=WHITE); d.rectangle([bx2 + 3, by2 + 30, bx2 + 43, by2 + 52], fill=WHITE); d.rectangle([bx2 - 5, by2 + 48, bx2 + 51, by2 + 56], fill=WHITE); d.ellipse([bx2 + 16, by2 + 54, bx2 + 30, by2 + 66], fill=WHITE)
    d.text((bx2 + 76, sy + 6), s1, font=f1, fill=WHITE); d.text((sx + (w - d.textlength(s2, font=f2)) / 2, sy + 90), s2, font=f2, fill=YEL)
    # --- channel signature (our bug): right side, always on
    # channel signature: small tab hanging from the title plate's bottom-right corner (branded, out of the play)
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = px1 - 40; tx0 = tx1 - sw - 70; ty0 = py1 - 4
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE)
    d.rectangle([tx0, ty0 - 6, tx1, ty0], fill=YEL + (255,))
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED + (255,)); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE + (255,))
    d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232, 255))
    im = Image.alpha_composite(im, ov).convert('RGB')
    if lt < 0.07 and t0 > 0: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.3)
    return im
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        ims = [frame(p[0] + 1.2).resize((270, 480)) for p in PL]
        s = Image.new('RGB', (270 * NR, 480)); [s.paste(im, (i * 270, 0)) for i, im in enumerate(ims)]; s.save('logs/stills2.jpg'); sys.exit()
    fc = ';'.join(f'[0:a]atrim={p[4]:.3f}:{p[4] + p[1] - p[0]:.3f},asetpts=PTS-STARTPTS[a{i}]' for i, p in enumerate(PL))
    fc += ';' + ''.join(f'[a{i}]' for i in range(NR)) + f'concat=n={NR}:v=0:a=1,loudnorm=I=-14:TP=-1.5[aout]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'src/src.mp4', '-filter_complex', fc, '-map', '[aout]', '-ar', '48000', 'logs/audio.wav'], check=True)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'logs/audio.wav', '-map', '0:v', '-map', '1:a',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', 'out/Insane Diagonal Passes.mp4'], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('TOTAL', TOTAL)
