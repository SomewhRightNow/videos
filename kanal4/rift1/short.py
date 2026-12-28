# The World Amazes — vertical Short (1440x2560, 30 fps) from rift1: the sunken coral island. Own 3D scenes (sscenes.py) + real reef clips (Mixkit) + NOAA deep-sea garden clips.
# python3 short.py PREVIEW=time|grid|t,t  ->  /dev/shm/rift/S/{base.mp4,ov.mp4,vo.wav,bed.wav,cuts.json}; PREVIEW=time also writes voS/times.json (event times for sscenes.py) and jobs.txt (render list)
import os, sys, json, re, math, difflib, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from functools import lru_cache
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P); PV = os.environ.get('PREVIEW'); B = '/dev/shm/rift/S'; SRCD = '/dev/shm/rift/src'; OC = '/dev/shm/rift/ocean'; os.makedirs(B, exist_ok=True)
VW, VH, FPS, GAP, SR, TAIL = 1440, 2560, 30, .13, 48000, 1.7
FD = '/home/user/Filmler/fonts'; ICE = (120, 220, 255); AMBER = (255, 178, 32); W3 = (255, 255, 255); HOT = (255, 90, 80); SUNC = (255, 214, 70)
FB = lru_cache(None)(lambda z: ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', int(z))); FM = lru_cache(None)(lambda z: ImageFont.truetype(f'{FD}/GeistMono-Bold.ttf', int(z)))
ease = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
ss = lambda x: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, x)))
TXT = ['This island is 900 metres under the sea.', 'A robot found it in the dark, in the middle of the Atlantic. And it has no business being there.', "Because it's made of coral. 300 metres thick. That's nearly an Eiffel Tower of it.",
       "And coral like that needs the sun. It only grows up near the surface. Down here, there's nowhere near enough light.", 'So go back 5 million years. This was a real island. With waves, and a lagoon.', 'Then, the mountain underneath it started to sink. And the coral kept growing up, chasing the light.',
       'Until it lost. And the whole island went down into the dark.', "But it isn't dead. On top of its bones, there's a new garden growing. The kind that doesn't need the sun.", "And right next to it, there's a crack that drops almost seven kilometres deeper. The robot couldn't reach the bottom.", "So what's down there? That's the full video."]
N = len(TXT); WJ = json.load(open('voS/words.json'))
# shots per line: (name, cut-in word or None = line start). 'cut' runs on over the next line until its second shot
SH = [[('swallow', None)], [('robot', None), ('dive', 'middle'), ('dark', 'And')], [('wall', None)], [('reefA', None), ('reefB', 'only'), ('gloom', 'Down')], [('rewind', None), ('beach', 'waves')], [('cut', None)], [('=', None), ('lost', 'And')], [('alive', None), ('gardA', 'On'), ('gardB', 'kind')], [('opens', None), ('plunge', 'drops'), ('hang', 'robot')], [('sink', None)]]
STACK = {'reefA': (('m44870', .5, .55), ('m44872', 2., .35)), 'reefB': (('m26316', 0., .60), ('m26315', .3, .70)), 'gardA': (('bub4', 2.35, .62), ('wei1', .3, .55)), 'gardB': (('bub2', .3, .10), ('wei2', .2, .15))}   # (clip, from second, crop centre 0..1) top / bottom
HOOK = ('THIS ISLAND IS', '900 M', 'UNDERWATER'); MUS = ('Deep_Haze', float(os.environ.get('MS', '12')))
# ---------- voice + word times
nrm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower()).replace('meters', 'metres').replace('kilometers', 'kilometres'); AUD, TM = [], []
for i in range(N):
    a, sr = sf.read(f'voS/{i:02d}.wav', dtype='float32'); a = a.mean(1) if a.ndim > 1 else a; assert sr == SR; a = a * 10 ** ((-18.6 - 20 * math.log10(math.sqrt(float((a ** 2).mean())))) / 20); last = np.nonzero(np.abs(a) > .008)[0][-1]; a = a[:min(len(a), last + int(.1 * SR))]; AUD.append(a)
    ww = WJ[str(i)]; ds = TXT[i].split(); tm = [None] * len(ds)
    for m in difflib.SequenceMatcher(None, [nrm(x) for x in ds], [nrm(x[0]) for x in ww], autojunk=False).get_matching_blocks():
        for q in range(m.size): tm[m.a + q] = (ww[m.b + q][1], ww[m.b + q][2])
    q = 0
    while q < len(tm):
        if tm[q] is None:
            j = q
            while j < len(tm) and tm[j] is None: j += 1
            t0 = tm[q - 1][1] if q else 0.; t1 = tm[j][0] if j < len(tm) else len(a) / SR; print('interp', i, ds[q:j])
            for z in range(q, j): tm[z] = (t0 + (t1 - t0) * (z - q) / (j - q), t0 + (t1 - t0) * (z - q + 1) / (j - q))
            q = j
        else: q += 1
    TM.append(tm)
