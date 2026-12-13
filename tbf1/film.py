"""tbf1 'Transfers That Would Break Football' — Short 1440x2560, FULL BLEED template (sheru v3) as a #8 -> #1 countdown.
python film.py band          -> build/band.mp4 (background only, film_finish)
python film.py still t1 t2   -> qc/still.jpg (band + overlay at given seconds)
python film.py               -> out/<title>.mp4
Sources: clips/<k>/f_NNN.jpg (Wan clip frames x2, 16 fps) or up/<k>.jpg (still x2). Crests: crest/<club>.png (ESPN)."""
import json, os, subprocess, sys, wave, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
sys.path.insert(0, '../_engine/tools'); import film_finish
W, H, FPS, CFPS = 1440, 2560, 30, 16
F = '../fonts/'
_fc = {}
def font(n, s):
    k = (n, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(F + n, s)
    return _fc[k]
fA = lambda s: font('Anton-Regular.ttf', s)
fO = lambda s: font('Outfit-Bold.ttf', s)
YEL, RED, WHITE, INK = (255, 206, 0), (226, 30, 40), (255, 255, 255), (7, 8, 11)
GAP = 0.16
TITLE = 'Transfers That Would Break Football'
# line -> (scene key, rank, name, club label, crest file)
RANK = {1: ('t8', '8', 'NICO PAZ', 'MAN UNITED', 'mun'), 2: ('t7', '7', 'NEYMAR JR', 'INTER MIAMI', 'mia'),
        3: ('t6', '6', 'JULIÁN ÁLVAREZ', 'BARCELONA', 'bar'), 4: ('t5', '5', 'MICHAEL OLISE', 'PSG', 'psg'),
        5: ('t4', '4', 'PAU CUBARSÍ', 'LIVERPOOL', 'liv'), 6: ('t3', '3', 'ERLING HAALAND', 'REAL MADRID', 'rma'),
        7: ('t2', '2', 'VINÍCIUS JR', 'MAN CITY', 'mci'), 8: ('t1', '1', 'LAMINE YAMAL', 'PSG', 'psg')}
HOOK = [('t3', 1.0), ('t2', 1.0), ('t7', 1.0), ('T1', 0.0)]   # T1 = dark blurred #1 teaser
CLIPTRIM = {}                                                 # k -> last usable frame (1-based), filled after QC
NL = 10
def dur(p):
    with wave.open(p) as w: return w.getnframes() / w.getframerate()
t = 0.0; lines = []
for i in range(NL):
    d = dur(f'vo/a{i:02d}.wav'); lines.append((i, t, t + d)); t += d + GAP
TOTAL = t + 1.2
seg = {i: (a, (lines[i + 1][1] if i + 1 < NL else TOTAL)) for i, a, b in lines}
cuts = [seg[0][0] + j * (seg[0][1] - seg[0][0]) / len(HOOK) for j in range(len(HOOK))] + [seg[i][0] for i in range(1, NL)]

# ---------- background
_ic = {}
def load(p):
    if p not in _ic: _ic[p] = Image.open(p).convert('RGB')
    return _ic[p]
def frames(k):
    return sorted(glob.glob(f'out/clips/{k}/f_*.jpg'))
def src(k, dt, span=None):
    fs = frames(k)
    if fs:
        n = CLIPTRIM.get(k, len(fs)); r = CFPS if not span else max(10.0, min(CFPS, n / span))   # stretch (>=10 fps) instead of freezing
        return load(fs[max(0, min(n - 1, int(dt * r)))])
    return load(f'out/up/{k}.jpg')
def cover(im, z, ay=0.42):
    s = max(W / im.width, H / im.height) * z; w, h = int(im.width * s + .5), int(im.height * s + .5)
    r = im.resize((w, h), Image.BICUBIC); x = (w - W) // 2; y = int((h - H) * ay)
    return r.crop((x, y, x + W, y + H))
_grid = None
def grid():
    global _grid
    if _grid is None:
        g = Image.new('RGB', (W, H), (10, 11, 16)); tw, th, gx, y0 = 690, 400, 20, 600
        for j, li in enumerate(range(1, 9)):
            k, rk, nm, cl, cf = RANK[li]; fs = frames(k)
            im = load(fs[min(len(fs), CLIPTRIM.get(k, len(fs))) - 1]) if fs else load(f'out/up/{k}.jpg')
            s = tw / im.width; r = im.resize((tw, int(im.height * s)), Image.BICUBIC)
            tile = r.crop((0, int(r.height * 0.12), tw, int(r.height * 0.12) + th))
            x = gx + (j % 2) * (tw + gx); y = y0 + (j // 2) * (th + 18)
            g.paste(tile, (x, y)); d = ImageDraw.Draw(g)
            d.rounded_rectangle([x + 14, y + 14, x + 104, y + 104], 18, fill=YEL); d.text((x + 59, y + 59), rk, font=fA(76), fill=INK, anchor='mm')
            c = Image.open(f'crest/{cf}.png').convert('RGBA'); c.thumbnail((92, 92)); g.paste(c, (x + tw - 106, y + th - 106), c)
        _grid = g
    return _grid
def teaser():
    im = src('t1', 1.0).filter(ImageFilter.GaussianBlur(38)); return ImageEnhance.Brightness(im).enhance(0.22)
def bg(tm):
    a0, e0 = seg[0]
    if tm < e0:
        step = (e0 - a0) / len(HOOK); j = min(len(HOOK) - 1, int((tm - a0) / step)); k, off = HOOK[j]; dt = tm - a0 - j * step
        im = teaser() if k == 'T1' else src(k, off + dt)
        return cover(im, 1.04 + 0.05 * dt / step)
    i = max(x for x in seg if seg[x][0] <= tm); a, e = seg[i]; p = (tm - a) / (e - a)
    if i == NL - 1: return cover(grid(), 1.0 + 0.03 * p, 0.5)
    return cover(src(RANK[i][0], tm - a, e - a), 1.0 + 0.07 * p)

# ---------- captions (film3 chunking)
FIX = {'OLEESE': 'OLISE', 'CUBARSEE': 'CUBARSÍ', 'JULIAN': 'JULIÁN', 'ALVAREZ': 'ÁLVAREZ', 'VINICIUS': 'VINÍCIUS'}   # phonetic VO spellings -> real names
words = json.load(open('vo/words.json')); chunks = []
for i, a, b in lines:
    if i == 0: continue
    ws = words[str(i)]; cur = []
    for k, wd in enumerate(ws):
        tok = wd['w'].strip().upper(); core = tok.strip('.,?!'); tok = tok.replace(core, FIX.get(core, core)) if core else tok
        cur.append((a + wd['s'], a + wd['e'], tok))
        last = k == len(ws) - 1; nxt_short = (not last) and k + 1 == len(ws) - 1
        if (len(cur) == 3 and not nxt_short) or len(cur) == 4 or last or (len(cur) >= 2 and wd['w'].rstrip().endswith(('.', ',', '?'))) or wd['w'].rstrip().endswith(('.', '?')):
            end = a + (ws[k + 1]['s'] if not last else ws[-1]['e'] + 0.2)
            chunks.append((cur[0][0], end, cur)); cur = []

# ---------- overlay
def grad(h, a0, a1, p=1.5):
    y = np.linspace(0, 1, h)[:, None] ** p
    al = (a0 + (a1 - a0) * y) + np.random.uniform(-2.5, 2.5, (h, W))
    arr = np.zeros((h, W, 4), np.uint8); arr[..., :3] = INK; arr[..., 3] = np.clip(al, 0, 255)
    return Image.fromarray(arr, 'RGBA')
def bell(d, cx, cy, s, col):
    d.ellipse([cx - s, cy - s, cx + s, cy + s * .7], fill=col); d.rectangle([cx - s * .93, cy - s * .1, cx + s * .93, cy + s * .7], fill=col)
    d.rectangle([cx - s * 1.15, cy + s * .62, cx + s * 1.15, cy + s * .82], fill=col); d.ellipse([cx - s * .3, cy + s * .8, cx + s * .3, cy + s * 1.2], fill=col)
def base_layer():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    im.alpha_composite(Image.fromarray(np.array(grad(480, 0, 185))[::-1].copy(), 'RGBA'), (0, 0))
    im.alpha_composite(grad(820, 0, 215, 1.3), (0, H - 820))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 92, 150, 182], 22, fill=RED); d.polygon([(93, 116), (93, 158), (128, 137)], fill=WHITE)
    d.text((176, 80), 'WHAT IF...', font=fA(86), fill=WHITE)
    d.text((180, 188), 'TRANSFERS THAT WOULD BREAK FOOTBALL', font=fO(34), fill=YEL)
    sg = '@somewhrightnow'; fs = fO(28); sw = d.textlength(sg, font=fs); tx1 = W - 56; tx0 = tx1 - sw - 74; ty0 = 104
    d.rounded_rectangle([tx0, ty0, tx1, ty0 + 60], 16, fill=(12, 13, 18, 215)); d.rectangle([tx0 + 16, ty0 + 56, tx1 - 16, ty0 + 60], fill=YEL)
    d.rounded_rectangle([tx0 + 16, ty0 + 17, tx0 + 48, ty0 + 41], 7, fill=RED); d.polygon([(tx0 + 28, ty0 + 22), (tx0 + 28, ty0 + 36), (tx0 + 39, ty0 + 29)], fill=WHITE)
    d.text((tx0 + 60, ty0 + 12), sg, font=fs, fill=(230, 231, 236))
    w, h = 820, 150; sx = (W - w) // 2; sy = 2290
    d.rounded_rectangle([sx + 6, sy + 10, sx + w + 6, sy + h + 10], 75, fill=(0, 0, 0, 120))
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 75, fill=RED)
    d.ellipse([sx + 16, sy + 16, sx + 134, sy + 134], fill=WHITE); bell(d, sx + 75, sy + 66, 26, RED)
    d.text((sx + 160, sy + 8), 'SUBSCRIBE', font=fA(86), fill=WHITE)
    d.text((sx + 164, sy + 104), 'MORE FOOTBALL WHAT IFS', font=fO(32), fill=YEL)
    cr = 'A.I. ANIMATION · HYPOTHETICAL, NOT REAL TRANSFERS'; d.text(((W - d.textlength(cr, font=fO(24))) / 2, 2478), cr, font=fO(24), fill=(150, 152, 162))
    return im
