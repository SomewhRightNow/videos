# MOST VALUABLE PLAYERS — Transfermarkt Aralık 2026 güncellemesi, geri sayım #10 -> #1 (kullanıcı 15.12, ref X @onedio 2132817585896915099).
# Veri: Transfermarkt 'wertvollstespieler' (15.12 doğrulandı) + Onedio. #10'da 5 oyuncu eşit (120M), #7'de 2, #3'te 3 -> 'TIED' etiketi.
# Görsel: ESPN haber fotoğrafları (gerçek), PRO plaka (kulüp renk şeridi + arma + bayrak + #sıra kutusu, #1 sarı), değer sayacı + çubuk,
# üstte başlık + 10'lu ilerleme çipleri, imza sekmesi, kırmızı SUBSCRIBE 'MORE TOP LISTS DAILY'. Ses: Chatterbox Turbo VO + Kevin MacLeod 'Pump'.
import os, sys, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
R = '/home/user/Filmler'; CR = f'{R}/_live/crests'; PH = 'src/ph'
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
W, H, FPS = 1440, 2560, 30
WHITE = (255, 255, 255); RED = (215, 25, 35); YEL = (255, 214, 10); PLATE = (11, 13, 20); INK = (12, 13, 18); GREY = (196, 199, 210); BG = (9, 10, 14)
# key, NAME, club, country, flag, crest id, club colour, value (M), rank, tie label, photo, crop centre x (px of 1296), zoom, crop top y
PL = {
 'arda':  ('ARDA GÜLER', 'REAL MADRID', 'TÜRKİYE', 'tr', 86, (254, 190, 16), 120, 10, '5-WAY TIE', 'arda_x3.jpg', 690, 1.0, 0),
 'kvara': ('KVARATSKHELIA', 'PARIS SAINT-GERMAIN', 'GEORGIA', 'ge', 160, (0, 65, 112), 130, 9, '', 'kvara_0.jpg', 650, 1.0, 0),
 'neves': ('JOÃO NEVES', 'PARIS SAINT-GERMAIN', 'PORTUGAL', 'pt', 160, (0, 65, 112), 140, 7, 'TIED', 'neves_0.jpg', 600, 1.0, 0),
 'vitinha': ('VITINHA', 'PARIS SAINT-GERMAIN', 'PORTUGAL', 'pt', 160, (0, 65, 112), 140, 7, 'TIED', 'vitinha_0.jpg', 690, 1.0, 0),
 'pedri': ('PEDRI', 'FC BARCELONA', 'SPAIN', 'es', 83, (165, 0, 68), 150, 6, '', 'pedri_0.jpg', 800, 1.0, 0),
 'olise': ('MICHAEL OLISE', 'BAYERN MUNICH', 'FRANCE', 'fr', 132, (220, 5, 45), 200, 3, 'TIED', 'olise_2.jpg', 620, 1.0, 0),
 'bellingham': ('JUDE BELLINGHAM', 'REAL MADRID', 'ENGLAND', 'gb-eng', 86, (254, 190, 16), 200, 3, 'TIED', 'bellingham_3.jpg', 760, 1.25, 0),
 'mbappe': ('KYLIAN MBAPPÉ', 'REAL MADRID', 'FRANCE', 'fr', 86, (254, 190, 16), 200, 3, 'TIED', 'mbappe_0.jpg', 640, 1.0, 0),
 'haaland': ('ERLING HAALAND', 'MANCHESTER CITY', 'NORWAY', 'no', 382, (108, 171, 221), 220, 2, '', 'haaland_4.jpg', 700, 1.0, 0),
 'yamal': ('LAMINE YAMAL', 'FC BARCELONA', 'SPAIN', 'es', 83, (165, 0, 68), 250, 1, '', 'yamal_1.jpg', 680, 1.0, 0),
}
ORDER = ['arda', 'kvara', 'neves', 'vitinha', 'pedri', 'olise', 'bellingham', 'mbappe', 'haaland', 'yamal']   # VO satırı 1..10
TIED10 = 'ALSO €120M: D. DOUÉ · FERMÍN LÓPEZ · E. ANDERSON · Y. DIOMANDE'
# layout
HX0, HX1 = 70, W - 70
PY0, PY1 = 470, 1640                       # photo panel
QY0, QY1 = 1690, 2215                      # PRO plate