start = []; t = .10
for i, a in enumerate(AUD): start.append(t); t += len(a) / SR + GAP + (.15 if i in (3, 8) else 0)
END = t - GAP + TAIL; NF = round(END * FPS)
def T(i, key, n=0):
    h = [q for q, x in enumerate(TXT[i].split()) if re.sub(r"[^A-Za-z0-9']", '', x).startswith(key)] or [q for q, x in enumerate(TXT[i].split()) if re.sub(r"[^a-z0-9']", '', x.lower()).startswith(key.lower())]; return start[i] + TM[i][h[n]][0]
bnd = [0.] + [start[i] - GAP / 2 for i in range(1, N)] + [END]; pieces = []
for i in range(N):
    for q, (c, k) in enumerate(SH[i]):
        if c == '=': continue
        ta = bnd[i] if q == 0 else T(i, k) - .06
        if pieces: pieces[-1]['tb'] = ta
        pieces.append(dict(c=c, ta=ta, tb=END, i=i))
PC = {p['c']: p for p in pieces}
for p in pieces: p['f0'], p['f1'] = round(p['ta'] * FPS), round(p['tb'] * FPS)
REL = dict(wall_ruler=(T(2, '300') - .1, 'wall'), wall_tower=(T(2, 'Eiffel') - .25, 'wall'), cut_sink=(T(5, 'started') - .2, 'cut'), cut_lost=(T(6, 'lost') - .15, 'cut')); TIMES = {k: round(v - PC[c]['ta'], 3) for k, (v, c) in REL.items()}
TIMES['cut_end'] = round(PC['cut']['tb'] - PC['cut']['ta'], 3); TIMES['rew_up'] = round(T(4, 'years') - PC['rewind']['ta'], 3)
@lru_cache(None)
def posj(c):
    f = f'{SRCD}/s_{c}.json'; return json.load(open(f)) if os.path.exists(f) else None
def pos(c, k, t):
    j = posj(c); p = j[min(len(j) - 1, max(0, round(t * FPS) - PC[c]['f0']))].get(k) if j else None; return p
caps = []
for i in range(N):
    ch = []
    for x, tt in zip(TXT[i].split(), TM[i]):
        ch.append((x, start[i] + tt[0], start[i] + tt[1]))
        if len(ch) == 3 or len(' '.join(c[0] for c in ch)) > 14 or x[-1] in '.?!,': caps.append(ch); ch = []
    if ch: caps.append(ch)
