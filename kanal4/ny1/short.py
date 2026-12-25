# The World Amazes — ny1 'New Year Takes 26 Hours' vertical Short (1440x2560, 30 fps). Moving footage only:
# Mixkit clips (9:16 crops) + own NASA-texture globe renders (globe_shots.py) with date line / midnight / pins.
# python3 short.py  [PREVIEW=t,t]  [PIECES=0 to reuse base.mp4]
import os, sys, json, math, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P); sys.path.insert(0, P)
import globe_shots as G
B = '/dev/shm/ny1'; VW, VH, FPS = 1440, 2560, 30; GAP, TAIL = 0.2, 2.8
FD = '/home/user/Filmler/fonts'; AMBER = (255, 178, 32); GREEN = (46, 229, 157); RED = (230, 40, 48)
FB = lambda z: ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', z)
FM = lambda z: ImageFont.truetype(f'{FD}/GeistMono-Bold.ttf', z)
ease = lambda x: 0 if x <= 0 else 1 if x >= 1 else 1 - (1 - x) ** 3
L = json.load(open('lines.json'))
dur = [sf.info(f'vo/{i:02d}.wav').duration for i in range(len(L))]
start = []; t = 0.25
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
SPOKEN = {'Kiribas': 'Kiribati', 'Kiri-bass': 'Kiribati'}
def shown(i):
    s = L[i][1]
    for a, b in (('twenty-six', '26'), ('twenty-five', '25'), ('December thirtieth', 'December 30'), ('Kiribas', 'Kiribati')): s = s.replace(a, b)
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
# visuals: (line, kind, key, src_offset, focus0, focus1, frac_of_line)
VIS = [(0, 'mk', '4157', 1.5, .40, .55, .55), (0, 'g', 'g1', 0, 0, 0, .45),
       (1, 'g', 'g2', 0, 0, 0, .62), (1, 'mk', '1572', 2.0, .62, .78, .38),
       (2, 'g', 'g3', 0, 0, 0, 1),
       (3, 'g', 'g4', 0, 0, 0, .78), (3, 'mk', '4156', 3.0, .40, .62, .22),
       (4, 'mk', '4692', 2.0, .45, .65, 1),
       (5, 'g', 'g5', 0, 0, 0, 1),
       (6, 'mk', '1926', 4.0, .25, .45, 1),
       (7, 'mk', '4155', 2.0, .30, .50, 1)]
pieces = []
for n, (i, kind, key, off, f0, f1, fr) in enumerate(VIS):
    same = [v for v in VIS if v[0] == i]; k = same.index(VIS[n])
    a = (start[i] - (0.25 if i == 0 else GAP / 2)) + sum(v[6] for v in same[:k]) * (dur[i] + GAP)
    b = a + fr * (dur[i] + GAP) + (TAIL if i == len(L) - 1 and k == len(same) - 1 else 0)
    if i == 0 and k == 0: a = 0.0
    pieces.append(dict(i=i, kind=kind, key=key, off=off, f0=f0, f1=f1, ta=a, tb=b))
