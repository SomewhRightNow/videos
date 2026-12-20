# The World Amazes — night1 'The Longest Night' vertical Short (1440x2560, 30 fps). Moving footage only:
# Mixkit clips (full-screen 9:16 crops) + own NASA-texture globe renders (globe_shots.py). Word captions, hook on frame 0,
# labels over moving video, end card. python3 short.py [PREVIEW=t,t]
import os, sys, json, math, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P); sys.path.insert(0, P)
import globe_shots as G
B = '/dev/shm/night1'; VW, VH, FPS = 1440, 2560, 30; GAP, TAIL = 0.2, 2.8
FD = '/home/user/Filmler/fonts'; AMBER = (255, 178, 32); GREEN = (46, 229, 157)
FB = lambda z: ImageFont.truetype(f'{FD}/Outfit-Bold.ttf', z)
FM = lambda z: ImageFont.truetype(f'{FD}/GeistMono-Bold.ttf', z)
ease = lambda x: 0 if x <= 0 else 1 if x >= 1 else 1 - (1 - x) ** 3
L = json.load(open('lines.json'))
# ---------- timeline ----------
dur = [sf.info(f'vo/{i:02d}.wav').duration for i in range(len(L))]
start = []; t = 0.25
for d in dur: start.append(t); t += d + GAP
END = t + TAIL
# ---------- word timings (whisper words if they match, else proportional) ----------
WJ = f'{B}/words.json'
if not os.path.exists(WJ):
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8'); W = {}
    for i in range(len(L)):
        a, sr = sf.read(f'vo/{i:02d}.wav'); a16 = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
        W[i] = [(w.word.strip(), w.start, w.end) for s in m.transcribe(a16, language='en', word_timestamps=True)[0] for w in s.words]
    json.dump(W, open(WJ, 'w'))
W = {int(k): v for k, v in json.load(open(WJ)).items()}
SHOW = {2: L[2][1].replace('Oot-kee-ahg-vik', 'Utqiaġvik').replace('November eighteenth', 'November 18'), 3: L[3][1].replace('sixty-five', '65'),
        5: L[5][1].replace('twenty-three', '23'), 9: L[9][1].replace('sixty-five', '65')}
def words(i): return (SHOW.get(i) or L[i][1]).split()
def wt(i, key):   # global time of first word containing key
    ws = words(i); tm = times(i)
    for x, tt in zip(ws, tm):
        if key.lower() in x.lower(): return start[i] + tt[0]
    return start[i]
def times(i):
    ws = words(i); ww = W.get(i, [])
    if len(ww) == len(ws): return [(x[1], x[2]) for x in ww]
    a0, a1 = (ww[0][1], ww[-1][2]) if ww else (0, dur[i]); tot = sum(len(x) + 1 for x in ws); acc = 0; tm = []
    for x in ws: b0 = a0 + (a1 - a0) * acc / tot; acc += len(x) + 1; tm.append((b0, a0 + (a1 - a0) * acc / tot))
    return tm
caps = []
for i in range(len(L)):
    ch = []
    for x, tt in zip(words(i), times(i)):
        ch.append((x, start[i] + tt[0], start[i] + tt[1]))
        if len(ch) == 3 or len(' '.join(c[0] for c in ch)) > 15 or x[-1] in '.?!,': caps.append(ch); ch = []
    if ch: caps.append(ch)
# ---------- visuals: (line, kind, key, src_offset, focus0, focus1, frac_of_line) ----------
VIS = [(0, 'mk', '4034', 0.0, .45, .55, 1), (1, 'mk', '27776', 3.0, .40, .60, 1), (2, 'g', 'g1', 0, 0, 0, 1),
       (3, 'mk', '27439', 6.0, .5, .5, 1), (4, 'mk', '4357', 0.0, .55, .45, 1), (5, 'g', 'g2', 0, 0, 0, 1),
       (6, 'g', 'g3', 0, 0, 0, 1), (7, 'g', 'g4', 0, 0, 0, .5), (7, 'mk', '21291', 4.0, .80, .86, .5),
       (8, 'mk', '13069', 0.0, .62, .66, 1), (9, 'mk', '4035', 0.0, .40, .60, 1)]
