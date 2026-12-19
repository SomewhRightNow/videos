# flight1 — "extreme machines" channel test #1 (2560x1440, 30 fps). Ref: O Mundo Surpreende (OPERASYON 18.12).
# Layers: AI stills (Z-Image) -> depth_parallax 2.5D; code globe routes (globe.py); graphic cards; big white number + amber unit
# top-right, chapter tag top-left, mono labels lower-left, AI tag bottom-right; VO (Chatterbox Turbo) + Kevin MacLeod + soft SFX + cabin hum.
# Env: SEG=1 renders only base segments; PREVIEW=t1,t2 writes stills of the final composite; AUDIO_ONLY=1.
import json, os, subprocess, sys, math, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P); sys.path.insert(0, P)
import globe as G
W, H, FPS = 2560, 1440, 30
T = '/home/user/Filmler/_engine/tools'; SFX = '/home/user/Filmler/_sfx/sfx-kit/sounds'; FD = '/home/user/Filmler/fonts'
OUT = 'out/The Longest Flight.mp4'
os.makedirs('build/seg', exist_ok=True); os.makedirs('out', exist_ok=True)
L = json.load(open('lines.json'))
WORDS = {int(k): v for k, v in json.load(open('words.json')).items()} if os.path.exists('words.json') else {}
dur = [float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'vo/{i:02d}.wav'],
                            capture_output=True, text=True).stdout) for i in range(len(L))]
LEAD, GAP, TAIL = 0.45, 0.32, 3.2
GAPS = {3: 0.9, 6: 0.9, 12: 0.9, 16: 0.9, 18: 0.5, 21: 1.0, 22: 0.5, 25: 0.6}
start = []; t = LEAD
for i, d in enumerate(dur): start.append(t); t += d + GAPS.get(i, GAP)
END = start[-1] + dur[-1] + TAIL
def wt(i, w, k=0, frac=None):
    n = 0
    for x in WORDS.get(i, []):
        if x[0].lower().strip('.,!?\'"') == w:
            if n == k: return start[i] + x[1]
            n += 1
    return start[i] + dur[i] * (frac if frac is not None else 0.3)

# visual per line: ('img', key, move, amt) | ('globe', name) | ('card', name) | ('photo', file, move, amt)
VIS = {0: ('globe', 'g1'), 1: ('img', 'a01', 'dolly', 0.9),
       2: ('stock', [('30966', 1.0), ('28013', 6.0)]), 3: ('stock', [('6770', 3.0), ('6791', 4.0)]),
       4: ('mix', [('s', '4008', 1.0), ('i', 'a04', 'truck', 0.9)]), 5: ('mix', [('i', 'a05', 'dolly', 0.8), ('s', '4003', 8.0), ('s', '7379', 4.0)]),
       6: ('card', 'sleep'), 7: ('stock', [('11303', 2.0), ('6758', 3.0)]),
       8: ('img', 'a06', 'dolly', 1.0), 9: ('img', 'a02', 'dolly', 0.8), 10: ('img', 'a16', 'dolly', 0.7), 11: ('img', 'a07', 'dolly', 1.0),
       12: ('stock', [('21692', 0.0)]), 13: ('img', 'a03', 'dolly', 0.8), 14: ('img', 'a13', 'dolly', 0.7), 15: ('card', 'meal'),
       17: ('stock', [('40102', 4.0), ('12425', 2.0)]), 18: ('mix', [('i', 'a17', 'dolly', 0.8), ('s', '4204', 6.0)]), 19: ('globe', 'g2'),
       20: ('mix', [('s', '11864', 8.0), ('i', 'a08', 'dolly', 0.8)]), 21: ('stock', [('6933', 2.0), ('7142', 6.0)]), 22: ('card', 'record'), 23: ('globe', 'g3'),
       24: ('stock', [('7030', 3.0), ('28000', 2.0)]), 25: ('globe', 'g4'), 26: ('card', 'end')}
