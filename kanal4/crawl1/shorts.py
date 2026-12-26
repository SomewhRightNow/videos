# The World Amazes — 3 vertical Shorts (1440x2560, 30 fps) cut from the crawl1 long video. All footage NASA 4K originals (public domain), read by range requests.
# python3 shorts.py A|B|C  [PREVIEW=t,t | PREVIEW=grid]  [PIECES=0 reuses base]   -> /dev/shm/crawl1/S/<k>/{base.mp4,nat.wav,ov.mp4,vo.wav,bed.wav}
import os, sys, json, re, math, difflib, subprocess, io, contextlib, numpy as np, soundfile as sf
from PIL import Image, ImageDraw
P = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, P); os.chdir(P)
with contextlib.redirect_stdout(io.StringIO()):
    PV = os.environ.pop('PREVIEW', None); _wj = '/dev/shm/crawl1/L/words.json'; _stub = not os.path.exists(_wj)   # long.py would re-transcribe 31 lines; shorts do not need its word times
    if _stub: os.makedirs(os.path.dirname(_wj), exist_ok=True); json.dump({'n': len(json.load(open('lines.json')))}, open(_wj, 'w'))
    import long as G
    if _stub and os.path.exists(_wj): os.remove(_wj)
import src
K = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in 'ABC' else 'A'
B = f'/dev/shm/crawl1/S/{K}'; os.makedirs(B, exist_ok=True)
VW, VH, FPS, GAP = 1440, 2560, 30, 0.14
FB, FM, ease, AMBER, GREEN, RED, big, pill, shadow, fade, C = G.FB, G.FM, G.ease, G.AMBER, G.GREEN, G.RED, G.big, G.pill, G.shadow, G.fade, G.C
W3 = (255, 255, 255)
# line: (id, wav, caption text, cut_after_word or None)
N_ = 'shorts/vo/'; LG = lambda k: f"vo/{G.idx(k):02d}.wav"
LINES = {
 'A': [('a1', N_ + '00.wav', 'How do you drive a moon rocket uphill, without letting it tilt?', None),
       ('a2', N_ + '01.wav', "This is NASA's crawler-transporter. On its back, about 11 million pounds of rocket and launch tower.", None),
       ('a3', N_ + '02.wav', 'And the last part of the road is a 5% ramp.', None),
       ('r2', LG('r2'), "A rocket that tall can't tilt. Not even a little.", None),
       ('r3', LG('r3'), 'So giant hydraulic cylinders at every corner push and pull, keeping the rocket level the entire way up.', None),
       ('r4', LG('r4'), 'For Artemis II, the climb took about 45 minutes. And the crawler never stopped.', None),
       ('z1', (os.environ.get('Z1') or N_ + '07.wav'), 'The full story is on our channel.', None)],
 'B': [('b1', N_ + '03.wav', 'This machine burns a gallon of diesel every 32 feet.', None),
       ('s1', 'short_v/vo/01.wav', "It's NASA's crawler-transporter. It weighs 6.6 million pounds. Empty.", None),
       ('m3', LG('m3'), 'Every track has 57 steel shoes. And each shoe weighs about a ton.', None),
       ('d2', LG('d2'), 'Top speed? 0.82 miles per hour. You could walk faster.', None),
       ('b2', N_ + '04.wav', "For one trip to the launch pad, that's around 660 gallons.", 'gallons'),
       ('s7', 'short_v/vo/07.wav', 'Would you take the wheel? Tell us in the comments.', None),
       ('z1', (os.environ.get('Z1') or N_ + '07.wav'), 'The full story is on our channel.', None)],
 'C': [('c1', N_ + '05.wav', "NASA's newest Moon rocket rides on a machine built in 1965.", None),
       ('c2', N_ + '06.wav', 'Back then, nothing on Earth could carry a rocket standing up. So NASA hired a company that made giant mining machines.', None),
       ('x1', LG('x1'), 'The crawlers carried every Saturn V to the pad, starting with Apollo 4 in 1967.', None),
       ('x2', LG('x2'), 'Then, for 30 years, every Space Shuttle.', None),
       ('x3', LG('x3'), "When the new SLS rocket arrived, about 6 million pounds heavier than the Shuttle, NASA didn't build a new machine.", None),
       ('x4', LG('x4'), 'It rebuilt the old one. Bigger bearings, stronger hydraulic cylinders, larger generators and brakes.', 'brakes'),
       ('z1', (os.environ.get('Z1') or N_ + '07.wav'), 'The full story is on our channel.', None)]}[K]