pieces = []
for n, (i, kind, key, off, f0, f1, fr) in enumerate(VIS):
    same = [v for v in VIS if v[0] == i]; k = same.index(VIS[n])
    a = (start[i] - (0.25 if i == 0 else GAP / 2)) + sum(v[6] for v in same[:k]) * (dur[i] + GAP)
    b = a + fr * (dur[i] + GAP) + (TAIL if i == len(L) - 1 else 0)
    if i == 0: a = 0.0
    pieces.append(dict(i=i, kind=kind, key=key, off=off, f0=f0, f1=f1, ta=a, tb=b))
for p in pieces: print(f"{p['ta']:6.2f} {p['tb']-p['ta']:5.2f} {p['kind']} {p['key']}")
print('END', round(END, 2))
GM = {}
def render_piece(k, p):
    out = f'{B}/p{k:02d}.mp4'; nf = round(p['tb'] * FPS) - round(p['ta'] * FPS); d = nf / FPS
    if p['kind'] == 'g':
        src = f"{B}/{p['key']}.mp4"; sd = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
        sp = min(1.0, sd / d)   # stretch a short render to fill the line
        vf = f"setpts=PTS/{sp:.4f},fps={FPS},tpad=stop_mode=clone:stop_duration=3"
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-vf', vf, '-frames:v', str(nf), '-an', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', out], check=True)
        return out
    src = f"{B}/hd/{p['key']}.mp4"
    sd = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
    avail = sd - p['off'] - 0.1; sp = min(1.0, avail / d)   # slow down slightly if the clip is short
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
def pill(text, font, fg=(255, 255, 255), bg=(6, 10, 18, 200), pad=(28, 16), dot=None):
    d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8))); bb = d0.textbbox((0, 0), text, font=font)
    w = bb[2] - bb[0] + pad[0] * 2 + (34 if dot else 0); h = font.size + pad[1] * 2
    im = Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 14, fill=bg); x = pad[0]
    if dot: d.ellipse([x, h / 2 - 9, x + 18, h / 2 + 9], fill=dot + (255,)); x += 34
    d.text((x - bb[0], pad[1] - bb[1] + (font.size - (bb[3] - bb[1])) / 2), text, font=font, fill=fg + (255,))
    for c in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):   # green corner ticks (channel look)
        sx = 1 if c[0] == 0 else -1; sy = 1 if c[1] == 0 else -1
        d.line([c, (c[0] + 26 * sx, c[1])], fill=GREEN + (255,), width=5); d.line([c, (c[0], c[1] + 26 * sy)], fill=GREEN + (255,), width=5)
    return im
