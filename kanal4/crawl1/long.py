# The World Amazes — crawl1 LONG (16:9 2560x1440, 30 fps): NASA crawler-transporter.
# All footage NASA (public domain). Every shot moves (slow push-in / pan on real video); numbers are animated graphics ON the footage.
# python3 long.py  [PREVIEW=t,t,...]  [PIECES=0 reuses base.mp4]
import os, sys, json, math, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
B = '/dev/shm/crawl1/L'; S = '/dev/shm/crawl1/src'; os.makedirs(B, exist_ok=True)
VW, VH, FPS = 2560, 1440, 30; GAP, TAIL, HEAD = 0.25, 5.0, 0.6
FD = '/home/user/Filmler/fonts'; AMBER = (255, 178, 32); GREEN = (46, 229, 157); RED = (226, 40, 48)
FB = lambda z: ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', int(z))
FM = lambda z: ImageFont.truetype(f'{FD}/GeistMono-Bold.ttf', int(z))
ease = lambda x: 0 if x <= 0 else 1 if x >= 1 else 1 - (1 - x) ** 3
L = json.load(open('lines.json')); N = len(L)
dur = [sf.info(f'vo/{i:02d}.wav').duration for i in range(N)]
start = []; t = HEAD
for i, d in enumerate(dur):
    start.append(t); t += d + GAP + (0.5 if L[i][0] in ('h4', 'p6', 'm5', 'd5', 'r4', 'x4') else 0)   # breath at chapter ends
END = t + TAIL
WJ = f'{B}/words.json'
if not os.path.exists(WJ) or json.load(open(WJ)).get('n') != N:
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8'); W = {'n': N}
    for i in range(N):
        a, sr = sf.read(f'vo/{i:02d}.wav')
        if a.ndim > 1: a = a.mean(1)
        a16 = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
        W[str(i)] = [(w.word.strip(), w.start, w.end) for s in m.transcribe(a16, language='en', word_timestamps=True)[0] for w in s.words]
    json.dump(W, open(WJ, 'w'))
W = json.load(open(WJ))
def wt(i, key, nth=0):
    k = 0
    for w, a, b in W[str(i)]:
        if key.lower() in w.lower():
            if k == nth: return start[i] + a
            k += 1
    return start[i] + dur[i] * 0.3
# ---------------- shot list: line -> [(src, offset_s, move)]  move: in/out/l/r/u (push-in, pull-out, pan left/right, tilt up)
SH = {
 'h1': [('launch2', 52.0, 'in'), ('launch1', 50.0, 'u')],
 'h2': [('launch2', 333.0, 'r'), ('broll', 205.0, 'in')],
 'h3': [('drone', 96.0, 'r'), ('m2500', 98.0, 'in'), ('apollo', 640.0, 'l')],
 'h4': [('m2500', 34.0, 'in'), ('driver', 150.0, 'r')],
 'p1': [('apollo', 1046.0, 'in')],
 'p2': [('apollo', 20.0, 'u'), ('apollo', 1244.0, 'in')],
 'p3': [('apollo', 118.0, 'in'), ('apollo', 412.0, 'r')],
 'p4': [('apollo', 462.0, 'in'), ('apollo', 508.0, 'l'), ('rover', 140.0, 'in')],
 'p5': [('hist', 39.0, 'in'), ('hist', 92.0, 'r'), ('hist', 150.0, 'in')],
 'p6': [('apollo', 902.0, 'in'), ('apollo', 952.0, 'l')],
 'm1': [('driver', 17.0, 'in'), ('m2500', 121.0, 'r')],
 'm2': [('drone', 112.0, 'l'), ('ct2vab', 104.0, 'in')],
 'm3': [('m2500', 101.0, 'in'), ('ct2vab', 199.0, 'r'), ('ct2vab', 270.0, 'in')],
 'm4': [('m2500', 166.0, 'in'), ('m2500', 323.0, 'r')],
 'm5': [('ct2vab', 33.0, 'in'), ('launchroll', 205.0, 'r'), ('m2500', 189.0, 'in')],
 'd1': [('broll', 164.0, 'u'), ('broll', 215.0, 'in')],
 'd2': [('broll', 128.0, 'in'), ('driver', 133.0, 'r')],
 'd3': [('tl39b', 14.0, 'in'), ('drone', 125.0, 'l')],
 'd4': [('m2500', 211.0, 'in'), ('ct2vab', 530.0, 'r'), ('m2500', 480.0, 'in')],
 'd5': [('ct2vab', 81.0, 'in'), ('m2500', 413.0, 'r')],
 'r1': [('broll', 252.0, 'in'), ('broll', 265.0, 'u')],
 'r2': [('broll', 278.0, 'u')],
 'r3': [('broll', 240.0, 'in'), ('m2500', 256.0, 'r')],
 'r4': [('tl39b', 38.0, 'in'), ('tl39b', 84.0, 'r')],
 'x1': [('apollo', 1196.0, 'in'), ('apollo', 1295.0, 'u'), ('apollo', 1343.0, 'in')],
 'x2': [('shuttle', 60.0, 'in'), ('shuttle', 88.0, 'r')],
 'x3': [('sunset', 62.0, 'in'), ('rover', 176.0, 'r')],
 'x4': [('ct2vab', 294.0, 'in'), ('ct2vab', 317.0, 'r'), ('m2500', 280.0, 'in')],
 'e1': [('launch2', 70.0, 'u'), ('launch1', 34.0, 'in')],
 'e2': [('sunset', 6.0, 'r'), ('apollo', 612.0, 'in')],
 'e3': [('drone', 300.0, 'in')],
}
ARCH = {'apollo': (1280, 720, 4 / 3), 'hist': (720, 486, 4 / 3)}   # 4:3 archive -> framed card over blurred fill
LOUD = {'launch1', 'launch2'}                                       # keep natural sound up on launches
pieces = []
for i, (key, _) in enumerate(L):
    shots = SH[key]; a0 = 0.0 if i == 0 else start[i] - GAP / 2
    b0 = (start[i + 1] - GAP / 2) if i < N - 1 else END
    for k, (src, off, mv) in enumerate(shots):
        a = a0 + (b0 - a0) * k / len(shots); b = a0 + (b0 - a0) * (k + 1) / len(shots)
        pieces.append(dict(i=i, key=key, src=src, off=off, mv=mv, ta=a, tb=b))