segs = []
ks = sorted(VIS)
for j, i in enumerate(ks):
    t0 = 0 if j == 0 else start[i] - 0.1
    t1 = start[ks[j + 1]] - 0.1 if j + 1 < len(ks) else END
    segs.append(dict(i=i, t0=t0, t1=t1, v=VIS[i]))
for s in segs: print(f"{s['i']:2d} {str(s['v'][1])[:6]:6s} {s['t0']:6.2f}-{s['t1']:6.2f} ({s['t1'] - s['t0']:.2f}s)")
print('END', round(END, 2))

AMBER = (255, 178, 32); NAVY = (6, 12, 24)
FB = lambda z: ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', z)
FM = lambda z: ImageFont.truetype(f'{FD}/GeistMono-Bold.ttf', z)
FMR = lambda z: ImageFont.truetype(f'{FD}/GeistMono-Regular.ttf', z)
ease = lambda x: 1 - (1 - min(max(x, 0), 1)) ** 3
sm = lambda x: (lambda y: y * y * (3 - 2 * y))(min(max(x, 0), 1))

def pipe_out(path, fps=FPS):
    return subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                             '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)

# ---------------- base: stills ----------------
def prep_still(src, key):
    out = f'build/up_{key}.png'
    if not os.path.exists(out):
        im = Image.open(src).convert('RGB')
        sc = max(W * 1.06 / im.width, H * 1.06 / im.height)
        im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
        im.save(out)
    return out
def render_still(s, path):
    v = s['v']; d = s['t1'] - s['t0']
    src = f'img/{v[1]}.jpg' if v[0] == 'img' else v[1]
    key = v[1] if v[0] == 'img' else os.path.basename(v[1]).split('.')[0]
    subprocess.run(['python3', f'{T}/depth_parallax.py', prep_still(src, key), path, '--w', str(W), '--h', str(H), '--dur', f'{d + 0.15:.3f}',
                    '--fps', str(FPS), '--move', v[2], '--amt', str(v[3])], check=True, capture_output=True)

# ---------------- base: globes ----------------
R1 = G.gc(G.SIN, G.JFK); R2 = G.gc(G.SYD, G.LHR)
PINS1 = [(*G.SIN, 'SINGAPORE', 'r'), (*G.JFK, 'NEW YORK', 'l')]
PINS2 = [(*G.SYD, 'SYDNEY', 'r'), (*G.LHR, 'LONDON', 'r')]
def lerp(a, b, x): return a + (b - a) * x
def globe_frame(name, x):
    if name == 'g1':
        p = ease((x - 0.08) / 0.8)
        cl = lerp(18, 42, sm(x)); co = lerp(118, 175, sm(x)); R = lerp(560, 640, sm(x))
        return G.frame(W, H, cl, co, R, 1280, 760, [(R1, p, AMBER)], PINS1)
    if name == 'g2':
        p = lerp(0.84, 0.995, ease(x)); cl = lerp(48, 44, x); co = lerp(-110, -86, sm(x)); R = lerp(760, 900, sm(x))
        return G.frame(W, H, cl, co, R, 1280, 800, [(R1, p, AMBER)], PINS1)
    if name == 'g3':
        p = ease((x - 0.05) / 0.85)
        cl = lerp(-5, 30, sm(x)); co = lerp(125, 60, sm(x)); R = 600
        return G.frame(W, H, cl, co, R, 1280, 760, [(R1, 1, (120, 150, 190)), (R2, p, AMBER)], PINS2)
    cl = lerp(30, 24, x); co = lerp(70, 20, sm(x)); R = lerp(620, 430, sm(x))
    return G.frame(W, H, cl, co, R, 1280, 720, [(R1, 1, AMBER), (R2, 1, AMBER)], PINS1 + PINS2)
def render_globe(s, path):
    n = int(round((s['t1'] - s['t0'] + 0.15) * FPS)); pr = pipe_out(path)
    for f in range(n): pr.stdin.write(np.asarray(globe_frame(s['v'][1], f / max(1, n - 1))).tobytes())
    pr.stdin.close(); pr.wait()

