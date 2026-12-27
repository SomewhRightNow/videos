# The World Amazes — 2 vertical Shorts (1440x2560, 30 fps) from water1. Own Blender scenes rendered vertically + public-domain NASA/US clips (shorts/prep_nasa.py).
# python3 shorts.py A|B [PREVIEW=grid|t,t|time] [PIECES=0]  -> /dev/shm/water1/S/<k>/{base.mp4,ov.mp4,vo.wav,bed.wav,cuts.json,srt_lines.json}
import os, sys, json, re, math, difflib, subprocess, io, contextlib, glob, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
P = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, P); os.chdir(P)
PV = os.environ.pop('PREVIEW', None); os.environ['VO'] = 'voF'
with contextlib.redirect_stdout(io.StringIO()): import film as G
K = sys.argv[1]; B = f'/dev/shm/water1/S/{K}'; os.makedirs(B, exist_ok=True); VW, VH, FPS, GAP, SR = 1440, 2560, 30, .14, 48000
FB, FM, ease, ss, C, pill, slam, shadow, fade, h2o, ICE, AMBER, RED = G.FB, G.FM, G.ease, G.ss, G.C, G.pill, G.slam, G.shadow, G.fade, G.h2o, G.ICE, G.AMBER, G.RED; W3 = (255, 255, 255); HOT = (255, 90, 80)
WN, WF = json.load(open('shorts/voN/fit/words.json')), json.load(open('/dev/shm/water1/L/words.json'))
# line: id, wav, words source, caption text, from word (key, or None), up to word (key, or None)
LN = {
 'A': [('n0', 'N0', 'This is ice. And if you touched it, it would burn you.', None, None), ('n1', 'N1', 'You take a glass of water, and you just keep squeezing.', None, None),
       ('l9', 'F9', 'At around 10,000 atmospheres, it gets weird. The water freezes. At room temperature. And nobody cooled it down.', None, None),
       ('n2', 'N2', 'Then scientists hit it with giant lasers. More than one million atmospheres.', None, None),
       ('l16', 'F16', 'And it turned into black ice. More than 2,000 degrees, and somehow, still solid.', None, None),
       ('l17', 'F17', "What's happening is, the oxygen stays put, while the hydrogen flows right through it, like a liquid. So it's solid and liquid, at the same time.", None, None),
       ('n3', 'N3', 'But keep squeezing, and one level later, it stops being water at all.', None, None)],
 'B': [('n4', 'N4', 'This glass of water could go off like a five megaton bomb. You just have to crush it.', None, None),
       ('l21', 'F21', 'Inside a dead star, a white dwarf, even the atoms get crushed. And our whole glass is now about as small as a grain of sand.', 'inside', None),
       ('l22', 'F22', "Harder still, and you're inside a neutron star.", None, 'star'),
       ('l23', 'F23', 'Our glass of water is now smaller than a bacterium. And it still weighs exactly as much as a glass of water.', None, None),
       ('l24', 'F24', 'Squeeze every ocean on Earth that hard, and the whole lot would fit inside one apartment building.', None, None),
       ('l25', 'F25', "And then, there's the last step. You squeeze that glass until it's a trillion times smaller than a proton, and now, nothing in the universe can push back. It becomes a black hole.", None, None),
       ('l26', 'F26', "And if Stephen Hawking was right, a black hole that small can't survive. It would be gone instantly, with the energy of a five megaton bomb.", None, None)]}[K]
# shots per line: (clip, first frame | seconds, last frame | None, cut-in word key or None = line start)
SH = {
 'A': {'n0': [('black', 0, 105, None)], 'n1': [('glass2', 0, 102, None)], 'l9': [('press2', 0, 150, None), ('lock', 60, 141, 'room')], 'n2': [('anvil', 60, 183, None)],
       'l16': [('laser', 0, None, None), ('black2', 0, 141, 'black')], 'l17': [('super', 0, 111, None), ('super2', 0, 111, 'flows')], 'n3': [('jup', 0, None, None), ('split', 40, 121, 'stops')]},
 'B': {'n4': [('glass', 30, 150, None), ('boom', .1, None, 'bomb'), ('press2', 60, 150, 'just')], 'l21': [('wd', 0, None, None), ('shrink', 0, 141, 'whole')], 'l22': [('ns2', 0, None, None)],
       'l23': [('bact', 0, 141, None), ('glass2', 0, 102, 'weighs')], 'l24': [('ocean', 0, None, None), ('block', 0, 120, 'whole')], 'l25': [('merge', 0, None, None), ('prim', 0, None, 'squeeze'), ('app', 0, None, 'nothing')],
       'l26': [('bare', 0, None, None), ('boom', .9, None, 'gone'), ('redwing', 0, None, 'energy')]}}[K]
