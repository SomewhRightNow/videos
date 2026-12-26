# The World Amazes — crawl1 'NASA crawler-transporter' vertical Short (1440x2560, 30 fps).
# All footage: NASA (public domain) real video, 9:16 crops with slow pan; 1960s archive shown as framed 4:3 card on blurred fill.
# python3 short.py  [PREVIEW=t,t]  [PIECES=0 reuses base.mp4]
import os, sys, json, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
B = '/dev/shm/crawl1'; S = f'{B}/src'; VW, VH, FPS = 1440, 2560, 30; GAP, TAIL = 0.2, 2.6
FD = '/home/user/Filmler/fonts'; AMBER = (255, 178, 32); GREEN = (46, 229, 157)
FB = lambda z: ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', z)
FM = lambda z: ImageFont.truetype(f'{FD}/GeistMono-Bold.ttf', z)
ease = lambda x: 0 if x <= 0 else 1 if x >= 1 else 1 - (1 - x) ** 3
L = json.load(open('lines.json'))
dur = [sf.info(f'vo/{i:02d}.wav').duration for i in range(len(L))]
start = []; t = 0.2
for d in dur: start.append(t); t += d + GAP
END = t + TAIL
WJ = f'{B}/words.json'
if not os.path.exists(WJ):
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8'); W = {}
    for i in range(len(L)):
        a, sr = sf.read(f'vo/{i:02d}.wav'); a16 = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
        W[i] = [(w.word.strip(), w.start, w.end) for s in m.transcribe(a16, language='en', word_timestamps=True)[0] for w in s.words]
    json.dump(W, open(WJ, 'w'))
W = {int(k): v for k, v in json.load(open(WJ)).items()}
REP = (('six point six million', '6.6 million'), ('eleven million', '11 million'), ('one mile', '1 mile'), ('Four miles', '4 miles'),
       ('twelve hours', '12 hours'), ('thirty-two feet', '32 feet'), ('Sixty years', '60 years'))
def shown(i):
    s = L[i][1]
    for a, b in REP: s = s.replace(a, b)
    return s
def words(i): return shown(i).split()
def times(i):
    ws = words(i); ww = W.get(i, [])
    if len(ww) == len(ws): return [(x[1], x[2]) for x in ww]
    a0, a1 = (ww[0][1], ww[-1][2]) if ww else (0, dur[i]); tot = sum(len(x) + 1 for x in ws); acc = 0; tm = []
    for x in ws: b0 = a0 + (a1 - a0) * acc / tot; acc += len(x) + 1; tm.append((b0, a0 + (a1 - a0) * acc / tot))
    return tm
def wt(i, key):
    for x, tt in zip(words(i), times(i)):
        if key.lower() in x.lower(): return start[i] + tt[0]
    return start[i]
caps = []
for i in range(len(L)):
    ch = []
    for x, tt in zip(words(i), times(i)):
        ch.append((x, start[i] + tt[0], start[i] + tt[1]))
        if len(ch) == 3 or len(' '.join(c[0] for c in ch)) > 15 or x[-1] in '.?!,': caps.append(ch); ch = []
    if ch: caps.append(ch)
# (line, src, offset_s, focus0, focus1, frac, kind)  kind: v = 16:9 crop, a = archive 4:3 card
VIS = [(0, 'broll', 112.0, .45, .60, .55, 'v'), (0, 'driver', 151.0, .30, .50, .45, 'v'),
       (1, 'driver', 17.0, .25, .45, .55, 'v'), (1, 'driver', 157.0, .55, .40, .45, 'v'),
       (2, 'broll', 166.0, .45, .55, .5, 'v'), (2, 'broll', 205.0, .50, .62, .5, 'v'),
       (3, 'drone', 92.0, .52, .56, .4, 'v'), (3, 'tl39b', 12.0, .40, .45, .6, 'v'),
       (4, 'driver', 68.0, .45, .60, .5, 'v'), (4, 'hist', 144.0, 0, 0, .5, 'a'),
       (5, 'broll', 253.0, .45, .60, .55, 'v'), (5, 'broll', 268.0, .40, .55, .45, 'v'),
       (6, 'hist', 506.0, 0, 0, .55, 'a'), (6, 'rover', 470.0, .40, .55, .45, 'v'),
       (7, 'rover', 136.0, .30, .45, 1, 'v')]