# ---------------- base: cards ----------------
def card_bg():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot((xx - W * 0.5) / W, (yy - H * 0.45) / H)
    a = np.clip(1 - r * 1.3, 0, 1)[..., None] * np.array([16, 30, 52], np.float32) + np.array([4, 7, 14], np.float32)
    im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
    for x in range(0, W, 80): d.line([(x, 0), (x, H)], fill=(14, 24, 40))
    for y in range(0, H, 80): d.line([(0, y), (W, y)], fill=(14, 24, 40))
    return im
BG = None
def shadow_text(d, xy, txt, font, fill, anchor='la'):
    d.text((xy[0] + 3, xy[1] + 4), txt, font=font, fill=(0, 0, 0), anchor=anchor); d.text(xy, txt, font=font, fill=fill, anchor=anchor)
def card_frame(name, tt, s):
    im = BG.copy(); d = ImageDraw.Draw(im, 'RGBA')
    if name == 'sleep':
        a = ease(tt / 0.6)
        d.text((200, 150), 'THE SLEEP PLAN', font=FB(110), fill=(255, 255, 255, int(255 * a)))
        d.text((204, 290), 'ILLUSTRATIVE  ·  REAL ROSTERS VARY BY FLIGHT', font=FMR(36), fill=(170, 185, 205, int(255 * a)))
        x0, x1, ys = 420, 2340, (620, 840); hrs = 18.5
        X = lambda h: x0 + (x1 - x0) * h / hrs
        rows = {'PAIR A': [('F', 0, 5), ('R', 5, 9.5), ('F', 9.5, 14), ('R', 14, 16.5), ('F', 16.5, 18.5)],
                'PAIR B': [('R', 0, 5), ('F', 5, 9.5), ('R', 9.5, 14), ('F', 14, 18.5)]}
        sweep = hrs * ease((tt - 0.5) / 4.2)
        for (name_, blocks), y in zip(rows.items(), ys):
            d.text((200, y + 22), name_, font=FM(46), fill=(255, 255, 255, int(255 * a)))
            d.rounded_rectangle([x0, y, x1, y + 120], 14, fill=(20, 32, 52, int(220 * a)))
            for kind, h0, h1 in blocks:
                if X(min(h1, sweep)) - X(h0) < 30: continue
                c = AMBER if kind == 'F' else (70, 120, 200)
                d.rounded_rectangle([X(h0) + 4, y + 8, X(min(h1, sweep)) - 4, y + 112], 10, fill=c + (255,))
                if sweep > h0 + 1.6:
                    d.text(((X(h0) + X(min(h1, sweep))) / 2, y + 60), 'FLYING' if kind == 'F' else 'REST', font=FM(34),
                           fill=(10, 14, 22) if kind == 'F' else (235, 242, 255), anchor='mm')
        for h in range(0, 19, 3):
            d.text((X(h), 1010), f'{h}h', font=FMR(34), fill=(150, 165, 185, int(255 * a)), anchor='mm')
        if sweep > 0: d.line([(X(sweep), 590), (X(sweep), 990)], fill=(255, 255, 255, 200), width=4)
        b = ease((tt - 4.9) / 0.5)
        if b > 0:
            d.rounded_rectangle([x1 - 560, 1060, x1 + 10, 1160], 14, outline=AMBER + (int(255 * b),), width=4)
            d.text((x1 - 275, 1110), 'LANDING: ALL 4 AWAKE', font=FM(34), fill=AMBER + (int(255 * b),), anchor='mm')
    elif name == 'meal':
        i16 = start[16] - s['t0']
        a = ease(tt / 0.5)
        d.text((W / 2, 170), 'THE MEAL RULE', font=FB(120), fill=(255, 255, 255, int(255 * a)), anchor='mm')
        for k, (role, meal, dish, cx) in enumerate([('CAPTAIN', 'MEAL A', 'PASTA', 760), ('FIRST OFFICER', 'MEAL B', 'CHICKEN', 1800)]):
            e = ease((tt - 0.4 - 0.25 * k) / 0.6); dy = int(60 * (1 - e))
            d.rounded_rectangle([cx - 400, 380 + dy, cx + 400, 940 + dy], 28, fill=(18, 30, 50, int(235 * e)), outline=(60, 90, 130, int(255 * e)), width=3)
            d.text((cx, 470 + dy), role, font=FM(48), fill=(170, 190, 215, int(255 * e)), anchor='mm')
            d.text((cx, 640 + dy), meal, font=FB(150), fill=(255, 255, 255, int(255 * e)), anchor='mm')
            tdish = (wt(16, 'pasta') if k == 0 else wt(16, 'chicken')) - s['t0']
            f = ease((tt - tdish) / 0.35)
            if f > 0: d.text((cx, 830 + dy), dish, font=FM(64), fill=AMBER + (int(255 * f),), anchor='mm')
        q = ease((tt - 1.3) / 0.4)
        d.text((W / 2, 660), '≠', font=FM(200), fill=AMBER + (int(255 * q),), anchor='mm')
        r = ease((tt - (wt(15, 'different') - s['t0'])) / 0.4)
        d.text((W / 2, 1060), 'DIFFERENT DISHES  ·  OFTEN DIFFERENT TIMES', font=FM(46), fill=(235, 240, 250, int(255 * r)), anchor='mm')
        u = ease((tt - i16) / 0.35)
        if u > 0:
            sc = 1 + 0.25 * (1 - u)
            box = Image.new('RGBA', (1100, 150), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
            bd.rounded_rectangle([4, 4, 1096, 146], 18, outline=AMBER + (255,), width=8, fill=(30, 20, 6, 200))
            bd.text((550, 76), 'AIRLINE POLICY · NOT A LAW', font=FM(58), fill=AMBER + (255,), anchor='mm')
            box = box.rotate(-3, expand=True, resample=Image.BICUBIC).resize((int(box.width * sc), int(box.height * sc)))
            al = box.split()[3].point(lambda v: int(v * u)); box.putalpha(al)
            im.paste(box, (int(W / 2 - box.width / 2), int(1230 - box.height / 2)), box)
    elif name == 'record':
        a = ease(tt / 0.3)
        d.text((W / 2, 430), "TODAY'S LONGEST", font=FM(54), fill=(170, 190, 215, int(255 * a)), anchor='mm')
        d.text((W / 2, 720), '18.5 H', font=FB(360), fill=(255, 255, 255, int(255 * a)), anchor='mm')
        k = ease((tt - 0.9) / 0.35)
        if k > 0: d.line([(W / 2 - 620, 730), (W / 2 - 620 + 1240 * k, 700)], fill=AMBER + (255,), width=26)
        m = ease((tt - 1.3) / 0.4)
        d.text((W / 2, 1030), 'BUT NOT FOR LONG', font=FM(64), fill=AMBER + (int(255 * m),), anchor='mm')
    elif name == 'end':
        a = ease(tt / 0.6)
        d.text((W / 2 - 60, 380), '18.5 H', font=FB(260), fill=(255, 255, 255, int(255 * a)), anchor='rm')
        d.text((W / 2, 395), 'vs', font=FM(80), fill=(160, 175, 195, int(255 * a)), anchor='mm')
        b = ease((tt - 0.4) / 0.6)
        d.text((W / 2 + 60, 380), '22 H', font=FB(260), fill=AMBER + (int(255 * b),), anchor='lm')
        c = ease((tt - 1.0) / 0.6)
        d.text((W / 2, 700), 'WOULD YOU FLY IT NONSTOP?', font=FB(130), fill=(255, 255, 255, int(255 * c)), anchor='mm')
        d.text((W / 2, 830), 'TELL US IN THE COMMENTS', font=FM(52), fill=(170, 190, 215, int(255 * c)), anchor='mm')
        e = ease((tt - (wt(26, 'subscribe') - s['t0'])) / 0.5)
        if e > 0:
            y = 1080 + int(40 * (1 - e))
            d.rounded_rectangle([W / 2 - 520, y - 85, W / 2 + 520, y + 85], 85, fill=(214, 28, 36, int(255 * e)))
            d.text((W / 2, y), 'SUBSCRIBE  ·  MORE EXTREME MACHINES', font=FM(48), fill=(255, 255, 255, int(255 * e)), anchor='mm')
    return im
def render_card(s, path):
    global BG
    if BG is None: BG = card_bg()
    n = int(round((s['t1'] - s['t0'] + 0.15) * FPS)); pr = pipe_out(path)
    for f in range(n): pr.stdin.write(np.asarray(card_frame(s['v'][1], f / FPS, s).convert('RGB')).tobytes())
    pr.stdin.close(); pr.wait()

def stock_clip(cid, off, d, path):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(off), '-i', f'stock/hd/{cid}.mp4', '-t', f'{d:.3f}',
                    '-vf', f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},unsharp=5:5:0.6,tpad=stop_mode=clone:stop_duration=2',
                    '-t', f'{d:.3f}', '-an', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', path], check=True)