def hook_img():
    im = Image.new('RGBA', (VW, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((VW / 2, 200), 'THE LONGEST NIGHT', font=FB(128), fill=(255, 255, 255, 255), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, 255))
    d.text((VW / 2, 350), 'STARTS TOMORROW', font=FB(106), fill=AMBER + (255,), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, 255))
    d.rectangle([VW / 2 - 150, 395, VW / 2 + 150, 407], fill=AMBER + (255,))
    d.text((VW / 2, 480), 'DEC 21 · 20:50 UTC', font=FM(54), fill=(235, 240, 250, 255), anchor='ms', stroke_width=5, stroke_fill=(0, 0, 0, 255))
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
def big65():
    im = Image.new('RGBA', (VW, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((VW / 2, 470), '65', font=FB(470), fill=(255, 255, 255, 255), anchor='ms', stroke_width=8, stroke_fill=(0, 0, 0, 255))
    d.text((VW / 2, 600), 'DAYS', font=FB(150), fill=GREEN + (255,), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, 255))
    d.text((VW / 2, 700), 'WITHOUT A SUNRISE', font=FM(64), fill=(235, 240, 250, 255), anchor='ms', stroke_width=5, stroke_fill=(0, 0, 0, 255))
    return shadow(im, 20)
def endcard(a):
    im = Image.new('RGBA', (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, VW, VH], fill=(0, 0, 0, int(120 * a)))
    d.text((VW / 2, 980), '65 DAYS', font=FB(190), fill=(255, 255, 255, int(255 * a)), anchor='ms', stroke_width=8, stroke_fill=(0, 0, 0, int(255 * a)))
    d.text((VW / 2, 1110), 'WITHOUT THE SUN?', font=FB(104), fill=AMBER + (int(255 * a),), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, int(255 * a)))
    d.rounded_rectangle([VW / 2 - 560, 1260, VW / 2 + 560, 1420], 80, fill=(214, 28, 36, int(255 * a)))
    d.text((VW / 2, 1342), 'SUBSCRIBE', font=FB(84), fill=(255, 255, 255, int(255 * a)), anchor='mm')
    d.text((VW / 2, 1500), 'STRANGER THAN YOU THINK. ALL REAL.', font=FM(40), fill=(235, 240, 250, int(255 * a)), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))
    return im
# ---------- per-frame globe annotations ----------
def gmeta(key, t, p):
    if key not in GM: GM[key] = json.load(open(f'{B}/{key}.json'))
    ms = GM[key]; d = p['tb'] - p['ta']; src_d = len(ms) / FPS; sp = min(1.0, src_d / d)
    k = min(len(ms) - 1, int((t - p['ta']) * sp * FPS)); return ms[k]
