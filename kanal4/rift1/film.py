# The World Amazes — rift1 (16:9 2560x1440, 30 fps): the 950 km crack between Brazil and Africa.
# Own 3D scenes from real NOAA/NCEI relief (b_*: scenes.py, globe.py) + NOAA Ocean Exploration public-domain deep-sea footage. Every shot moves.
# python3 film.py [PREVIEW=t,t,...] [PIECES=0 reuse base.mp4 | only]
import os, sys, json, math, subprocess, numpy as np, soundfile as sf, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
B = os.environ.get('LB', '/dev/shm/rift/L'); S = '/dev/shm/rift/src'; NO = '/dev/shm/rift/noaa'; os.makedirs(B, exist_ok=True)
VO = os.environ.get('VO', 'vo'); VW, VH, FPS = 2560, 1440, 30; GAP, TAIL, HEAD = 0.26, 7.5, 0.35
FD = '/home/user/Filmler/fonts'; ICE = (120, 220, 255); AMBER = (255, 178, 32); RED = (226, 40, 48); W_ = (255, 255, 255)
FB = lambda z: ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', int(z)); FM = lambda z: ImageFont.truetype(f'{FD}/GeistMono-Bold.ttf', int(z))
ss = lambda x: max(0, min(1, x)) ** 2 * (3 - 2 * max(0, min(1, x))); ease = lambda x: 0 if x <= 0 else 1 if x >= 1 else 1 - (1 - x) ** 3
L = json.load(open('lines.json')); N = len(L); SEC = [l[0] for l in L]
dur = [sf.info(f'{VO}/{i:02d}.wav').duration for i in range(N)]
XG = {8: .55, 3: .35, 18: .2, 34: .25, 36: .2, 42: .5}                                   # small extra pauses where the picture has to land
start = []; t = HEAD
for i, d in enumerate(dur): start.append(t); t += d + GAP + XG.get(i, 0) + (0.35 if i + 1 < N and SEC[i + 1] != SEC[i] else 0)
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
    if (i, key) not in MISS: MISS.append((i, key)); print('WT MISS', i, key, [w[0] for w in W[str(i)]])
    return start[i] + dur[i] * frac
# ---------------- shots: line -> [(src, offset|cont, move, weight | "word" = the cut lands on that word)]
SH = {int(k): v for k, v in json.load(open('shots.json')).items()}
TRIM = {'ctd': '.985:0:.007', 'helm': '.80:.17:.14', 'mid': '.84:.08:0', 'bigred': '.86:.14:.12', 'pig': '.56:.215:.06', 'csq': '.9:.1:.08', 'high': '.86:.14:.13', 'atolla': '.9:.1:0', 'gsq': '.84:.08:.13', 'trawl': '.94:.03:.03'}   # keep-size : x : y (fractions)
LINEOF = {}; pieces = []; last = {}
for i in range(N):
    a0 = 0.0 if i == 0 else start[i] - GAP / 2; b0 = start[i + 1] - GAP / 2 if i < N - 1 else END; sh = SH[i]; T_ = [a0] + [None] * (len(sh) - 1) + [b0]
    for j, x in enumerate(sh):
        if j and isinstance(x[3], str): T_[j] = wt(i, x[3]) - .10
    j = 0
    while j < len(sh):                                       # spread the un-timed ones evenly between the timed cuts
        k = j + 1
        while T_[k] is None: k += 1
        for q in range(j + 1, k): T_[q] = T_[j] + (T_[k] - T_[j]) * (q - j) / (k - j)
        j = k
    for j, x in enumerate(sh):
        off = last[x[0]] if x[1] == 'cont' else float(x[1])
        if x[1] == 'cont' and pieces and pieces[-1]['src'] == x[0]: pieces[-1]['tb'] = T_[j + 1]; last[x[0]] = off + T_[j + 1] - T_[j]; continue       # same take runs on
        pieces.append(dict(i=i, src=x[0], off=round(off, 3), mv=x[2], ta=T_[j], tb=T_[j + 1])); last[x[0]] = off + T_[j + 1] - T_[j]
if __name__ == '__main__' and not os.environ.get('PREVIEW'):
    for p in pieces: print(f"{p['ta']:6.2f} {p['tb']-p['ta']:4.1f} {p['i']:2d} {p['src']} {p['off']}")
    print('END', round(END, 2), 'shots', len(pieces))