def crest(tid, size):
    p = f'{CR}/{tid}.png'
    if not os.path.exists(p):
        for kind in ('500-dark', '500'):
            subprocess.run(['curl', '-s', '-o', p, f'https://a.espncdn.com/i/teamlogos/soccer/{kind}/{tid}.png'])
            try: Image.open(p).verify(); break
            except Exception: pass
    c = Image.open(p).convert('RGBA'); c.thumbnail((size, size), Image.LANCZOS)
    out = Image.new('RGBA', (size, size)); out.paste(c, ((size - c.width) // 2, (size - c.height) // 2), c); return out

def fit(d, text, fn, size, maxw):
    f = fn(size)
    while d.textlength(text, font=f) > maxw and size > 20: size -= 2; f = fn(size)
    return f

def rmask(w, h, r):
    m = Image.new('L', (w, h)); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255); return m

PW, PHh = HX1 - HX0, PY1 - PY0
def photo_src(k):
    _, _, _, _, _, _, _, _, _, _, fn, cx, zoom, top = PL[k]
    im = Image.open(f'{PH}/{fn}').convert('RGB')
    ch = im.height / zoom; cw = ch * PW / PHh
    x0 = min(max(0, cx - cw / 2), im.width - cw); y0 = min(top, im.height - ch)
    big = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((int(PW * 1.10), int(PHh * 1.10)), Image.LANCZOS)
    big = big.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(big).enhance(1.08)).enhance(1.05)
PHOTO = {k: photo_src(k) for k in PL}
PMASK = rmask(PW, PHh, 34)
# alt gradyan (fotoğrafın altı plakaya yumuşak geçsin)
GRAD = Image.new('RGBA', (PW, PHh)); gd = ImageDraw.Draw(GRAD)
for y in range(PHh - 260, PHh): gd.line([0, y, PW, y], fill=(0, 0, 0, int(150 * ((y - (PHh - 260)) / 260) ** 1.6)))

def kb(img, lt, dur, d0=0.0):
    """Ken Burns: 1.10x kaynaktan yavaş yakınlaşma (1.00 -> 1.06) + hafif kayma."""
    s = 1.0 + 0.06 * min(1, lt / max(dur, 0.1))
    w, h = int(PW * 1.10 / s), int(PHh * 1.10 / s)
    x = (img.width - w) // 2 + int(d0 * 20 * lt); y = (img.height - h) // 2
    return img.crop((x, y, x + w, y + h)).resize((PW, PHh), Image.BILINEAR)

def header(cur_idx):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    lab = 'UPDATED'; fl = fO(34); lw = d.textlength(lab, font=fl)
    d.rounded_rectangle([HX0, 70, HX0 + lw + 80, 128], 29, fill=RED)
    d.ellipse([HX0 + 22, 90, HX0 + 40, 108], fill=WHITE); d.text((HX0 + 52, 99), lab, font=fl, fill=WHITE, anchor='lm')
    d.text((HX1, 99), 'TRANSFERMARKT · DEC 2026', font=fO(34), fill=GREY, anchor='rm')
    d.text((HX0, 150), "WORLD'S MOST", font=fB(118), fill=WHITE)
    d.text((HX0 + d.textlength("WORLD'S MOST ", font=fB(118)), 150), 'VALUABLE', font=fB(118), fill=YEL)
    d.text((HX0, 262), 'PLAYERS · TOP 10', font=fB(84), fill=WHITE)
    # ilerleme çipleri (sıra no, eşitlik dahil)
    ranks = [PL[k][7] for k in ORDER]; cw = (PW - 9 * 12) / 10; y0 = 378
    for i, r in enumerate(ranks):
        x = HX0 + i * (cw + 12); past = cur_idx is not None and i < cur_idx; cur = cur_idx == i
        fill = (YEL if r == 1 else WHITE) if cur else ((44, 47, 60) if past else (24, 26, 34))
        d.rounded_rectangle([x, y0, x + cw, y0 + 62], 14, fill=fill)
        d.text((x + cw / 2, y0 + 33), f'#{r}', font=fB(46), fill=INK if cur else (GREY if past else (95, 98, 112)), anchor='mm')
    return im