def put(im, o, cx, y): im.alpha_composite(o, (int(cx - o.width / 2), int(y)))
def annotate(im, p, t):
    i = p['i']; d = ImageDraw.Draw(im, 'RGBA'); a_in = ease((t - p['ta'] - 0.25) / 0.4)
    if p['key'] == 'g1':
        m = gmeta('g1', t, p); x, y, vis = G.proj(71.29, -156.79, m['lat0'], m['lon0'], m['roll'], m['cx'], m['cy'], m['R'])
        if vis:
            r = 14 + 6 * math.sin(t * 6); d.ellipse([x - r - 16, y - r - 16, x + r + 16, y + r + 16], outline=AMBER + (int(200 * a_in),), width=5)
            d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=AMBER + (int(255 * a_in),))
            lab = fade(pill('UTQIAĠVIK, ALASKA', FB(70), dot=AMBER), a_in); put(im, lab, VW / 2, 330)
        b = ease((t - wt(2, 'November') + 0.1) / 0.35)
        if b > 0: put(im, fade(pill('LAST SUNSET · NOV 18', FM(54), fg=AMBER), b), VW / 2, 460)
        c = ease((t - wt(2, 'January') + 0.1) / 0.35)
        if c > 0: put(im, fade(pill('NEXT SUNRISE · LATE JAN', FM(54), fg=GREEN), c), VW / 2, 575)
    elif p['key'] == '27439':
        put(im, fade(BIG65, min(a_in, ease((p['tb'] - t) / 0.25))), VW / 2, 260)
    elif p['key'] == '4357':
        b = ease((t - wt(4, 'midday') + 0.1) / 0.35)
        if b > 0: put(im, fade(pill('MIDDAY · A FEW HOURS OF TWILIGHT', FM(50)), b), VW / 2, 420)
    elif p['key'] == 'g2':
        m = gmeta('g2', t, p); nx, ny, _ = G.proj(90, 0, m['lat0'], m['lon0'], m['roll'], m['cx'], m['cy'], m['R'])
        sx, sy, _ = G.proj(-90, 0, m['lat0'], m['lon0'], m['roll'], m['cx'], m['cy'], m['R'])
        cx, cy = m['cx'], m['cy']; ux, uy = nx - cx, ny - cy; nrm = math.hypot(ux, uy); ux, uy = ux / nrm, uy / nrm; R = m['R']
        e = ease((t - p['ta'] - 0.2) / 0.6); ln = R * 1.32 * e
        for k in range(0, 40):   # dashed vertical reference
            if k % 2 == 0:
                y0 = cy - R * 1.32 + k * R * 2.64 / 40; d.line([(cx, y0), (cx, y0 + R * 2.64 / 40)], fill=(200, 210, 230, int(150 * e)), width=4)
        d.line([(cx - ux * ln, cy - uy * ln), (cx + ux * ln, cy + uy * ln)], fill=AMBER + (int(255 * e),), width=10)
        f = ease((t - wt(5, '23') + 0.1) / 0.35)
        if f > 0:
            ang0 = -90; ang1 = -90 + math.degrees(math.atan2(uy, ux)) + 90
            d.arc([cx - R * 1.15, cy - R * 1.15, cx + R * 1.15, cy + R * 1.15], min(ang0, ang1), max(ang0, ang1), fill=GREEN + (int(255 * f),), width=8)
            put(im, fade(pill('23.4°', FB(96), fg=GREEN), f), VW / 2, cy - R - 330)
        lab = fade(pill("EARTH'S AXIS", FM(48), fg=AMBER), e); im.alpha_composite(lab, (int(cx + ux * ln - lab.width / 2), int(cy + uy * ln - 120)))
        sun = fade(pill('SUNLIGHT  →', FM(48)), e); im.alpha_composite(sun, (VW - sun.width - 60, int(cy + R + 260)))
    elif p['key'] == 'g3':
        m = gmeta('g3', t, p); x, y, vis = G.proj(90, 0, m['lat0'], m['lon0'], m['roll'], m['cx'], m['cy'], m['R'])
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(255, 255, 255, int(255 * a_in)))
        put(im, fade(pill('NORTH POLE · NO SUN', FM(52), dot=(120, 140, 170)), a_in), VW / 2, 360)
        b = ease((t - wt(6, 'tomorrow') + 0.1) / 0.35)
        if b > 0: put(im, fade(pill('DEC 21 · 20:50 UTC', FB(74), fg=AMBER), b), VW / 2, 480)
    elif p['key'] == 'g4':
        m = gmeta('g4', t, p); x, y, vis = G.proj(-90, 0, m['lat0'], m['lon0'], m['roll'], m['cx'], m['cy'], m['R'])
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=AMBER + (int(255 * a_in),))
        put(im, fade(pill('SOUTH POLE · SUN ALL DAY', FM(52), dot=AMBER), a_in), VW / 2, 360)
    elif p['key'] == '21291':
        put(im, fade(pill('ANTARCTICA · 24-HOUR DAYLIGHT', FM(52), fg=AMBER), a_in), VW / 2, 360)
    elif p['key'] == '13069':
        b = ease((t - wt(8, 'few') + 0.1) / 0.35)
        if b > 0: put(im, fade(pill('+ A FEW SECONDS OF LIGHT A DAY', FM(50), fg=GREEN), b), VW / 2, 420)
def compose(fr, t):
    im = Image.fromarray(fr).convert('RGBA')
    pc = [p for p in pieces if p['ta'] <= t < p['tb'] + 1e-6]; pc = pc[-1] if pc else pieces[-1]
    if t < 2.9:   # hook: full strength from frame 0 (cover)
        im.alpha_composite(fade(HOOK, 1 if t < 2.6 else (2.9 - t) / 0.3), (0, 180))
    else: annotate(im, pc, t)
    if t < END - TAIL + 0.1:
        for ch in caps:
            if ch[0][1] - 0.08 <= t < ch[-1][2] + 0.15: im.alpha_composite(cap_img(ch, t), (0, 1760)); break
    else:
        im.alpha_composite(endcard(ease((t - (END - TAIL + 0.1)) / 0.4)))
    return np.asarray(im.convert('RGB'))
if __name__ == '__main__':
    HOOK = hook_img(); BIG65 = big65()
    PREV = os.environ.get('PREVIEW')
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
    # voice track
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