def path(s): return f'{S}/{s}.mp4' if s.startswith('b_') else f'{NO}/{s}.mp4'
def render_piece(p):
    nf = round(p['tb'] * FPS) - round(p['ta'] * FPS); d = nf / FPS; out = f"{B}/c_{p['src']}_{p['off']}_{p['mv']}_{nf}.mp4"; src = path(p['src'])
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(src): return out
    u = f'min(t/{d:.3f},1)'; mv = p['mv']; z = {'in': f'(1.0+0.08*{u})', 'out': f'(1.08-0.08*{u})', 'n': '1.0'}.get(mv, '1.10')
    sl = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
    k = max(1.0, d / max(.1, sl - p['off'] - .04)) if p['src'].startswith('b_') else 1.0                       # stretch own 3D renders if the line is longer than the render
    if k > 1.02: print('STRETCH', p['src'], round(k, 3))
    if sl - p['off'] < d - .05 and k == 1.0: print('SHORT', p['src'], p['off'], round(sl - p['off'], 2), '<', round(d, 2))
    slow = f"setpts={k:.4f}*PTS," if k > 1.001 else ''; tr = TRIM.get(p['src']); tr = '' if not tr else 'crop=iw*{0}:ih*{0}:iw*{1}:ih*{2},'.format(*tr.split(':'))
    cx, cy = f'(iw-{VW})/2', f'(ih-{VH})/2'; own = p['src'].startswith('b_'); gr = {'b_bottom': "curves=all='0/0 .06/.06 .12/.19 .25/.52 .45/.85 1/1',colorbalance=rm=-.10:bm=.12:rs=-.03:bs=.05,", 'pig': 'eq=contrast=1.08:brightness=.02,'}.get(p['src'], '')
    fc = f"[0:v]{slow}fps={FPS},{tr}{gr}scale={VW}:{VH}:force_original_aspect_ratio=increase:flags=lanczos,crop={VW}:{VH},setsar=1," + ('' if mv == 'n' else f"scale='{VW}*{z}':-2:eval=frame:flags=lanczos,crop={VW}:{VH}:'{cx}':'{cy}',") + ('' if own else 'unsharp=5:5:0.6,') + 'format=yuv420p[v]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-threads', '2', '-ss', f"{p['off']:.3f}", '-i', src, '-filter_complex', fc, '-map', '[v]', '-frames:v', str(nf), '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-threads', '2', '-pix_fmt', 'yuv420p', out], check=True); return out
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
def tag(text, col=(205, 215, 228)): return C(('tag', text), lambda: pill(text, FM(34), fg=col, bg=(6, 12, 22, 170), pad=(22, 12)))
# ---------------- depth line (right edge): where we are, what we passed, what is still unknown
DM = 7856.; KF = None
def depth(t):
    global KF
    if KF is None:
        s = start; e = lambda i: start[i] + dur[i]
        KF = [(0, 0), (s[4], 0), (e(4), 0), (e(5), 6), (e(6), 60), (e(8), 180), (s[9] + .1, 200), (e(9), 260), (e(11), 850), (s[12] + .1, 1000), (e(12), 1150), (e(14), 1900), (e(16), 2700), (e(17), 3900), (e(18), 4300), (e(19), 4900), (e(20), 7000),
              (s[31], 3000), (wt(32, 'sea') - .5, 3400), (wt(32, 'sea'), 3846), (wt(32, 'lizard|lizardfish') - .5, 3846), (wt(32, 'lizard|lizardfish'), 2986), (e(32), 2986), (s[33] + 1, 1200), (wt(33, 'past') - .3, 1200), (wt(33, 'past') + .5, 4300), (e(33), 4300), (e(34), 4300), (s[35] + 1., 900), (e(39), 900), (s[40], 900), (wt(40, 'four|4', 0, .8), 4500), (e(40), 4500), (s[42], 4500), (s[42] + 1.6, 7856), (e(42), 7856), (s[44], 7856), (e(44), 7856), (e(45) + 4, 6000)]
    for (a, x), (b, y) in zip(KF, KF[1:]):
        if a <= t < b: return x + (y - x) * ss((t - a) / max(1e-3, b - a))
    return KF[-1][1]
