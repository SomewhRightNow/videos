# The World Amazes — water1 (16:9 2560x1440, 30 fps): what happens if you never stop squeezing water.
# Own Blender scenes (b_*) + NASA / NOAA / USGS / US Navy / US DOE public-domain footage. Every shot moves; numbers sit ON the footage.
# python3 film.py [PREVIEW=t,t,...] [PIECES=0 reuse base.mp4 | only]
import os, sys, json, math, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
B = '/dev/shm/water1/L'; S = '/dev/shm/water1/src'; os.makedirs(B, exist_ok=True); os.makedirs(S, exist_ok=True)
VO = os.environ.get('VO', 'vo'); VW, VH, FPS = 2560, 1440, 30; GAP, TAIL, HEAD = 0.28, 6.0, 0.5
FD = '/home/user/Filmler/fonts'; ICE = (120, 220, 255); AMBER = (255, 178, 32); RED = (226, 40, 48); W_ = (255, 255, 255)
FB = lambda z: ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', int(z)); FM = lambda z: ImageFont.truetype(f'{FD}/GeistMono-Bold.ttf', int(z))
ss = lambda x: max(0, min(1, x)) ** 2 * (3 - 2 * max(0, min(1, x))); ease = lambda x: 0 if x <= 0 else 1 if x >= 1 else 1 - (1 - x) ** 3
L = json.load(open('lines.json')); N = len(L); SEC = [l[0] for l in L]
dur = [sf.info(f'{VO}/{i:02d}.wav').duration for i in range(N)]
start = []; t = HEAD
for i, d in enumerate(dur): start.append(t); t += d + GAP + (0.45 if i + 1 < N and SEC[i + 1] != SEC[i] else 0)
END = t + TAIL; WJ = f'{B}/words.json'; sig = [round(d, 3) for d in dur]
if not os.path.exists(WJ) or json.load(open(WJ)).get('sig') != sig:
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8'); W = {'sig': sig}
    for i in range(N):
        a, sr = sf.read(f'{VO}/{i:02d}.wav'); a16 = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
        W[str(i)] = [(w.word.strip(), w.start, w.end) for s in m.transcribe(a16, language='en', word_timestamps=True, temperature=0.0, condition_on_previous_text=False)[0] for w in s.words]
    json.dump(W, open(WJ, 'w'))
W = json.load(open(WJ)); MISS = []
def wt(i, key, nth=0, frac=0.3):
    k = 0
    for w, a, b in W[str(i)]:
        if any(q.lower() in w.lower() for q in key.split('|')):
            if k == nth: return start[i] + a
            k += 1
    if (i, key) not in MISS: MISS.append((i, key)); print('WT MISS', i, key)
    return start[i] + dur[i] * frac
# ---------------- shots: line -> [(src, offset, move, weight)]
SH = json.load(open('shots.json')); SH = {int(k): v for k, v in SH.items()}
CROP = {'navy': '640:460:40:10', 'redwing': '596:446:22:14'}      # 4:3 archive -> framed card
TRIM = {'ns': '.92:.04:0', 'boom': '.9:.05:0', 'steam': '.9:.05:0', 'steam2': '.9:.05:0', 'wd': '.88:.12:.12', 'ns2': '.86:0:0'}   # keep-size : x : y (fractions)
pieces = []
for i in range(N):
    a0 = 0.0 if i == 0 else start[i] - GAP / 2; b0 = start[i + 1] - GAP / 2 if i < N - 1 else END
    sh = SH[i]; tw = sum(x[3] for x in sh); a = a0
    for x in sh: b = a + (b0 - a0) * x[3] / tw; pieces.append(dict(i=i, src=x[0], off=x[1], mv=x[2], ta=a, tb=b)); a = b
if __name__ == '__main__' and not os.environ.get('PREVIEW'):
    for p in pieces: print(f"{p['ta']:6.2f} {p['tb']-p['ta']:4.1f} {p['i']:2d} {p['src']} {p['off']}")
    print('END', round(END, 2), 'shots', len(pieces))