STEP = {'black': 3, 'glass': 3, 'glass2': 3, 'press2': 3, 'lock': 2, 'anvil': 3, 'black2': 3, 'super': 2, 'super2': 2, 'split': 2, 'shrink': 2, 'bact': 3, 'block': 3}
HOOK = {'A': ('THIS IS ICE', '2,000°C', "DON'T TOUCH IT"), 'B': ('ONE GLASS OF WATER', '5 MEGATONS', 'HOW???')}[K]; MUS = {'A': ('Mechanolith', 5.0), 'B': ('Industrial_Cinematic', 30.0)}[K]; TAIL = 1.6
# ---------- voice + word times
nrm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower().replace('five', '5').replace('one', '1')); AUD, TM = [], []
for id_, w, txt, fr, to in LN:
    i = int(w[1:]); a, sr = sf.read(f'shorts/voN/fit/{i:02d}.wav' if w[0] == 'N' else f'voF/{i:02d}.wav', dtype='float32'); a = a.mean(1) if a.ndim > 1 else a; assert sr == SR
    ww = [list(x) for x in (WN if w[0] == 'N' else WF)[str(i)]]; ky = [nrm(x[0]) for x in ww]
    if to: k = next(q for q, x in enumerate(ky) if x.startswith(to)); e = min(ww[k + 1][1] - .03, ww[k][2] + .2) if k + 1 < len(ww) else len(a) / SR; a = a[:int(e * SR)].copy(); f = int(.05 * SR); a[-f:] *= np.linspace(1, 0, f); ww = ww[:k + 1]
    if fr: k = next(q for q, x in enumerate(ky) if x.startswith(fr)); s = max(ww[k][1] - .05, ww[k - 1][2] - .02); a = a[int(s * SR):].copy(); f = int(.02 * SR); a[:f] *= np.linspace(0, 1, f); ww = [[x[0], x[1] - s, x[2] - s] for x in ww[k:]]
    last = np.nonzero(np.abs(a) > .008)[0][-1]; a = a[:min(len(a), last + int(.1 * SR))]; AUD.append(a)
    ds = txt.split(); A_, B_ = [nrm(x) for x in ds], [nrm(x[0]) for x in ww]; tm = [None] * len(ds)
    for m in difflib.SequenceMatcher(None, A_, B_, autojunk=False).get_matching_blocks():
        for q in range(m.size): tm[m.a + q] = (ww[m.b + q][1], ww[m.b + q][2])
    q = 0
    while q < len(tm):
        if tm[q] is None:
            j = q
            while j < len(tm) and tm[j] is None: j += 1
            t0 = tm[q - 1][1] if q else 0.; t1 = tm[j][0] if j < len(tm) else len(a) / SR
            for z in range(q, j): tm[z] = (t0 + (t1 - t0) * (z - q) / (j - q), t0 + (t1 - t0) * (z - q + 1) / (j - q))
            q = j
        else: q += 1
    TM.append(tm)
start = []; t = .10
for a in AUD: start.append(t); t += len(a) / SR + GAP
END = t - GAP + TAIL; NF = round(END * FPS); N = len(LN); IDS = [l[0] for l in LN]; TXT = [l[2] for l in LN]
def T(id_, key, n=0):
    i = IDS.index(id_); h = [q for q, x in enumerate(TXT[i].split()) if re.sub(r"[^a-z0-9,']", '', x.lower()).strip(',').startswith(key.lower())]; return start[i] + TM[i][h[n]][0]
bnd = [0.] + [start[i] - GAP / 2 for i in range(1, N)] + [END]; pieces = []
for i in range(N):
    sh = SH[IDS[i]]; cut = [bnd[i]] + [T(IDS[i], s[3]) - .06 for s in sh[1:]] + [bnd[i + 1]]
    for q, s in enumerate(sh): pieces.append(dict(s=s, ta=cut[q], tb=cut[q + 1], id=IDS[i], c=s[0]))
caps = []
for i in range(N):
    ch = []
    for x, tt in zip(TXT[i].split(), TM[i]):
        ch.append((x, start[i] + tt[0], start[i] + tt[1]))
        if len(ch) == 3 or len(' '.join(c[0] for c in ch)) > 14 or x[-1] in '.?!,': caps.append(ch); ch = []
    if ch: caps.append(ch)