for p in pieces: print(f"{p['ta']:6.2f} {p['tb']-p['ta']:4.1f} {p['key']:3s} {p['src']} {p['off']}")
print('END', round(END, 2), 'shots', len(pieces))
def move_expr(mv, d):
    u = f'min(t/{d:.3f},1)'
    if mv == 'out': z = f'(1.12-0.12*{u})'
    else: z = f'(1.0+0.10*{u})' if mv == 'in' else '1.12'
    return z, u
def render_piece(k, p):
    out = f'{B}/p{k:03d}.mp4'; nf = round(p['tb'] * FPS) - round(p['ta'] * FPS); d = nf / FPS; src = f"{S}/{p['src']}.mp4"
    z, u = move_expr(p['mv'], d); mv = p['mv']
    px = {'l': f'(iw-{VW})*(1-{u})', 'r': f'(iw-{VW})*{u}'}.get(mv, f'(iw-{VW})/2')
    py = {'u': f'(ih-{VH})*(1-{u})'}.get(mv, f'(ih-{VH})/2')
    if p['src'] in ARCH:
        w0, h0, ar = ARCH[p['src']]; cw = int(h0 * ar) // 2 * 2
        cardw, cardh = 1720, 1290
        fc = (f"[0:v]fps={FPS},crop={cw}:{h0},split[a][b];"
              f"[a]scale={VW}:-2,crop={VW}:{VH},boxblur=30:3,eq=brightness=-0.32:saturation=0.6[bg];"
              f"[b]scale='{cardw}*{z}':-2:eval=frame:flags=lanczos,crop={cardw}:{cardh}:'{px.replace(str(VW), str(cardw))}':'{py.replace(str(VH), str(cardh))}',"
              f"unsharp=5:5:0.6,pad={cardw + 16}:{cardh + 16}:8:8:color=0xE8E2D0[fg];"
              f"[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]")
    else:
        fc = (f"[0:v]fps={FPS},scale={VW}:{VH}:force_original_aspect_ratio=increase:flags=lanczos,crop={VW}:{VH},"
              f"scale='{VW}*{z}':-2:eval=frame:flags=lanczos,crop={VW}:{VH}:'{px}':'{py}',unsharp=5:5:0.4,format=yuv420p[v]")
    g = '0' if p['src'] in LOUD else '-14'
    fc += f";[0:a]aresample=48000,volume={g}dB,afade=t=in:d=0.05,afade=t=out:st={max(0, d - 0.08):.3f}:d=0.08[a]"
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f"{p['off']:.3f}", '-i', src, '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
                    '-frames:v', str(nf), '-t', f'{d:.4f}', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p',
                    '-c:a', 'pcm_s16le', '-ac', '2', '-ar', '48000', out.replace('.mp4', '.mov')], check=True)
    return out.replace('.mp4', '.mov')