def plate(k, lt):
    name, club, ctry, flag, tid, col, val, rank, tie = PL[k][:9]
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rounded_rectangle([HX0, QY0 + 12, HX1, QY1 + 16], 30, fill=(0, 0, 0, 160))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16))); d = ImageDraw.Draw(im)
    d.rounded_rectangle([HX0, QY0, HX1, QY1], 30, fill=PLATE + (255,))
    st = Image.new('RGBA', (PW, 12), col + (255,)); m = rmask(PW, QY1 - QY0, 30).crop((0, 0, PW, 12)); im.paste(st, (HX0, QY0), m); d = ImageDraw.Draw(im)
    # üst satır: kırmızı çip + kulüp
    lab = 'MARKET VALUE'; fl = fO(30); lw = d.textlength(lab, font=fl)
    d.rounded_rectangle([HX0 + 36, QY0 + 36, HX0 + 36 + lw + 76, QY0 + 88], 26, fill=RED)
    d.ellipse([HX0 + 56, QY0 + 53, HX0 + 74, QY0 + 71], fill=WHITE); d.text((HX0 + 88, QY0 + 62), lab, font=fl, fill=WHITE, anchor='lm')
    d.text((HX1 - 40, QY0 + 62), club, font=fO(32), fill=GREY, anchor='rm')
    d.line([HX0 + 36, QY0 + 114, HX1 - 36, QY0 + 114], fill=(255, 255, 255, 34), width=2)
    cy = QY0 + 228; cs = 160
    im.alpha_composite(crest(tid, cs), (HX0 + 50, cy - cs // 2)); d = ImageDraw.Draw(im)
    bw, bh = 236, 172; bx1 = HX1 - 46; bx0 = bx1 - bw; by0 = cy - bh / 2
    d.rounded_rectangle([bx0, by0, bx1, by0 + bh], 24, fill=YEL if rank == 1 else WHITE)
    d.text(((bx0 + bx1) / 2, cy + (-8 if tie else 4)), f'#{rank}', font=fB(150 if not tie else 128), fill=INK, anchor='mm')
    if tie:
        d.text(((bx0 + bx1) / 2, by0 + bh - 22), tie, font=fO(26), fill=RED, anchor='mm')
    nx0 = HX0 + 50 + cs + 36; nmax = bx0 - 34 - nx0
    d.text((nx0, cy - 30), name, font=fit(d, name, fB, 124, nmax), fill=WHITE, anchor='lm')
    fl = Image.open(f'{PH}/flag_{flag}.png').convert('RGBA'); fl = fl.resize((64, int(64 * fl.height / fl.width)), Image.LANCZOS)
    im.alpha_composite(fl, (int(nx0 + 4), int(cy + 58 - fl.height / 2))); d = ImageDraw.Draw(im)
    d.text((nx0 + 84, cy + 58), ctry, font=fO(38), fill=GREY, anchor='lm')
    # değer sayacı + çubuk
    p = min(1, max(0, (lt - 0.15) / 0.7)); p = 1 - (1 - p) ** 3
    v = round(val * p)
    gy0, gy1 = QY1 - 132, QY1 - 32
    d.rounded_rectangle([HX0 + 36, gy0, HX1 - 36, gy1], 22, fill=(25, 28, 40))
    vt = f'€{v}M'; fv = fB(92); d.text((HX0 + 70, (gy0 + gy1) / 2 + 2), vt, font=fv, fill=YEL, anchor='lm')
    bx = HX0 + 70 + d.textlength('€250M', font=fv) + 40; bxe = HX1 - 70; byc = (gy0 + gy1) / 2
    d.rounded_rectangle([bx, byc - 13, bxe, byc + 13], 13, fill=(48, 52, 68))
    d.rounded_rectangle([bx, byc - 13, bx + max(26, (bxe - bx) * (val * p) / 250), byc + 13], 13, fill=YEL if rank == 1 else WHITE)
    if k == 'arda':
        d.text((W / 2, QY1 + 40), TIED10, font=fit(d, TIED10, fO, 34, PW - 40), fill=GREY, anchor='mm')
    return im

def chrome(im):
    d = ImageDraw.Draw(im)
    sg = '@somewhrightnow'; fsg = fO(26); sgw = d.textlength(sg, font=fsg); tx1 = HX1 - 24; tx0 = tx1 - sgw - 70; ty0 = PY1 - 70
    d.rounded_rectangle([tx0, ty0, tx1, ty0 + 52], 20, fill=PLATE + (225,))
    d.rounded_rectangle([tx0 + 16, ty0 + 15, tx0 + 46, ty0 + 37], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 20), (tx0 + 27, ty0 + 32), (tx0 + 37, ty0 + 26)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 11), sg, font=fsg, fill=(225, 226, 232))
    pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2330; t2 = 'MORE TOP LISTS DAILY'
    d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1 = 'SUBSCRIBE'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=YEL)