def render_mix(s, path):
    v = s['v']; items = v[1] if v[0] == 'mix' else [('s',) + tuple(x) for x in v[1]]
    d = s['t1'] - s['t0'] + 0.15; n = len(items); parts = []
    for k, it in enumerate(items):
        dk = d / n + (0.05 if k < n - 1 else 0); p = path.replace('.mp4', f'_p{k}.mp4')
        if it[0] == 's': stock_clip(it[1], it[2], dk, p)
        else: render_still(dict(t0=0, t1=dk - 0.15, v=('img', it[1], it[2], it[3])), p)
        parts.append(p)
    lst = path.replace('.mp4', '_l.txt'); open(lst, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    fr = [round(d / n * k * FPS) for k in range(n + 1)]
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', f'fps={FPS},scale={W}:{H}', '-frames:v', str(round(d * FPS)),
                    '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', path], check=True)
def render(j):
    s = segs[j]; path = f'build/seg/{j:02d}.mp4'
    if os.path.exists(path) and os.environ.get('REDO') not in ('1', s['v'][1]): return path
    k = s['v'][0]
    if k in ('img', 'photo'): render_still(s, path)
    elif k in ('stock', 'mix'): render_mix(s, path)
    elif k == 'globe': render_globe(s, path)
    else: render_card(s, path)
    print('seg', j, s['v'][1], flush=True); return path