# ---------- footage
def render_piece(p):
    c = p['c']; nf = p['f1'] - p['f0']; out = f'{B}/p_{c}_{nf}.mp4'; src = f'{SRCD}/s_{c}.mp4'
    if os.path.exists(out) and (c in STACK or os.path.getmtime(out) > os.path.getmtime(src)): return out
    enc = ['-frames:v', str(nf), '-r', '30', '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-threads', '2', '-pix_fmt', 'yuv420p', out + '.t.mp4']
    if c in STACK:
        (a, sa, xa), (b, sb, xb) = STACK[c]; g = {'reef': 'eq=saturation=1.12:contrast=1.04', 'gard': 'eq=saturation=1.10:contrast=1.05:brightness=0.02'}[c[:4]]
        f = lambda n, x: f'[{n}:v]fps=30,crop=720:640:(iw-720)*{x}:{40},scale=1440:1280:flags=lanczos,unsharp=5:5:0.5,{g},setsar=1,tpad=stop_mode=clone:stop_duration=0.3[v{n}]'
        cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', str(sa), '-i', f'{OC}/{a}.mp4', '-ss', str(sb), '-i', f'{OC}/{b}.mp4', '-filter_complex', f(0, xa) + ';' + f(1, xb) + ';[v0][v1]vstack,drawbox=x=0:y=1276:w=1440:h=8:color=0x05080f:t=fill,format=yuv420p[o]', '-map', '[o]'] + enc
    else: cmd = ['ffmpeg', '-y', '-v', 'error', '-i', src, '-vf', 'setsar=1,tpad=stop_mode=clone:stop_duration=0.2'] + enc
    r = subprocess.run(cmd, capture_output=True, text=True); assert r.returncode == 0, (c, r.stderr[:300]); os.replace(out + '.t.mp4', out); return out
# ---------- graphics
CACHE = {}
def C(k, fn):
    if k not in CACHE: CACHE[k] = fn()
    return CACHE[k]
def fade(im, a):
    if a >= .999: return im
    o = im.copy(); o.putalpha(im.getchannel('A').point(lambda v: int(v * a))); return o
def shadow(im, r=22, a=.75): s = Image.new('RGBA', im.size, (0, 0, 0, 0)); s.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a))); s.alpha_composite(im); return s
def cput(im, o, y, a=1., pop=0., x=None):
    if a > 0: im.alpha_composite(fade(o, a), (max(0, min(VW - o.width, int((VW / 2 if x is None else x) - o.width / 2))), int(y + pop * (1 - a) * 50)))
def pill(text, font, fg=W3, bg=(6, 12, 22, 215), pad=(34, 18), dot=None):
    d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); bb = d0.textbbox((0, 0), text, font=font); w = bb[2] - bb[0] + pad[0] * 2 + (46 if dot else 0); h = font.size + pad[1] * 2; im = Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, h - 1], 16, fill=bg); x = pad[0]
    if dot: d.ellipse([x, h / 2 - 14, x + 28, h / 2 + 14], fill=dot); x += 46
    d.text((x - bb[0], pad[1] - bb[1] + (font.size - (bb[3] - bb[1])) / 2), text, font=font, fill=fg + (255,)); return im
def fit(txt, z, w=VW - 130):
    d = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    while d.textlength(txt, font=FB(z)) > w: z -= 4
    return z