HIDE = [(21, 31), (37, 39), (41, 42), (43, 45)]              # map / globe shots: no depth line
def hud(im, t):
    if t < start[4] + .1 or t > END - TAIL: return
    a = ease((t - start[4] - .1) / .5) * (1 - ss((t - (END - TAIL - .5)) / .5))
    for i, j in HIDE: a *= 1 - ss((t - start[i] + .15) / .3) * (1 - ss((t - start[j] + .15) / .3))
    if a <= .01: return
    x, y0, y1 = 2478, 190, 1200; Y = lambda d: y0 + (y1 - y0) * d / DM; D = depth(t); lay = Image.new('RGBA', (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); d.rounded_rectangle([x - 330, y0 - 92, x + 46, y1 + 74], 28, fill=(4, 9, 18, 96)); d.text((x - 306, y0 - 52), 'DEPTH', font=FM(34), fill=ICE + (255,), anchor='lm'); d.line([(x, y0), (x, y1)], fill=(255, 255, 255, 70), width=8); mx = max(depth(q) for q in np.linspace(start[4], t, 24)) if t > start[31] else D; d.line([(x, y0), (x, Y(D))], fill=(40, 150, 230, 255), width=12)
    kn = t >= wt(35, 'ring', 0, .45); M = [(200, 'LAST PLANT', '200 M', D >= 199 or t > start[9]), (1000, 'LAST SUNLIGHT', '1,000 M', t >= start[12]), (4500, 'ROBOT LIMIT', '4,500 M', t >= start[40]), (7856, 'BOTTOM', '7,856 M', True)]
    for dv, nm, lb, on in M:
        if not on: continue
        yy = Y(dv); d.ellipse([x - 11, yy - 11, x + 11, yy + 11], fill=(235, 240, 250, 255)); near = abs(Y(D) - yy) < 62
        if near: continue
        d.text((x - 34, yy + (-8 if dv == 200 else 24 if dv == 1000 else 0)), nm, font=FM(32), fill=(214, 224, 238, 255), anchor='rm', stroke_width=4, stroke_fill=(4, 9, 18, 200))
    if t >= start[12]:                                        # the thing that does not belong: we swam past it
        pu = 1 + .22 * math.sin(t * 5); yy = Y(900); d.ellipse([x - 17 * pu, yy - 17 * pu, x + 17 * pu, yy + 17 * pu], fill=AMBER + (255,))
        if abs(Y(D) - yy) >= 60: d.text((x - 34, yy - 14), '???' if not kn else 'ISLAND', font=FB(38), fill=AMBER + (255,), anchor='rm')
    yy = Y(D); p = 1 + .2 * math.sin(t * 6); d.ellipse([x - 24 * p, yy - 24 * p, x + 24 * p, yy + 24 * p], outline=ICE + (230,), width=5); tx = f'{int(round(D if D < 100 else round(D / 10) * 10 if abs(D - round(D / 10) * 10) > 0 and D not in (3846, 2986, 7856) else D)):,} M'; f = FB(58); w = d.textlength(tx, font=f); yq = max(y0 + 6, min(y1 - 6, yy)); d.rounded_rectangle([x - 60 - w - 22, yq - 42, x - 48, yq + 42], 16, fill=(10, 34, 62, 240)); d.text((x - 70, yq), tx, font=f, fill=W_ + (255,), anchor='rm'); im.alpha_composite(fade(lay, a))
def eiffel(h, col):                                          # simple tower outline for scale (330 m)
    w = h * .40; im = Image.new('RGBA', (int(w) + 8, int(h) + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = w / 2 + 4; hw = lambda q: w * .5 * (math.exp(-3.1 * q) * .97 + .012); pts = [(c - hw(q), h + 4 - q * h) for q in np.linspace(0, 1, 60)] + [(c + hw(q), h + 4 - q * h) for q in np.linspace(1, 0, 60)]; d.polygon(pts, fill=col + (255,)); r = w * .27; d.pieslice([c - r, h + 4 - r * 1.05, c + r, h + 4 + r * 1.05], 180, 360, fill=(0, 0, 0, 0)); 
    for q, k in ((.18, .10), (.36, .07)): d.rectangle([c - hw(q) - w * .02, h + 4 - q * h - h * .012, c + hw(q) + w * .02, h + 4 - q * h + h * .012], fill=col + (255,)); m = hw(q + .02) * .55; d.polygon([(c - m, h + 4 - (q + .02) * h), (c + m, h + 4 - (q + .02) * h), (c, h + 4 - (q + .13) * h)], fill=(0, 0, 0, 0))
    return im
def bars(im, t, x, y, items):                                # animated comparison bars
    for k, (nm, v, col, t0, lab) in enumerate(items):
        u = ease((t - t0) / .9)
        if u <= 0: continue
        w = int(20 + 1180 * v * u); o = Image.new('RGBA', (1560, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.text((10, 34), nm, font=FB(56), fill=W_ + (255,), anchor='lm', stroke_width=6, stroke_fill=(0, 0, 0, 255)); d.rounded_rectangle([10, 78, 10 + w, 158], 18, fill=col + (255,)); u > .6 and d.text((w + 40, 118), lab, font=FB(60), fill=col + (255,), anchor='lm', stroke_width=6, stroke_fill=(0, 0, 0, 255)); put(im, shadow(o, 14, .6), x, y + k * 220, min(1, u * 3))
SRCLAB = {'b_drain': 'REAL DEPTH DATA · HEIGHT EXAGGERATED', 'b_jump': 'REAL DEPTH DATA · HEIGHT EXAGGERATED', 'b_tear': 'RECONSTRUCTION FROM REAL COASTLINES', 'b_abw': 'REAL RELIEF DATA · FLOW SIMPLIFIED', 'b_river': 'REAL DEPTH DATA ×4 · FLOW SIMULATED', 'b_ever': 'REAL ELEVATION DATA · TRUE SCALE', 'b_dot': 'REAL RELIEF DATA', 'b_mig': 'SIMULATION · NOT TO SCALE', 'b_bio': 'SIMULATION', 'b_spit': 'SIMULATION', 'b_snowfall': 'SIMULATION', 'b_floc': 'SIMULATION', 'b_bottom': '3D RECONSTRUCTION', 'b_quake': 'REAL DEPTH DATA ×4 · RUPTURE SIMULATED', 'b_quake2': 'REAL DEPTH DATA ×4 · RUPTURE SIMULATED', 'b_sub1': '3D ON REAL DEPTH DATA · HEIGHT ×4'}
SAME = {'cgar', 'gsq', 'pig', 'liz', 'bubble', 'weird', 'sponge', 'anc', 'poly', 'wall'}
PT = [p['ta'] for p in pieces]
def cur(t): return pieces[max(k for k in range(len(PT)) if t >= PT[k] - 1e-6)]['src']
SPEC = [('RED', (232, 44, 40), 5), ('ORANGE', (255, 136, 30), 6), ('YELLOW', (250, 214, 50), 6), ('GREEN', (60, 200, 110), 6), ('BLUE', (60, 140, 255), 6)]
def specT(): return [wt(5, 'red', 0, .8) + .1, wt(6, 'orange', 0, .5), wt(6, 'yellow', 0, .6), wt(6, 'left', 0, .85) + .1, 1e9]
def annotate(im, t):
    li = max([i for i in range(N) if t >= start[i] - GAP / 2] or [0]); X, Y = 90, 110; T = lambda key, n=0, f=.3: wt(li, key, n, f)
    def b(key, *a, n=0, f=.3, y=None, x=X, off=-.08, till=1e9, **k):
        t0 = T(key, n, f) + off if isinstance(key, str) else key
        if t0 <= t < till: put(im, C(('b', a), lambda: big(*a, **k)), x, Y if y is None else y, ease((t - t0) / .3), 40)
    def pl(txt, key, y, x=X + 40, col=W_, dot=None, z=60, f=.3, n=0, till=1e9):
        t0 = T(key, n, f) - .06 if isinstance(key, str) else key
        if t0 <= t < till: put(im, C(('p', txt), lambda: pill(txt, FB(z), fg=col, dot=dot)), x, y, ease((t - t0) / .3), 30)
    def sl(txt, key, t1, col=W_, y=1080, f=.3, n=0, z=210):
        t0 = T(key, n, f) - .05 if isinstance(key, str) else key
        if t0 <= t < t1: o = C(('s', txt), lambda: slam(txt, col, z)); put(im, o, CX - o.width / 2, y, ease((t - t0) / .22), 60)
    CX = VW / 2 if (li < 4 or any(i <= li < j for i, j in HIDE)) else (VW - 380) / 2
    e = start[li + 1] - GAP / 2 if li + 1 < N else END - TAIL
    if li == 0:
        for tx, x, y in (('BRAZIL', 150, 1130), ('AFRICA', 1660, 560)):
            if t < 2.0: put(im, C(('pn', tx), lambda: pill(tx, FB(78), pad=(40, 20))), x, y, ease((t - .1) / .3) * (1 - ss((t - 1.6) / .35)), 30)
        sl('SPLIT OPEN', 'split', e, AMBER, f=.8, z=230, y=1010)
    elif li == 1: b('nine|900|950', '950 KM', 'ONE SINGLE CRACK', '590 MILES', col=AMBER, till=T('years', 0, .45) - .1); sl('ALMOST NOTHING', 'almost', e, (255, 90, 80), f=.85, z=200)
    elif li == 2: pl('"IT\'S DEAD DOWN THERE"', 'dead', 160, z=84, f=.35, till=T('Then', 0, .4) - .1); b('2026|twenty', '2026', 'A ROBOT GOES IN', None, f=.5, till=T('switched', 0, .8) - .15); sl('LIGHTS ON', 'lights', e + .1, ICE, f=.9)
    elif li == 3: 
        t0 = start[3] + .1; o = C('qqq', lambda: slam('???', AMBER, 620)); put(im, o, VW / 2 - o.width / 2, 240, ease((t - t0) / .5) * (.86 + .14 * math.sin(t * 5)), 60); sl('IT SHOULD NOT BE HERE', 'no', e, W_, f=.55, z=120, y=1130)
    elif li in (5, 6):
        q = specT(); lay = Image.new('RGBA', (900, 860), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); d.rounded_rectangle([0, 0, 660, 820], 28, fill=(4, 9, 18, 175)); d.text((40, 62), 'COLOURS LEFT', font=FM(42), fill=(205, 215, 228, 255), anchor='lm')
        for k, (nm, col, _) in enumerate(SPEC):
            u = 1 - ss((t - q[k]) / .8); yy = 130 + k * 134; d.rounded_rectangle([40, yy, 620, yy + 104], 18, fill=(26, 32, 44, 255)); u > .02 and d.rounded_rectangle([40, yy, 40 + 580 * max(.06, u), yy + 104], 18, fill=tuple(int(c * (.25 + .75 * u)) for c in col) + (255,)); d.text((330, yy + 52), nm, font=FB(56), fill=(255, 255, 255, int(90 + 165 * u)), anchor='mm')
            if u < .5: d.line([(150, yy + 52), (510, yy + 52)], fill=(255, 255, 255, 200), width=7)
        put(im, lay, X, 200, ease((t - start[5] - .2) / .4), 40)
    elif li == 7: pl('BRIGHT RED ANIMALS', 'red', 160, z=84, dot=RED, f=.4); sl('WORST DISGUISE EVER?', 'worst', e, W_, f=.7, z=150)
    elif li == 8: pl('SAME JELLYFISH', 'Same', 160, z=84, f=.5); pl('RED LIGHT: OFF', wt(8, 'same', 0, .5) + .75, 320, z=84, dot=RED); sl('GONE', 'gone', e, W_, f=.92, z=300, y=960)
    elif li == 9: b(start[9] + .1, '200 M', 'NO MORE PLANTS BELOW THIS', '≈ 660 FT'); sl('NOT ENOUGH SUN', 'enough', e, AMBER, f=.8, z=150)
    elif li == 10: b('billions', 'BILLIONS', 'COME UP EVERY NIGHT', None, f=.4, z=190, y=880)
    elif li == 11: pl('BIGGEST ANIMAL MIGRATION ON EARTH', 'biggest', 1090, z=80, f=.2, till=T('nobody', 0, .7) - .1); pl('NOBODY ON DECK NOTICES', 'nobody', 160, z=80, dot=AMBER, f=.75)
    elif li == 12: b(start[12] + .1, '1,000 M', 'NO SUNLIGHT AT ALL', '≈ 3,300 FT'); pl('7 KM TO GO', 'seven|7', 1090, z=110, col=AMBER, f=.75)
    elif li == 13: b('Three|300|350', '350,000', 'ANIMALS ON VIDEO', 'MBARI · CALIFORNIA', f=.65, till=T('Three', 1, .85) - .1 if not any('350' in w[0] or '300' in w[0] for w in W['13']) else T('Three|three', 0, .85) - .1); tq = T('out', 0, .88) - .35; b(tq, '3 OUT OF 4', 'MAKE THEIR OWN LIGHT', None, col=ICE)
    elif li == 14: pl('WEAPON: LIGHT', start[14] + .2, 160, z=84, dot=ICE)
    elif li == 15: pl('NO PLANTS · NO SUN · NO FOOD?', 'nothing', 160, z=84, f=.35, till=T('Well', 0, .7) - .1); sl('IT SNOWS', 'snow', e + .1, ICE, f=.9, z=260)
    elif li == 16: pl('DEAD PLANKTON', 'plankton', 150, z=70, f=.2); pl('SLIME', 'slime', 285, z=70, f=.3); pl('FISH POOP', 'poop', 420, z=70, col=AMBER, f=.4); b('weeks', 'WEEKS', 'TO REACH THE BOTTOM', None, y=900, z=170, f=.8)
    elif li == 17: b('bottom', '~800 ×', 'THE PRESSURE UP HERE', None, f=.4, col=AMBER); pl('= A SMALL CAR ON YOUR THUMBNAIL', 'car', 1090, z=80, f=.75)
    elif li == 18: pl('ROBOT: TITANIUM', 'titanium', 160, z=84, dot=(170, 180, 195), f=.2); pl('JELLYFISH: NOTHING', 'nothing', 320, z=84, dot=ICE, f=.55)
    elif li == 20: pl('REAL SEAFLOOR DATA', 'real', 160, z=92, dot=ICE, f=.2); pl('EVERY CLIFF IS REALLY THERE', 'cliffs', 330, z=70, f=.5)
    elif li == 21: sl('WHO DID THIS?', 'who', T('look|map', 0, .3) - .1, AMBER, f=.05, z=190); tv = next(t - p['ta'] + p['off'] for p in pieces if p['src'] == 'b_tear'); q = ss((tv - .5) / 6.5); pl('BRAZIL', 'Brazil', int(780 - 60 * q), x=int(470 + 640 * q), z=84, f=.4); pl('AFRICA', 'Africa', 250, x=1640, z=84, f=.5)
    elif li == 22: b('hundred|100', '100+ MILLION', 'YEARS AGO: ONE LAND', None, f=.12, z=150, y=860, till=T('still', 0, .6) - .1); b('fingernails', 'STILL TEARING', 'AS FAST AS YOUR FINGERNAILS GROW', None, f=.8, z=150, y=880, off=-1.6, col=AMBER)
    elif li == 23: b('nine|900', '900 KM', 'SIDEWAYS', None, f=.55, col=AMBER, till=T('jump', 1, .85) - .1); sl('THIS IS OUR CRACK', 'crack|craft', e, ICE, f=.9, z=160, y=1060)
    elif li == 24: b('twenty|29|August', '29 AUG 2016', 'MID-ATLANTIC', None, f=.25, z=150, till=T('magnitude', 0, .55) - .05); b('magnitude', 'M 7.1', 'RIGHT HERE', None, f=.55, col=(255, 90, 80))
    elif li == 25: pl('RUPTURE: EAST  →', 'east', 160, z=92, dot=AMBER, f=.35); sl('IT TURNS AROUND', 'turns', e, (255, 90, 80), f=.85, z=190)
    elif li == 26: pl('←  BACK WEST · SAME CRACK', 'back', 160, z=92, dot=AMBER, f=.12); b('fast', 'TOO FAST', 'FASTER THAN ITS OWN SHOCK WAVES', None, f=.55, y=860, z=170, col=(255, 90, 80))
    elif li == 27:
        sl('BOOMERANG QUAKE', 'boomerang', T('instruments', 0, .6) - .1, AMBER, f=.2, z=180); t0 = T('instruments', 0, .6) - .1
        if t >= t0:                                           # live trace of the seabed listeners
            a = ease((t - t0) / .4); lay = Image.new('RGBA', (VW, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); d.rounded_rectangle([90, 10, VW - 90, 500], 28, fill=(4, 9, 18, 190)); d.text((140, 66), 'SEABED LISTENING STATION', font=FM(42), fill=ICE + (255,), anchor='lm'); w = VW - 280; n = 900; ph = (t - t0) / 4.6; f_ = lambda q: 95 * math.exp(-((q - .30) / .06) ** 2) * math.sin(q * 640) + 165 * math.exp(-max(0, q - .62) * 9) * (q > .60) * math.sin(q * 820) + 6 * math.sin(q * 400); pts = [(140 + w * k / n, 300 + f_(k / n)) for k in range(int(n * min(1, ph)))]; len(pts) > 2 and d.line(pts, fill=(120, 240, 190, 255), width=5, joint='curve')
            for q, tx in ((.30, 'GOING EAST'), (.66, 'COMING BACK')):
                if ph > q + .04: d.text((140 + w * q, 120), tx, font=FB(44), fill=AMBER + (255,), anchor='mm')
            put(im, lay, 0, 860, a, 40)
    elif li == 28: pl('SO COLD AND SALTY IT SINKS', 'cold', 160, z=80, dot=ICE, f=.35); pl('CRAWLING NORTH', 'north', 310, z=80, dot=ICE, f=.85)
    elif li == 29: pl('MOUNTAIN RANGE: NO WAY THROUGH', 'mountain', 160, z=76, dot=(255, 110, 60), f=.45); sl('THE GAP', 'gap', e, ICE, f=.9, z=240)
    elif li == 30: bars(im, t, X, 130, [('THE AMAZON RIVER', .40, (70, 190, 110), T('low', 0, .4) - .1, '1×'), ('THE RIVER IN THE CRACK · LOW ESTIMATE', .84, (60, 170, 255), T('double', 0, .75) - .2, '2×+')])
    elif li == 31: b('SuBastian|Sebastian|Bastion|Bastian', 'SuBastian', 'THE ROBOT', None, f=.35, z=150, till=T('thirty|35', 0, .45) - .1); b('thirty|35', '35 DAYS', 'IN THE CRACK', None, f=.5)
    elif li == 32: sl('NOT DEAD', "wasn't|not", T('sea', 0, .2) - .1, (90, 230, 150), f=.08, z=220); pl('SEA PIG · 3,846 M', 'pigs', 160, z=84, dot=(255, 170, 190), f=.3, till=T('lizard', 0, .6) - .1); pl('LIZARDFISH · 2,986 M', 'lizard', 160, z=84, dot=ICE, f=.6)
    elif li == 33: b('thousand|1', '1,000 YEARS', 'STILL ALIVE', None, f=.25, z=170, till=T('past', 0, .4) - .1); pl('4,300 M · A GARDEN', 'garden', 160, z=92, dot=(255, 200, 120), f=.85)
    elif li == 34: sl('NEVER EMPTY', 'never', T('net', 0, .6) - .1, (90, 230, 150), f=.1, z=220); pl('NETS SLIDE OFF CLIFFS', 'net', 160, z=80, f=.6)
    elif li == 35:
        b('Nine|900', '900 M DOWN', 'A RING OF CORAL', None, f=.3, z=150, till=T('Three|300', 0, .6) - .1); t0 = T('Three|300', 0, .6) - .1
        if t >= t0:
            a = ease((t - t0) / .5); h = 640; y1 = 1180; lay = Image.new('RGBA', (1100, 1200), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); hh = int(h * 300 / 330 * a); d.rounded_rectangle([60, y1 - hh - 100, 330, y1 - 100], 12, fill=(255, 150, 120, 255)); d.text((195, y1 - 60), 'CORAL', font=FB(48), fill=W_ + (255,), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 255)); d.text((195, y1 - hh - 140), '300 M', font=FB(64), fill=(255, 170, 140, 255), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, 255)); t2 = T('Eiffel', 0, .85) - .25
            if t >= t2: et = C('eif', lambda: eiffel(h, (235, 240, 250))); q = ease((t - t2) / .4); lay.alpha_composite(fade(et, q), (470, y1 - 100 - h - 4)); d.text((470 + et.width / 2, y1 - 60), 'EIFFEL TOWER', font=FB(48), fill=(255, 255, 255, int(255 * q)), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, int(255 * q))); d.text((470 + et.width / 2, y1 - h - 140), '330 M', font=FB(64), fill=(235, 240, 250, int(255 * q)), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, int(255 * q)))
            put(im, shadow(lay, 14, .6), X, 90, min(1, a * 2))
    elif li == 36: pl('THIS CORAL NEEDS SUNSHINE', 'sunshine', 160, z=84, dot=AMBER, f=.5); pl('SUNLIGHT AT 900 M: ZERO', 'surface', 320, z=84, dot=(120, 130, 145), f=.75)
    elif li == 37: b('five|5', '5 MILLION', 'YEARS AGO: AN ISLAND', None, f=.2, col=AMBER, z=190)
    elif li == 38: sl('THEN IT SANK', 'sank', e, W_, f=.45, z=220)
    elif li == 39: pl('A NEW GARDEN', 'garden', 160, z=92, dot=(255, 170, 140), f=.55); pl('NO SUN NEEDED', 'sun', 330, z=84, f=.9)
    elif li == 40: b('four|4', '4,500 M', "THE ROBOT'S LIMIT", None, f=.75, col=AMBER)
    elif li == 41:
        pl('MOUNT EVEREST', 'Everest', 160, z=92, dot=(235, 240, 250), f=.5); b('tip', '~990 M', 'STICKS OUT OF THE SEA', None, f=.75, y=330, z=170)
    elif li == 42: b(start[42] + .5, '7,856 M', 'THE DEEPEST FLOOR', None, col=AMBER); sl('NO PHOTO FOUND', "couldn't", e, W_, f=.75, z=190)
    elif li == 43: b('seen', '< 0.001 %', 'OF THE DEEP FLOOR HAS BEEN SEEN', None, f=.4, col=AMBER, z=190, till=T('Rhode', 0, .7) - .1); pl('RHODE ISLAND', 'Rhode', 160, z=92, dot=(90, 230, 150), f=.7); sl('EVERYTHING ELSE: A GUESS', 'else', e, W_, f=.88, z=130)
    elif li == 44: sl('THE LAST 3 KM', 'three|3', T('Tell', 0, .85) - .1, AMBER, f=.65, z=160); sl('YOUR GUESS?', 'Tell', e, W_, f=.85, z=220)
    if t < END - TAIL and li > 0:
        k = cur(t); lab = SRCLAB.get(k) or ('NOAA ROBOT · FILMED ELSEWHERE' if k == 'cgar' else 'NOAA · FILMED ELSEWHERE' if k in ('dumbo', 'casper', 'wall') else ('NOAA · SAME KIND OF LIFE, FILMED ELSEWHERE' if k in SAME else 'NOAA OCEAN EXPLORATION') if not k.startswith('b_') else '3D RECONSTRUCTION' if 'ato' in k else 'REAL DEPTH DATA · HEIGHT ×4'); o = tag(lab); put(im, o, VW - 90 - o.width, 1330, .9)
def endcard(a, t):
    im = Image.new('RGBA', (VW, VH), (0, 0, 0, int(105 * a))); d = ImageDraw.Draw(im); A = int(255 * a); d.text((VW / 2, 190), "WHAT IS LIVING IN THE LAST 3 KM?", font=FB(120), fill=AMBER + (A,), anchor='mm', stroke_width=10, stroke_fill=(0, 0, 0, A)); x0, y0, w, h = 1310, 380, 1060, 596; d.rounded_rectangle([x0 - 8, y0 - 8, x0 + w + 8, y0 + h + 8], 26, outline=ICE + (A,), width=8); d.text((x0 + w / 2, y0 + h + 70), 'NEVER STOP CRUSHING WATER', font=FB(52), fill=W_ + (A,), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, A)); d.text((x0 + w / 2, y0 + h / 2), 'WATCH NEXT', font=FB(84), fill=W_ + (int(A * .8),), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, A))
    p = 1 + .025 * math.sin(t * 5); cx, cy = 690, 640; d.rounded_rectangle([cx - 440 * p, cy - 100 * p, cx + 440 * p, cy + 100 * p], 100, fill=RED + (A,)); d.text((cx, cy), 'SUBSCRIBE', font=FB(118), fill=W_ + (A,), anchor='mm'); d.text((cx, cy + 190), 'THE WORLD AMAZES', font=FB(70), fill=W_ + (A,), anchor='mm', stroke_width=6, stroke_fill=(0, 0, 0, A)); return im