# ---------------- overlays ----------------
CH = {4: ('01', 'BEFORE TAKEOFF'), 7: ('02', 'THE HIDDEN ROOM'), 13: ('03', 'THE MEAL RULE'), 17: ('04', 'OVER THE PACIFIC'),
      19: ('05', 'THE LANDING'), 23: ('06', 'THE NEXT RECORD')}
# big number: line -> list of (time, number_text, unit, sub, countup)
BIG = {0: [(None, '15,300', 'KM', 'SINGAPORE → NEW YORK', True), ('eighteen', '≈18.5', 'H', 'NONSTOP', False)],
       2: [(0.25, 'SQ24', '', 'ONE OF THE LONGEST FLIGHTS ON EARTH', False)],
       4: [('four', '4', 'PILOTS', '2 CAPTAINS · 2 FIRST OFFICERS', False)],
       9: [('two', '2', 'BUNKS', '+ 1 SEAT  ·  NO WINDOW', False)],
       11: [('eight', 'UP TO 8', 'BUNKS', 'CABIN CREW REST · REAR CABIN', False)],
       14: [(0.2, 'DIFFERENT', 'MEALS', 'CAPTAIN ≠ FIRST OFFICER', False)],
       20: [('four', '4', 'PILOTS', 'ALL AWAKE FOR LANDING', False)],
       21: [('eighteen', '≈18.5', 'H', 'WHEELS DOWN · NEW YORK JFK', False)],
       23: [(('twenty', 1), 'UP TO 22', 'H', 'SYDNEY → LONDON · FROM OCT 2027', False)],
       24: [('twenty', '+20,000', 'L', 'EXTRA FUEL TANK', True)]}
