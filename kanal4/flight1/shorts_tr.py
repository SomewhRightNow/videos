# TURKISH version (shorts_tr.py, generated from shorts.py 20.12): TR dub lines (dub_gpu/dub/tr), TR captions/hook/cards.
# flight1 v3 -> vertical Shorts (1440x2560, 30 fps). Same VO lines as the long video, re-cut tighter (0.22 s gaps),
# full-screen 9:16 crops of the same footage (per-clip focus / pan), vertical globes, vertical graphics, word captions,
# hook title on frame 0 (IG/TikTok cover), 'FULL STORY ON OUR CHANNEL' tail. python3 shorts.py A|B|C [PREVIEW=t,t]
import os, sys, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P); sys.path.insert(0, P)
import film3 as F, globe as G
VW, VH, FPS = 1440, 2560, 30
GAP, TAIL = 0.22, 2.4
SH = {'A': dict(lines=[0, 8, 9, 10, 11, 12], hook=('YOLCULARIN', 'HİÇ GÖRMEDİĞİ ODA'), name='hidden_room'),
      'B': dict(lines=[13, 14, 15, 16], hook=('PİLOTLAR NEDEN', 'AYNI YEMEĞİ YEMEZ?'), name='meal_rule'),
      'C': dict(lines=[21, 22, 23, 24, 25], hook=('22 SAAT', 'HİÇ İNMEDEN?'), name='22_hours')}
import re as _re
TRX = {'15,300': '15.300', '18.5': '18,5', 'H': 'SA', 'KM': 'KM', 'BUNKS': 'RANZA', 'MEALS': 'YEMEK', 'DIFFERENT': 'FARKLI', 'UP TO 8': 'EN FAZLA 8',
       'UP TO 22': 'EN FAZLA 22', '+ 1 SEAT  ·  NO WINDOW': '+ 1 KOLTUK  ·  PENCERE YOK', 'CABIN CREW REST · REAR CABIN': 'KABİN EKİBİ ODASI · ARKA KABİN',
       'CAPTAIN ≠ FIRST OFFICER': 'KAPTAN ≠ İKİNCİ PİLOT', 'WHEELS DOWN · NEW YORK JFK': 'İNİŞ · NEW YORK JFK',
       'SYDNEY → LONDON · FROM OCT 2027': 'SİDNEY → LONDRA · EKİM 2027', 'EXTRA FUEL TANK': 'EK YAKIT DEPOSU',
       'THE MEAL RULE': 'YEMEK KURALI', 'CAPTAIN': 'KAPTAN', 'FIRST OFFICER': 'İKİNCİ PİLOT', 'MEAL A': 'YEMEK A', 'MEAL B': 'YEMEK B',
       'PASTA': 'MAKARNA', 'CHICKEN': 'TAVUK', 'AIRLINE POLICY · NOT A LAW': 'HAVAYOLU KURALI · YASA DEĞİL', "TODAY'S LONGEST": 'BUGÜNÜN EN UZUNU',
       '18.5 H': '18,5 SA', 'BUT NOT FOR LONG': 'AMA UZUN SÜRMEYECEK', 'FULL STORY': 'TAMAMI', 'ON OUR CHANNEL': 'KANALIMIZDA', 'SUBSCRIBE': 'ABONE OL',
       'STRANGER THAN YOU THINK. ALL REAL.': 'SANDIĞINDAN DAHA TUHAF. HEPSİ GERÇEK.'}
def _tx(t):
    if isinstance(t, str):
        if t in TRX: return TRX[t]
        if _re.fullmatch(r'\+?[\d,]+', t): return t.replace(',', '.')
    return t