def remap(fr, t):                                            # light tricks on the real footage: take colours away
    if start[5] - GAP / 2 <= t < start[7] - GAP / 2:
        q = specT(); kr, ko, ky, kg = (ss((t - x) / 1.0) for x in q[:4]); f = fr.astype(np.float32); r, g, b = f[..., 0], f[..., 1], f[..., 2]; red = np.clip(r - np.maximum(g, b), 0, None); r2 = r * (1 - .72 * kr) - red * kr * .28; g2 = g * (1 - .16 * ko - .22 * ky - .34 * kg); b2 = b * (1 + .10 * kg); return np.clip(np.stack([r2 * (1 - .45 * ko), g2, b2], -1), 0, 255).astype(np.uint8)
    if start[8] - GAP / 2 <= t < start[9] - GAP / 2:
        t0 = wt(8, 'Same', 0, .5) + .75; k = ss((t - t0) / .9); k2 = ss((t - wt(8, 'gone', 0, .92) + .55) / .7)
        if k > 0: f = fr.astype(np.float32); m = np.clip((f[..., 0] - f[..., 2] * .75) / 70, 0, 1); m = cv2.GaussianBlur(m, (0, 0), 3); r = f[..., 0] * (1 - k); g = f[..., 1] * (1 - k * m * .85); b = f[..., 2] * (1 - k * m * .85); lim = 1 - .80 * k2; return np.clip(np.stack([r * lim, g * lim, b * lim], -1), 0, 255).astype(np.uint8)
    if start[3] - GAP / 2 <= t < start[4] - GAP / 2: return cv2.GaussianBlur(fr, (0, 0), 9)
    return fr