BASE = base_layer()
CREST = {cf: Image.open(f'crest/{cf}.png').convert('RGBA') for cf in {v[4] for v in RANK.values()}}
ease = lambda x: 1 - (1 - max(0, min(1, x))) ** 3
def back(x):
    x = max(0, min(1, x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def fade(lay, al):
    if al < 255: lay.putalpha(Image.eval(lay.getchannel('A'), lambda v: v * al // 255))
    return lay

def overlay(tm):
    im = BASE.copy(); d = ImageDraw.Draw(im)
    n = NL; g = 10; sw = (W - 120 - g * (n - 1)) / n
    for j, (i, a, b) in enumerate(lines):
        x0 = 60 + j * (sw + g); d.rounded_rectangle([x0, 40, x0 + sw, 50], 5, fill=(255, 255, 255, 80))
        e = seg[i][1]; k = max(0, min(1, (tm - a) / (e - a)))
        if k > 0: d.rounded_rectangle([x0, 40, x0 + max(10, sw * k), 50], 5, fill=WHITE)
    for c in cuts[1:]:
        if c <= tm < c + 0.067: d.rectangle([0, 0, W, H], fill=(255, 255, 255, 55))
    a8 = seg[8][0]
    if a8 <= tm < a8 + 0.2: d.rectangle([0, 0, W, H], fill=(255, 255, 255, int(170 * (1 - (tm - a8) / 0.2))))
    a0, e0 = seg[0]
    if tm < e0:   # hook (frame 0 = IG/TikTok cover)
        k = ease(tm / 0.2); sc = 1.12 - 0.12 * k
        lay = Image.new('RGBA', (W, 900), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for s, f, c, y in [('TRANSFERS THAT', fA(176), WHITE, 0), ('WOULD BREAK', fA(236), YEL, 200), ('FOOTBALL.', fA(236), WHITE, 470)]:
            ld.text(((W - ld.textlength(s, font=f)) / 2, y), s, font=f, fill=c, stroke_width=9, stroke_fill=INK)
        tz = '#1 IS UNTHINKABLE'; ft = fO(58); tw_ = ld.textlength(tz, font=ft)
        ld.rounded_rectangle([(W - tw_) / 2 - 30, 790, (W + tw_) / 2 + 30, 880], 22, fill=RED); ld.text(((W - tw_) / 2, 798), tz, font=ft, fill=WHITE)
        if sc != 1: lay = lay.resize((int(W * sc), int(900 * sc)), Image.BICUBIC)
        im.alpha_composite(lay, ((W - lay.width) // 2, 900 - (lay.height - 900) // 2))
        return im
    i = max(x for x in seg if seg[x][0] <= tm); a, e = seg[i]; dt = tm - a
    if i in RANK:
        k, rk, nm, cl, cf = RANK[i]
        # outlined countdown numeral
        lay = Image.new('RGBA', (W, 470), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        x = 64 + int(-80 * (1 - ease(dt / 0.35)))
        ld.text((x, 0), '#' + rk, font=fA(400), fill=(0, 0, 0, 0), stroke_width=7, stroke_fill=YEL)
        im.alpha_composite(fade(lay, int(255 * min(1, dt / 0.15))), (0, 270))
        # name + destination crest card
        st = 0.25
        if dt >= st:
            s_ = max(0.05, back((dt - st) / 0.3)); fb, fs2 = fA(112), fO(50)
            cw = 1240; ch = 230; card = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
            cd.rounded_rectangle([0, 0, cw - 1, ch - 1], 28, fill=(255, 255, 255, 246)); cd.rectangle([0, 28, 16, ch - 28], fill=YEL)
            f = fb
            while cd.textlength(nm, font=f) > cw - 330: f = fA(f.size - 6)
            cd.text((50, 10), nm, font=f, fill=INK)
            cd.text((54, 152), '→ ' + cl, font=fs2, fill=RED)
            cr = CREST[cf].copy(); cr.thumbnail((200, 200)); card.alpha_composite(cr, (cw - 30 - cr.width, (ch - cr.height) // 2))
            card = card.resize((max(1, int(cw * s_)), max(1, int(ch * s_))), Image.BICUBIC)
            im.alpha_composite(card, ((W - card.width) // 2, 2150 - card.height // 2))
    elif i == NL - 1:
        lay = Image.new('RGBA', (W, 340), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for s, f, c, y in [('WHICH ONE IS', fA(140), WHITE, 0), ('THE CRAZIEST?', fA(170), YEL, 150)]:
            ld.text(((W - ld.textlength(s, font=f)) / 2, y), s, font=f, fill=c, stroke_width=8, stroke_fill=INK)
        im.alpha_composite(fade(lay, int(255 * min(1, dt / 0.2))), (0, 250))
    for s0, s1, ws in chunks:
        if s0 <= tm < s1 and i != NL - 1:
            f = fA(116); gap = 28; parts = [w for _, _, w in ws]
            widths = [d.textlength(p, font=f) for p in parts]; tot = sum(widths) + gap * (len(parts) - 1)
            while tot > W - 140:
                f = fA(f.size - 6); widths = [d.textlength(p, font=f) for p in parts]; tot = sum(widths) + gap * (len(parts) - 1)
            k = ease((tm - s0) / 0.12); y = 1880 + int(26 * (1 - k)); x = (W - tot) / 2
            act = None
            for j, (ws0, we, p) in enumerate(ws):
                if ws0 - 0.04 <= tm: act = j
            for j, ((ws0, we, p), wd) in enumerate(zip(ws, widths)):
                if j == act:
                    d.rounded_rectangle([x - 14, y + 6, x + wd + 14, y + f.size * 1.32], 18, fill=YEL); d.text((x, y), p, font=f, fill=INK)
                else:
                    d.text((x, y), p, font=f, fill=WHITE, stroke_width=8, stroke_fill=INK)
                x += wd + gap
            break
    return im

def audio():
    os.makedirs('build', exist_ok=True)
    fc = ''.join(f'[{i}:a]aresample=48000,apad=pad_dur={seg[i][1] - lines[i][2]:.3f}[a{i}];' for i in range(NL))
    fc += ''.join(f'[a{i}]' for i in range(NL)) + f'concat=n={NL}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=7[o]'
    cmd = ['ffmpeg', '-y', '-v', 'error']
    for i in range(NL): cmd += ['-i', f'vo/a{i:02d}.wav']
    subprocess.run(cmd + ['-filter_complex', fc, '-map', '[o]', '-ar', '48000', '-t', f'{TOTAL:.3f}', 'build/audio.wav'], check=True)

mode = sys.argv[1] if len(sys.argv) > 1 else 'final'
if mode == 'band':
    os.makedirs('build', exist_ok=True)
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-filter_complex', film_finish.chain(0.6), '-map', '[v]', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-pix_fmt', 'yuv420p',
                            'build/band.mp4'], stdin=subprocess.PIPE)
    for fi in range(int(TOTAL * FPS)): enc.stdin.write(bg(fi / FPS).tobytes())
    enc.stdin.close(); enc.wait(); print('band ok', round(TOTAL, 2)); sys.exit()
if mode == 'still':
    ims = []
    for tm in [float(a) for a in sys.argv[2:]]:
        fr = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{tm}', '-i', 'build/band.mp4', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        im = Image.frombytes('RGB', (W, H), fr).convert('RGBA'); im.alpha_composite(overlay(tm)); ims.append(im.convert('RGB').resize((360, 640)))
    os.makedirs('qc', exist_ok=True)
    sh = Image.new('RGB', (360 * len(ims), 640)); [sh.paste(m, (j * 360, 0)) for j, m in enumerate(ims)]; sh.save('qc/still.jpg'); sys.exit()
audio(); os.makedirs('out', exist_ok=True)
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', 'build/band.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'build/audio.wav',
                        '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p',
                        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart',
                        f'out/{TITLE}.mp4'], stdin=subprocess.PIPE)
last = None
for fi in range(int(TOTAL * FPS)):
    raw = dec.stdout.read(W * H * 3)
    if len(raw) == W * H * 3: last = raw
    im = Image.frombytes('RGB', (W, H), last).convert('RGBA'); im.alpha_composite(overlay(fi / FPS))
    enc.stdin.write(im.convert('RGB').tobytes())
enc.stdin.close(); enc.wait(); dec.kill(); print('TOTAL', round(TOTAL, 2))