# ---------- footage
def render_piece(p):
    c, a, b, _ = p['s']; nf = round(p['tb'] * FPS) - round(p['ta'] * FPS); d = nf / FPS; out = f'{B}/p_{c}_{a}_{nf}.mp4'
    if os.path.exists(out): return out
    enc = ['-frames:v', str(nf), '-r', '30', '-c:v', 'libx264', '-crf', '13', '-preset', 'veryfast', '-threads', '2', '-pix_fmt', 'yuv420p', out + '.t.mp4']
    if c in STEP:
        st = STEP[c]; fs = [f'/dev/shm/water1/blv/{c}/f_{k:04d}.jpg' for k in range(a, b, st)]; fs = [f for f in fs if os.path.exists(f)]; av = (len(fs) - 1) * st / 30; sl = max(1., (d + .05) / av)
        if len(fs) < 4: raise RuntimeError(f'{c}: no frames')
        if sl > 1.5: print('SLOW', c, round(sl, 2))
        use = min(len(fs), math.ceil(d * 30 / st / sl) + 3); lst = out + '.txt'; open(lst, 'w').write(''.join(f"file '{f}'\nduration {st * sl / 30:.5f}\n" for f in fs[:use]))
        cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', f"setpts=N*{st * sl / 30:.5f}/TB,fps={30 / (st * sl):.5f},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale=1440:2560:flags=lanczos,unsharp=5:5:0.4,setsar=1,tpad=stop_mode=clone:stop_duration=1,format=yuv420p"] + enc
    elif c == 'laser': cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', '1.25', '-i', '/dev/shm/water1/keep/b_anvil2.mp4', '-vf', f"fps=30,crop=810:1440,scale='1440*(1+.10*min(t/{d:.3f},1))':-2:eval=frame:flags=lanczos,crop=1440:2560,setsar=1,format=yuv420p"] + enc
    else: cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', str(a), '-i', f'/dev/shm/water1/V/{c}.mp4', '-vf', 'tpad=stop_mode=clone:stop_duration=.4,setsar=1'] + enc
    r = subprocess.run(cmd, capture_output=True, text=True); assert r.returncode == 0, (c, r.stderr[-300:]); os.replace(out + '.t.mp4', out); return out