_otext, _olen = ImageDraw.ImageDraw.text, ImageDraw.ImageDraw.textlength
ImageDraw.ImageDraw.text = lambda self, xy, text, *a, **k: _otext(self, xy, _tx(text), *a, **k)
ImageDraw.ImageDraw.textlength = lambda self, text, *a, **k: _olen(self, _tx(text), *a, **k)
def tr_upper(x): return x.replace('i', 'İ').replace('ı', 'I').upper()
FOCUS = {'a06': (0.50, 0.55), 'a02': (0.40, 0.42), 'n02': (0.5, 0.5), 'a01': (0.32, 0.45), 'n03': (0.55, 0.55), 'a17': (0.45, 0.45),
         '6758': (0.35, 0.38), 'a11': (0.5, 0.5), '21692': (0.5, 0.5), 'a07': (0.52, 0.52), 'a09': (0.36, 0.44), '4368': (0.5, 0.5),
         'n01': (0.52, 0.52), 'a03': (0.28, 0.74), 'a13': (0.55, 0.75), '2684': (0.6, 0.6), '46128': (0.45, 0.45), '3099': (0.6, 0.6),
         '6933': (0.5, 0.5), '7142': (0.48, 0.48), '7030': (0.33, 0.38), '28000': (0.5, 0.5)}
key = sys.argv[1]; cfg = SH[key]; B = f'build/short_{key}_tr'; os.makedirs(B, exist_ok=True)
OUT = f"out/short_{key}_{cfg['name']}_TR.mp4"

# ---------- timeline: short time <-> global long-film time ----------
win = []; t = 0.0
for n, i in enumerate(cfg['lines']):
    ga = F.start[i] - 0.1; gb = F.start[i] + F.dur[i] + GAP + (TAIL if n == len(cfg['lines']) - 1 else 0)
    win.append(dict(i=i, ga=ga, gb=gb, ta=t, tb=t + gb - ga, vo=t + 0.1)); t += gb - ga
END = t
def seg_of(i): return [s for s in F.segs if s['i'] <= i][-1]
def g2s(g, w): return w['ta'] + g - w['ga']

# ---------- base pieces ----------
pieces = []   # dict(kind, key, off, dur, ta, gfx, seg, x0)
for n, w in enumerate(win):
    s = seg_of(w['i']); last = n == len(win) - 1
    if s['v'][0] == 'globe':
        pieces.append(dict(kind='g', key=s['v'][1], seg=s, ga=w['ga'], dur=w['gb'] - w['ga'], ta=w['ta'])); continue
    ps = [dict(p) for p in s['parts']]
    if last: ps[-1]['t1'] += TAIL + 1
    cur = []
    for p in ps:
        a, b = max(p['t0'], w['ga']), min(p['t1'], w['gb'])
        if b - a <= 0.01: continue
        cur.append(dict(kind=p['kind'], key=p['key'], off=(p['off'] if p['kind'] == 's' else 0) + (a - p['t0']), dur=b - a, ta=g2s(a, w),
                        gfx=s['v'][0] == 'gfx', seg=s, ga=a))
    while len(cur) > 1 and cur[0]['dur'] < 0.45:   # sliver at window start -> give it to the next piece
        d = cur[0]['dur']; cur[1]['off'] = max(0, cur[1]['off'] - d); cur[1]['dur'] += d; cur[1]['ta'] -= d; cur[1]['ga'] -= d; cur.pop(0)
    while len(cur) > 1 and cur[-1]['dur'] < 0.45:
        cur[-2]['dur'] += cur[-1]['dur']; cur.pop()
    pieces += cur
for p in pieces: print(f"{p['ta']:6.2f} {p['dur']:5.2f} {p['kind']} {p['key']}")
print('END', round(END, 2))

def vglobe(name, x):
    lerp = lambda a, b, u: a + (b - a) * u; sm, ease = F.sm, F.ease; cx, cy = VW / 2, VH * 0.47
    if name == 'g1':
        p = ease((x - 0.08) / 0.8); return G.frame(VW, VH, lerp(18, 42, sm(x)), lerp(118, 175, sm(x)), lerp(560, 640, sm(x)) * 0.95, cx, cy, [(F.R1, p, F.AMBER)], F.PINS1)
    if name == 'g3':
        p = ease((x - 0.05) / 0.85)
        return G.frame(VW, VH, lerp(-5, 30, sm(x)), lerp(125, 60, sm(x)), 610, cx, cy, [(F.R1, 1, (120, 150, 190)), (F.R2, p, F.AMBER)], F.PINS2)
    co = lerp(80, 45, sm(min(x, 1))) - 70 * max(0, x - 1)
    return G.frame(VW, VH, lerp(30, 24, min(x, 1)), co, lerp(640, 520, sm(min(x, 1))), cx, cy, [(F.R1, 1, F.AMBER), (F.R2, 1, F.AMBER)], F.PINS1 + F.PINS2)