def render_piece(p):
    nf = round(p['tb'] * FPS) - round(p['ta'] * FPS); d = nf / FPS; out = f"{B}/c_{p['src']}_{p['off']}_{p['mv']}_{nf}.mp4"; src = f"{S}/{p['src']}.mp4"
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(src): return out
    u = f'min(t/{d:.3f},1)'; mv = p['mv']; z = {'in': f'(1.0+0.08*{u})', 'out': f'(1.08-0.08*{u})', 'n': '1.0'}.get(mv, '1.10')
    sl = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
    k = max(1.0, d / max(.1, sl - p['off'] - .04)) if p['src'].startswith('b_') else 1.0                       # stretch own 3D renders if the line is longer than the render
    if sl - p['off'] < d - .05 and k == 1.0: print('SHORT', p['src'], p['off'], round(sl - p['off'], 2), '<', round(d, 2))
    slow = f"setpts={k:.4f}*PTS," if k > 1.001 else ''
    px = {'l': f'(iw-{VW})*(1-{u})', 'r': f'(iw-{VW})*{u}'}.get(mv, f'(iw-{VW})/2'); py = {'u': f'(ih-{VH})*(1-{u})', 'd': f'(ih-{VH})*{u}'}.get(mv, f'(ih-{VH})/2')
    if p['src'] in CROP:
        cw, ch = 1760, 1320
        fc = (f"[0:v]fps={FPS},crop={CROP[p['src']]},scale={cw}:{ch}:flags=lanczos,setsar=1,split[a][b];[a]scale={VW}:-2,crop={VW}:{VH},boxblur=30:3,eq=brightness=-0.30:saturation=0.6[bg];"
              f"[b]scale='{cw}*{z}':-2:eval=frame:flags=lanczos,crop={cw}:{ch}:'{px.replace(str(VW), str(cw))}':'{py.replace(str(VH), str(ch))}',unsharp=5:5:0.6,pad={cw+16}:{ch+16}:8:8:color=0xE8E2D0[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]")
    else:
        tr = TRIM.get(p['src']); tr = '' if not tr else 'crop=iw*{0}:ih*{0}:iw*{1}:ih*{2},'.format(*tr.split(':'))
        fc = f"[0:v]{slow}fps={FPS},{tr}scale={VW}:{VH}:force_original_aspect_ratio=increase:flags=lanczos,crop={VW}:{VH},setsar=1," + ('' if mv == 'n' else f"scale='{VW}*{z}':-2:eval=frame:flags=lanczos,crop={VW}:{VH}:'{px}':'{py}',") + "unsharp=5:5:0.5,format=yuv420p[v]"
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-threads', '2', '-ss', f"{p['off']:.3f}", '-i', src, '-filter_complex', fc, '-map', '[v]', '-frames:v', str(nf), '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-threads', '2', '-pix_fmt', 'yuv420p', out], check=True)
    return out
# ---------------- graphics
def shadow(im, r=22, a=0.75):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a))); o = Image.new('RGBA', im.size, (0, 0, 0, 0)); o.alpha_composite(sh, (0, 8)); o.alpha_composite(im); return o
def fade(im, a):
    if a >= 1: return im
    im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * max(0, a)))); return im
CACHE = {}
def C(key, fn):
    if key not in CACHE: CACHE[key] = fn()
    return CACHE[key]
def put(im, o, x, y, a=1.0, dy=0):
    if a > 0: im.alpha_composite(fade(o, a), (max(0, int(x)), max(0, int(y + dy * (1 - a)))))
def pill(text, font, fg=W_, bg=(6, 12, 22, 215), pad=(34, 18), dot=None, strike=None):
    d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); bb = d0.textbbox((0, 0), text, font=font); w = bb[2] - bb[0] + pad[0] * 2 + (46 if dot else 0); h = font.size + pad[1] * 2
    im = Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, h - 1], 16, fill=bg); x = pad[0]
    if dot: d.ellipse([x, h / 2 - 14, x + 28, h / 2 + 14], fill=dot + (255,)); x += 46
    d.text((x - bb[0], pad[1] - bb[1] + (font.size - (bb[3] - bb[1])) / 2), text, font=font, fill=fg + (255,)); return im