FI = {k: SEC.index(k) for k in dict.fromkeys(SEC)}; FLASH = [start[FI[k]] - GAP / 2 for k in FI if k not in ('hook', 'end', 'sun')]
def compose(fr, t):
    im = Image.fromarray(remap(fr, t)).convert('RGBA')
    for f in FLASH:
        if f <= t < f + .2: im.alpha_composite(Image.new('RGBA', (VW, VH), (190, 225, 255, int(120 * (1 - (t - f) / .2)))))
    hud(im, t); annotate(im, t)
    if t >= END - TAIL + .1: im.alpha_composite(endcard(ease((t - (END - TAIL + .1)) / .5), t))
    return np.asarray(im.convert('RGB'))
def vo_full():
    sr = 48000; vo = np.zeros(int(END * sr) + sr, np.float32)
    for i in range(N):                                        # lines come from separate takes: bring each one to the same speaking level
        a_, _ = sf.read(f'{VO}/{i:02d}.wav', dtype='float32'); act = a_[np.abs(a_) > .02]; g = 10 ** (max(-3.5, min(4.2, -17.8 - 20 * math.log10(math.sqrt(float((act ** 2).mean()))))) / 20); g = min(g, .97 / float(np.abs(a_).max())); k = int(start[i] * sr); vo[k:k + len(a_)] += a_ * g
    sf.write(f'{B}/vo_full.wav', vo[:int(END * sr)], sr)