def three(a, b, c, cb=AMBER, zb=330, za=112):   # white / huge colour / white
    im = Image.new('RGBA', (VW, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(im); z = fit(b, zb)
    for tx, y, f, col, sw in ((a, 120, FB(fit(a, za)), W3, 9), (b, 150 + z * .8, FB(z), cb, 13), (c, 150 + z * .8 + 140, FB(fit(c or ' ', za)), W3, 9)):
        if tx: d.text((VW / 2, y), tx, font=f, fill=col + (255,), anchor='ms', stroke_width=sw, stroke_fill=(0, 0, 0, 255))
    return shadow(im)
def two(b, c, cb=ICE, zb=210): return three('', b, c, cb, zb, 84)
def tag(txt, col, z=74, line=None): return pill(txt, FB(z), fg=col, bg=(4, 9, 18, 205), pad=(30, 14))
def counter(im, head, s, a=1., col=ICE, y=240, pop=1):
    def mk():
        o = Image.new('RGBA', (VW, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(o); f = FB(fit(s, 176)); w = max(d.textlength(s, font=f), d.textlength(head, font=FM(44)), 480) + 110; d.rounded_rectangle([VW / 2 - w / 2, 0, VW / 2 + w / 2, 284], 34, fill=(4, 9, 18, 205)); d.text((VW / 2, 54), head, font=FM(44), fill=col + (255,), anchor='mm'); d.text((VW / 2, 236), s, font=f, fill=W3 + (255,), anchor='ms'); return o
    cput(im, mk(), y, a, pop)
def sunbar(im, v, a):
    o = Image.new('RGBA', (VW, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.rounded_rectangle([190, 0, VW - 190, 250], 34, fill=(4, 9, 18, 205)); word = 'FULL SUN' if v > .8 else ('ALMOST ZERO' if v < .06 else ''); d.text((240, 72), 'LIGHT', font=FM(50), fill=SUNC + (255,), anchor='lm')
    if word: d.text((VW - 240, 72), word, font=FB(72), fill=(W3 if v > .8 else HOT) + (255,), anchor='rm')
    x0, x1 = 240, VW - 240; d.rounded_rectangle([x0, 140, x1, 204], 32, fill=(40, 48, 66, 255)); xe = x0 + 40 + (x1 - x0 - 40) * v; d.rounded_rectangle([x0, 140, xe, 204], 32, fill=tuple(int(p * (.45 + .55 * v)) for p in SUNC) + (255,)); cput(im, o, 240, a, 1)
SRC = {'dive': 'NASA IMAGERY · 3D', 'reefA': 'REAL REEFS · TODAY', 'reefB': 'REAL REEFS · TODAY', 'gardA': 'NOAA ROBOT · FILMED ELSEWHERE', 'gardB': 'NOAA ROBOT · FILMED ELSEWHERE', 'cut': 'OUR DRAWING · NOT TO SCALE', 'opens': 'REAL DEPTH DATA · HEIGHT EXAGGERATED', 'plunge': 'REAL DEPTH DATA · HEIGHT EXAGGERATED', 'hang': 'REAL DEPTH DATA · HEIGHT EXAGGERATED', 'sink': 'REAL DEPTH DATA · HEIGHT EXAGGERATED'}
for _c in ('swallow', 'robot', 'dark', 'wall', 'gloom', 'rewind', 'beach', 'lost', 'alive'): SRC[_c] = 'OUR 3D RECONSTRUCTION'
def at(im, c, key, t, o, dx=0, dy=0, a=1.):
    p = pos(c, key, t)
    if p and -.05 < p[0] < 1.05 and -.05 < p[1] < 1.05: cput(im, o, p[1] * VH + dy, a, 0, p[0] * VW + dx)
def cur(t): return max((p for p in pieces if t >= p['ta'] - 1e-6), key=lambda p: p['ta'])
def annotate(im, t):
    c = cur(t)['c']; on = lambda t0, d=.25: ease((t - t0 + .06) / d); out = lambda t1, d=.2: min(1, max(0, (t1 - t) / d))
    if t >= END - TAIL - .05: cput(im, C('end', lambda: three("WHAT'S DOWN THERE?", 'FULL VIDEO', 'ON THE CHANNEL')), 300, on(END - TAIL), 1)
    elif c == 'swallow':
        cput(im, C('hook', lambda: three(*HOOK)), 210, out(PC['swallow']['tb']))
    elif c == 'dive':
        at(im, 'dive', 'pin', t, C('pin', lambda: tag('MIDDLE OF THE ATLANTIC', AMBER, 72)), 0, 120, on(PC['dive']['ta'] + .15))
    elif c == 'dark':
        cput(im, C('nb', lambda: two("SHOULDN'T BE HERE", '', AMBER, fit("SHOULDN'T BE HERE", 200))), 200, on(T(1, 'business')) if t >= T(1, 'business') - .06 else 0, 1)
    elif c == 'wall':
        t3, te = T(2, '300') - .1, T(2, 'Eiffel') - .25
        cput(im, C('coral', lambda: two('SOLID CORAL', '', (255, 150, 120), 210)), 200, on(T(2, 'coral')) if t >= T(2, 'coral') - .06 else 0, 1)
        if t >= t3: at(im, 'wall', 'ruler', t, C('300', lambda: tag('300 M', ICE, 112)), -260, -90, on(t3 + .3))
        if t >= te: at(im, 'wall', 'foot', t, C('eif', lambda: tag('EIFFEL TOWER · 330 M', AMBER, 60)), 40, 40, on(te + .35))
    elif c in ('reefA', 'reefB'): sunbar(im, 1., on(T(3, 'sun')) if t >= T(3, 'sun') - .06 else 0)
    elif c == 'gloom':
        k = ss((t - PC['gloom']['ta'] - .05) / 1.0); sunbar(im, 1 - .975 * k, 1)
    elif c in ('rewind', 'beach') and t < T(4, 'With') + 9:
        k = ss((t - T(4, '5') + .15) / (T(4, 'years') + .25 - T(4, '5'))); n = 5e6 * k; s = f'{int(round(n / 1e4) * 1e4):,}' if k < 1 else '5,000,000'; counter(im, 'YEARS AGO', s, on(PC['rewind']['ta'] + .2) * (out(T(4, 'waves') + .1) if t > T(4, 'waves') - .2 else 1), SUNC)
    elif c == 'cut':
        for key, w, tx, col, dy in (('base', T(5, 'mountain'), 'MOUNTAIN SINKS ↓', W3, 60), ('top', T(5, 'coral'), 'CORAL GROWS ↑', (255, 150, 120), 60)):
            if w - .06 <= t < T(6, 'Until') - .1: at(im, 'cut', key, t, C(tx, lambda: tag(tx, col, 78)), 0, dy, on(w))
        if t >= T(6, 'lost') - .1: cput(im, C('lost', lambda: two('IT LOST', '', HOT, 260)), 200, on(T(6, 'lost')), 1)
    elif c == 'lost':
        k = ss((t - PC['lost']['ta']) / (PC['lost']['tb'] - PC['lost']['ta'] - .5)); counter(im, 'DEPTH', f'{int(round(900 * k / 10) * 10)} M', 1.)
    elif c == 'alive': cput(im, C('nd', lambda: two('NOT DEAD', '', (110, 240, 170), 230)), 200, on(T(7, "isn't")) if t >= T(7, "isn't") - .06 else 0, 1)
    elif c == 'gardA': cput(im, C('ng', lambda: two('A NEW GARDEN', '', (255, 140, 120), 200)), 200, on(T(7, 'new')) if t >= T(7, 'new') - .06 else 0, 1)
    elif c == 'gardB': cput(im, C('ns', lambda: two('NO SUN NEEDED', '', SUNC, 190)), 200, on(T(7, 'need')) if t >= T(7, 'need') - .06 else 0, 1)
    elif c in ('plunge', 'hang') or (c == 'opens' and t >= PC['opens']['ta']):
        if c == 'opens': counter(im, 'THE ISLAND', '900 M', on(PC['opens']['ta'] + .1))
        else:
            k = ss((t - PC['plunge']['ta']) / (T(8, 'deeper') + .25 - PC['plunge']['ta'])); v = 900 + 6956 * k; counter(im, 'THE CRACK NEXT TO IT', f'{int(round(v / 10) * 10):,} M' if k < 1 else '7,856 M', 1., AMBER)
            if c == 'hang': at(im, 'hang', 'bot', t, C('rl', lambda: tag('ROBOT LIMIT · 4,500 M', HOT, 70)), 0, 90, on(T(8, "couldn't")) if t >= T(8, "couldn't") - .06 else 0)
    elif c == 'sink': cput(im, C('q', lambda: two('???', '', W3, 330)), 230, on(T(9, "what's")) if t >= T(9, "what's") - .06 else 0, 1)
    lab = SRC.get(c)
    if lab and t < END - TAIL: cput(im, C(('src', lab), lambda: pill(lab, FM(36), fg=(205, 215, 228), bg=(6, 12, 22, 165), pad=(22, 12))), 2060, .9)
def cap_img(ch, t):
    txt = [c[0].upper() for c in ch]; d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); z = 122
    while True:
        f = FB(z); ws = [d0.textlength(x, font=f) for x in txt]; sp = d0.textlength(' ', font=f); tw = sum(ws) + sp * (len(ws) - 1)
        if tw <= VW - 190: break
        z -= 4
    im = Image.new('RGBA', (VW, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = (VW - tw) / 2; cur_ = max([q for q, c in enumerate(ch) if t >= c[1] - .05] or [-1])
    for q, (s_, wd) in enumerate(zip(txt, ws)): d.text((x, 150), s_, font=f, fill=(AMBER if q == cur_ else W3) + (255,), anchor='ls', stroke_width=11, stroke_fill=(0, 0, 0, 255)); x += wd + sp
    return im
def compose(fr, t):
    im = Image.fromarray(fr).convert('RGBA'); annotate(im, t)
    for q, ch in enumerate(caps):
        if ch[0][1] - .06 <= t < ch[-1][2] + .12 and not (q + 1 < len(caps) and t >= caps[q + 1][0][1] - .06): im.alpha_composite(cap_img(ch, t), (0, 1800)); break
    return np.asarray(im.convert('RGB'))
def grab(tt):
    fr = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{tt:.3f}', '-i', f'{B}/base.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return Image.fromarray(compose(np.frombuffer(fr, np.uint8).reshape(VH, VW, 3), tt)) if len(fr) == VW * VH * 3 else None
def bed():
    KIT = '/home/user/Filmler/_sfx/sfx-kit/sounds'; n = int(END * SR); out = np.zeros(n + 2 * SR, np.float32)
    def add(name, t, g):
        a, r = sf.read(f'{KIT}/{name}.wav', dtype='float32', always_2d=True); a = a.mean(1)
        if r != SR: a = np.interp(np.arange(0, len(a), r / SR), np.arange(len(a)), a).astype(np.float32)
        k = int(max(0, t) * SR); m = min(len(a), len(out) - k); out[k:k + m] += a[:m] * g
    def noise(t0, t1, lo, hi, g, seed=1):      # filtered noise: surf / deep water
        m = int((t1 - t0) * SR); x = np.random.default_rng(seed).standard_normal(m); F = np.fft.rfft(x); fr = np.fft.rfftfreq(m, 1 / SR); F *= 1 / (1 + (lo / np.maximum(fr, 1)) ** 4) / (1 + (fr / hi) ** 4); x = np.fft.irfft(F, m); x /= np.abs(x).max() + 1e-9
        e = np.minimum(1, np.arange(m) / (.12 * SR)) * np.minimum(1, (m - np.arange(m)) / (.4 * SR)); k = int(t0 * SR); m = min(m, len(out) - k); out[k:k + m] += (x * e * g).astype(np.float32)[:m]
    H = 'cinematic-hits/cinematic-'; D = 'data/data-'; add(H + 'slam-massive', 0, .45)
    for p in pieces[1:]: add('whooshes/whoosh-fast-soft', p['ta'] - .1, .18)
    noise(0, 1.5, 300, 3500, .22, 1); noise(PC['rewind']['tb'] - 1.2, PC['beach']['tb'], 300, 4000, .26, 2)
    for c in ('robot', 'dark', 'gloom', 'lost', 'plunge', 'hang', 'sink'): noise(PC[c]['ta'], PC[c]['tb'], 30, 170, .30, hash(c) % 97)
    for nm, tt, g in ((H + 'drum-big', 1.15, .35), (D + 'number-land', T(2, '300') - .04, .4), (H + 'drum-big', T(2, 'Eiffel') - .1, .35), (D + 'decrease-long', T(3, 'Down'), .3), (D + 'countup-medium', T(4, '5') - .1, .3), (H + 'drum-big', T(5, 'sink') - .04, .35), (H + 'slam-big', T(6, 'lost') - .04, .5), (H + 'metal-big', T(7, "isn't") - .04, .25), (D + 'countup-medium', T(8, 'drops'), .3), (H + 'metal-big', T(8, "couldn't") - .04, .3), (H + 'thunder-big', T(9, "what's") - .04, .4)): add(nm, tt, g)
    add('whooshes/whoosh-slow-medium', END - TAIL - .05, .3)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(MUS[1]), '-i', f'/home/user/Filmler/_music/cand/{MUS[0]}.mp3', '-t', f'{END:.3f}', '-af', f'afade=t=in:d=0.15,afade=t=out:st={END - 1:.2f}:d=1', '-ar', '48000', '-ac', '1', f'{B}/mus.wav'], check=True)
    mus, _ = sf.read(f'{B}/mus.wav', dtype='float32'); mus = np.pad(mus[:n], (0, max(0, n - len(mus)))); b = mus * .12 / np.sqrt(np.mean(mus ** 2) + 1e-12) + out[:n] * .9; b /= max(1., np.abs(b).max() / .95); sf.write(f'{B}/bed.wav', b, SR)
if __name__ == '__main__':
    json.dump([[round(start[i], 3), round(start[i] + len(AUD[i]) / SR + .1, 3), TXT[i]] for i in range(N)], open('voS/timing.json', 'w')); json.dump([round(p['f0'] / FPS, 3) for p in pieces], open(f'{B}/cuts.json', 'w')); json.dump(TIMES, open('voS/times.json', 'w'))
    if PV == 'time':
        print('END', round(END, 2), NF, TIMES); [print(f"{p['ta']:6.2f} {p['tb'] - p['ta']:5.2f} {p['f1'] - p['f0']:4d} L{p['i']} {p['c']}") for p in pieces]; open(f'{B}/jobs.txt', 'w').write(''.join(f"{p['c']} {(p['f1'] - p['f0']) / FPS:.5f}\n" for p in pieces if p['c'] not in STACK)); sys.exit()
    vo = np.zeros(int(END * SR) + SR, np.float32)
    for s, a in zip(start, AUD): k = int(s * SR); vo[k:k + len(a)] += a
    sf.write(f'{B}/vo.wav', vo[:int(END * SR)], SR); bed()
    if PV == 'audio': sys.exit()
    if os.environ.get('PIECES') != '0':
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(2) as ex: files = list(ex.map(render_piece, pieces))
        open(f'{B}/l.txt', 'w').write(''.join(f"file '{f}'\n" for f in files)); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/l.txt', '-c', 'copy', f'{B}/base.mp4'], check=True)
    if PV:
        ts = [p['ta'] + (p['tb'] - p['ta']) * f for p in pieces for f in (.4, .93)] if PV == 'grid' else [float(x) for x in PV.split(',')]; from multiprocessing import get_context
        def _g(x): i = grab(x); return i.resize((int(os.environ.get('GW', 288)), int(os.environ.get('GW', 288)) * 16 // 9)) if i else None
        with get_context('fork').Pool(3) as pl: ims = [y for y in pl.map(_g, ts) if y]
        w_, h_ = ims[0].size; cols = min(9, len(ims)); R = (len(ims) + cols - 1) // cols; S_ = Image.new('RGB', (cols * (w_ + 4), R * (h_ + 4))); [S_.paste(i, ((q % cols) * (w_ + 4), (q // cols) * (h_ + 4))) for q, i in enumerate(ims)]; S_.save(f'{B}/grid.jpg', quality=88); sys.exit()
    J = 2; seg = [(NF * j // J, NF * (j + 1) // J) for j in range(J)]; pids = []
    for j, (a_, b_) in enumerate(seg):
        pid = os.fork()
        if pid == 0:
            dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{max(0, (a_ - .5) / FPS):.4f}', '-i', f'{B}/base.mp4', '-frames:v', str(b_ - a_), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
            enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-preset', 'faster', '-threads', '2', '-vf', 'scale=out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-pix_fmt', 'yuv420p', f'{B}/ov{j}.mp4'], stdin=subprocess.PIPE); n = a_; fs = VW * VH * 3
            while n < b_:
                buf = dec.stdout.read(fs)
                if len(buf) < fs: break
                enc.stdin.write(compose(np.frombuffer(buf, np.uint8).reshape(VH, VW, 3), n / FPS).tobytes()); n += 1
            enc.stdin.close(); enc.wait(); os._exit(0 if n == b_ else 3)
        pids.append(pid)
    ok = all([os.waitpid(p, 0)[1] == 0 for p in pids]); open(f'{B}/ol.txt', 'w').write(''.join(f"file '{B}/ov{j}.mp4'\n" for j in range(J))); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/ol.txt', '-c', 'copy', f'{B}/ov.mp4'], check=True); print('render ok' if ok else 'RENDER SEGMENT FAILED', NF)