def render_piece(k, p):
    out = f'{B}/p{k:02d}.mp4'; nf = round((p['ta'] + p['dur']) * FPS) - round(p['ta'] * FPS)
    if p['kind'] == 'g':
        pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        s = p['seg']; L = s['t1'] - s['t0']
        for f in range(nf): pr.stdin.write(np.asarray(vglobe(p['key'], (p['ga'] + f / FPS - s['t0']) / L).convert('RGB')).tobytes())
        pr.stdin.close(); pr.wait(); return out
    c0, c1 = FOCUS.get(p['key'], (0.5, 0.5)); d = p['dur']
    src = ['-ss', f"{p['off']:.3f}", '-i', f"stock/hd/{p['key']}.mp4"] if p['kind'] == 's' else \
          ['-framerate', '16', '-start_number', str(int(p['off'] * 16) + 1), '-i', f"hd/out/clips/{p['key']}/f_%03d.jpg"]
    sw = round(VH * 16 / 9 / 2) * 2
    vf = (f"fps={FPS},scale={sw}:{VH}:flags=lanczos,crop={VW}:{VH}:'({sw}-{VW})*({c0}+({c1}-{c0})*min(t/{d:.3f},1))':0,"
          f"unsharp=5:5:0.7,tpad=stop_mode=clone:stop_duration=2")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *src, '-vf', vf, '-frames:v', str(nf), '-an', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', out], check=True)
    return out

# ---------- overlays ----------
FB, FM, FMR = F.FB, F.FM, F.FMR; AMBER = F.AMBER; ease = F.ease
def hook_img():
    a, b = cfg['hook']; im = Image.new('RGBA', (VW, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fa = FB(150); fb = FB(104)
    while d.textlength(b, font=fb) > VW - 140: fb = FB(fb.size - 4)
    for xy, txt, f, c in (((VW / 2, 190), a, fa, (255, 255, 255)), ((VW / 2, 340), b, fb, AMBER)):
        d.text(xy, txt, font=f, fill=c + (255,), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, 255))
    d.rectangle([VW / 2 - 140, 385, VW / 2 + 140, 397], fill=AMBER + (255,))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.7)))
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); o.alpha_composite(sh, (0, 8)); o.alpha_composite(im); return o
import soundfile as sf
TRL = [l.strip() for l in open('dub/lines_tr.txt', encoding='utf-8') if l.strip()]
SRA = 48000; TRA = {}   # i -> (audio48k, place_t, voiced_t0, voiced_t1)
def _tempo(a, f):
    sf.write('/dev/shm/_t.wav', a, SRA)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '/dev/shm/_t.wav', '-af', f'atempo={f:.4f}', '/dev/shm/_t2.wav'], check=True)
    return sf.read('/dev/shm/_t2.wav', dtype='float32')[0]
for n, w in enumerate(win):
    i = w['i']; a, r = sf.read(f'dub_gpu/dub/tr/{i:02d}.wav', dtype='float32'); a = a if a.ndim == 1 else a.mean(1)
    a = np.interp(np.arange(0, len(a), r / SRA), np.arange(len(a)), a).astype(np.float32)
    place = F.start[i] - w['ga'] + w['ta']
    room = (win[n + 1]['ta'] + 0.1 - 0.12 - place) if n + 1 < len(win) else (w['tb'] - TAIL + 1.0 - place)
    f = len(a) / SRA / room
    if f > 1.0: a = _tempo(a, min(f, 1.25)); print('tempo', i, round(f, 3))
    nz = np.where(np.abs(a) > 0.01)[0]; TRA[i] = (a, place, place + nz[0] / SRA, place + nz[-1] / SRA)