pieces = []
for n, v in enumerate(VIS):
    i = v[0]; same = [x for x in VIS if x[0] == i]; k = same.index(v)
    a = (start[i] - (0.2 if i == 0 else GAP / 2)) + sum(x[5] for x in same[:k]) * (dur[i] + GAP)
    b = a + v[5] * (dur[i] + GAP) + (TAIL if i == len(L) - 1 else 0)
    if n == 0: a = 0.0
    pieces.append(dict(i=i, key=v[1], off=v[2], f0=v[3], f1=v[4], kind=v[6], ta=a, tb=b))
for p in pieces: print(f"{p['ta']:6.2f} {p['tb']-p['ta']:5.2f} {p['key']} {p['off']}")
print('END', round(END, 2))
def render_piece(k, p):
    out = f'{B}/p{k:02d}.mp4'; nf = round(p['tb'] * FPS) - round(p['ta'] * FPS); d = nf / FPS; src = f"{S}/{p['key']}.mp4"
    if p['kind'] == 'a':   # archive card: 4:3 framed over blurred fill, slow push-in
        vf = (f"fps={FPS},split[a][b];[a]scale={VW}:{VH}:force_original_aspect_ratio=increase,crop={VW}:{VH},boxblur=40:2,eq=brightness=-0.25[bg];"
              f"[b]scale=1400:-2:flags=lanczos,unsharp=5:5:0.8,scale='1400*(1+0.06*t/{d:.3f})':-2:eval=frame[fg];"
              f"[bg][fg]overlay=(W-w)/2:(H-h)/2-80,format=yuv420p")
    else:
        sw = round(VH * 16 / 9 / 2) * 2; c0, c1 = p['f0'], p['f1']
        vf = (f"fps={FPS},scale={sw}:{VH}:flags=lanczos,crop={VW}:{VH}:'({sw}-{VW})*({c0}+({c1}-{c0})*min(t/{d:.3f},1))':0,unsharp=5:5:0.5")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f"{p['off']:.3f}", '-i', src, '-filter_complex' if p['kind'] == 'a' else '-vf', vf,
                    '-frames:v', str(nf), '-an', '-c:v', 'libx264', '-crf', '13', '-pix_fmt', 'yuv420p', out], check=True)
    return out
def shadow(im, r=16, a=0.7):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a)))
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); o.alpha_composite(sh, (0, 6)); o.alpha_composite(im); return o
def fade(im, a):
    if a >= 1: return im
    im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * max(0, a)))); return im
def pill(text, font, fg=(255, 255, 255), bg=(6, 10, 18, 210), pad=(28, 16), dot=None):
    d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); bb = d0.textbbox((0, 0), text, font=font)
    w = bb[2] - bb[0] + pad[0] * 2 + (34 if dot else 0); h = font.size + pad[1] * 2
    im = Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 14, fill=bg); x = pad[0]
    if dot: d.ellipse([x, h / 2 - 9, x + 18, h / 2 + 9], fill=dot + (255,)); x += 34
    d.text((x - bb[0], pad[1] - bb[1] + (font.size - (bb[3] - bb[1])) / 2), text, font=font, fill=fg + (255,))
    for c in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        sx = 1 if c[0] == 0 else -1; sy = 1 if c[1] == 0 else -1
        d.line([c, (c[0] + 26 * sx, c[1])], fill=GREEN + (255,), width=5); d.line([c, (c[0], c[1] + 26 * sy)], fill=GREEN + (255,), width=5)
    return im