# ---------------- graphics
def shadow(im, r=22, a=0.75):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a)))
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); o.alpha_composite(sh, (0, 8)); o.alpha_composite(im); return o
def fade(im, a):
    if a >= 1: return im
    im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * max(0, a)))); return im
def pill(text, font, fg=(255, 255, 255), bg=(6, 10, 18, 215), pad=(34, 18), dot=None):
    d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); bb = d0.textbbox((0, 0), text, font=font)
    w = bb[2] - bb[0] + pad[0] * 2 + (40 if dot else 0); h = font.size + pad[1] * 2
    im = Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 16, fill=bg); x = pad[0]
    if dot: d.ellipse([x, h / 2 - 10, x + 20, h / 2 + 10], fill=dot + (255,)); x += 40
    d.text((x - bb[0], pad[1] - bb[1] + (font.size - (bb[3] - bb[1])) / 2), text, font=font, fill=fg + (255,))
    for c in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        sx = 1 if c[0] == 0 else -1; sy = 1 if c[1] == 0 else -1
        d.line([c, (c[0] + 30 * sx, c[1])], fill=GREEN + (255,), width=6); d.line([c, (c[0], c[1] + 30 * sy)], fill=GREEN + (255,), width=6)
    return im
def big(num, unit, sub=None, align='l'):
    im = Image.new('RGBA', (1300, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x, an = (40, 'ls') if align == 'l' else (650, 'ms')
    d.text((x, 230), num, font=FB(230), fill=AMBER + (255,), anchor=an, stroke_width=10, stroke_fill=(0, 0, 0, 255))
    d.text((x, 320), unit, font=FB(80), fill=(255, 255, 255, 255), anchor=an, stroke_width=7, stroke_fill=(0, 0, 0, 255))
    o = shadow(im)
    if sub:
        s = pill(sub, FM(46)); o.alpha_composite(s, (x if align == 'l' else int(650 - s.width / 2), 358))
    return o
CACHE = {}
def C(key, fn):
    if key not in CACHE: CACHE[key] = fn()
    return CACHE[key]
def put(im, o, x, y, a=1.0, slide=0.0):
    o = fade(o, a); im.alpha_composite(o, (int(x - slide * (1 - a) * 60), int(y)))
CH = {'p1': 'PART 1 · THE PROBLEM', 'm1': 'PART 2 · THE MACHINE', 'd1': 'PART 3 · THE DRIVE', 'r1': 'PART 4 · THE RAMP', 'x1': 'PART 5 · SIXTY YEARS ON'}
CHI = {k: [i for i in range(N) if L[i][0] == k][0] for k in CH}
def chapter_tag(im, t):
    cur = None
    for k, i in CHI.items():
        if t >= start[i] - 0.2: cur = k
    if cur is None or t > END - TAIL: return
    i = CHI[cur]; a = ease((t - start[i] + 0.2) / 0.4)
    if t < start[i] + 3.2:   # big chapter slam, then shrink to corner tag
        o = C(('chb', cur), lambda: shadow(chap_big(CH[cur]))); put(im, o, VW / 2 - o.width / 2, 520, a)
    else:
        put(im, C(('chs', cur), lambda: pill(CH[cur], FM(40), fg=AMBER)), 80, 70, ease((t - start[i] - 3.2) / 0.3))
def chap_big(txt):
    part, name = txt.split(' · ')
    im = Image.new('RGBA', (1800, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((900, 120), part, font=FM(70), fill=AMBER + (255,), anchor='ms', stroke_width=5, stroke_fill=(0, 0, 0, 255))
    d.text((900, 300), name, font=FB(190), fill=(255, 255, 255, 255), anchor='ms', stroke_width=10, stroke_fill=(0, 0, 0, 255))
    d.rectangle([700, 340, 1100, 352], fill=AMBER + (255,)); return im
def cars(im, t0, t, x0, y0, n_total=160, lab='AS HEAVY AS ~1,600 CARS'):
    n = int(min(1, max(0, (t - t0) / 1.6)) * n_total); d = ImageDraw.Draw(im); cw, ch, cols = 56, 32, 16
    for k in range(n):
        x = x0 + (k % cols) * (cw + 12); y = y0 + (k // cols) * (ch + 16)
        d.rounded_rectangle([x, y + 9, x + cw, y + ch], 8, fill=(255, 255, 255, 235)); d.rounded_rectangle([x + 11, y, x + cw - 13, y + 15], 6, fill=(255, 255, 255, 235))
        d.ellipse([x + 6, y + ch - 7, x + 20, y + ch + 7], fill=(20, 20, 20, 255)); d.ellipse([x + cw - 20, y + ch - 7, x + cw - 6, y + ch + 7], fill=(20, 20, 20, 255))
    if n >= n_total: put(im, C(('cl', lab), lambda: pill(lab + '  (1 ICON = 10 CARS)', FM(40), fg=AMBER)), x0, y0 + 10 * (ch + 16) + 20)
def counter(im, t0, t, v1, fmt, unit, sub, x, y, dt=1.0):
    v = v1 * ease((t - t0) / dt); a = ease((t - t0 + 0.1) / 0.3)
    put(im, big(fmt(v), unit, sub if t - t0 > dt else None), x, y, a)
def height_bar(im, t0, t, x, y):
    d = ImageDraw.Draw(im); H = 900; u = ease((t - t0) / 1.4); h = H * u; base = y + H
    d.rectangle([x, base - h, x + 26, base], fill=AMBER + (255,))
    for k in range(0, 8):
        yy = base - H * k / 7.26
        if yy >= base - h: d.line([(x - 22, yy), (x, yy)], fill=(255, 255, 255, 255), width=5)
    v = int(363 * u); d.text((x + 60, base - h + 70), f'{v} FT', font=FB(150), fill=(255, 255, 255, 255), anchor='ls', stroke_width=8, stroke_fill=(0, 0, 0, 255))
    if u >= 1: put(im, C('hb', lambda: pill('≈ 111 M · A 36-STOREY BUILDING', FM(44), fg=AMBER)), x + 60, base - h + 110)
def stackbar(im, t0, t, x, y, a_lab='CRAWLER 6.6M LB', b_val=11, b_lab='ROCKET + TOWER ~11M LB', total='~17.6 MILLION LB ON THE MOVE'):
    d = ImageDraw.Draw(im); H = 760; base = y + H; k = 6.6 + b_val; h1 = H * 6.6 / k; h2 = H * b_val / k * ease((t - t0) / 0.9)
    d.rectangle([x, base - h1, x + 220, base], fill=(160, 166, 176, 245)); d.text((x + 260, base - h1 / 2), a_lab, font=FM(50), fill=(255, 255, 255, 255), anchor='lm', stroke_width=5, stroke_fill=(0, 0, 0, 255))
    if h2 > 2:
        d.rectangle([x, base - h1 - h2, x + 220, base - h1], fill=AMBER + (250,)); d.text((x + 260, base - h1 - h2 / 2), b_lab, font=FM(50), fill=AMBER + (255,), anchor='lm', stroke_width=5, stroke_fill=(0, 0, 0, 255))
    if t - t0 > 1.0: put(im, C(('tot', total), lambda: pill(total, FB(64), fg=AMBER)), x, base + 40, ease((t - t0 - 1.0) / 0.3))
def race(im, t0, t, x, y, w=1500):
    d = ImageDraw.Draw(im); u = max(0, t - t0); pw = min(1, u / 2.6); pc = pw * 0.82 / 3.0
    for k, (lab, p, col) in enumerate((('YOU, WALKING · ~3 MPH', pw, (255, 255, 255)), ('CRAWLER, LOADED · 0.82 MPH (1.3 KM/H)', pc, AMBER))):
        yy = y + k * 190; d.rounded_rectangle([x, yy + 70, x + w, yy + 104], 17, fill=(0, 0, 0, 160))
        d.rounded_rectangle([x, yy + 70, x + max(34, w * p), yy + 104], 17, fill=col + (255,))
        d.text((x, yy + 50), lab, font=FM(52), fill=col + (255,), anchor='ls', stroke_width=5, stroke_fill=(0, 0, 0, 255))
def clock(im, t0, t, cx, cy, hours=12):
    d = ImageDraw.Draw(im); r = 230; u = min(1, max(0, (t - t0) / 2.6)); hh = hours * ease(u)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(6, 10, 18, 215), outline=AMBER + (255,), width=14)
    for k in range(12):
        a_ = k / 12 * 2 * math.pi; d.line([(cx + math.sin(a_) * (r - 46), cy - math.cos(a_) * (r - 46)), (cx + math.sin(a_) * (r - 18), cy - math.cos(a_) * (r - 18))], fill=(255, 255, 255, 255), width=8)
    for L_, ang, w in ((r - 60, hh * 2 * math.pi, 12), (r - 105, hh / 12 * 2 * math.pi, 18)):
        d.line([(cx, cy), (cx + math.sin(ang) * L_, cy - math.cos(ang) * L_)], fill=AMBER + (255,), width=w)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=AMBER + (255,))
    d.text((cx, cy + r + 140), f'{hh:4.1f} HOURS', font=FB(130), fill=(255, 255, 255, 255), anchor='ms', stroke_width=8, stroke_fill=(0, 0, 0, 255))
    d.text((cx, cy + r + 220), '4 MILES · 6.4 KM', font=FM(56), fill=AMBER + (255,), anchor='ms', stroke_width=5, stroke_fill=(0, 0, 0, 255))
def fuel(im, t0, t, cx, cy):
    d = ImageDraw.Draw(im); u = min(1, max(0, (t - t0) / 3.0)); r = 300
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(6, 10, 18, 220)); d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(255, 255, 255, 255), width=14)
    d.arc([cx - r + 9, cy - r + 9, cx + r - 9, cy + r - 9], 324, 360, fill=RED + (255,), width=24)
    ang = math.pi * (1 - 0.85 * ease(u)); d.line([(cx, cy), (cx + math.cos(ang) * (r - 35), cy - math.sin(ang) * (r - 35))], fill=AMBER + (255,), width=16)
    d.text((cx - r + 30, cy + 14), 'F', font=FB(72), fill=(255, 255, 255, 255), anchor='lt'); d.text((cx + r - 30, cy + 14), 'E', font=FB(72), fill=RED + (255,), anchor='rt')
    g = int(660 * ease(u)); d.text((cx, cy + 210), f'{g:,} GALLONS', font=FB(140), fill=(255, 255, 255, 255), anchor='ms', stroke_width=8, stroke_fill=(0, 0, 0, 255))
    d.text((cx, cy + 290), '≈ 2,500 LITRES · ONE 4-MILE TRIP', font=FM(52), fill=AMBER + (255,), anchor='ms', stroke_width=5, stroke_fill=(0, 0, 0, 255))
def level(im, t0, t, cx, cy):   # ramp tilts (exaggerated), rocket + bubble stay level
    d = ImageDraw.Draw(im); u = ease((t - t0) / 1.2); ang = math.radians(9) * u; L_ = 700
    p1 = (cx - L_ * math.cos(ang), cy + L_ * math.sin(ang)); p2 = (cx + L_ * math.cos(ang), cy - L_ * math.sin(ang))
    d.polygon([p1, p2, (p2[0], cy + 120), (p1[0], cy + 120)], fill=(6, 10, 18, 170)); d.line([p1, p2], fill=(255, 255, 255, 255), width=18)
    d.text((p2[0] - 10, p2[1] - 50), '5% RAMP (ANGLE EXAGGERATED)', font=FM(44), fill=(255, 255, 255, 255), anchor='rs', stroke_width=5, stroke_fill=(0, 0, 0, 255))
    d.rectangle([cx - 36, cy - 460, cx + 36, cy - 40], fill=AMBER + (255,)); d.polygon([(cx - 36, cy - 460), (cx + 36, cy - 460), (cx, cy - 545)], fill=(255, 255, 255, 255))
    d.line([(cx, cy - 560), (cx, cy - 20)], fill=GREEN + (200,), width=4)
    bx, by = cx, cy + 230
    d.rounded_rectangle([bx - 320, by - 50, bx + 320, by + 50], 50, fill=(6, 10, 18, 225), outline=GREEN + (255,), width=8)
    d.line([(bx - 56, by - 50), (bx - 56, by + 50)], fill=(255, 255, 255, 200), width=4); d.line([(bx + 56, by - 50), (bx + 56, by + 50)], fill=(255, 255, 255, 200), width=4)
    wob = 10 * math.sin(t * 9) * (1 - u); d.ellipse([bx - 44 + wob, by - 34, bx + 44 + wob, by + 34], fill=GREEN + (255,))
    d.text((bx, by + 150), 'ROCKET STAYS LEVEL', font=FB(96), fill=GREEN + (255,), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, 255))