for p in pieces: print(f"{p['ta']:6.2f} {p['tb']-p['ta']:5.2f} {p['kind']} {p['key']}")
print('END', round(END, 2))
GM = {}; G4T = []
def render_piece(k, p):
    out = f'{B}/p{k:02d}.mp4'; nf = round(p['tb'] * FPS) - round(p['ta'] * FPS); d = nf / FPS
    if p['key'] == 'g4':   # time-warp: midnight hits each region as it is named (render is linear T 11->28)
        import glob, shutil
        fd = f'{B}/g4f'; shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{B}/g4.mp4', '-q:v', '2', f'{fd}/%04d.jpg'], check=True)
        fs = sorted(glob.glob(f'{fd}/*.jpg')); n0 = len(fs)
        kt = [p['ta'], wt(3, 'Zealand'), wt(3, 'Australia'), wt(3, 'Asia'), wt(3, 'Europe'), wt(3, 'Americas'), p['tb']]
        kT = [11.0, 11.0, 13.0, 16.0, 23.0, 27.0, 28.0]
        G4T.clear()
        with open(f'{B}/g4l.txt', 'w') as f:
            for j in range(nf):
                T = float(np.interp(p['ta'] + j / FPS, kt, kT)); G4T.append(T)
                f.write(f"file '{fs[min(n0 - 1, round((T - 11) / 17 * (n0 - 1)))]}'\nduration {1 / FPS:.6f}\n")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/g4l.txt', '-frames:v', str(nf), '-r', str(FPS), '-an', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', out], check=True)
        json.dump(G4T, open(f'{B}/g4T.json', 'w')); return out
    if p['kind'] == 'g':
        src = f"{B}/{p['key']}.mp4"; sd = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
        sp = min(1.0, sd / d)
        vf = f"setpts=PTS/{sp:.4f},fps={FPS},tpad=stop_mode=clone:stop_duration=3"
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-vf', vf, '-frames:v', str(nf), '-an', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', out], check=True)
        return out
    src = f"{B}/hd/{p['key']}.mp4"
    sd = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
    avail = sd - p['off'] - 0.1; sp = min(1.0, avail / d)
    sw = round(VH * 16 / 9 / 2) * 2; c0, c1 = p['f0'], p['f1']
    vf = (f"setpts=PTS/{sp:.4f},fps={FPS},scale={sw}:{VH}:flags=lanczos,crop={VW}:{VH}:'({sw}-{VW})*({c0}+({c1}-{c0})*min(t/{d:.3f},1))':0,"
          f"unsharp=5:5:0.6,tpad=stop_mode=clone:stop_duration=2")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', f"{p['off']:.3f}", '-i', src, '-vf', vf, '-frames:v', str(nf), '-an', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', out], check=True)
    return out
# ---------- overlay helpers ----------
def shadow(im, r=16, a=0.7):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a)))
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); o.alpha_composite(sh, (0, 6)); o.alpha_composite(im); return o
def fade(im, a):
    if a >= 1: return im
    im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * max(0, a)))); return im