LAB = {1: 'PILOT REST COMPARTMENT', 3: 'ALMOST A FULL DAY AT WORK', 5: ('FLIGHT PLANNING · JET STREAM', 0), 7: 'CRUISING ALTITUDE',
       8: 'UNMARKED DOOR · FORWARD CABIN', 10: 'DIRECT LINE TO THE COCKPIT', 12: 'PASSENGER CABIN · NIGHT', 13: 'DINNER IN THE COCKPIT',
       17: 'NIGHT OVER THE OCEAN', 18: ('CREW REST SEAT', 0), 19: 'APPROACH · NEW YORK'}
def big_img(num, unit, sub):
    fn, fu, fs = FB(200), FB(110), FM(40)
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    pre = ''
    if num.startswith('≈'): pre, num = '≈', num[1:]
    fp = FM(150); wp = tmp.textlength(pre, font=fp) + 10 if pre else 0
    wn = tmp.textlength(num, font=fn) + wp; wu = tmp.textlength(unit, font=fu) if unit else 0; gap = 26 if unit else 0
    ws = tmp.textlength(sub, font=fs) if sub else 0
    w = int(max(wn + gap + wu, ws)) + 60; h = 330
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = w - 30 - (wn + gap + wu)
    if pre: d.text((x, 200), pre, font=fp, fill=(255, 255, 255, 255), anchor='ls')
    d.text((x + wp, 210), num, font=fn, fill=(255, 255, 255, 255), anchor='ls')
    if unit: d.text((x + wn + gap, 210), unit, font=fu, fill=AMBER + (255,), anchor='ls')
    if sub: d.text((w - 30, 280), sub, font=fs, fill=(235, 240, 250, 255), anchor='rs')
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.75)))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.alpha_composite(sh, (4, 6)); out.alpha_composite(im); return out
def pill(text, font, fg=(255, 255, 255), bg=(6, 10, 18, 190), pad=(26, 16), lead=None):
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10))); tw = tmp.textlength(text, font=font); lw = tmp.textlength(lead, font=font) + 30 if lead else 0
    h = font.size + pad[1] * 2; im = Image.new('RGBA', (int(tw + lw + pad[0] * 2), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, h - 1], 12, fill=bg)
    if lead: d.text((pad[0], h / 2), lead, font=font, fill=AMBER, anchor='lm')
    d.text((pad[0] + lw, h / 2), text, font=font, fill=fg, anchor='lm'); return im
EL = []   # (t_in, t_out, kind, img|callable, x_right_or_left, y, anchor)
def build_overlays():
    for s in segs:
        i = s['i']; seg_end = s['t1']
        if s['v'][0] == 'card': continue
        if i in CH:
            EL.append((s['t0'] + 0.35, min(s['t0'] + 4.2, seg_end - 0.2), pill(CH[i][1], FM(40), lead=CH[i][0]), 110, 100, 'l'))
        if i in LAB:
            lt = LAB[i]
            if isinstance(lt, tuple):   # label only during one part of a mixed segment
                dd = (seg_end - s['t0']) / len(s['v'][1]); a0 = s['t0'] + lt[1] * dd
                EL.append((a0 + 0.6, a0 + dd - 0.25, pill(lt[0], FM(36)), 110, H - 170, 'l'))
            else:
                EL.append((s['t0'] + 0.6, seg_end - 0.25, pill(lt, FM(36)), 110, H - 170, 'l'))
        if s['v'][0] == 'img':
            EL.append((s['t0'], seg_end, pill('AI DRAMATIZATION', FMR(24), fg=(220, 225, 235), bg=(0, 0, 0, 110), pad=(14, 8)), W - 60, H - 80, 'r'))
        if s['v'][0] == 'mix':
            its = s['v'][1]; dd = (seg_end - s['t0']) / len(its)
            for k, it in enumerate(its):
                if it[0] == 'i':
                    EL.append((s['t0'] + k * dd, s['t0'] + (k + 1) * dd, pill('AI DRAMATIZATION', FMR(24), fg=(220, 225, 235), bg=(0, 0, 0, 110), pad=(14, 8)), W - 60, H - 80, 'r'))
        if s['v'][0] == 'photo':
            EL.append((s['t0'], seg_end, pill('PHOTO: NASA', FMR(24), fg=(220, 225, 235), bg=(0, 0, 0, 110), pad=(14, 8)), W - 60, H - 80, 'r'))
        bigs = BIG.get(i, [])
        for n, (when, num, unit, sub, cnt) in enumerate(bigs):
            t_in = s['t0'] + 0.45 if when is None else (start[i] + dur[i] * when if isinstance(when, float) else (wt(i, *when) if isinstance(when, tuple) else wt(i, when)) - 0.05)
            t_out = (wt(i, bigs[n + 1][0]) - 0.15) if n + 1 < len(bigs) else seg_end - 0.2
            EL.append((t_in, t_out, ('big', num, unit, sub, cnt), W - 90, 120, 'r'))