def flow(im, t0, t, x, y):
    items = ['DIESEL ENGINES', 'GENERATORS', 'ELECTRIC MOTORS', 'TRACKS']; d = ImageDraw.Draw(im)
    for k, s in enumerate(items):
        a = ease((t - t0 - k * 0.7) / 0.3)
        if a <= 0: break
        o = C(('fl', s), lambda: pill(s, FB(64), dot=AMBER if k < 3 else GREEN)); put(im, o, x, y + k * 170, a, slide=1)
        if k and a > 0: d.polygon([(x + 60, y + k * 170 - 50), (x + 100, y + k * 170 - 50), (x + 80, y + k * 170 - 16)], fill=AMBER + (int(255 * a),))
def checklist(im, t0, t, x, y, items):
    for k, s in enumerate(items):
        a = ease((t - t0 - k * 0.6) / 0.3)
        if a <= 0: break
        put(im, C(('ck', s), lambda: pill('✓  ' + s, FB(62), fg=(255, 255, 255), dot=None)), x, y + k * 150, a, slide=1)
def yearroll(im, t0, t1, t, x, y):
    u = ease((t - t1) / 1.4) if t >= t1 else 0; yr = int(round(1965 + 61 * u))
    put(im, C(('yr', yr), lambda: big(str(yr), 'BUILT FOR APOLLO' if yr < 2026 else 'ARTEMIS II · STILL ON THE JOB')), x, y, ease((t - t0 + 0.1) / 0.3))