def big(num, unit, sub):   # big amber number + unit + metric sub-pill
    im = Image.new('RGBA', (VW, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((VW / 2, 200), num, font=FB(210), fill=AMBER + (255,), anchor='ms', stroke_width=9, stroke_fill=(0, 0, 0, 255))
    d.text((VW / 2, 290), unit, font=FB(76), fill=(255, 255, 255, 255), anchor='ms', stroke_width=6, stroke_fill=(0, 0, 0, 255))
    o = shadow(im, 18)
    if sub: s = pill(sub, FM(44)); o.alpha_composite(s, (int(VW / 2 - s.width / 2), 320))
    return o
def hook_img():
    im = Image.new('RGBA', (VW, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((VW / 2, 150), 'IT CARRIES A', font=FB(96), fill=(255, 255, 255, 255), anchor='ms', stroke_width=6, stroke_fill=(0, 0, 0, 255))
    d.text((VW / 2, 330), 'MOON ROCKET', font=FB(190), fill=AMBER + (255,), anchor='ms', stroke_width=9, stroke_fill=(0, 0, 0, 255))
    d.text((VW / 2, 460), 'SLOWER THAN YOU WALK', font=FB(96), fill=(255, 255, 255, 255), anchor='ms', stroke_width=6, stroke_fill=(0, 0, 0, 255))
    return shadow(im, 18)
FC = FB(104)
def cap_img(ch, t):
    txt = [c[0].upper() for c in ch]; d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    f = FC; ws = [d0.textlength(x, font=f) for x in txt]; sp = d0.textlength(' ', font=f); tw = sum(ws) + sp * (len(ws) - 1)
    if tw > VW - 120: f = FB(int(104 * (VW - 120) / tw)); ws = [d0.textlength(x, font=f) for x in txt]; sp = d0.textlength(' ', font=f); tw = sum(ws) + sp * (len(ws) - 1)
    im = Image.new('RGBA', (VW, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = (VW - tw) / 2
    for (w_, a, b), s_, wd in zip(ch, txt, ws):
        on = a - 0.05 <= t < b + 0.12
        d.text((x, 130), s_, font=f, fill=(AMBER if on else (255, 255, 255)) + (255,), anchor='ls', stroke_width=8, stroke_fill=(0, 0, 0, 255)); x += wd + sp
    return im
def endcard(a):
    im = Image.new('RGBA', (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, VW, VH], fill=(0, 0, 0, int(120 * a)))
    d.text((VW / 2, 1000), 'WOULD YOU DRIVE IT?', font=FB(110), fill=AMBER + (int(255 * a),), anchor='ms', stroke_width=8, stroke_fill=(0, 0, 0, int(255 * a)))
    d.rounded_rectangle([VW / 2 - 560, 1160, VW / 2 + 560, 1320], 80, fill=(214, 28, 36, int(255 * a)))
    d.text((VW / 2, 1242), 'SUBSCRIBE', font=FB(84), fill=(255, 255, 255, int(255 * a)), anchor='mm')
    d.text((VW / 2, 1400), 'STRANGER THAN YOU THINK. ALL REAL.', font=FM(40), fill=(235, 240, 250, int(255 * a)), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))
    return im
def put(im, o, cx, y): im.alpha_composite(o, (int(cx - o.width / 2), int(y)))
CACHE = {}
def C(key, fn):
    if key not in CACHE: CACHE[key] = fn()
    return CACHE[key]
import math
def counter(val, fmt, unit, sub, y, im, a):
    o = C(('cnt', unit, fmt(val)), lambda: big(fmt(val), unit, sub)); put(im, fade(o, a), VW / 2, y)
def cars(im, t0, t, y):   # ~2,000 cars: grid of 200 icons (1 icon = 10 cars) filling in
    n = int(min(1, max(0, (t - t0) / 1.4)) * 200); d = ImageDraw.Draw(im)
    cw, ch, cols = 52, 30, 20; x0 = (VW - cols * (cw + 10)) / 2
    for k in range(n):
        x = x0 + (k % cols) * (cw + 10); yy = y + (k // cols) * (ch + 12)
        d.rounded_rectangle([x, yy + 8, x + cw, yy + ch], 7, fill=(255, 255, 255, 235))
        d.rounded_rectangle([x + 10, yy, x + cw - 12, yy + 14], 6, fill=(255, 255, 255, 235))
        d.ellipse([x + 6, yy + ch - 6, x + 18, yy + ch + 6], fill=(20, 20, 20, 255)); d.ellipse([x + cw - 18, yy + ch - 6, x + cw - 6, yy + ch + 6], fill=(20, 20, 20, 255))
    if n >= 200: put(im, C('carsp', lambda: pill('= ABOUT 2,000 CARS', FB(64), fg=AMBER)), VW / 2, y + 10 * (ch + 12) + 30)
def stackbar(im, t0, t, y):   # crawler 6.6 + rocket 11 = 17.6M lb
    d = ImageDraw.Draw(im); H = 520; x = VW / 2 - 90; base = y + H; k = 17.6
    h1 = H * 6.6 / k; h2 = H * 11 / k * ease((t - t0) / 0.8)
    d.rectangle([x, base - h1, x + 180, base], fill=(150, 156, 166, 240)); d.text((x + 210, base - h1 / 2), 'CRAWLER 6.6M', font=FM(42), fill=(255, 255, 255, 255), anchor='lm', stroke_width=4, stroke_fill=(0, 0, 0, 255))
    if h2 > 2:
        d.rectangle([x, base - h1 - h2, x + 180, base - h1], fill=AMBER + (245,)); d.text((x + 210, base - h1 - h2 / 2), 'ROCKET+TOWER 11M', font=FM(42), fill=AMBER + (255,), anchor='lm', stroke_width=4, stroke_fill=(0, 0, 0, 255))
    if t - t0 > 0.9: put(im, C('tot', lambda: pill('17.6 MILLION LB MOVING', FB(60), fg=AMBER)), VW / 2, base + 30)
def race(im, t0, t, y):   # walker 3 mph vs crawler 0.82 mph
    d = ImageDraw.Draw(im); L0, L1 = 140, VW - 140; u = max(0, t - t0); span = L1 - L0
    pw = min(1, u / 2.4); pc = pw * 0.82 / 3.0
    for k, (lab, p, col) in enumerate((('YOU, WALKING · 3 MPH', pw, (255, 255, 255)), ('CRAWLER · 0.82 MPH', pc, AMBER))):
        yy = y + k * 150; d.rounded_rectangle([L0, yy + 60, L1, yy + 84], 12, fill=(0, 0, 0, 150))
        d.rounded_rectangle([L0, yy + 60, L0 + span * p, yy + 84], 12, fill=col + (255,))
        d.text((L0, yy + 40), lab, font=FM(44), fill=col + (255,), anchor='ls', stroke_width=4, stroke_fill=(0, 0, 0, 255))
def clock(im, t0, t, y, hours=12):
    d = ImageDraw.Draw(im); cx, cy, r = VW / 2, y + 170, 150; u = min(1, max(0, (t - t0) / 2.2)); hh = hours * u
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(6, 10, 18, 210), outline=AMBER + (255,), width=10)
    for k in range(12):
        a_ = k / 12 * 2 * math.pi; d.line([(cx + math.sin(a_) * (r - 30), cy - math.cos(a_) * (r - 30)), (cx + math.sin(a_) * (r - 12), cy - math.cos(a_) * (r - 12))], fill=(255, 255, 255, 255), width=6)
    for L_, ang, w in ((r - 40, hh * 2 * math.pi, 10), (r - 70, hh / 12 * 2 * math.pi, 14)):
        d.line([(cx, cy), (cx + math.sin(ang) * L_, cy - math.cos(ang) * L_)], fill=AMBER + (255,), width=w)
    d.text((cx, cy + r + 90), f'{hh:4.1f} HOURS', font=FB(96), fill=(255, 255, 255, 255), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, 255))
    d.text((cx, cy + r + 160), 'FOR 4 MILES (6.4 KM)', font=FM(46), fill=AMBER + (255,), anchor='ms', stroke_width=4, stroke_fill=(0, 0, 0, 255))
def fuel(im, t0, t, y):
    d = ImageDraw.Draw(im); u = min(1, max(0, (t - t0) / 2.6)); cx, cy, r = VW / 2, y + 230, 210
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(6, 10, 18, 215))
    d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=(255, 255, 255, 255), width=10)
    d.arc([cx - r + 6, cy - r + 6, cx + r - 6, cy + r - 6], 180, 215, fill=(230, 40, 48, 255), width=18)
    ang = math.pi * (1 - (1 - 0.85 * u)); d.line([(cx, cy), (cx - math.cos(ang) * (r - 25), cy - math.sin(ang) * (r - 25))], fill=AMBER + (255,), width=12)
    d.text((cx - r + 20, cy + 10), 'E', font=FB(56), fill=(230, 40, 48, 255), anchor='lt'); d.text((cx + r - 20, cy + 10), 'F', font=FB(56), fill=(255, 255, 255, 255), anchor='rt')
    g = int(660 * u); d.text((cx, cy + 150), f'{g:,} GALLONS', font=FB(104), fill=(255, 255, 255, 255), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, 255))
    d.text((cx, cy + 220), 'BURNED ON ONE 4-MILE TRIP', font=FM(44), fill=AMBER + (255,), anchor='ms', stroke_width=4, stroke_fill=(0, 0, 0, 255))
def level(im, t0, t, y):   # ramp tilts 5% (≈2.9°), rocket icon + bubble stay level
    d = ImageDraw.Draw(im); u = ease((t - t0) / 1.0); ang = math.radians(2.9 * 3) * u   # exaggerated x3 for readability
    cx, cy = VW / 2, y + 330; L_ = 520
    p1 = (cx - L_ * math.cos(ang), cy + L_ * math.sin(ang)); p2 = (cx + L_ * math.cos(ang), cy - L_ * math.sin(ang))
    d.line([p1, p2], fill=(255, 255, 255, 255), width=14)
    d.text((p2[0] - 10, p2[1] - 40), '5% RAMP', font=FM(42), fill=(255, 255, 255, 255), anchor='rs', stroke_width=4, stroke_fill=(0, 0, 0, 255))
    d.rectangle([cx - 26, cy - 300, cx + 26, cy - 20], fill=AMBER + (255,)); d.polygon([(cx - 26, cy - 300), (cx + 26, cy - 300), (cx, cy - 360)], fill=(255, 255, 255, 255))
    d.rounded_rectangle([cx - 230, cy + 60, cx + 230, cy + 130], 35, fill=(6, 10, 18, 220), outline=GREEN + (255,), width=6)
    d.line([(cx - 40, cy + 60), (cx - 40, cy + 130)], fill=(255, 255, 255, 200), width=3); d.line([(cx + 40, cy + 60), (cx + 40, cy + 130)], fill=(255, 255, 255, 200), width=3)
    wob = 6 * math.sin(t * 9) * (1 - u); d.ellipse([cx - 32 + wob, cy + 72, cx + 32 + wob, cy + 118], fill=GREEN + (255,))
    d.text((cx, cy + 200), 'ROCKET STAYS LEVEL', font=FB(70), fill=GREEN + (255,), anchor='ms', stroke_width=6, stroke_fill=(0, 0, 0, 255))
def yearroll(im, t0, t1, t, y):
    u = ease((t - t1) / 1.2) if t >= t1 else 0; yr = int(1965 + 61 * u)
    o = big(str(yr), 'BUILT FOR APOLLO' if yr < 2026 else 'STILL ON THE JOB', 'NASA ARCHIVE FOOTAGE' if yr == 1965 else '')
    put(im, fade(o, ease((t - t0 + 0.1) / 0.3)), VW / 2, y)
def annotate(im, t):
    li = max([i for i in range(len(L)) if t >= start[i] - 0.1] or [0])
    a = lambda tt: ease((t - tt + 0.1) / 0.3)
    if li == 1:
        put(im, fade(C('ct', lambda: pill('NASA CRAWLER-TRANSPORTER', FB(66), dot=AMBER)), a(start[1])), VW / 2, 300)
        t6 = wt(1, '6.6')
        if t >= t6 - 0.1:
            v = 6.6 * min(1, (t - t6 + 0.1) / 0.9); counter(round(v, 1), lambda x: f'{x:.1f}M LB', 'EMPTY WEIGHT', '≈ 3,000 TONNES', 420, im, 1)
            cars(im, t6 + 1.0, t, 900)
    elif li == 2:
        put(im, fade(C('sls', lambda: pill('ARTEMIS II · SLS MOON ROCKET', FB(62), dot=AMBER)), a(start[2])), VW / 2, 300)
        if t >= wt(2, '11') - 0.1: stackbar(im, wt(2, '11'), t, 460)
    elif li == 3:
        tl = wt(3, 'Less'); tf = wt(3, '4')
        if tl - 0.1 <= t < tf - 0.1: race(im, tl, t, 360)
        elif t >= tf - 0.1: clock(im, tf, t, 300)
    elif li == 4:
        if t >= wt(4, 'gallon') - 0.2: fuel(im, wt(4, 'gallon'), t, 300)
    elif li == 5:
        if t >= wt(5, 'ramp') - 0.1: level(im, wt(5, 'ramp'), t, 260)
    elif li == 6:
        if t >= wt(6, '1965') - 0.1: yearroll(im, wt(6, '1965'), wt(6, '60'), t, 300)
def compose(fr, t):
    im = Image.fromarray(fr).convert('RGBA')
    if t < 2.9: im.alpha_composite(fade(HOOK, 1 if t < 2.6 else (2.9 - t) / 0.3), (0, 220))
    else: annotate(im, t)
    if t < END - TAIL + 0.1:
        for ch in caps:
            if ch[0][1] - 0.08 <= t < ch[-1][2] + 0.15: im.alpha_composite(cap_img(ch, t), (0, 1760)); break
    else: im.alpha_composite(endcard(ease((t - (END - TAIL + 0.1)) / 0.4)))
    return np.asarray(im.convert('RGB'))
if __name__ == '__main__':
    HOOK = hook_img(); PREV = os.environ.get('PREVIEW')
    if os.environ.get('PIECES') != '0':
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(4) as ex: files = list(ex.map(lambda kp: render_piece(*kp), enumerate(pieces)))
        open(f'{B}/l.txt', 'w').write(''.join(f"file '{f}'\n" for f in files))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/l.txt', '-c', 'copy', f'{B}/base.mp4'], check=True)
    if PREV:
        for tt in [float(x) for x in PREV.split(',')]:
            fr = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{tt:.3f}', '-i', f'{B}/base.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            if len(fr) == VW * VH * 3: Image.fromarray(compose(np.frombuffer(fr, np.uint8).reshape(VH, VW, 3), tt)).resize((360, 640)).save(f'{B}/prev_{tt:05.2f}.jpg', quality=85)
        sys.exit()
    sr = 48000; vo = np.zeros(int(END * sr) + sr, np.float32)
    for i in range(len(L)):
        a_, s_ = sf.read(f'vo/{i:02d}.wav', dtype='float32'); k = int(start[i] * sr); vo[k:k + len(a_)] += a_
    sf.write(f'{B}/vo_full.wav', vo[:int(END * sr)], sr)
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{B}/base.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-pix_fmt', 'yuv420p', f'{B}/ov.mp4'], stdin=subprocess.PIPE)
    n = 0; fs = VW * VH * 3; NF = round(END * FPS)
    while n < NF:
        buf = dec.stdout.read(fs)
        if len(buf) < fs: break
        enc.stdin.write(compose(np.frombuffer(buf, np.uint8).reshape(VH, VW, 3), n / FPS).tobytes()); n += 1
    enc.stdin.close(); enc.wait(); print('frames', n, 'END', END)