# shots per line: (src, offset, cx0, cx1, zoom0, zoom1, weight)   cx = crop centre as fraction of source width
SHOTS = {
 'A': {'a1': [('broll', 264.4, .58, .58, 1.0, 1.10, 1)],
       'a2': [('driver', 149.0, .46, .56, 1.0, 1.0, .46), ('broll', 111.3, .50, .50, 1.0, 1.08, .54)],
       'a3': [('tl39b', 17.0, .265, .335, 1.0, 1.0, 1)],
       'r2': [('broll', 276.2, .50, .50, 1.0, 1.10, 1)],
       'r3': [('ct2vab', 152.7, .30, .30, 1.0, 1.08, .5), ('broll', 230.0, .42, .42, 1.0, 1.10, .5)],
       'r4': [('tl39b', 26.0, .335, .37, 1.0, 1.0, .5), ('rover', 390.0, .55, .60, 1.0, 1.0, .5)],
       'z1': [('drone', 433.1, .46, .46, 1.0, 1.06, 1)]},
 'B': {'b1': [('broll', 159.5, .50, .50, 1.0, 1.10, 1)],
       's1': [('ct2vab', 101.1, .33, .33, 1.0, 1.08, .5), ('rover', 224.0, .40, .46, 1.0, 1.0, .5)],
       'm3': [('driver', 141.0, .40, .40, 1.0, 1.08, .5), ('m2500', 479.0, .55, .55, 1.0, 1.0, .5)],
       'd2': [('broll', 104.0, .72, .72, 1.0, 1.08, .5), ('broll', 129.0, .52, .56, 1.0, 1.0, .5)],
       'b2': [('m2500', 410.0, .12, .12, 1.0, 1.06, .5), ('broll', 212.0, .45, .45, 1.0, 1.08, .5)],
       's7': [('driver', 66.2, .55, .55, 1.0, 1.06, .5), ('driver', 47.0, .50, .50, 1.0, 1.06, .5)],
       'z1': [('broll', 176.0, .42, .42, 1.0, 1.06, 1)]},
 'C': {'c1': [('rover', 235.0, .47, .47, 1.0, 1.10, 1)],
       'c2': [('hist', 39.0, 0, 0, 1.0, 1.10, .34), ('hist', 92.0, 0, 0, 1.0, 1.10, .33), ('hist', 432.0, 0, 0, 1.0, 1.10, .33)],
       'x1': [('apollo', 1196.0, 0, 0, 1.0, 1.10, .5), ('hist', 517.0, 0, 0, 1.0, 1.10, .5)],
       'x2': [('sts', 13.0, 0, 0, 1.0, 1.10, 1)],
       'x3': [('launchroll', 258.0, .48, .48, 1.0, 1.06, .5), ('rover', 183.0, .30, .40, 1.0, 1.0, .5)],
       'x4': [('m2500', 189.0, .35, .35, 1.0, 1.08, .34), ('ct2vab', 314.0, .35, .35, 1.0, 1.08, .33), ('launchroll', 243.0, .35, .35, 1.0, 1.08, .33)],
       'z1': [('broll', 189.0, .42, .42, 1.0, 1.06, 1)]}}[K]