CACHE = {}
def el_img(spec, t, t_in):
    if not isinstance(spec, tuple): return spec
    _, num, unit, sub, cnt = spec
    if cnt:
        x = ease((t - t_in) / 1.1); digits = int(num.replace(',', '').replace('+', ''))
        cur = int(round(digits * x / 10)) * 10 if x < 1 else digits
        num = ('+' if num.startswith('+') else '') + f'{cur:,}'
    key = (num, unit, sub)
    if key not in CACHE: CACHE[key] = big_img(num, unit, sub)
    return CACHE[key]
def composite(frame, t):
    im = Image.fromarray(frame).convert('RGBA')
    for t_in, t_out, spec, x, y, anc in EL:
        if not (t_in <= t < t_out): continue
        a = min(ease((t - t_in) / 0.35), ease((t_out - t) / 0.3))
        if a <= 0: continue
        o = el_img(spec, t, t_in); dy = int(26 * (1 - ease((t - t_in) / 0.35)))
        if a < 1: o = o.copy(); o.putalpha(o.split()[3].point(lambda v, a=a: int(v * a)))
        im.alpha_composite(o, (int(x - o.width if anc == 'r' else x), int(y + dy)))
    return np.asarray(im.convert('RGB'))

if __name__ == '__main__':
    if os.environ.get('AUDIO_ONLY') != '1':
        todo = list(range(len(segs)))
        with ThreadPoolExecutor(2) as ex: list(ex.map(render, todo))
        if os.environ.get('SEG') == '1': sys.exit(0)
        missing = [segs[j]['v'][1] for j in range(len(segs)) if not os.path.exists(f'build/seg/{j:02d}.mp4')]
        if missing: print('MISSING', missing); sys.exit(1)
        fr = [round(s['t0'] * FPS) for s in segs] + [round(END * FPS)]
        with open('build/list.txt', 'w') as lst:
            for j in range(len(segs)):
                subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'build/seg/{j:02d}.mp4', '-frames:v', str(fr[j + 1] - fr[j]), '-vf', f'fps={FPS},scale={W}:{H}',
                                '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', f'build/seg/c{j:02d}.mp4'], check=True)
                lst.write(f"file 'seg/c{j:02d}.mp4'\n")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'build/list.txt', '-c', 'copy', 'build/cat.mp4'], check=True)
        # crossfade-free hard cuts (competitor style); light film finish
        subprocess.run(['python3', f'{T}/film_finish.py', 'build/cat.mp4', 'build/fin.mp4', '--strength', '0.35'], check=True)
        build_overlays()
        PREV = os.environ.get('PREVIEW')
        dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', 'build/fin.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        enc = None if PREV else subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                                  '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', 'build/ov.mp4'], stdin=subprocess.PIPE)
        pts = [float(x) for x in PREV.split(',')] if PREV else []
        n = 0; fs = W * H * 3
        while True:
            buf = dec.stdout.read(fs)
            if len(buf) < fs: break
            t = n / FPS; fr_ = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
            if PREV:
                if any(abs(t - p) < 0.5 / FPS for p in pts): Image.fromarray(composite(fr_, t)).save(f'build/prev_{t:06.2f}.jpg', quality=88)
            else: enc.stdin.write(composite(fr_, t).tobytes())
            n += 1
        if PREV: sys.exit(0)
        enc.stdin.close(); enc.wait()
    # ---------------- audio ----------------
    sr = 48000; N = int(END * sr)
    vo = np.zeros(N, np.float32)
    import soundfile as sf
    for i in range(len(L)):
        a, r = sf.read(f'vo/{i:02d}.wav', dtype='float32'); a = a if a.ndim == 1 else a.mean(1)
        k = int(start[i] * sr); vo[k:k + len(a)] += a[:N - k]
    sf.write('build/vo_full.wav', vo, sr)
    fx = np.zeros(N, np.float32)
    def add(path, t, g):
        a, r = sf.read(path, dtype='float32'); a = a if a.ndim == 1 else a.mean(1)
        if r != sr: a = np.interp(np.arange(0, len(a), r / sr), np.arange(len(a)), a).astype(np.float32)
        k = int(t * sr); m = min(len(a), N - k)
        if m > 0: fx[k:k + m] += a[:m] * g
    # cabin hum under inside-the-plane scenes (filtered noise, synthetic)
    rng = np.random.default_rng(3); noise = rng.standard_normal(N).astype(np.float32)
    b = np.exp(-2 * np.pi * 180 / sr); hum = np.zeros(N, np.float32); acc = 0.0
    from scipy.signal import lfilter
    hum = lfilter([1 - b], [1, -b], noise).astype(np.float32); hum = lfilter([1 - b], [1, -b], hum).astype(np.float32)
    hum /= (np.abs(hum).max() + 1e-6)
    env = np.zeros(N, np.float32)
    for s in segs:
        if s['v'][0] == 'img' and s['v'][1] not in ('a10', 'a15', 'a14', 'a11', 'a01'):
            k0, k1 = int(s['t0'] * sr), int(s['t1'] * sr); env[k0:k1] = 1
    env = np.convolve(env, np.ones(int(0.4 * sr)) / int(0.4 * sr), mode='same').astype(np.float32)
    fx += hum * env * 0.05
    for s in segs:
        k = s['v'][0]
        if k == 'globe': add(f'{SFX}/whooshes/whoosh-slow-hard.wav' if os.path.exists(f'{SFX}/whooshes/whoosh-slow-hard.wav') else f'{SFX}/whooshes/whoosh-medium-soft.wav', max(0, s['t0'] - 0.2), 0.35)
        elif k == 'card': add(f'{SFX}/whooshes/whoosh-medium-soft.wav', max(0, s['t0'] - 0.15), 0.4)
        else: add(f'{SFX}/whooshes/whoosh-fast-soft.wav', max(0, s['t0'] - 0.12), 0.18)
    for t_in, t_out, spec, *_ in EL or (build_overlays() or EL):
        if isinstance(spec, tuple):
            add(f'{SFX}/data/data-countup-medium.wav' if spec[4] else f'{SFX}/data/data-number-land.wav', t_in, 0.45 if spec[4] else 0.5)
    rec = [s for s in segs if s['v'][1] == 'record'][0]
    add(f'{SFX}/booms-and-bass/boom-drop-soft.wav', rec['t0'] + 0.9, 0.6)
    sf.write('build/fx.wav', fx, sr)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/vo_full.wav', '-i', 'build/fx.wav', '-filter_complex', 'amix=inputs=2:normalize=0', 'build/vofx.wav'], check=True)
    music = '/home/user/Filmler/_music/doc/Long_Note_One.mp3'
    subprocess.run(['python3', f'{T}/vo_mix.py', '--vo', 'build/vofx.wav', '--music', music, '--dur', f'{END:.3f}', '--out', 'build/mix.wav', '--no-check', '--gap', '15'], check=True)
    sys.path.insert(0, T); from vo_mix import whisper_ratio
    r, _ = whisper_ratio('build/vo_full.wav', 'build/mix.wav'); print('whisper_match', round(r, 3))
    if r < 0.85: print('MIX FAIL'); sys.exit(2)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/ov.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k',
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-shortest', '-movflags', '+faststart', OUT], check=True)
    print('OK', OUT)
