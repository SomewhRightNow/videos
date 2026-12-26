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
def annotate(im, t):
    li = max([i for i in range(len(L)) if t >= start[i] - 0.1] or [0])
    a = lambda tt: ease((t - tt + 0.1) / 0.3)
    if li == 1:
        put(im, fade(C('ct', lambda: pill('NASA CRAWLER-TRANSPORTER', FB(66), dot=AMBER)), a(start[1])), VW / 2, 300)
        if t >= wt(1, '6.6') - 0.1: put(im, fade(C('w1', lambda: big('6.6M LB', 'EMPTY WEIGHT', '≈ 3,000 TONNES')), a(wt(1, '6.6'))), VW / 2, 440)
    elif li == 2:
        if t >= wt(2, '11') - 0.1: put(im, fade(C('w2', lambda: big('+11M LB', 'ROCKET + LAUNCH TOWER', '≈ 5,000 TONNES')), a(wt(2, '11'))), VW / 2, 300)
        else: put(im, fade(C('sls', lambda: pill('ARTEMIS II · SLS ROCKET', FB(66), dot=AMBER)), a(start[2])), VW / 2, 300)
    elif li == 3:
        if t < wt(3, 'Four') - 0.1: put(im, fade(C('sp', lambda: big('0.82 MPH', 'TOP SPEED, LOADED', '≈ 1.3 KM/H')), a(wt(3, 'Less'))), VW / 2, 300) if t >= wt(3, 'Less') - 0.1 else None
        else:
            put(im, fade(C('tr', lambda: big('~12 HOURS', 'FOR 4 MILES', '≈ 6.4 KM · TIMELAPSE')), a(wt(3, 'Four'))), VW / 2, 300)
    elif li == 4:
        if t >= wt(4, 'gallon') - 0.1: put(im, fade(C('fu', lambda: big('1 GALLON', 'EVERY 32 FEET', '≈ 390 LITRES PER KM')), a(wt(4, 'gallon'))), VW / 2, 300)
    elif li == 5:
        put(im, fade(C('rp', lambda: pill('5% RAMP TO LAUNCH PAD 39B', FB(62), dot=AMBER)), a(wt(5, 'ramp'))), VW / 2, 300) if t >= wt(5, 'ramp') - 0.1 else None
        if t >= wt(5, 'level') - 0.1: put(im, fade(C('lv', lambda: pill('ROCKET KEPT LEVEL', FM(56), fg=GREEN)), a(wt(5, 'level'))), VW / 2, 420)
    elif li == 6:
        if t >= wt(6, '1965') - 0.1: put(im, fade(C('y', lambda: big('1965', 'BUILT FOR APOLLO', 'NASA ARCHIVE FOOTAGE')), a(wt(6, '1965'))), VW / 2, 300)
        if t >= wt(6, '60') - 0.1: put(im, fade(C('y2', lambda: pill('STILL WORKING IN 2026', FM(54), fg=GREEN)), a(wt(6, '60'))), VW / 2, 780)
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