HOOK = {'A': ('11 MILLION POUNDS', "DON'T TIP IT", 'GOING UPHILL'), 'B': ('NASA MACHINE', '0.006 MPG', 'NOT A TYPO'), 'C': ('MACHINE FROM', '1965', 'ROCKET FROM 2026')}[K]
MUS = {'A': ('Volatile_Reaction', 20.0), 'B': ('Rocket', 12.0), 'C': ('Heroic_Age', 0.0)}[K]
TAIL = 1.5; AMB = {'broll', 'ct2vab', 'm2500', 'launchroll'}
# ---------- words + timing
norm = lambda s: re.sub(r'[^a-z0-9.%]', '', s.lower()).strip('.')
def whisper_words():
    f = f'{B}/words.json'; key = [l[1] for l in LINES]
    if os.path.exists(f):
        d = json.load(open(f))
        if d['key'] == key: return d['w']
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=3); o = []
    for _, w, *_r in LINES:
        a, sr = sf.read(w); a = a.mean(1) if a.ndim > 1 else a
        a16 = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
        o.append([(x.word.strip(), x.start, x.end) for s in m.transcribe(a16, language='en', word_timestamps=True, temperature=0.0, condition_on_previous_text=False, beam_size=3)[0] for x in s.words])
    json.dump({'key': key, 'w': o}, open(f, 'w')); return o
WW = whisper_words(); AUD = []; TM = []
for (id_, w, txt, cut), ww in zip(LINES, WW):
    a, sr = sf.read(w, dtype='float32'); a = a.mean(1) if a.ndim > 1 else a
    if cut:   # keep the line only up to the given word (natural pause after it)
        e = [x[2] for x in ww if x[0].lower().strip('.,') in (cut, cut.replace('brakes', 'breaks'))][0]; k = [i for i, x in enumerate(ww) if x[0].lower().strip('.,') in (cut, cut.replace('brakes', 'breaks'))][0]
        nx = ww[k + 1][1] if k + 1 < len(ww) else len(a) / sr; end = min(nx - 0.02, e + 0.22); a = a[:int(end * sr)].copy(); f = int(0.05 * sr); a[-f:] *= np.linspace(1, 0, f); ww = ww[:k + 1]
    else:     # trim trailing silence
        lv = np.abs(a) > 0.01; last = np.nonzero(lv)[0][-1]; a = a[:min(len(a), last + int(0.10 * sr))]
    AUD.append(a); ds = txt.split(); A_, B_ = [norm(x) for x in ds], [norm(x[0]) for x in ww]; tm = [None] * len(ds)
    if len(ds) == len(ww): tm = [(x[1], x[2]) for x in ww]
    else:
        for m in difflib.SequenceMatcher(None, A_, B_, autojunk=False).get_matching_blocks():
            for q in range(m.size): tm[m.a + q] = (ww[m.b + q][1], ww[m.b + q][2])
        i = 0
        while i < len(tm):
            if tm[i] is None:
                j = i
                while j < len(tm) and tm[j] is None: j += 1
                t0 = tm[i - 1][1] if i else 0.0; t1 = tm[j][0] if j < len(tm) else len(a) / sr
                for q in range(i, j): tm[q] = (t0 + (t1 - t0) * (q - i) / (j - i), t0 + (t1 - t0) * (q - i + 1) / (j - i))
                i = j
            else: i += 1
    TM.append(tm)
SR = 48000; start = []; t = 0.12
for a in AUD: start.append(t); t += len(a) / SR + GAP
END = t - GAP + TAIL; NF = round(END * FPS); N = len(LINES); IDS = [l[0] for l in LINES]
def T(id_, key, n=0):
    i = IDS.index(id_); h = [q for q, x in enumerate(LINES[i][2].split()) if key.lower() in x.lower()]
    return start[i] + TM[i][h[n]][0]
bnd = [0.0] + [start[i] - GAP / 2 for i in range(1, N)] + [END]
pieces = []
for i in range(N):
    sh = SHOTS[IDS[i]]; tw = sum(x[6] for x in sh); acc = 0
    for s in sh:
        a = bnd[i] + (bnd[i + 1] - bnd[i]) * acc / tw; acc += s[6]; pieces.append(dict(s=s, ta=a, tb=bnd[i] + (bnd[i + 1] - bnd[i]) * acc / tw, id=IDS[i]))