# ---------- graphics
def cput(im, o, y, a=1., pop=0.):
    if a > 0: im.alpha_composite(fade(o, a), (max(0, int((VW - o.width) / 2)), int(y + pop * (1 - a) * 50)))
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
def meter(im, t):       # the pressure on our water: never goes down
    KP = [(T('n1', 'keep') - .1, 1, 3000, 2.0), (T('l9', '10,000') - .15, 3000, 10000, .8), (T('n2', 'one') - .5, 10000, 1e6, 1.2), (T('n3', 'one') - .2, 1e6, 5e7, 1.2)]
    if t < KP[0][0]: v = 1
    else: q = max(k for k in range(4) if t >= KP[k][0]); t0, p0, p1, dt = KP[q]; v = math.exp(math.log(p0) + (math.log(p1) - math.log(p0)) * ss((t - t0) / dt))
    n = G.fmt(v); s = n + ('+' if v > 9.9e5 else '') + ' ATM'
    def mk():
        o = Image.new('RGBA', (VW, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(o); f = FB(fit(s, 168)); w = max(d.textlength(s, font=f), 520) + 110; d.rounded_rectangle([VW / 2 - w / 2, 0, VW / 2 + w / 2, 280], 34, fill=(4, 9, 18, 200)); d.text((VW / 2, 52), 'PRESSURE ON THE WATER', font=FM(44), fill=ICE + (255,), anchor='mm'); d.text((VW / 2, 232), s, font=f, fill=W3 + (255,), anchor='ms'); return o
    cput(im, C(('m', s), mk) if v in (1, 1e4, 1e6, 5e7) else mk(), 240, ease((t - bnd[1]) / .3))
def size(im, t, t0, txt, col=AMBER):
    def mk():
        o = Image.new('RGBA', (VW, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(o); f = FB(fit(txt, 170, VW - 240)); w = max(d.textlength(txt, font=f), 640) + 110; d.rounded_rectangle([VW / 2 - w / 2, 0, VW / 2 + w / 2, 310], 34, fill=(4, 9, 18, 205)); d.text((VW / 2, 60), 'OUR GLASS OF WATER IS NOW', font=FM(46), fill=col + (255,), anchor='mm'); d.text((VW / 2, 250), txt, font=f, fill=W3 + (255,), anchor='ms'); return o
    cput(im, C(('sz', txt), mk), 480, ease((t - t0) / .3), 1)
SRC = {'jup': 'NASA · HUBBLE DATA', 'wd': 'NASA ANIMATION', 'ns2': 'NASA ANIMATION', 'merge': 'NASA SIMULATION', 'prim': 'NASA ANIMATION', 'app': 'NASA SIMULATION', 'bare': 'NASA SIMULATION', 'boom': 'NASA ANIMATION', 'ocean': 'NASA VISUALIZATION', 'redwing': 'U.S. BOMB TEST FILM · 1956'}
def annotate(im, t):
    li = max([i for i in range(N) if t >= bnd[i]] or [0]); k = IDS[li]; out = lambda t1, d=.2: min(1, max(0, (t1 - t) / d)); on = lambda key, n=0, kk=None: ease((t - T(kk or k, key, n) + .08) / .25)
    if li == 0:
        e = bnd[1] if K == 'A' else T('n4', 'just') - .1
        if t < e: cput(im, C('hook', lambda: three(*HOOK, cb=AMBER if K == 'A' else HOT)), 230, out(e))
        elif K == 'B': cput(im, C('crush', lambda: three('YOU JUST HAVE TO', 'CRUSH IT', '', ICE)), 300, ease((t - e) / .2), 1)
        return
    if t >= END - TAIL + .1:
        cput(im, C('end', lambda: three('WHAT IT BECOMES?' if K == 'A' else 'ALL 10 LEVELS', 'FULL VIDEO', 'ON THE CHANNEL')), 480 if K == 'A' else 300, ease((t - END + TAIL - .1) / .25), 1)
        if K == 'A': meter(im, t)
        return
    if K == 'A':
        meter(im, t); Y = 590
        if k == 'l9': cput(im, C('w', lambda: two('WARM ICE', 'ROOM TEMPERATURE')), Y - 60, on('freezes') if t >= T('l9', 'freezes') - .08 else 0, 1)
        elif k == 'n2' and t >= T('n2', 'giant') - .08: cput(im, C('l', lambda: pill('GIANT LASERS', FB(92), dot=(60, 235, 110))), Y, on('giant'), 1)
        elif k == 'l16':
            if t >= T('l16', '2,000') - .08: cput(im, C('2k', lambda: two('2,000°C+', 'AND STILL SOLID', AMBER, 230)), Y - 60, on('2,000'), 1)
            elif t >= T('l16', 'black') - .08: cput(im, C('bi', lambda: slam('BLACK ICE', ICE, 230)), Y - 30, on('black'), 1)
        elif k == 'l17':
            e = T('l17', 'solid') - .08
            if t < e:
                for key, tx, col, y in (('oxygen', 'OXYGEN: STANDS STILL', (110, 116, 136), Y), ('hydrogen', 'HYDROGEN: FLOWS', AMBER, Y + 160)):
                    if t >= T('l17', key) - .08: cput(im, C(tx, lambda: pill(tx, FB(80), dot=col)), y, on(key), 1)
            else: cput(im, C('sl', lambda: two('SOLID + LIQUID', 'AT THE SAME TIME', AMBER, 220)), Y - 60, on('solid'), 1)
        elif k == 'n3':
            if t >= T('n3', 'stops') - .08: cput(im, C('nw', lambda: two('NOT WATER', 'ANYMORE', HOT, 230)), Y - 60, on('stops'), 1)
    else:
        Y = 250
        if k == 'l21':
            cput(im, C('wd', lambda: pill('INSIDE A DEAD STAR', FB(96), fg=ICE)), Y, ease((t - bnd[li]) / .3), 1)
            if t >= T('l21', 'whole') - .08: size(im, t, T('l21', 'whole'), 'A GRAIN OF SAND')
        elif k == 'l22': cput(im, C('ns', lambda: pill('INSIDE A NEUTRON STAR', FB(88), fg=ICE)), Y, on('neutron') if t >= T('l22', 'neutron') - .08 else 0, 1); size(im, t, bnd[li] - 9, 'A GRAIN OF SAND')
        elif k == 'l23':
            cput(im, C('ns', lambda: pill('INSIDE A NEUTRON STAR', FB(88), fg=ICE)), Y); size(im, t, bnd[li] - 9 if t < T('l23', 'smaller') - .05 else T('l23', 'smaller'), 'A GRAIN OF SAND' if t < T('l23', 'smaller') - .05 else 'TINIER THAN A GERM')
            if t >= T('l23', 'weighs') - .08: cput(im, C('wt', lambda: pill('SAME WEIGHT AS BEFORE', FB(80), dot=AMBER)), 840, on('weighs'), 1)
        elif k == 'l24':
            cput(im, C('oc', lambda: pill('ALL THE OCEANS ON EARTH', FB(80), dot=(60, 140, 255))), Y, on('every') if t >= T('l24', 'every') - .08 else 0, 1)
            if t >= T('l24', 'one') - .08: cput(im, C('ob', lambda: slam('= 1 BUILDING', AMBER, fit('= 1 BUILDING', 200))), Y + 170, on('one'), 1)
        elif k == 'l25':
            if t >= T('l25', 'black') - .08: cput(im, C('bh', lambda: slam('BLACK HOLE', W3, fit('BLACK HOLE', 240))), Y + 60, on('black'), 1)
            elif t >= T('l25', 'trillion') - .08: cput(im, C('tr', lambda: three('', '÷ 1 TRILLION', 'SMALLER THAN A PROTON', AMBER, 230, 92)), Y - 60, on('trillion'), 1)
            elif t >= T('l25', 'last') - .08: cput(im, C('ls', lambda: slam('THE LAST STEP', ICE, fit('THE LAST STEP', 200))), Y + 60, on('last'), 1)
        elif k == 'l26':
            if t >= T('l26', 'five') - .08: cput(im, C('5m', lambda: three('', '5 MEGATONS', 'FROM ONE GLASS OF WATER', HOT, 240, 88)), Y - 60, on('five'), 1)
            elif t < T('l26', 'gone') - .1: cput(im, C('hw', lambda: pill('IF HAWKING WAS RIGHT', FB(88))), Y, on('Hawking') if t >= T('l26', 'hawking') - .08 else 0, 1)
    j = max(q for q in range(len(pieces)) if t >= pieces[q]['ta'] - 1e-6); lab = SRC.get(pieces[j]['c'])
    if lab: cput(im, C(('src', lab), lambda: pill(lab, FM(36), fg=(205, 215, 228), bg=(6, 12, 22, 165), pad=(22, 12))), 2060, .9)
def cap_img(ch, t):
    txt = [c[0].upper() for c in ch]; d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); z = 122
    while True:
        f = FB(z); ws = [d0.textlength(x, font=f) for x in txt]; sp = d0.textlength(' ', font=f); tw = sum(ws) + sp * (len(ws) - 1)
        if tw <= VW - 190: break
        z -= 4
    im = Image.new('RGBA', (VW, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = (VW - tw) / 2; cur = max([q for q, c in enumerate(ch) if t >= c[1] - .05] or [-1])
    for q, (s_, wd) in enumerate(zip(txt, ws)): d.text((x, 150), s_, font=f, fill=(AMBER if q == cur else W3) + (255,), anchor='ls', stroke_width=11, stroke_fill=(0, 0, 0, 255)); x += wd + sp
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
    def noise(t0, t1, lo, hi, g, seed=1):
        m = int((t1 - t0) * SR); x = np.random.default_rng(seed).standard_normal(m); F = np.fft.rfft(x); fr = np.fft.rfftfreq(m, 1 / SR); F *= 1 / (1 + (lo / np.maximum(fr, 1)) ** 4) / (1 + (fr / hi) ** 4); x = np.fft.irfft(F, m); x /= np.abs(x).max() + 1e-9
        e = np.minimum(1, np.arange(m) / (.06 * SR)) * np.minimum(1, (m - np.arange(m)) / (.6 * SR)); k = int(t0 * SR); out[k:k + m] += (x * e * g).astype(np.float32)[:len(out) - k]
    add('cinematic-hits/cinematic-slam-massive', 0, .5); add('booms-and-bass/bass-rumble-long', 0, .3); H = 'cinematic-hits/cinematic-'; D = 'data/data-'
    for p in pieces[1:]: add('whooshes/whoosh-fast-soft', p['ta'] - .1, .18)
    E = {'A': [(D + 'countup-medium', 'n1', 'keep', .3), (D + 'number-land', 'l9', '10,000', .4), (H + 'drum-big', 'l9', 'freezes', .4), (H + 'thunder-big', 'l16', 'and', .45), (H + 'slam-big', 'l16', 'black', .45), (D + 'number-land', 'l16', '2,000', .35), (H + 'metal-big', 'l17', 'solid', .3), (D + 'countup-medium', 'n3', 'one', .3), (H + 'slam-massive', 'n3', 'stops', .4)],
         'B': [(H + 'slam-massive', 'n4', 'bomb', .6), (H + 'metal-big', 'n4', 'crush', .35), (D + 'decrease-long', 'l21', 'whole', .3), (D + 'number-land', 'l21', 'grain', .35), (H + 'drum-big', 'l22', 'neutron', .35), (D + 'number-land', 'l23', 'smaller', .35), (H + 'metal-big', 'l23', 'weighs', .3), (H + 'drum-big', 'l24', 'one', .35), (D + 'decrease-long', 'l25', 'squeeze', .3), (H + 'slam-big', 'l25', 'black', .5), (H + 'slam-massive', 'l26', 'gone', .5), (H + 'thunder-big', 'l26', 'energy', .5)]}[K] if K in 'AB' else []
    for nm, i, k, g in E: add(nm, T(i, k) - .04, g)
    if K == 'B': noise(T('l26', 'energy'), END, 22, 160, .5, 3); noise(T('n4', 'bomb'), T('n4', 'just'), 22, 200, .45, 4)
    add('whooshes/whoosh-slow-medium', END - TAIL - .05, .3)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(MUS[1]), '-i', f'/home/user/Filmler/_music/cand/{MUS[0]}.mp3', '-t', f'{END:.3f}', '-af', f'afade=t=in:d=0.15,afade=t=out:st={END - 1:.2f}:d=1', '-ar', '48000', '-ac', '1', f'{B}/mus.wav'], check=True)
    mus, _ = sf.read(f'{B}/mus.wav', dtype='float32'); mus = np.pad(mus[:n], (0, max(0, n - len(mus)))); b = mus * .12 / np.sqrt(np.mean(mus ** 2) + 1e-12) + out[:n] * .9; b /= max(1., np.abs(b).max() / .95); sf.write(f'{B}/bed.wav', b, SR)
if __name__ == '__main__':
    json.dump([[IDS[i], round(start[i], 3), round(start[i] + len(AUD[i]) / SR + .1, 3)] for i in range(N)], open(f'shorts/timing_{K}.json', 'w')); json.dump([round(p['ta'], 3) for p in pieces], open(f'{B}/cuts.json', 'w'))
    print(K, 'END', round(END, 2)); [print(f"{p['ta']:6.2f} {p['tb'] - p['ta']:5.2f} {p['id']:4s} {p['c']}") for p in pieces]
    vo = np.zeros(int(END * SR) + SR, np.float32)
    for s, a in zip(start, AUD): k = int(s * SR); vo[k:k + len(a)] += a
    sf.write(f'{B}/vo.wav', vo[:int(END * SR)], SR); bed()
    if PV == 'time': sys.exit()
    if os.environ.get('PIECES') != '0':
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(int(os.environ.get('J', '3'))) as ex: files = list(ex.map(render_piece, pieces))
        open(f'{B}/l.txt', 'w').write(''.join(f"file '{f}'\n" for f in files)); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/l.txt', '-c', 'copy', f'{B}/base.mp4'], check=True)
    if PV:
        ts = [p['ta'] + (p['tb'] - p['ta']) * f for p in pieces for f in (.35, .9)] if PV == 'grid' else [float(x) for x in PV.split(',')]; from multiprocessing import get_context
        def _g(x): i = grab(x); return i.resize((288, 512)) if i else None
        with get_context('fork').Pool(3) as pl: ims = [y for y in pl.map(_g, ts) if y]
        cols = 8; R = (len(ims) + cols - 1) // cols; S_ = Image.new('RGB', (cols * 292, R * 516)); [S_.paste(i, ((q % cols) * 292, (q // cols) * 516)) for q, i in enumerate(ims)]; S_.save(f'{B}/grid.jpg', quality=88); sys.exit()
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
    ok = all(os.waitpid(p, 0)[1] == 0 for p in pids); open(f'{B}/ol.txt', 'w').write(''.join(f"file '{B}/ov{j}.mp4'\n" for j in range(J))); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/ol.txt', '-c', 'copy', f'{B}/ov.mp4'], check=True); print('render ok' if ok else 'RENDER SEGMENT FAILED', NF)