# ---- zaman çizelgesi (VO satır süreleri) ----
import soundfile as sf
VO = [sf.read(f'vo/l{i:02d}.wav')[0] for i in range(12)]
VSR = sf.info('vo/l00.wav').samplerate
def trim(a):
    i = np.where(np.abs(a) > 0.01)[0]; return a[max(0, i[0] - 600): i[-1] + 2400] if len(i) else a
VO = [trim(a) for a in VO]
GAP = [0.35] * 12; GAP[0] = 0.25; GAP[9] = 0.55; GAP[10] = 0.5; GAP[2] = 0.3
SEGS = []; t = 0.12
for i, a in enumerate(VO):
    dur = len(a) / VSR + GAP[i]
    if i == 11: dur += 1.6
    SEGS.append((t - (0.12 if i == 0 else 0), t + dur, i)); t += dur
TOTAL = t
VO_AT = [s[0] + (0.12 if s[2] == 0 else 0) for s in SEGS]

HOOK = ['haaland', 'mbappe', 'arda', 'olise']
def hook_panel(lt):
    pan = Image.new('RGB', (PW, PHh)); hw, hh = PW // 2, PHh // 2
    for j, k in enumerate(HOOK):
        tile = PHOTO[k].resize((int(PW * 1.10), int(PHh * 1.10)))
        s = 1.0 + 0.04 * lt; w, h = int(hw * 1.6 / s), int(hh * 1.6 / s)
        cx, cy = tile.width // 2, tile.height // 2 - 40
        tile = tile.crop((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)).resize((hw, hh))
        pan.paste(tile, ((j % 2) * hw, (j // 2) * hh))
    pan = ImageEnhance.Brightness(pan).enhance(0.42)
    d = ImageDraw.Draw(pan); d.line([hw, 0, hw, PHh], fill=BG, width=8); d.line([0, hh, PW, hh], fill=BG, width=8)
    a = min(1, lt / 0.25)
    t1, t2 = 'THE NEW TOP 10', 'IS IN.'
    d.text((PW / 2, PHh / 2 - 150), t1, font=fB(150), fill=WHITE, anchor='mm')
    d.text((PW / 2, PHh / 2 + 10), t2, font=fB(150), fill=WHITE, anchor='mm')
    if lt > 0.9:
        f = fB(132); tw = d.textlength('#1 IS ONLY 19', font=f)
        d.rounded_rectangle([PW / 2 - tw / 2 - 40, PHh / 2 + 120, PW / 2 + tw / 2 + 40, PHh / 2 + 290], 24, fill=YEL)
        d.text((PW / 2, PHh / 2 + 205), '#1 IS ONLY 19', font=f, fill=INK, anchor='mm')
    return pan

def end_panel(lt):
    pan = Image.new('RGB', (PW, PHh), (16, 18, 26)); d = ImageDraw.Draw(pan)
    d.text((PW / 2, 90), 'THE FULL TOP 10', font=fB(96), fill=WHITE, anchor='mm')
    rows = list(reversed(ORDER)); rh = (PHh - 190) / 10
    for j, k in enumerate(rows):
        y = 170 + j * rh; name, club, ctry, flag, tid, col, val, rank = PL[k][:8]
        a = min(1, max(0, (lt - j * 0.05) / 0.2))
        if a <= 0: continue
        d.rounded_rectangle([30, y + 6, PW - 30, y + rh - 6], 16, fill=(52, 40, 10) if rank == 1 else (28, 31, 42))
        d.text((90, y + rh / 2), f'#{rank}', font=fB(64), fill=YEL if rank == 1 else GREY, anchor='mm')
        cr = crest(tid, int(rh - 26)); pan.paste(cr, (160, int(y + 13)), cr)
        d.text((175 + rh, y + rh / 2), name, font=fit(d, name, fB, 64, 660), fill=WHITE, anchor='lm')
        d.text((PW - 60, y + rh / 2), f'€{val}M', font=fB(64), fill=YEL, anchor='rm')
    return pan

HEAD = {None: header(None)}
for i in range(10): HEAD[i] = header(i)
PLATES = {}
def end_plate(lt):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([HX0, QY0, HX1, QY1], 30, fill=PLATE + (255,))
    d.text((W / 2, QY0 + 175), 'WHO DESERVES #1?', font=fB(150), fill=YEL, anchor='mm')
    d.text((W / 2, QY0 + 330), 'TELL US IN THE COMMENTS', font=fO(52), fill=WHITE, anchor='mm')
    d.text((W / 2, QY0 + 430), 'Values: Transfermarkt, December 2026', font=fO(32), fill=GREY, anchor='mm')
    return im
def hook_plate():
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([HX0, QY0, HX1, QY1], 30, fill=PLATE + (255,))
    d.text((W / 2, QY0 + 170), 'COUNTDOWN', font=fB(160), fill=WHITE, anchor='mm')
    d.text((W / 2, QY0 + 330), '#10  →  #1', font=fB(120), fill=YEL, anchor='mm')
    d.text((W / 2, QY0 + 445), 'MARKET VALUES IN EUROS', font=fO(36), fill=GREY, anchor='mm')
    return im
HPLATE = hook_plate(); EPLATE = end_plate(0)

def frame(t):
    s0, s1, i = [s for s in SEGS if s[0] <= t][-1]; lt = t - s0; dur = s1 - s0
    im = Image.new('RGBA', (W, H), BG + (255,))
    if i == 0: pan = hook_panel(lt); head = HEAD[None]
    elif i == 11: pan = end_panel(lt); head = HEAD[9]
    else:
        k = ORDER[i - 1]; pan = kb(PHOTO[k], lt, dur, d0=(1 if i % 2 else -1)); head = HEAD[i - 1]
    pan = pan.convert('RGBA')
    if 0 < i < 11: pan.alpha_composite(GRAD)
    # giriş: beyaz flaş + hafif kayma
    if i > 0 and lt < 0.2:
        wv = Image.new('RGBA', pan.size, (255, 255, 255, int(150 * (1 - lt / 0.2)))); pan.alpha_composite(wv)
    im.paste(pan, (HX0, PY0), PMASK)
    im.alpha_composite(head)
    if i == 0: im.alpha_composite(HPLATE)
    elif i == 11: im.alpha_composite(EPLATE)
    else:
        k = ORDER[i - 1]
        pl = plate(k, lt)
        if lt < 0.25:  # plaka alttan kayarak
            off = int((1 - (lt / 0.25)) ** 2 * 120); pl = pl.transform(pl.size, Image.AFFINE, (1, 0, 0, 0, 1, -off))
        im.alpha_composite(pl)
    im = im.convert('RGB'); chrome(im)
    return im

def audio():
    vo = np.zeros(int((TOTAL + 0.5) * VSR))
    for a, at in zip(VO, VO_AT):
        k = int(at * VSR); vo[k:k + len(a)] += a
    sf.write('logs/vo_full.wav', vo, VSR)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'logs/vo_full.wav', '-ss', '0', '-i', f'{R}/_music/cand/Pump.mp3', '-filter_complex',
                    f'[1:a]atrim=0:{TOTAL:.2f},volume=0.9,afade=t=out:st={TOTAL - 1.5:.2f}:d=1.5[m];[0:a]aresample=48000,asplit[v1][v2];'
                    f'[m]aresample=48000[m2];[m2][v1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[md];[md][v2]amix=inputs=2:weights=0.55 1:normalize=0,'
                    f'loudnorm=I=-14:TP=-1.5,atrim=0:{TOTAL:.2f}', '-ar', '48000', '-ac', '2', 'logs/mix.wav'], check=True)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'stills':
        ts = [s[0] + 1.2 for s in SEGS]
        ims = [frame(x).resize((360, 640)) for x in ts]
        sh = Image.new('RGB', (360 * 6, 640 * 2)); [sh.paste(im, ((j % 6) * 360, (j // 6) * 640)) for j, im in enumerate(ims)]; sh.save('logs/stills.jpg', quality=88)
        frame(SEGS[10][0] + 1.5).save('logs/still_yamal.png'); frame(SEGS[1][0] + 1.5).save('logs/still_arda.png'); print('TOTAL', round(TOTAL, 2)); sys.exit()
    audio()
    out = 'out/Most Valuable Players 2026.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'logs/mix.wav', '-map', '0:v', '-map', '1:a',
                          '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for j in range(int(TOTAL * FPS)): p.stdin.write(frame(j / FPS).tobytes())
    p.stdin.close(); p.wait(); print('TOTAL', TOTAL, out)