caps = []
for i in range(N):
    ch = []
    for x, tt in zip(LINES[i][2].split(), TM[i]):
        ch.append((x, start[i] + tt[0], start[i] + tt[1]))
        if len(ch) == 3 or len(' '.join(c[0] for c in ch)) > 14 or x[-1] in '.?!,': caps.append((IDS[i], ch)); ch = []
    if ch: caps.append((IDS[i], ch))
# ---------- footage
ARCH = {'apollo': ('880:660:226:34', 1376, 1032), 'hist': ('686:462:17:12,setsar=1', 1376, 1032), 'sts': ('400:332:218:59', 1376, 1142)}
def render_piece(p):
    k, off, c0, c1, z0, z1, _ = p['s']; nf = round(p['tb'] * FPS) - round(p['ta'] * FPS); d = nf / FPS; out = f'{B}/p_{k}_{off}_{c0}_{c1}_{z1}_{nf}.mov'
    if os.path.exists(out): return out
    u = f'min(t/{d:.3f},1)'; url = src.pick(k); z = f'({z0}+({z1}-{z0})*{u})'
    if k in ARCH:
        crop, cw, chh = ARCH[k]; cy = 1130
        fc = (f"[0:v]fps={FPS},crop={crop},scale={cw}:{chh}:flags=lanczos,setsar=1,split[a][b];[a]scale=-2:{VH},crop={VW}:{VH},boxblur=36:3,eq=brightness=-0.14:saturation=0.7[bg];"
              f"[b]scale='{cw}*{z}':-2:eval=frame:flags=lanczos,crop={cw}:{chh},unsharp=5:5:0.6,pad={cw + 16}:{chh + 16}:8:8:color=0xE8E2D0[fg];[bg][fg]overlay=(W-w)/2:{cy}-h/2,format=yuv420p[v]")
    else:   # 4K original: take a static band around the pan path, then scale + moving crop
        fc = (f"[0:v]fps={FPS},scale='-2':'{VH}*{z}':eval=frame:flags=lanczos,crop={VW}:{VH}:'max(0,min(iw-{VW},iw*({c0}+({c1}-{c0})*{u})-{VW}/2))':'(ih-{VH})/2',unsharp=5:5:0.35,setsar=1,format=yuv420p[v]")
    amb = k in AMB
    cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', f'{off:.3f}', '-t', f'{d + 0.4:.3f}', '-i', url] + ([] if amb else ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo'])
    fc += f";[{0 if amb else 1}:a]aresample=48000,volume=-12dB,afade=t=in:d=0.05,afade=t=out:st={max(0, d - 0.08):.3f}:d=0.08[a]"
    cmd += ['-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-frames:v', str(nf), '-t', f'{d:.4f}', '-r', str(FPS), '-c:v', 'libx264', '-crf', '13', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-ac', '2', '-ar', '48000', out + '.tmp.mov']
    for att in range(3):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0: os.replace(out + '.tmp.mov', out); return out
    raise RuntimeError(f'{k} {off}: {r.stderr[-300:]}')
# ---------- graphics
def put(im, o, x, y, a=1.0, slide=0.0): G.put(im, o, x, y, a, slide)
def cput(im, o, y, a=1.0, pop=0.0): im.alpha_composite(fade(o, a), (int((VW - o.width) / 2), int(y + pop * (1 - a) * 50)))
def num(n, u_, s=None): return big(n, u_, s, align='c')
def ntxt(im, t, t0, v1, fmt, unit, sub, y, dt=0.9):
    v = v1 * ease((t - t0) / dt); cput(im, num(fmt(v), unit, sub if t - t0 > dt else None), y, ease((t - t0 + 0.1) / 0.25))
def hook_img():
    a, b, c = HOOK; im = Image.new('RGBA', (VW, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im); z = 330
    while d.textlength(b, font=FB(z)) > VW - 110: z -= 4
    d.text((VW / 2, 120), a, font=FB(104), fill=W3 + (255,), anchor='ms', stroke_width=8, stroke_fill=(0, 0, 0, 255))
    d.text((VW / 2, 140 + z * 0.80), b, font=FB(z), fill=AMBER + (255,), anchor='ms', stroke_width=12, stroke_fill=(0, 0, 0, 255))
    d.text((VW / 2, 140 + z * 0.80 + 130), c, font=FB(104), fill=W3 + (255,), anchor='ms', stroke_width=8, stroke_fill=(0, 0, 0, 255))
    return shadow(im)
def race(im, t0, t, y):
    d = ImageDraw.Draw(im); x, w = 110, VW - 220; u = max(0, t - t0); pw = min(1, u / 2.4)
    d.rounded_rectangle([x - 40, y - 60, x + w + 40, y + 440], 30, fill=(6, 10, 18, 175))
    for k, (lab, r_, p, col) in enumerate((('YOU, WALKING', '~3 MPH', pw, W3), ('CRAWLER, LOADED', '0.82 MPH', pw * 0.82 / 3.0, AMBER))):
        yy = y + k * 210
        d.text((x, yy + 50), lab, font=FB(72), fill=col + (255,), anchor='ls'); d.text((x + w, yy + 50), r_, font=FB(72), fill=col + (255,), anchor='rs')
        d.rounded_rectangle([x, yy + 80, x + w, yy + 122], 21, fill=(58, 66, 84, 255)); d.rounded_rectangle([x, yy + 80, x + max(42, w * p), yy + 122], 21, fill=col + (255,))
def endcard(im, a):
    im.alpha_composite(Image.new('RGBA', (VW, VH), (0, 0, 0, int(130 * a))))
    def mk():
        o = Image.new('RGBA', (VW, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        d.text((VW / 2, 170), 'WATCH THE', font=FB(120), fill=W3 + (255,), anchor='ms', stroke_width=9, stroke_fill=(0, 0, 0, 255))
        d.text((VW / 2, 370), 'FULL VIDEO', font=FB(224), fill=AMBER + (255,), anchor='ms', stroke_width=12, stroke_fill=(0, 0, 0, 255))
        d.rounded_rectangle([VW / 2 - 470, 470, VW / 2 + 470, 640], 85, fill=RED + (255,)); d.text((VW / 2, 556), 'SUBSCRIBE', font=FB(104), fill=W3 + (255,), anchor='mm')
        d.text((VW / 2, 740), 'THE WORLD AMAZES', font=FM(60), fill=W3 + (255,), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 255)); return o
    cput(im, C('end', mk), 640, a, 1)
def cap_img(ch, t):
    txt = [c[0].upper() for c in ch]; d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); z = 122
    while True:
        f = FB(z); ws = [d0.textlength(x, font=f) for x in txt]; sp = d0.textlength(' ', font=f); tw = sum(ws) + sp * (len(ws) - 1)
        if tw <= VW - 150: break
        z -= 4
    im = Image.new('RGBA', (VW, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = (VW - tw) / 2
    cur = max([q for q, c in enumerate(ch) if t >= c[1] - 0.05] or [-1])   # only the word being spoken is amber
    for q, ((w_, a, b), s_, wd) in enumerate(zip(ch, txt, ws)):
        on = q == cur
        d.text((x, 150), s_, font=f, fill=(AMBER if on else W3) + (255,), anchor='ls', stroke_width=11, stroke_fill=(0, 0, 0, 255)); x += wd + sp
    return im
def arch_tag(im): cput(im, C('arch', lambda: pill('NASA ARCHIVE FILM', FM(42), fg=AMBER)), 1130 + 540)
def annotate(im, t):
    li = max([i for i in range(N) if t >= bnd[i]] or [0]); k = IDS[li]; Y = 270; t0 = start[li]; pop = lambda x: ease((t - x + 0.1) / 0.25)
    if li == 0: cput(im, C('hook', hook_img), 250, 1 if t < bnd[1] - 0.2 else max(0, (bnd[1] - t) / 0.2)); return
    if k == 'a2':
        tt = T('a2', '11')
        if t < tt - 0.1: cput(im, C('a2t', lambda: pill('NASA CRAWLER-TRANSPORTER', FB(68), dot=AMBER)), Y, pop(t0), 1)
        else: G.stackbar(im, tt, t, 130, Y - 20)
    elif k == 'a3':
        cput(im, C('tl', lambda: pill('TIMELAPSE · ARTEMIS II', FM(44))), Y, 1)
        if t >= T('a3', '5%') - 0.1: cput(im, C('a3n', lambda: num('5% RAMP', 'UP TO THE LAUNCH PAD')), Y + 80, pop(T('a3', '5%')), 1)
    elif k == 'r3': G.level(im, t0 + 0.2, t, VW / 2, Y + 560)
    elif k == 'r4':
        if t < pieces[[q for q, p in enumerate(pieces) if p['id'] == 'r4'][1]]['ta']: cput(im, C('tl', lambda: pill('TIMELAPSE · ARTEMIS II', FM(44))), Y, 1)
        if t >= T('r4', '45') - 0.1: ntxt(im, t, T('r4', '45'), 45, lambda v: f'~{v:.0f} MIN', 'NON-STOP CLIMB', None, Y + 80)
    elif k == 's1':
        if t < T('s1', '6.6') - 0.1: cput(im, C('a2t', lambda: pill('NASA CRAWLER-TRANSPORTER', FB(68), dot=AMBER)), Y, pop(t0), 1)
        else:
            ntxt(im, t, T('s1', '6.6'), 6.6, lambda v: f'{v:.1f}M LB', 'EMPTY WEIGHT', '≈ 3,000 TONNES', Y - 40)
            if t >= T('s1', '6.6') + 0.9: G.cars(im, T('s1', '6.6') + 0.9, t, 140, Y + 500)
    elif k == 'm3':
        a = T('m3', '57'); b = T('m3', 'ton')
        if a - 0.1 <= t < T('m3', 'each') - 0.1: ntxt(im, t, a, 57, lambda v: f'{v:.0f}', 'STEEL SHOES PER TRACK', '8 TRACKS = 456 SHOES', Y)
        elif t >= T('m3', 'each') - 0.1: cput(im, C('ton', lambda: num('~1 TON', 'EACH SHOE', '≈ 2,200 LB')), Y, pop(T('m3', 'each')), 1)
    elif k == 'd2':
        if t >= T('d2', '0.82') - 0.1: race(im, T('d2', '0.82'), t, Y + 60)
    elif k == 'b2': G.fuel(im, t0 + 0.2, t, VW / 2, Y + 420)
    elif k == 'c2':
        arch_tag(im)
        if t >= T('c2', 'hired') - 0.1: cput(im, C('mar', lambda: num('1963', 'MARION POWER SHOVEL CO.')), Y - 60, pop(T('c2', 'hired')), 1)
        else: cput(im, C('sat', lambda: num('363 FT', 'THE SATURN V ROCKET')), Y - 60, pop(T('c2', 'rocket')), 1) if t >= T('c2', 'rocket') - 0.1 else None
    elif k == 'x1':
        arch_tag(im); a = T('x1', 'Apollo'); cput(im, C('x1', lambda: num('1967', 'APOLLO 4 · FIRST TO FLY')), Y - 60, pop(a), 1) if t >= a - 0.1 else cput(im, C('x1b', lambda: num('SATURN V', 'EVERY SINGLE ONE')), Y - 60, pop(T('x1', 'Saturn')), 1) if t >= T('x1', 'Saturn') - 0.1 else None
    elif k == 'x2': cput(im, C('x2', lambda: num('1981–2011', 'SPACE SHUTTLE ERA')), Y - 90, pop(t0), 1)
    elif k == 'x3':
        a = T('x3', '6')
        if t >= a - 0.1: cput(im, C('x3', lambda: num('+6M LB', 'HEAVIER THAN THE SHUTTLE')), Y, pop(a), 1)
        else: cput(im, C('x3t', lambda: pill('NEW ROCKET: SLS · ARTEMIS', FB(68), dot=AMBER)), Y, pop(t0), 1)
    elif k == 'x4':
        for q, (w_, s_) in enumerate((('Bigger', 'BIGGER BEARINGS'), ('stronger', 'STRONGER HYDRAULICS'), ('larger', 'LARGER GENERATORS'), ('brakes', 'BIGGER BRAKES'))):
            a = T('x4', w_)
            if t >= a - 0.1: cput(im, C(('ck', s_), lambda: pill('✓  ' + s_, FB(84))), Y + q * 170, pop(a), 1)
def compose(fr, t):
    im = Image.fromarray(fr).convert('RGBA'); z0 = bnd[N - 1]
    if t >= z0: endcard(im, ease((t - z0) / 0.3))
    else: annotate(im, t)
    for id_, ch in caps:
        if ch[0][1] - 0.06 <= t < ch[-1][2] + 0.12 and id_ != 'z1':
            nx = [c for c in caps if c[1][0][1] > ch[0][1]]
            if nx and t >= nx[0][1][0][1] - 0.06: continue
            im.alpha_composite(cap_img(ch, t), (0, 1800)); break
    return np.asarray(im.convert('RGB'))
def grab(tt):
    fr = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{tt:.3f}', '-i', f'{B}/base.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return Image.fromarray(compose(np.frombuffer(fr, np.uint8).reshape(VH, VW, 3), tt)) if len(fr) == VW * VH * 3 else None
def bed():
    KIT = '/home/user/Filmler/_sfx/sfx-kit/sounds'; n = int(END * SR); out = np.zeros(n + SR, np.float32)
    def add(name, t, g):
        a, r = sf.read(f'{KIT}/{name}.wav', dtype='float32', always_2d=True); a = a.mean(1)
        if r != SR: a = np.interp(np.arange(0, len(a), r / SR), np.arange(len(a)), a).astype(np.float32)
        k = int(max(0, t) * SR); m = min(len(a), len(out) - k); out[k:k + m] += a[:m] * g
    add('cinematic-hits/cinematic-slam-massive', 0, 0.5); add('booms-and-bass/bass-rumble-long', 0, 0.3)
    for p in pieces[1:]: add('whooshes/whoosh-fast-soft', p['ta'] - 0.1, 0.2)
    E = {'A': [('data/data-bar-grow', T_('a2', '11'), .4), ('cinematic-hits/cinematic-metal-big', T_('a2', '11') + .9, .3), ('data/data-number-land', T_('a3', '5%'), .4), ('mechanical/mechanical-slider-heavy', T_('r3', 'cylinders'), .4), ('data/data-countup-medium', T_('r4', '45'), .35)],
         'B': [('data/data-countup-medium', T_('s1', '6.6'), .35), ('data/data-progress-long', T_('s1', '6.6') + .9, .25), ('data/data-countup-medium', T_('m3', '57'), .35), ('cinematic-hits/cinematic-metal-big', T_('m3', 'ton'), .3), ('data/data-progress-short', T_('d2', '0.82'), .35), ('data/data-decrease-long', T_('b2', 'For') + .2, .35)],
         'C': [('data/data-number-land', T_('c2', 'hired'), .4), ('data/data-number-land', T_('x1', 'Apollo'), .4), ('data/data-number-land', T_('x2', 'Then'), .35), ('cinematic-hits/cinematic-metal-big', T_('x3', '6'), .35)] + [('mechanical/mechanical-switch-heavy', T_('x4', w), .35) for w in ('Bigger', 'stronger', 'larger', 'brakes')]}[K]
    for e in E: add(*e)
    add('whooshes/whoosh-slow-medium', bnd[N - 1] - 0.1, 0.35)
    nat, _ = sf.read(f'{B}/nat.wav', dtype='float32', always_2d=True); nat = nat.mean(1)[:n]; nat = np.pad(nat, (0, n - len(nat)))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(MUS[1]), '-i', f'/home/user/Filmler/_music/cand/{MUS[0]}.mp3', '-t', f'{END:.3f}', '-af', f'afade=t=in:d=0.2,afade=t=out:st={END - 1.2:.2f}:d=1.2', '-ar', '48000', '-ac', '1', f'{B}/mus.wav'], check=True)
    mus, _ = sf.read(f'{B}/mus.wav', dtype='float32'); mus = np.pad(mus[:n], (0, max(0, n - len(mus)))); rms = lambda x: np.sqrt(np.mean(x ** 2) + 1e-12)
    b = mus * 0.12 / rms(mus) + nat * min(3.0, 0.06 / max(rms(nat), 1e-6)) + out[:n] * 0.9; b /= max(1.0, np.abs(b).max() / 0.95); sf.write(f'{B}/bed.wav', b, SR)
def T_(i, k): return T(i, k) if i in IDS else 0.0
if __name__ == '__main__':
    os.makedirs('shorts/out', exist_ok=True); json.dump([[IDS[i], round(start[i], 3), round(start[i] + len(AUD[i]) / SR + 0.1, 3)] for i in range(N)], open(f'shorts/out/timing_{K}.json', 'w')); json.dump([round(p['ta'], 3) for p in pieces], open(f'{B}/cuts.json', 'w'))
    if PV == 'time': sys.exit()
    print(K, 'END', round(END, 2)); [print(f"{p['ta']:6.2f} {p['tb'] - p['ta']:4.1f} {p['id']} {p['s'][0]} {p['s'][1]}") for p in pieces]
    if os.environ.get('PIECES') != '0':
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(int(os.environ.get('J', '3'))) as ex: files = list(ex.map(render_piece, pieces))
        open(f'{B}/l.txt', 'w').write(''.join(f"file '{f}'\n" for f in files))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/l.txt', '-map', '0:v', '-c:v', 'copy', f'{B}/base.mp4'], check=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/l.txt', '-map', '0:a', '-c:a', 'pcm_s16le', f'{B}/nat.wav'], check=True)
    if PV:
        ts = [p['ta'] + (p['tb'] - p['ta']) * f for p in pieces for f in (0.45, 0.92)] if PV == 'grid' else [float(x) for x in PV.split(',')]
        from multiprocessing import get_context
        def _g(x): i = grab(x); return (x, i.resize((270, 480)) if i else None)
        globals()['_g'] = _g
        with get_context('fork').Pool(3) as pl: ims = [y for y in pl.map(_g, ts) if y[1]]
        ims = ims; cols = 9; R = (len(ims) + cols - 1) // cols
        S_ = Image.new('RGB', (cols * 274, R * 484)); [S_.paste(i, ((q % cols) * 274, (q // cols) * 484)) for q, (x, i) in enumerate(ims)]; S_.save(f'{B}/grid.jpg', quality=88); sys.exit()
    vo = np.zeros(int(END * SR) + SR, np.float32)
    for s, a in zip(start, AUD): k = int(s * SR); vo[k:k + len(a)] += a
    sf.write(f'{B}/vo.wav', vo[:int(END * SR)], SR); bed()
    J = 2; seg = [(NF * j // J, NF * (j + 1) // J) for j in range(J)]; pids = []
    for j, (a_, b_) in enumerate(seg):
        pid = os.fork()
        if pid == 0:
            dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{max(0, (a_ - 0.5) / FPS):.4f}', '-i', f'{B}/base.mp4', '-frames:v', str(b_ - a_), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
            enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-preset', 'faster', '-threads', '2',
                                    '-vf', 'scale=out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-pix_fmt', 'yuv420p', f'{B}/ov{j}.mp4'], stdin=subprocess.PIPE)
            n = a_; fs = VW * VH * 3
            while n < b_:
                buf = dec.stdout.read(fs)
                if len(buf) < fs: break
                enc.stdin.write(compose(np.frombuffer(buf, np.uint8).reshape(VH, VW, 3), n / FPS).tobytes()); n += 1
            enc.stdin.close(); enc.wait(); os._exit(0 if n == b_ else 3)
        pids.append(pid)
    ok = all(os.waitpid(p, 0)[1] == 0 for p in pids)
    open(f'{B}/ol.txt', 'w').write(''.join(f"file '{B}/ov{j}.mp4'\n" for j in range(J)))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/ol.txt', '-c', 'copy', f'{B}/ov.mp4'], check=True); print('render ok' if ok else 'RENDER SEGMENT FAILED', NF)