def big(num, unit=None, sub=None, col=ICE, z=230):
    d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); w = max(d0.textlength(num, font=FB(z)), d0.textlength(unit or '', font=FB(80)), d0.textlength(sub or '', font=FM(46)) + 70) + 110
    im = Image.new('RGBA', (int(w), 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((40, 230), num, font=FB(z), fill=col + (255,), anchor='ls', stroke_width=10, stroke_fill=(0, 0, 0, 255))
    if unit: d.text((40, 325), unit, font=FB(80), fill=W_ + (255,), anchor='ls', stroke_width=7, stroke_fill=(0, 0, 0, 255))
    o = shadow(im)
    if sub: o.alpha_composite(pill(sub, FM(46)), (40, 362))
    return o
def slam(txt, col=W_, z=210):
    f = FB(z); d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); w = d0.textlength(txt, font=f) + 120; im = Image.new('RGBA', (int(w), int(z * 1.5)), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((w / 2, z * 1.1), txt, font=f, fill=col + (255,), anchor='ms', stroke_width=12, stroke_fill=(0, 0, 0, 255)); return shadow(im)
def h2o(z=230):
    im = Image.new('RGBA', (760, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 40
    for ch, k, dy in (('H', 1, 0), ('2', .55, 34), ('O', 1, 0)): f = FB(z * k); d.text((x, 230 + dy), ch, font=f, fill=ICE + (255,), anchor='ls', stroke_width=10, stroke_fill=(0, 0, 0, 255)); x += d.textlength(ch, font=f) + 8
    return shadow(im)
def tag(text, col=(205, 215, 228)): return C(('tag', text), lambda: pill(text, FM(34), fg=col, bg=(6, 12, 22, 170), pad=(22, 12)))
# ---------------- pressure ladder (right edge): the one thing that never stops rising
STEP = [('hook', 1, '1 ATM', 'YOUR KITCHEN'), ('1k', 1086, '1,000', 'MARIANA TRENCH'), ('4k', 4000, '4,000', 'CUTS STEEL'), ('10k', 10000, '10,000', 'WARM ICE'), ('24k', 24000, '24,000', 'BURNING ICE'), ('1m', 1.0e6, '1 MILLION', 'BLACK ICE'), ('50m', 5.0e7, '50 MILLION', 'NOT WATER'), ('wd', 0, 'WHITE DWARF', ''), ('ns', 0, 'NEUTRON STAR', ''), ('bh', 0, 'BLACK HOLE', '')]
FI = {k: SEC.index(k) for k in dict.fromkeys(SEC)}
def when(k):       # moment the pressure of a step is reached
    i = FI[k]; key = {'1k': 'thousand|1,000', '4k': 'four', '10k': 'ten|10', '24k': 'twenty|24', '1m': 'million', '50m': 'fifty|50', 'wd': 'white', 'ns': 'neutron', 'bh': 'black'}.get(k)
    return start[0] if k == 'hook' else wt(i, key)
TS = None
def ladder(im, t):
    global TS
    if TS is None: TS = [when(s[0]) for s in STEP]
    if t < start[2] - .2 or t > END - TAIL: return
    a = ease((t - start[2] + .2) / .5) * (1 - ss((t - (END - TAIL - .5)) / .5)); cur = max(j for j in range(len(STEP)) if t >= TS[j]); x, y0, y1 = 2468, 250, 1190; n = len(STEP); Y = lambda j: y1 - (y1 - y0) * j / (n - 1)
    lay = Image.new('RGBA', (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); d.rounded_rectangle([x - 420, y0 - 62, x + 48, y1 + 62], 30, fill=(4, 9, 18, 150)); d.line([(x, y0), (x, y1)], fill=(255, 255, 255, 70), width=8)
    k = ss((t - TS[cur]) / 1.1) if cur else 1; yy = Y(cur - 1) + (Y(cur) - Y(cur - 1)) * k if cur > 1 else Y(1) if cur else Y(0) + (Y(1) - Y(0)) * max(0, min(1, (t - start[3]) / (TS[1] - start[3]))); col = (int(110 + 145 * cur / 9), int(215 - 120 * cur / 9), int(255 - 225 * cur / 9)); d.line([(x, y1), (x, yy)], fill=col + (255,), width=14)
    for j, (kk, v, lab, name) in enumerate(STEP):
        on = t >= TS[j]; r = 15 if on else 10; d.ellipse([x - r, Y(j) - r, x + r, Y(j) + r], fill=(col if on else (120, 130, 145)) + (255,))
        txt = lab if on else ('?' * 3); f = FB(44 if j == cur else 34); d.text((x - 40, Y(j) - (12 if name and on and j == cur else 0)), txt, font=f, fill=(W_ if j == cur else (178, 190, 205) if on else (120, 130, 145)) + (255,), anchor='rm')
        if name and on and j == cur: d.text((x - 40, Y(j) + 24), name, font=FM(26), fill=col + (255,), anchor='rm')
    p = 1 + .25 * math.sin(t * 6); d.ellipse([x - 26 * p, yy - 26 * p, x + 26 * p, yy + 26 * p], outline=col + (220,), width=5); im.alpha_composite(fade(lay, a))
def fmt(v): return f'{int(round(v)):,}' if v < 1000 else f'{int(float(f"{v:.3g}")):,}'
def counter(im, t):   # bottom-left live pressure read-out while water is still under a pressure we can name
    if t < start[2] - .2: return
    if t >= start[FI['wd']] - .15: return
    cur = max(j for j in range(7) if t >= TS[j]); v = STEP[cur][1]; p0 = STEP[max(0, cur - 1)][1]; u = ss((t - TS[cur]) / 1.3) if cur else 1; v = math.exp(math.log(p0) + (math.log(v) - math.log(p0)) * u)
    if cur == 0 and t > start[3]: v = 1 + 1085 * (t - start[3]) / (TS[1] - start[3]); u = .5
    if cur == 1: u = 1
    s = fmt(v if u < 1 else STEP[cur][1]); a = ease((t - start[2] + .2) / .5)
    def mk():
        d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); w = d0.textlength(s, font=FB(120)) + d0.textlength('ATM', font=FB(56)) + 130; o = Image.new('RGBA', (int(max(w, 560)), 214), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle([0, 0, o.width - 1, 213], 24, fill=(4, 9, 18, 190)); d.rectangle([0, 24, 9, 190], fill=ICE + (255,))
        d.text((44, 52), 'PRESSURE ON OUR WATER', font=FM(32), fill=ICE + (255,), anchor='lm'); d.text((40, 178), s, font=FB(120), fill=W_ + (255,), anchor='ls'); d.text((62 + d.textlength(s, font=FB(120)), 178), 'ATM', font=FB(56), fill=(190, 204, 220, 255), anchor='ls'); return o
    if u >= 1: o = C(('ct', s), mk)
    else: o = mk()
    put(im, o, 90, 1150, a)
def size_box(im, t, t0, txt, sub):   # after pressure stops being nameable: size of our glass
    def mk():
        d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); w = max(d0.textlength(txt, font=FB(104)), d0.textlength(sub, font=FM(34)), 560) + 100; o = Image.new('RGBA', (int(w), 250), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle([0, 0, o.width - 1, 249], 24, fill=(4, 9, 18, 195)); d.rectangle([0, 24, 9, 226], fill=AMBER + (255,))
        d.text((44, 50), 'OUR GLASS OF WATER IS NOW', font=FM(32), fill=AMBER + (255,), anchor='lm'); d.text((42, 168), txt, font=FB(104), fill=W_ + (255,), anchor='ls'); d.text((46, 214), sub, font=FM(34), fill=(190, 204, 220, 255), anchor='lm'); return o
    put(im, C(('sz', txt), mk), 90, 1110, ease((t - t0) / .35), 50)
SRCLAB = {'nep': 'NASA VISUALIZATION', 'ura': 'NASA VISUALIZATION', 'jup': 'NASA · HUBBLE DATA', 'wd': 'NASA ANIMATION', 'ns': 'NASA SIMULATION', 'ns2': 'NASA ANIMATION', 'prim': 'NASA ANIMATION', 'bare': 'NASA SIMULATION', 'app': 'NASA SIMULATION', 'navy': 'U.S. NAVY FILM · 1972', 'redwing': 'U.S. BOMB TEST FILM · 1956', 'snail': 'NOAA · DEEP SEA', 'rov': 'NOAA · DEEP SEA', 'ship': 'NOAA · CHALLENGER DEEP', 'ocean': 'NASA · OCEAN CURRENTS', 'steam': 'USGS · YELLOWSTONE', 'lava': 'USGS · HAWAII', 'lava2': 'USGS · HAWAII', 'bub': 'NOAA · DESCENT'}
PT = [p['ta'] for p in pieces]
def annotate(im, t):
    li = max([i for i in range(N) if t >= start[i] - GAP / 2] or [0]); X, Y = 90, 110; T = lambda key, n=0, f=.3: wt(li, key, n, f)
    def b(key, *a, n=0, f=.3, y=None, x=X, off=-.08, **k):
        t0 = T(key, n, f) + off
        if t >= t0: put(im, C(('b', a), lambda: big(*a, **k)), x, Y if y is None else y, ease((t - t0) / .3), 40)
    def pl(txt, key, y, x=X + 40, col=W_, dot=None, z=60, f=.3, n=0):
        t0 = T(key, n, f) - .06
        if t >= t0: put(im, C(('p', txt), lambda: pill(txt, FB(z), fg=col, dot=dot)), x, y, ease((t - t0) / .3), 30)
    def sl(txt, key, t1, col=W_, y=1080, f=.3, n=0, z=210):
        t0 = T(key, n, f) - .05
        if t0 <= t < t1: put(im, C(('s', txt), lambda: slam(txt, col, z)), VW / 2 - C(('s', txt), lambda: slam(txt, col, z)).width / 2, y, ease((t - t0) / .22), 60)
    if li == 0:
        sl('NEVER STOP SQUEEZING', 'never', start[1] - .1, ICE, f=.7, z=172); ts = T('squeeze', 0, .4) - .1; d = ImageDraw.Draw(im)
        for num, unit, col, x, t0 in (('10', 'LEVELS OF PRESSURE', ICE, 100, .35), ('7', 'WATER ENDS HERE', (255, 90, 80), 1790, 2.3)):     # opening promise: ten levels, water is gone by level seven
            def mk(num=num, unit=unit, col=col):
                o = Image.new('RGBA', (740, 620), (0, 0, 0, 0)); q = ImageDraw.Draw(o); q.text((370, 90), 'LEVEL' if num == '7' else 'ONE GLASS', font=FB(76), fill=W_ + (255,), anchor='mm', stroke_width=7, stroke_fill=(0, 0, 0, 255))
                q.text((370, 420), num, font=FB(340), fill=col + (255,), anchor='ms', stroke_width=12, stroke_fill=(0, 0, 0, 255)); q.text((370, 520), unit, font=FB(62), fill=W_ + (255,), anchor='mm', stroke_width=7, stroke_fill=(0, 0, 0, 255)); return shadow(o)
            if t0 <= t < ts: put(im, C(('op', num), mk), x, 360, ease((t - t0) / .3) * (1 - ss((t - ts + .35) / .3)), 50)
        if t >= ts:      # two glowing presses close in on the glass, pulsing
            u = ease((t - ts) / .45); pu = 14 * abs(math.sin((t - ts) * 5)); lay = Image.new('RGBA', (VW, 700), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
            for sx, x0 in ((1, 150 + 520 * u + pu), (-1, VW - 150 - 520 * u - pu)):
                for k in range(3): x = x0 - sx * k * 130; dl.polygon([(x, 350), (x - sx * 110, 190), (x - sx * 40, 190), (x + sx * 70, 350), (x - sx * 40, 510), (x - sx * 110, 510)], fill=AMBER + (int(255 * u * (1 - .28 * k)),))
            im.alpha_composite(shadow(lay, 16, .6), (0, 330))
    elif li == 1:
        q = [T('steel') - .35, T('freeze'), T('turn', 0, .55), T('stop', 0, .85), start[2] - GAP / 2]
        sl('CUTS STEEL', 'cut', q[1] - .12); sl('FREEZES WHILE HOT', 'freeze', q[2] - .12, ICE); sl('TURNS BLACK', 'black', T('somewhere', 0, .68) + .7, AMBER, f=.6); sl('STOPS BEING WATER', 'stop', q[4], (255, 90, 80), f=.85)
    elif li == 2:
        o = C('myth', lambda: pill('"WATER CANNOT BE COMPRESSED"', FB(84), pad=(46, 28))); t0 = T('cannot|can\'t', 0, .2) - .3; put(im, o, X + 40, 200, ease((t - t0) / .3), 30); t1 = T('almost', 0, .5)
        if t >= t1: d = ImageDraw.Draw(im); u = ease((t - t1) / .35); d.line([(X + 60, 262), (X + 60 + (o.width - 40) * u, 262)], fill=RED + (255,), width=14); put(im, C('alm', lambda: slam('ALMOST TRUE', RED, 130)), X, 340, ease((t - t1 - .2) / .3))
    elif li == 3: b('eleven|11', '11 KM', 'OF WATER ABOVE YOUR HEAD', '≈ 6.8 MILES')
    elif li == 4: b('sixty|1960', '1960', 'TWO MEN · ONE STEEL BALL', 'BATHYSCAPHE TRIESTE') if t < T('nine|9', 0, .5) - .1 else b('nine|9', '9,000 M', 'A WINDOW CRACKS', '≈ 29,500 FT', col=RED, f=.5)
    elif li == 5: b('five|5', '−5%', 'THAT IS ALL IT SHRINKS', None, f=.6)
    elif li == 6: b('thirty|30', '+30 M', 'IF WATER DID NOT SHRINK', '≈ 100 FT HIGHER SEA', f=.6)
    elif li == 7: b('three', '~MACH 3', 'OUT OF A TINY HOLE', None, f=.75)
    elif li == 8: pl('WATER + SAND', 'sand', 160, dot=AMBER, z=80); pl('VS. SOLID METAL', 'metal', 330, z=80, f=.8)
    elif li == 9: b('room', '20 °C', 'AND IT FREEZES', '68 °F · ROOM TEMPERATURE', f=.6)
    elif li == 10: pl('RED: OXYGEN', 'molecules', 170, dot=(214, 40, 34), z=56); pl('WHITE: HYDROGEN', 'molecules', 290, dot=(235, 238, 244), z=56); sl('LOCKED', 'lock', start[11] - .2, ICE, f=.7, y=850)
    elif li == 11: pl('NORMAL ICE: FLOATS', 'floats', 170, z=70, dot=ICE, f=.35); pl('THIS ICE: SINKS', 'sink', 330, z=70, dot=AMBER, f=.8)
    elif li == 12: b('hotter|boiling', '100 °C+', 'AND STILL ICE', '212 °F AND UP', col=AMBER)
    elif li == 13: b('diamonds', '2018', 'FOUND INSIDE DIAMONDS', None, f=.8)
    elif li == 14: b('water', 'ICE VII', 'FROM DEEP INSIDE THE EARTH', 'HUNDREDS OF KM DOWN')
    elif li == 15: pl('TWO DIAMONDS', 'diamonds', 160, z=76, dot=ICE); pl('GIANT LASERS', 'lasers', 310, z=76, dot=(60, 235, 110), f=.35); pl('A FEW BILLIONTHS OF A SECOND', 'billionths', 460, z=62, dot=AMBER, f=.65)
    elif li == 16: b('two|2', '2,000 °C+', 'AND STILL SOLID', '3,600 °F AND UP', col=AMBER, f=.5)
    elif li == 17: pl('OXYGEN: STANDS STILL', 'oxygen', 160, z=66, dot=(70, 74, 88)); pl('HYDROGEN: FLOWS', 'hydrogen', 300, z=66, dot=AMBER); sl('SOLID + LIQUID', 'solid', start[18] - .2, AMBER, f=.75, z=180, y=850)
    elif li == 18: pl('URANUS', 'Uranus', 170, z=110, col=ICE, f=.35); pl('NEPTUNE', 'Neptune', 370, z=110, col=(120, 160, 255), f=.45); pl('MOST COMMON WATER IN THE UNIVERSE?', 'common', 580, z=56, col=AMBER, f=.75)
    elif li == 19: pl('JUPITER\'S CORE', 'Jupiter', 170, z=100, col=AMBER, f=.35); pl('THEORY ONLY · NO LAB CAN DO THIS', 'theory', 350, z=56, f=.65); sl('WATER ENDS HERE', 'ends', start[20] - .2, (255, 90, 80), f=.9, z=190, y=850)
    elif li == 20:
        t0 = T('molecules', 0, .1); put(im, C('h2o', h2o), X, Y, ease((t - t0) / .3), 40); pl('→  HYDROGEN', 'hydrogen', 400, z=76, dot=(235, 238, 244), f=.4); pl('→  HYDROGEN PEROXIDE (BLEACH)', 'peroxide', 550, z=66, dot=RED, f=.55)
    elif li == 21:
        pl('WHITE DWARF · A DEAD STAR', 'white', 170, z=76, col=ICE, f=.4)
        if t >= T('whole|glass', 0, .65): size_box(im, t, T('whole|glass', 0, .65), 'A GRAIN OF SAND', 'ABOUT 0.6 MM')
    elif li == 22: size_box(im, start[li] + 9, start[li], 'A GRAIN OF SAND', 'ABOUT 0.6 MM') if t < T('oxygen') else None; pl('NEUTRON STAR', 'neutron', 170, z=110, col=ICE); pl('NO ATOMS LEFT', 'oxygen', 370, z=76, f=.45)
    elif li == 23: size_box(im, t, T('smaller', 0, .3), '< 0.001 MM', 'SMALLER THAN A BACTERIUM'); b('weighs|weigh', '250 G', 'STILL THE SAME WEIGHT', None, f=.6)
    elif li == 24: pl('ALL THE OCEANS ON EARTH', 'ocean', 150, z=76, dot=(60, 140, 255), f=.2); pl('= ONE BUILDING', 'apartment|building', 310, z=96, col=AMBER, f=.75)
    elif li == 25: b('trillion', '÷ 1 TRILLION', 'SMALLER THAN A PROTON', None, col=AMBER, f=.4, z=190); sl('BLACK HOLE', 'black', start[26] - .2, W_, f=.9, y=1050)
    elif li == 26: pl('IF HAWKING WAS RIGHT', 'Hawking', 160, z=66); b('five|5', '5 MEGATONS', 'FROM ONE GLASS OF WATER', None, col=(255, 90, 80), f=.75, y=300, z=190)
    elif li == 28 and t < END - TAIL + .1:
        for k, (w, f_) in enumerate((('AIR', .55), ('GOLD', .7), ('DIAMOND', .9))):
            t0 = T(w.lower(), 0, f_)
            if t >= t0: o = C(('q', w), lambda: pill(w, FB(130), pad=(60, 36))); put(im, o, [420, 960, 1560][k], 640, ease((t - t0) / .25), 50)
    j = max(k for k in range(len(PT)) if t >= PT[k] - 1e-6); lab = SRCLAB.get(pieces[j]['src'])
    if lab and t < END - TAIL: o = tag(lab); put(im, o, VW - 90 - o.width, 1330, .9)
    elif pieces[j]['src'].startswith('b_') and start[3] < t < END - TAIL: o = tag('3D MODEL · NOT TO SCALE'); put(im, o, VW - 90 - o.width, 1330, .9)
def endcard(a):
    im = Image.new('RGBA', (VW, VH), (0, 0, 0, int(120 * a))); d = ImageDraw.Draw(im); A = int(255 * a)
    d.text((VW / 2, 500), 'WHAT SHOULD WE CRUSH NEXT?', font=FB(150), fill=ICE + (A,), anchor='ms', stroke_width=10, stroke_fill=(0, 0, 0, A)); d.text((VW / 2, 625), 'AIR   ·   GOLD   ·   DIAMOND', font=FB(84), fill=W_ + (A,), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, A))
    d.rounded_rectangle([VW / 2 - 600, 740, VW / 2 + 600, 920], 90, fill=RED + (A,)); d.text((VW / 2, 832), 'SUBSCRIBE', font=FB(110), fill=W_ + (A,), anchor='mm')
    d.text((VW / 2, 1030), 'THE WORLD AMAZES · STRANGER THAN YOU THINK. ALL REAL.', font=FM(54), fill=(235, 240, 250, A), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, A)); return im
FLASH = [start[FI[k]] - GAP / 2 for k in FI if k not in ('hook', '1k', 'end')]
def compose(fr, t):
    im = Image.fromarray(fr).convert('RGBA')
    for f in FLASH:
        if f <= t < f + .2: im.alpha_composite(Image.new('RGBA', (VW, VH), (255, 255, 255, int(170 * (1 - (t - f) / .2)))))
    ladder(im, t); counter(im, t); annotate(im, t)
    if t >= END - TAIL + .1: im.alpha_composite(endcard(ease((t - (END - TAIL + .1)) / .5)))
    return np.asarray(im.convert('RGB'))
def vo_full():
    sr = 48000; vo = np.zeros(int(END * sr) + sr, np.float32)
    for i in range(N): a_, _ = sf.read(f'{VO}/{i:02d}.wav', dtype='float32'); k = int(start[i] * sr); vo[k:k + len(a_)] += a_
    sf.write(f'{B}/vo_full.wav', vo[:int(END * sr)], sr)
if __name__ == '__main__':
    PREV = os.environ.get('PREVIEW'); from concurrent.futures import ThreadPoolExecutor
    if os.environ.get('PIECES') != '0' and not PREV:
        with ThreadPoolExecutor(int(os.environ.get('J', '3'))) as ex: files = list(ex.map(render_piece, pieces))
        open(f'{B}/l.txt', 'w').write(''.join(f"file '{f}'\n" for f in files)); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/l.txt', '-c', 'copy', f'{B}/base.mp4'], check=True)
    if os.environ.get('PIECES') == 'only': sys.exit()
    if PREV:
        ladder(Image.new('RGBA', (VW, VH)), 0)
        def one(tt):
            fr = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '1', '-ss', f'{tt:.3f}', '-i', f'{B}/base.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            if len(fr) == VW * VH * 3: Image.fromarray(compose(np.frombuffer(fr, np.uint8).reshape(VH, VW, 3), tt)).resize((640, 360), Image.LANCZOS).save(f'{B}/prev_{tt:06.2f}.jpg', quality=85)
        with ThreadPoolExecutor(4) as ex: list(ex.map(one, [float(x) for x in PREV.split(',')]))
        sys.exit()
    vo_full(); NF = round(END * FPS); J = 4; pids = []; seg = [(NF * j // J, NF * (j + 1) // J) for j in range(J)]; ladder(Image.new('RGBA', (VW, VH)), 0)
    ONLY = [int(x) for x in os.environ.get('SEG', '0,1,2,3').split(',')]      # SEG=1 re-renders one killed quarter only
    RG = os.environ.get('RANGE')      # RANGE=a,b re-renders only these frames (key-frame aligned) to patch_a.mp4
    if RG: seg = [tuple(int(x) for x in RG.split(','))]; ONLY = [0]
    for j, (a_, b_) in enumerate(seg):
        if j not in ONLY: continue
        pid = os.fork()
        if pid == 0:
            dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{max(0, (a_ - 0.5) / FPS):.4f}', '-i', f'{B}/base.mp4', '-frames:v', str(b_ - a_), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
            enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-preset', 'faster', '-threads', '2', '-vf', 'scale=out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-pix_fmt', 'yuv420p', f'{B}/patch_{a_}.mp4' if RG else f'{B}/ov{j}.mp4'], stdin=subprocess.PIPE)
            fs = VW * VH * 3; n = a_
            while n < b_:
                buf = dec.stdout.read(fs)
                if len(buf) < fs: break
                enc.stdin.write(compose(np.frombuffer(buf, np.uint8).reshape(VH, VW, 3), n / FPS).tobytes()); n += 1
            enc.stdin.close(); enc.wait(); os._exit(0 if n == b_ else 3)
        pids.append(pid)
    ok = all(os.waitpid(pid, 0)[1] == 0 for pid in pids)
    if RG: print('patch ok' if ok else 'PATCH FAILED'); sys.exit()
    open(f'{B}/ol.txt', 'w').write(''.join(f"file '{B}/ov{j}.mp4'\n" for j in range(J)))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/ol.txt', '-c', 'copy', f'{B}/ov.mp4'], check=True); print('render ok' if ok else 'RENDER SEGMENT FAILED', NF, END)