def tag(text, col=(255, 255, 255)): return C(('tag', text), lambda: pill(text, FM(42), fg=col))
def hook_title(im, t, t0):
    a = ease((t - t0) / 0.5)
    o = C('ht', lambda: shadow(big_title())); put(im, o, VW / 2 - o.width / 2, 900, a)
def big_title():
    im = Image.new('RGBA', (2200, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((1100, 200), "NASA'S CRAWLER-TRANSPORTER", font=FB(170), fill=(255, 255, 255, 255), anchor='ms', stroke_width=10, stroke_fill=(0, 0, 0, 255))
    d.text((1100, 300), '2 BUILT IN 1965 · STILL MOVING MOON ROCKETS', font=FM(64), fill=AMBER + (255,), anchor='ms', stroke_width=6, stroke_fill=(0, 0, 0, 255))
    return im
def endcard(a):
    im = Image.new('RGBA', (VW, VH), (0, 0, 0, int(140 * a))); d = ImageDraw.Draw(im); A = int(255 * a)
    d.text((VW / 2, 560), 'WOULD YOU WANT TO DRIVE IT?', font=FB(150), fill=AMBER + (A,), anchor='ms', stroke_width=10, stroke_fill=(0, 0, 0, A))
    d.rounded_rectangle([VW / 2 - 600, 700, VW / 2 + 600, 880], 90, fill=RED + (A,)); d.text((VW / 2, 792), 'SUBSCRIBE', font=FB(110), fill=(255, 255, 255, A), anchor='mm')
    d.text((VW / 2, 990), 'THE WORLD AMAZES · STRANGER THAN YOU THINK. ALL REAL.', font=FM(54), fill=(235, 240, 250, A), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, A))
    return im
def idx(k): return [i for i in range(N) if L[i][0] == k][0]
def annotate(im, t):
    li = max([i for i in range(N) if t >= start[i] - 0.15] or [0]); k = L[li][0]; T = lambda key, n=0: wt(li, key, n)
    LX, LY = 120, 230
    if k == 'h1': put(im, tag('APRIL 1, 2026 · ARTEMIS II LAUNCH', AMBER), LX, 90, ease((t - 0.3) / 0.4))
    elif k == 'h3':
        if t >= T('Four') - 0.1: put(im, C('h3a', lambda: big('4 MILES', 'TO THE LAUNCH PAD', '≈ 6.4 KM')), LX, LY, ease((t - T('Four') + 0.1) / 0.3))
        if t >= T('twelve') - 0.1: put(im, C('h3b', lambda: big('~12 HOURS', 'ONE WAY', None)), LX, LY + 470, ease((t - T('twelve') + 0.1) / 0.3))
    elif k == 'h4': hook_title(im, t, T('crawler'))
    elif k == 'p2': height_bar(im, T('three'), t, 300, 220)
    elif k == 'p3': put(im, tag('ARCHIVE · APOLLO-ERA NASA FILM'), LX, 1250, 1)
    elif k == 'p4':
        if t >= T('standing') - 0.1: put(im, tag('VEHICLE ASSEMBLY BUILDING · 526 FT TALL', AMBER), LX, 1250, ease((t - T('standing')) / 0.3))
    elif k == 'p5':
        if t >= T('Marion') - 0.2: put(im, C('mar', lambda: big('1963', 'MARION POWER SHOVEL CO.', 'MAKERS OF GIANT MINING MACHINES')), LX, LY, ease((t - T('Marion') + 0.2) / 0.3))
    elif k == 'p6':
        if t >= T('first') - 0.1: put(im, C('p6', lambda: big('1965', 'FIRST TEST RUN', None)), LX, LY, ease((t - T('first') + 0.1) / 0.3))
    elif k == 'm1':
        t6 = T('six');
        if t >= t6 - 0.1: counter(im, t6, t, 6.6, lambda v: f'{v:.1f}M LB', 'EMPTY WEIGHT', '≈ 3,000 TONNES', LX, LY)
        if t >= T('thousand') + 0.4: cars(im, T('thousand') + 0.4, t, LX + 40, LY + 560)
    elif k == 'm2':
        if t >= T('hundred') - 0.1: counter(im, T('hundred'), t, 131, lambda v: f'{v:.0f} FT', 'LONG', '≈ 40 M', LX, LY)
        if t >= T('eight') - 0.1: put(im, C('m2b', lambda: big('8', 'GIANT TRACKS', None)), LX, LY + 470, ease((t - T('eight') + 0.1) / 0.3))
    elif k == 'm3':
        if t >= T('fifty') - 0.1: counter(im, T('fifty'), t, 57, lambda v: f'{v:.0f}', 'STEEL SHOES PER TRACK', '456 IN TOTAL', LX, LY, 1.2)
        if t >= T('ton') - 0.1: put(im, C('m3b', lambda: big('~1 TON', 'EACH SHOE', '≈ 2,200 LB')), LX, LY + 470, ease((t - T('ton') + 0.1) / 0.3))
    elif k == 'm4':
        if t >= T('cab') - 0.1: put(im, C('m4', lambda: pill('2 DRIVER CABS · ONE AT EACH END', FB(66), dot=AMBER)), LX, 1200, ease((t - T('cab')) / 0.3), slide=1)
    elif k == 'm5': flow(im, T('diesel'), t, LX, LY)
    elif k == 'd1':
        if t >= T('eleven') - 0.1: stackbar(im, T('eleven'), t, LX + 20, LY)
        else: put(im, tag('ARTEMIS II · SLS ROCKET + MOBILE LAUNCHER', AMBER), LX, 90, ease((t - start[li]) / 0.3))
    elif k == 'd2':
        if t >= T('Zero') - 0.1: race(im, T('Zero'), t, LX, LY + 60)
    elif k == 'd3':
        put(im, tag('TIMELAPSE'), VW - 420, 90, 1) if t < (start[li] + start[li + 1]) / 2 else None
        if t >= T('four') - 0.1: clock(im, T('four'), t, 560, 600)
    elif k == 'd5':
        if t >= T('gallon') - 0.2: fuel(im, T('gallon'), t, 640, 560)
        if t >= T('thirty') - 0.1: put(im, C('d5', lambda: pill('1 GALLON EVERY 32 FEET · ≈ 390 L/KM', FB(60), fg=AMBER)), VW / 2 + 60, 1180, ease((t - T('thirty')) / 0.3))
    elif k in ('r1', 'r2', 'r3'):
        t0 = wt(idx('r1'), 'ramp')
        if t >= t0 - 0.1: level(im, t0, t, 820, 700)
        if k == 'r3' and t >= T('hydraulic') - 0.1: put(im, C('r3', lambda: pill('HYDRAULIC CYLINDERS AT EVERY CORNER', FB(60), dot=GREEN)), VW / 2 + 140, 1200, ease((t - T('hydraulic')) / 0.3), slide=1)
    elif k == 'r4':
        put(im, tag('TIMELAPSE'), VW - 420, 90, 1)
        if t >= T('forty') - 0.1: counter(im, T('forty'), t, 45, lambda v: f'{v:.0f} MIN', 'NON-STOP CLIMB', None, LX, LY)
    elif k == 'x1':
        if t >= T('Apollo') - 0.1: put(im, C('x1', lambda: big('1967', 'APOLLO 4 · FIRST SATURN V', None)), LX, LY, ease((t - T('Apollo') + 0.1) / 0.3))
    elif k == 'x2':
        if t >= T('thirty') - 0.1: put(im, C('x2', lambda: big('1981–2011', 'SPACE SHUTTLE ERA', None)), LX, LY, ease((t - T('thirty') + 0.1) / 0.3))
    elif k == 'x3':
        if t >= T('six') - 0.1: put(im, C('x3', lambda: big('+6M LB', 'HEAVIER THAN THE SHUTTLE', None)), LX, LY, ease((t - T('six') + 0.1) / 0.3))
    elif k == 'x4':
        if t >= T('Bigger') - 0.1: checklist(im, T('Bigger'), t, LX, LY, ['BIGGER BEARINGS', 'STRONGER HYDRAULICS', 'LARGER GENERATORS', 'BIGGER BRAKES'])
        if t >= T('twenty') - 0.1: put(im, C('x4', lambda: big('2016', 'UPGRADE FINISHED', None)), VW - 1250, LY, ease((t - T('twenty') + 0.1) / 0.3))
    elif k == 'e1':
        if t >= T('Apollo') - 0.3: yearroll(im, T('Apollo') - 0.3, T('sixty'), t, LX, LY)
    elif k == 'e2':
        if t >= T('less') - 0.1: put(im, C('e2', lambda: big('< 1 MPH', 'WHERE EVERY MOON TRIP BEGINS', None)), LX, LY, ease((t - T('less') + 0.1) / 0.3))
FLASH = [start[CHI[k]] - GAP / 2 for k in CH]
def compose(fr, t):
    im = Image.fromarray(fr).convert('RGBA')
    for f in FLASH:   # white flash on chapter cut
        if f <= t < f + 0.2: im.alpha_composite(Image.new('RGBA', (VW, VH), (255, 255, 255, int(200 * (1 - (t - f) / 0.2)))))
    if t < END - TAIL + 0.2:
        annotate(im, t); chapter_tag(im, t)
    else: im.alpha_composite(endcard(ease((t - (END - TAIL + 0.2)) / 0.5)))
    return np.asarray(im.convert('RGB'))
if __name__ == '__main__':
    PREV = os.environ.get('PREVIEW')
    if os.environ.get('PIECES') != '0':
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(int(os.environ.get('J', '3'))) as ex: files = list(ex.map(lambda kp: render_piece(*kp), enumerate(pieces)))
        open(f'{B}/l.txt', 'w').write(''.join(f"file '{f}'\n" for f in files))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/l.txt', '-map', '0:v', '-c:v', 'copy', f'{B}/base.mp4'], check=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/l.txt', '-map', '0:a', '-c:a', 'pcm_s16le', f'{B}/nat.wav'], check=True)
    if PREV:
        for tt in [float(x) for x in PREV.split(',')]:
            fr = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{tt:.3f}', '-i', f'{B}/base.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            if len(fr) == VW * VH * 3: Image.fromarray(compose(np.frombuffer(fr, np.uint8).reshape(VH, VW, 3), tt)).resize((640, 360)).save(f'{B}/prev_{tt:06.2f}.jpg', quality=85)
        sys.exit()
    sr = 48000; vo = np.zeros(int(END * sr) + sr, np.float32)
    for i in range(N):
        a_, s_ = sf.read(f'vo/{i:02d}.wav', dtype='float32')
        if a_.ndim > 1: a_ = a_.mean(1)
        k = int(start[i] * sr); vo[k:k + len(a_)] += a_
    sf.write(f'{B}/vo_full.wav', vo[:int(END * sr)], sr)
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{B}/base.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', f'{B}/ov.mp4'], stdin=subprocess.PIPE)
    n = 0; fs = VW * VH * 3; NF = round(END * FPS)
    while n < NF:
        buf = dec.stdout.read(fs)
        if len(buf) < fs: break
        enc.stdin.write(compose(np.frombuffer(buf, np.uint8).reshape(VH, VW, 3), n / FPS).tobytes()); n += 1
    enc.stdin.close(); enc.wait(); print('frames', n, 'END', END)