caps = []   # (t0, t1, [words], [(w_t0, w_t1)])
for w in win:
    i = w['i']; words = TRL[i].replace('J F K', 'JFK').split()
    _, _, a0, a1 = TRA[i]; wt_ = [len(x) + 1 + (5 if x[-1] in '.?!,' else 0) for x in words]; tot = sum(wt_); acc = 0; tm = []
    for x, q in zip(words, wt_): b0 = a0 + (a1 - a0) * acc / tot; acc += q; tm.append((b0, a0 + (a1 - a0) * (acc - (5 if x[-1] in '.?!,' else 0)) / tot))
    base = 0.0; ch = []
    for x, tt in zip(words, tm):
        ch.append((x, base + tt[0], base + tt[1]))
        if len(ch) == 3 or len(' '.join(c[0] for c in ch)) > 16 or x[-1] in '.?!,':
            caps.append(ch); ch = []
    if ch: caps.append(ch)
FC = FB(108)
def cap_img(ch, t):
    txt = [tr_upper(c[0]) for c in ch]; d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    sp = d0.textlength(' ', font=FC); ws = [d0.textlength(x, font=FC) for x in txt]; tw = sum(ws) + sp * (len(ws) - 1)
    f = FC if tw < VW - 120 else FB(int(108 * (VW - 120) / tw)); ws = [d0.textlength(x, font=f) for x in txt]; sp = d0.textlength(' ', font=f); tw = sum(ws) + sp * (len(ws) - 1)
    im = Image.new('RGBA', (VW, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = (VW - tw) / 2
    for (w_, a, b), s_, wd in zip(ch, txt, ws):
        on = a - 0.05 <= t < b + 0.12
        d.text((x, 130), s_, font=f, fill=(AMBER if on else (255, 255, 255)) + (255,), anchor='ls', stroke_width=8, stroke_fill=(0, 0, 0, 255)); x += wd + sp
    return im
AIT = F.pill('AI DRAMATIZATION', FMR(30), fg=(220, 225, 235), bg=(0, 0, 0, 120), pad=(16, 10))
def big_for(w):
    out = []; i = w['i']; bigs = F.BIG.get(i, [])
    for n, (when, num, unit, sub, cnt) in enumerate(bigs):
        g_in = F.start[i] + 0.35 if when is None else (F.start[i] + F.dur[i] * when if isinstance(when, float) else (F.wt(i, *when) if isinstance(when, tuple) else F.wt(i, when)) - 0.05)
        g_out = (F.wt(i, bigs[n + 1][0]) - 0.15) if n + 1 < len(bigs) else w['gb'] - 0.2
        t_in, t_out = g2s(g_in, w), min(g2s(g_out, w), w['tb'] - 0.15)
        if t_in > 2.9 and t_out > t_in + 0.6: out.append((t_in, t_out, ('big', num, unit, sub, cnt)))
    return out
BIGS = [b for w in win for b in big_for(w)]
def endcard(a):
    im = Image.new('RGBA', (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((VW / 2, 1020), 'FULL STORY', font=FB(150), fill=(255, 255, 255, int(255 * a)), anchor='ms', stroke_width=8, stroke_fill=(0, 0, 0, int(255 * a)))
    d.text((VW / 2, 1150), 'ON OUR CHANNEL', font=FB(96), fill=AMBER + (int(255 * a),), anchor='ms', stroke_width=7, stroke_fill=(0, 0, 0, int(255 * a)))
    d.rounded_rectangle([VW / 2 - 560, 1290, VW / 2 + 560, 1450], 80, fill=(214, 28, 36, int(255 * a)))
    d.text((VW / 2, 1372), 'SUBSCRIBE', font=FB(84), fill=(255, 255, 255, int(255 * a)), anchor='mm')
    d.text((VW / 2, 1530), 'STRANGER THAN YOU THINK. ALL REAL.', font=FM(40), fill=(235, 240, 250, int(255 * a)), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))
    return im

# graphics drawn over gfx pieces (vertical re-layouts of the long video's cards)
def gfx_draw(im, name, g, s):
    d = ImageDraw.Draw(im, 'RGBA'); tt = g - s['t0']
    if name == 'meal':
        a = ease(tt / 0.5); d.text((VW / 2, 520), 'THE MEAL RULE', font=FB(130), fill=(255, 255, 255, int(255 * a)), anchor='mm')
        for k, (role, meal, dish, cy) in enumerate([('CAPTAIN', 'MEAL A', 'PASTA', 860), ('FIRST OFFICER', 'MEAL B', 'CHICKEN', 1330)]):
            e = ease((tt - 0.4 - 0.25 * k) / 0.6); dy = int(50 * (1 - e))
            d.rounded_rectangle([VW / 2 - 470, cy - 180 + dy, VW / 2 + 470, cy + 180 + dy], 30, fill=(18, 30, 50, int(235 * e)), outline=(60, 90, 130, int(255 * e)), width=3)
            d.text((VW / 2, cy - 105 + dy), role, font=FM(50), fill=(170, 190, 215, int(255 * e)), anchor='mm')
            d.text((VW / 2, cy + 10 + dy), meal, font=FB(150), fill=(255, 255, 255, int(255 * e)), anchor='mm')
            f_ = ease((g - (F.wt(16, 'pasta') if k == 0 else F.wt(16, 'chicken'))) / 0.35)
            if f_ > 0: d.text((VW / 2, cy + 125 + dy), dish, font=FM(66), fill=AMBER + (int(255 * f_),), anchor='mm')
        q = ease((tt - 1.3) / 0.4); d.text((VW / 2, 1095), '≠', font=FM(170), fill=AMBER + (int(255 * q),), anchor='mm')
        u = ease((g - F.start[16]) / 0.35)
        if u > 0:
            d.rounded_rectangle([VW / 2 - 560, 1600, VW / 2 + 560, 1740], 20, outline=AMBER + (int(255 * u),), width=8, fill=(30, 20, 6, int(200 * u)))
            d.text((VW / 2, 1670), 'AIRLINE POLICY · NOT A LAW', font=FM(56), fill=AMBER + (int(255 * u),), anchor='mm')
    elif name == 'record':
        a = ease(tt / 0.3)
        d.text((VW / 2, 840), "TODAY'S LONGEST", font=FM(58), fill=(190, 205, 225, int(255 * a)), anchor='mm')
        d.text((VW / 2, 1080), '18.5 H', font=FB(300), fill=(255, 255, 255, int(255 * a)), anchor='mm')
        k = ease((tt - 0.9) / 0.35)
        if k > 0: d.line([(VW / 2 - 520, 1090), (VW / 2 - 520 + 1040 * k, 1060)], fill=AMBER + (255,), width=24)
        m = ease((tt - 1.3) / 0.4); d.text((VW / 2, 1330), 'BUT NOT FOR LONG', font=FM(70), fill=AMBER + (int(255 * m),), anchor='mm')

def compose(fr, t):
    im = Image.fromarray(fr)
    pc = [p for p in pieces if p['ta'] <= t < p['ta'] + p['dur'] + 1e-6]
    pc = pc[-1] if pc else pieces[-1]
    lower = None
    if pc.get('gfx'):   # darkened, softened moving background + vertical card
        arr = np.asarray(im).astype(np.float32) * 0.55 + 4; im = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
        gfx_draw(im, pc['seg']['v'][1], pc['ga'] + (t - pc['ta']), pc['seg'])
    im = im.convert('RGBA')
    if t < 3.0:   # hook: full strength from frame 0 (cover frame)
        h = HOOK if t < 2.7 else HOOK.copy()
        if t >= 2.7: h.putalpha(h.split()[3].point(lambda v: int(v * (3.0 - t) / 0.3)))
        im.alpha_composite(h, (0, 150))
    for t_in, t_out, spec in BIGS:
        if t_in <= t < t_out:
            a = min(ease((t - t_in) / 0.3), ease((t_out - t) / 0.25)); o = F.el_img(spec, t, t_in)
            if o.width > VW - 60: o = o.resize((VW - 60, int(o.height * (VW - 60) / o.width)))
            if a < 1: o = o.copy(); o.putalpha(o.split()[3].point(lambda v, a=a: int(v * a)))
            im.alpha_composite(o, (int((VW - o.width) / 2), 260))
    pass  # AI tag removed 20.12 (user)
    if t < END - TAIL + 0.2:
        for ch in caps:
            if ch[0][1] - 0.08 <= t < ch[-1][2] + 0.15: im.alpha_composite(cap_img(ch, t), (0, 1720)); break
    else:
        im.alpha_composite(endcard(ease((t - (END - TAIL + 0.2)) / 0.4)))
    return np.asarray(im.convert('RGB'))

if __name__ == '__main__':
    HOOK = hook_img()
    if os.environ.get('PIECES') != '0':
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(3) as ex: files = list(ex.map(lambda kp: render_piece(*kp), enumerate(pieces)))
        open(f'{B}/l.txt', 'w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in files))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/l.txt', '-c', 'copy', f'{B}/base.mp4'], check=True)
    PREV = os.environ.get('PREVIEW'); pts = [float(x) for x in PREV.split(',')] if PREV else []
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{B}/base.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = None if PREV else subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-',
                                              '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', f'{B}/ov.mp4'], stdin=subprocess.PIPE)
    n = 0; fs = VW * VH * 3; NF = round(END * FPS)
    while n < NF:
        buf = dec.stdout.read(fs)
        if len(buf) < fs: break
        t = n / FPS; fr = np.frombuffer(buf, np.uint8).reshape(VH, VW, 3)
        if PREV:
            if any(abs(t - p) < 0.5 / FPS for p in pts): Image.fromarray(compose(fr.copy(), t)).save(f'{B}/prev_{t:05.2f}.jpg', quality=85)
        else: enc.stdin.write(compose(fr.copy(), t).tobytes())
        n += 1
    dec.stdout.close()
    if PREV: sys.exit(0)
    enc.stdin.close(); enc.wait()
    # ---------- audio: VO at new times + soft whooshes on cuts + music bed ----------
    import soundfile as sf
    sr = 48000; N = int(END * sr); vo = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
    for w in win:
        a, place, _, _ = TRA[w['i']]; k = int(place * sr); m = min(len(a), N - k); vo[k:k + m] += a[:m]
    def add(path, t, g):
        a, r = sf.read(path, dtype='float32'); a = a if a.ndim == 1 else a.mean(1)
        if r != sr: a = np.interp(np.arange(0, len(a), r / sr), np.arange(len(a)), a).astype(np.float32)
        k = int(t * sr); m = min(len(a), N - k)
        if m > 0: fx[k:k + m] += a[:m] * g
    for p in pieces[1:]: add(f'{F.SFX}/whooshes/whoosh-fast-soft.wav', max(0, p['ta'] - 0.12), 0.14)
    add(f'{F.SFX}/whooshes/whoosh-medium-soft.wav', END - TAIL, 0.35)
    sf.write(f'{B}/vo.wav', vo, sr); sf.write(f'{B}/vofx.wav', vo + fx, sr)
    music = '/home/user/Filmler/_music/doc/Long_Note_One.mp3'
    subprocess.run(['python3', f'{F.T}/vo_mix.py', '--vo', f'{B}/vofx.wav', '--music', music, '--dur', f'{END:.3f}', '--out', f'{B}/mix.wav', '--no-check', '--gap', '15'], check=True)

    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{B}/ov.mp4', '-i', f'{B}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '16',
                    '-maxrate', '45M', '-bufsize', '90M', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
                    '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-shortest',
                    '-movflags', '+faststart', OUT], check=True)
    for f in os.listdir(B):
        if f.startswith('p') and f.endswith('.mp4'): os.remove(f'{B}/{f}')
    print('OK', OUT)