def pill(text, font, fg=(255, 255, 255), bg=(6, 10, 18, 205), pad=(28, 16), dot=None):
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
def hook_img():
    im = Image.new('RGBA', (VW, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((VW / 2, 150), 'THE NEW YEAR TAKES', font=FB(92), fill=(255, 255, 255, 255), anchor='ms', stroke_width=6, stroke_fill=(0, 0, 0, 255))
    d.text((VW / 2, 390), '26 HOURS', font=FB(250), fill=AMBER + (255,), anchor='ms', stroke_width=9, stroke_fill=(0, 0, 0, 255))
    d.rectangle([VW / 2 - 170, 430, VW / 2 + 170, 442], fill=AMBER + (255,))
    d.text((VW / 2, 530), 'TO REACH EVERYONE', font=FB(92), fill=(255, 255, 255, 255), anchor='ms', stroke_width=6, stroke_fill=(0, 0, 0, 255))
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
def calendar(t, t_strike):
    im = Image.new('RGBA', (VW, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cards = [('THU', '29'), ('FRI', '30'), ('SAT', '31')]; cw, gap = 340, 50; x0 = (VW - (3 * cw + 2 * gap)) / 2
    for k, (dn, num) in enumerate(cards):
        x = x0 + k * (cw + gap); a = ease((t - t_strike + 1.2 - k * 0.15) / 0.3)
        if a <= 0: continue
        d.rounded_rectangle([x, 80, x + cw, 500], 28, fill=(250, 250, 252, int(240 * a)))
        d.rounded_rectangle([x, 80, x + cw, 190], 28, fill=RED + (int(255 * a),)); d.rectangle([x, 150, x + cw, 190], fill=RED + (int(255 * a),))
        d.text((x + cw / 2, 158), dn, font=FB(70), fill=(255, 255, 255, int(255 * a)), anchor='ms')
        d.text((x + cw / 2, 430), num, font=FB(210), fill=(20, 24, 32, int(255 * a)), anchor='ms')
    s = ease((t - t_strike) / 0.35)
    if s > 0:
        x = x0 + cw + gap; d.line([(x + 30, 470), (x + 30 + (cw - 60) * s, 470 - 360 * s)], fill=RED + (255,), width=26)
        d.line([(x + 30, 110), (x + 30 + (cw - 60) * s, 110 + 360 * s)], fill=RED + (255,), width=26)
    d.text((VW / 2, 50), 'DECEMBER 2011 · SAMOA', font=FM(56), fill=(255, 255, 255, 255), anchor='ms', stroke_width=5, stroke_fill=(0, 0, 0, 255))
    return shadow(im, 18)
def endcard(a):
    im = Image.new('RGBA', (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, VW, VH], fill=(0, 0, 0, int(120 * a)))
    d.text((VW / 2, 980), '2027', font=FB(260), fill=AMBER + (int(255 * a),), anchor='ms', stroke_width=9, stroke_fill=(0, 0, 0, int(255 * a)))
    d.text((VW / 2, 1110), 'WHERE WILL YOU BE?', font=FB(100), fill=(255, 255, 255, int(255 * a)), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, int(255 * a)))
    d.rounded_rectangle([VW / 2 - 560, 1260, VW / 2 + 560, 1420], 80, fill=(214, 28, 36, int(255 * a)))
    d.text((VW / 2, 1342), 'SUBSCRIBE', font=FB(84), fill=(255, 255, 255, int(255 * a)), anchor='mm')
    d.text((VW / 2, 1500), 'STRANGER THAN YOU THINK. ALL REAL.', font=FM(40), fill=(235, 240, 250, int(255 * a)), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))
    return im
def gmeta(key, t, p):
    if key not in GM: GM[key] = json.load(open(f'{B}/{key}.json'))
    ms = GM[key]; d = p['tb'] - p['ta']; src_d = len(ms) / FPS; sp = min(1.0, src_d / d)
    k = min(len(ms) - 1, int((t - p['ta']) * sp * FPS)); return ms[k]
def put(im, o, cx, y): im.alpha_composite(o, (int(cx - o.width / 2), int(y)))
def path_pts(pts, m):
    out = []
    for la, lo in pts:
        x, y, v = G.proj(la, lo, m['lat0'], m['lon0'], m['roll'], m['cx'], m['cy'], m['R']); out.append((x, y, v))
    return out
def dense(pts, step=1.0):
    o = []
    for (a0, b0), (a1, b1) in zip(pts, pts[1:]):
        n = max(2, int(max(abs(a1 - a0), abs(b1 - b0)) / step))
        o += [(a0 + (a1 - a0) * k / n, b0 + (b1 - b0) * k / n) for k in range(n)]
    return o + [pts[-1]]
def polyline(d, pts, m, col, w):
    pp = path_pts(dense(pts), m)
    for (x0, y0, v0), (x1, y1, v1) in zip(pp, pp[1:]):
        if v0 and v1: d.line([(x0, y0), (x1, y1)], fill=col, width=w)
def pin(d, im, m, lat, lon, a, col, t, r0=13):
    x, y, vis = G.proj(lat, lon, m['lat0'], m['lon0'], m['roll'], m['cx'], m['cy'], m['R'])
    if not vis or a <= 0: return x, y
    r = r0 + 6 * math.sin(t * 6); d.ellipse([x - r - 16, y - r - 16, x + r + 16, y + r + 16], outline=col + (int(200 * a),), width=5)
    d.ellipse([x - r0, y - r0, x + r0, y + r0], fill=col + (int(255 * a),)); return x, y
# date line (lon in 0..360 space so the Pacific bends interpolate cleanly); Kiribati bend animates in 1995
def dateline(k):
    kb = 180 + 30 * k   # Line Islands bend reaches ~150W
    return [(85, 180), (75, 180), (68.2, 191), (65.5, 191), (53, 170), (48, 180), (10, 180), (8, kb), (-8, kb), (-10, 180 + 8 * k),
            (-12, 188.5), (-16, 188.5), (-20, 180), (-44, 184), (-51, 180), (-80, 180)]
REG = [('zealand', 'NEW ZEALAND'), ('australia', 'AUSTRALIA'), ('asia', 'ASIA'), ('europe', 'EUROPE'), ('americas', 'THE AMERICAS')]
def annotate(im, p, t):
    i = p['i']; d = ImageDraw.Draw(im, 'RGBA'); a_in = ease((t - p['ta'] - 0.25) / 0.4)
    k = p['key']
    if k == 'g1':
        put(im, fade(pill('DEC 31 → JAN 1', FM(58), fg=AMBER), a_in), VW / 2, 360)
    elif k == 'g2':
        m = gmeta('g2', t, p); x, y = pin(d, im, m, 1.87, -157.4, a_in, AMBER, t)
        put(im, fade(pill('KIRITIMATI, KIRIBATI', FB(70), dot=AMBER), a_in), VW / 2, 330)
        b = ease((t - wt(1, 'first') + 0.1) / 0.35)
        if b > 0: put(im, fade(pill('FIRST INTO THE NEW YEAR', FM(52), fg=GREEN), b), VW / 2, 460)
        c = ease((t - wt(1, 'Pacific') + 0.1) / 0.35)
        if c > 0: put(im, fade(pill('MIDNIGHT = 10:00 UTC, DEC 31', FM(48)), c), VW / 2, 575)
    elif k == 'g3':
        m = gmeta('g3', t, p); kk = ease((t - wt(2, 'bent')) / 1.2)
        polyline(d, [(la, lo) for la, lo in dateline(kk)], m, AMBER + (255,), 9)
        for la, lo, nm in ((1.35, 173.0, ''), (1.87, -157.4, ''), (-4.2, -172.0, '')): pin(d, im, m, la, lo, a_in, GREEN, t, 10)
        put(im, fade(pill('INTERNATIONAL DATE LINE', FM(54), fg=AMBER), a_in), VW / 2, 330)
        b = ease((t - wt(2, '1995') + 0.1) / 0.35)
        if b > 0: put(im, fade(pill('1995', FB(120), fg=GREEN), b), VW / 2, 450)
        c = ease((t - wt(2, 'whole') + 0.1) / 0.35)
        if c > 0: put(im, fade(pill('KIRIBATI · ONE COUNTRY, ONE DATE', FM(46), fg=GREEN), c), VW / 2, int(m['cy'] + m['R'] * 0.62))
    elif k == 'g4':
        TT = json.load(open(f'{B}/g4T.json')); T = TT[min(len(TT) - 1, max(0, round(t * FPS) - round(p['ta'] * FPS)))]
        m = dict(lat0=22, lon0=-15 * T - 30, roll=0, cx=VW / 2, cy=VH * 0.47, R=640, T=T); lm = -15 * T
        pts = [(la, lm) for la in range(-75, 81, 2)]; pp = path_pts(pts, m)
        for w, al in ((26, 60), (12, 140), (5, 255)):
            for (x0, y0, v0), (x1, y1, v1) in zip(pp, pp[1:]):
                if v0 and v1: d.line([(x0, y0), (x1, y1)], fill=AMBER + (al,), width=w)
        top = [q for q in pp if q[2]]
        if top:
            x, y, _ = top[-1]; ch = pill('00:00', FB(64), fg=AMBER); im.alpha_composite(ch, (int(x - ch.width / 2), int(y - 130)))
        cur = None
        for key, lab in REG:
            if t >= wt(3, key) - 0.05: cur = (key, lab)
        if cur:
            b = ease((t - wt(3, cur[0]) + 0.05) / 0.25); put(im, fade(pill(cur[1], FB(84), dot=AMBER), b), VW / 2, 330)
    elif k == '4692':
        put(im, calendar(t, wt(4, 'deleted')), VW / 2, 300)
        c = ease((t - wt(4, 'never') + 0.1) / 0.35)
        if c > 0: put(im, fade(pill('DECEMBER 30, 2011 NEVER HAPPENED', FM(46), fg=AMBER), c), VW / 2, 900)
    elif k == 'g5':
        m = gmeta('g5', t, p)
        polyline(d, [(-5, 186.5), (-12, 188.5), (-16, 188.5), (-20, 180)], m, AMBER + (255,), 9)
        x1, y1 = pin(d, im, m, -13.83, -171.76, a_in, GREEN, t, 11); x2, y2 = pin(d, im, m, -14.28, -170.70, a_in, AMBER, t, 11)
        put(im, fade(pill('SAMOA · UTC+13', FM(48), dot=GREEN), a_in), VW / 2 - 280, 330)
        put(im, fade(pill('AMERICAN SAMOA · UTC−11', FM(48), dot=AMBER), ease((t - wt(5, 'American') + 0.1) / 0.35)), VW / 2 + 160, 450)
        b = ease((t - wt(5, 'last') + 0.1) / 0.35)
        if b > 0: put(im, fade(pill('LAST INHABITED PLACE INTO THE NEW YEAR', FM(42), fg=AMBER), b), VW / 2, 570)
        c = ease((t - wt(5, '25') + 0.1) / 0.35)
        if c > 0: put(im, fade(pill('+25 HOURS', FB(130), fg=AMBER), c), VW / 2, int(m['cy'] + 380))
    elif k == '1926':
        put(im, fade(pill('BAKER & HOWLAND ISLANDS', FB(70), dot=AMBER), a_in), VW / 2, 330)
        b = ease((t - wt(6, 'nobody') + 0.1) / 0.35)
        if b > 0: put(im, fade(pill('UNINHABITED · +26 HOURS', FM(52), fg=GREEN), b), VW / 2, 460)
def compose(fr, t):
    im = Image.fromarray(fr).convert('RGBA')
    fi = round(t * FPS); pc = [p for p in pieces if round(p['ta'] * FPS) <= fi < round(p['tb'] * FPS)]; pc = pc[-1] if pc else pieces[-1]
    if t < 2.9: im.alpha_composite(fade(HOOK, 1 if t < 2.6 else (2.9 - t) / 0.3), (0, 200))
    else: annotate(im, pc, t)
    if t < END - TAIL + 0.1:
        for ch in caps:
            if ch[0][1] - 0.08 <= t < ch[-1][2] + 0.15: im.alpha_composite(cap_img(ch, t), (0, 1760)); break
    else: im.alpha_composite(endcard(ease((t - (END - TAIL + 0.1)) / 0.4)))
    return np.asarray(im.convert('RGB'))
if __name__ == '__main__':
    HOOK = hook_img(); PREV = os.environ.get('PREVIEW')
    if os.environ.get('PIECES') != '0':
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(3) as ex: files = list(ex.map(lambda kp: render_piece(*kp), enumerate(pieces)))
        open(f'{B}/l.txt', 'w').write(''.join(f"file '{f}'\n" for f in files))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/l.txt', '-c', 'copy', f'{B}/base.mp4'], check=True)
    if PREV:
        for tt in [float(x) for x in PREV.split(',')]:
            fr = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{tt:.3f}', '-i', f'{B}/base.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            Image.fromarray(compose(np.frombuffer(fr, np.uint8).reshape(VH, VW, 3), tt)).resize((540, 960)).save(f'{B}/prev_{tt:05.2f}.jpg', quality=88)
        sys.exit()
    sr = 48000; vo = np.zeros(int(END * sr) + sr, np.float32)
    for i in range(len(L)):
        a, s_ = sf.read(f'vo/{i:02d}.wav', dtype='float32'); k = int(start[i] * sr); vo[k:k + len(a)] += a
    sf.write(f'{B}/vo_full.wav', vo[:int(END * sr)], sr)
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{B}/base.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', f'{B}/ov.mp4'], stdin=subprocess.PIPE)
    n = 0; fs = VW * VH * 3; NF = round(END * FPS)
    while n < NF:
        buf = dec.stdout.read(fs)
        if len(buf) < fs: break
        enc.stdin.write(compose(np.frombuffer(buf, np.uint8).reshape(VH, VW, 3), n / FPS).tobytes()); n += 1
    enc.stdin.close(); enc.wait(); print('frames', n, 'END', END)