if __name__ == '__main__':
    PREV = os.environ.get('PREVIEW'); from concurrent.futures import ThreadPoolExecutor
    if os.environ.get('PIECES') != '0' and not PREV:
        with ThreadPoolExecutor(int(os.environ.get('J', '3'))) as ex: files = list(ex.map(render_piece, pieces))
        open(f'{B}/l.txt', 'w').write(''.join(f"file '{f}'\n" for f in files)); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/l.txt', '-c', 'copy', f'{B}/base.mp4'], check=True)
    if os.environ.get('PIECES') == 'only': sys.exit()
    if PREV:
        def direct(tt):                                       # SRCPREV=1: frame straight from the source (no base.mp4 needed); missing 3D scene -> its test still
            p = pieces[max(k for k in range(len(PT)) if tt >= PT[k] - 1e-6)]; f = path(p['src']); q = p['off'] + tt - p['ta']; tr = TRIM.get(p['src']); im = None
            if os.path.exists(f):
                r = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '1', '-ss', f'{q:.3f}', '-i', f, '-frames:v', '1', '-f', 'image2pipe', '-c:v', 'png', '-'], capture_output=True).stdout
                if r: import io; im = Image.open(io.BytesIO(r)).convert('RGB')
            if im is None: g = f"/dev/shm/rift/t_{p['src'][2:]}.jpg"; im = Image.open(g).crop((0, 0, 960, 540)) if os.path.exists(g) else Image.new('RGB', (1920, 1080), (60, 20, 20)); print('NO FRAME', p['src'], round(q, 2), os.path.exists(g))
            if tr and os.path.exists(f): k, x, y = map(float, tr.split(':')); w, h = im.size; im = im.crop((int(w * x), int(h * y), int(w * (x + k)), int(h * (y + k))))
            k = max(VW / im.width, VH / im.height); im = im.resize((round(im.width * k), round(im.height * k))); x, y = (im.width - VW) // 2, (im.height - VH) // 2; return im.crop((x, y, x + VW, y + VH)).tobytes()
        def one(tt):
            fr = direct(tt) if os.environ.get('SRCPREV') else subprocess.run(['ffmpeg', '-v', 'error', '-threads', '1', '-ss', f'{tt:.3f}', '-i', f'{B}/base.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            if len(fr) == VW * VH * 3: Image.fromarray(compose(np.frombuffer(fr, np.uint8).reshape(VH, VW, 3), tt)).resize((640, 360), Image.LANCZOS).save(f'{B}/prev_{tt:06.2f}.jpg', quality=85)
        with ThreadPoolExecutor(4) as ex: list(ex.map(one, [float(x) for x in PREV.split(',')]))
        sys.exit()
    vo_full(); NF = round(END * FPS); J = 4; pids = []; seg = [(NF * j // J, NF * (j + 1) // J) for j in range(J)]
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
