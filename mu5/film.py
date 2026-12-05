# mu5 "Man United are 19th" — Pixar-style 3D story (GPU: gpu-mu5 vertical, gpu-mu5h horizontal + out/v phone inserts).
# Green phone screens keyed with REAL ESPN table / result notifications (ui.py). Facts: scenes.py header; table: table_pre.json / table_post.json.
# usage: python3 film.py v|h [stills]   env RESULT='Man Utd 2–1 Coventry' WIN=1|0
# Music: 'Heartbreaking' Kevin MacLeod (incompetech.com) Licensed under CC BY 4.0
import os, sys, json, subprocess, numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from ui import table, notif, Screen, fO, fB, ease
ORI = sys.argv[1]; V = ORI == 'v'
W, H = (1440, 2560) if V else (2560, 1440); FPS = 30; Z = 1.12
RESULT = os.environ.get('RESULT', 'Man Utd ?–? Coventry'); WIN = os.environ.get('WIN', '0') == '1'
PRE = json.load(open('table_pre.json')); POST = json.load(open('table_post.json')) if os.path.exists('table_post.json') else PRE
R = 'gv/out' if V else 'gh/out'; PH = 'gh/out/v' if V else 'gh/out'
SRC = {  # scene key -> (still, clip dir or None)
 'p01': (f'{PH}/up/p01_b.jpg', None), 's02': (f'{R}/up/s02_b.jpg', None), 's01': (f'{R}/up/s01.jpg', f'{R}/clips/s01'),
 's05': (f'{R}/up/s05_b.jpg', None), 'p02': (f'{PH}/up/p02_b.jpg', f'{PH}/clips/p02'), 's03': (f'{R}/up/s03.jpg', f'{R}/clips/s03'),
 's04': (f'{R}/up/s04_b.jpg' if V else f'{R}/up/s04.jpg', f'{R}/clips/s04'), 's03w': (f'{R}/up/s03_b.jpg', None), 's06': (f'{R}/up/s06.jpg', f'{R}/clips/s06'),
 'p03': (f'{PH}/up/p03.jpg', None), 'end': ((f'{R}/up/e_win.jpg' if V else f'{R}/up/e_win_b.jpg') if WIN else f'{R}/up/e_loss_b.jpg', f'{R}/clips/e_win' if WIN else f'{R}/clips/e_loss'),
 'p01b': (f'{PH}/up/p01.jpg', None)}
# (scene, vo line, extra hold s)
PLAN = [('p01', 'l01', 1.3), ('s02', 'l02', 0.2), ('s01', 'l03', 0.2), ('s05', 'l04', 0.3), ('p02', 'l05', 0.3), ('s03', 'l06', 0.3),
        ('s04', 'l07', 0.3), ('s03w', 'l08', 0.3), ('s06', 'l09', 0.3), ('p03', 'l10', 0.6), ('end', 'l11', 0.6), ('p01b', 'l12', 1.6)]
LINES = json.load(open('lines.json')); DUR = {k: sf.info(f'vo/{k}.wav').duration for k in LINES}
T = []; t = 0.35
for k, l, hold in PLAN: T.append((t, t + DUR[l] + hold, k, l)); t += DUR[l] + hold
TOTAL = t + 0.2
HOOK = 2.4; XF = 6
OUT = f"out/Man United 19th - {'Shorts 9x16' if V else '16x9'}.mp4"
CAM = {'p01': (1.0, 1.06), 's02': (1.0, 1.12), 's01': (1.0, 1.06), 's05': (1.0, 1.12), 'p02': (1.0, 1.05), 's03': (1.0, 1.08),
       's04': (1.0, 1.08), 's03w': (1.12, 1.0), 's06': (1.0, 1.08), 'p03': (1.0, 1.08), 'end': (1.0, 1.1), 'p01b': (1.06, 1.0)}
NOTES = [(0.0, 'Liverpool 4–0 Man Utd', 'Premier League · 22 Nov'), (0.9, 'Man Utd 0–4 Brentford', 'Premier League · 28 Nov'),
         (1.8, 'Newcastle 2–1 Man Utd', 'Premier League · 2 Dec')]
CACHE = {}
def canvas(p):
    if p not in CACHE:
        im = Image.open(p).convert('RGB'); w, h = im.size; r = W / H
        if w / h > r: cw = int(h * r); im = im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h))
        else: ch = int(w / r); im = im.crop((0, (h - ch) // 2, w, (h - ch) // 2 + ch))
        CACHE[p] = im.resize((int(W * Z), int(H * Z)), Image.LANCZOS)
    return CACHE[p]
SCR = {}
def phone(k, img, lt, dur):
    bgr = cv2.cvtColor(np.asarray(img), cv2.COLOR_RGB2BGR)
    key = (k, img.size)
    if key not in SCR or k == 'p02': SCR[key] = Screen(bgr)
    s = SCR[key]
    if k == 'p01': ui = table(PRE, min(1, lt / max(0.1, dur - 1.6)), s.w, s.h)
    elif k == 'p01b': ui = table(POST, min(1, lt / 1.2), s.w, s.h, head='LEAGUE TABLE · FULL TIME')
    elif k == 'p02': ui = notif(NOTES, lt * 1.6, s.w, s.h, clock='16:58')
    else: ui = notif(NOTES + [(0.6, RESULT, 'Premier League · Full time')], lt, s.w, s.h, clock='16:56')
    return Image.fromarray(cv2.cvtColor(s.put(bgr, ui), cv2.COLOR_BGR2RGB))
def frame_of(k, lt, dur):
    still, cd = SRC[k]
    if cd and os.path.isdir(cd):
        fs = sorted(os.listdir(cd)); p = f'{cd}/{fs[min(len(fs) - 1, int(lt * 16))]}'
    else: p = still
    src = canvas(p)
    if k.startswith('p'): src = phone(k, src, lt, dur)
    z0, z1 = CAM[k]; e = ease(lt / dur); z = z0 + (z1 - z0) * e
    cw, ch = W / z, H / z; cx = (src.width - cw) / 2; cy = (src.height - ch) / 2
    return src.transform((W, H), Image.AFFINE, (cw / W, 0, cx, 0, ch / H, cy), Image.BICUBIC)
def chunks():
    out = []
    for t0, t1, k, l in T:
        words = LINES[l].split(); cs, cur = [], []
        for w in words:
            cur.append(w)
            if len(cur) >= 4 or w[-1] in '.,?!': cs.append(' '.join(cur)); cur = []
        if cur: cs.append(' '.join(cur))
        tot = sum(len(c) for c in cs); t = t0
        for c in cs: d = DUR[l] * len(c) / tot; out.append((t, t + d, c)); t += d
    return out
CAPS = chunks()
U = W if V else H  # short side for sizing
def caption(d, t):
    for a, b, c in CAPS:
        if a <= t < b:
            f = fB(int(U * 0.072)); y = H * (0.835 if V else 0.925)
            d.text((W / 2, y), c.upper(), font=f, fill=(255, 255, 255), anchor='mm', stroke_width=int(U * 0.007), stroke_fill=(0, 0, 0)); return
def label(d, txt, y, sub=None, col=(255, 214, 10)):
    f = fB(int(U * 0.1))
    while d.textlength(txt, font=f) > W * 0.92: f = fB(f.size - 4)
    d.text((W / 2, y), txt, font=f, fill=col, anchor='mm', stroke_width=int(U * 0.008), stroke_fill=(0, 0, 0))
    if sub: d.text((W / 2, y + U * 0.085), sub, font=fO(int(U * 0.04)), fill=(255, 255, 255), anchor='mm', stroke_width=int(U * 0.004), stroke_fill=(0, 0, 0))
def chrome(d, t):
    # subscribe pill (fixed, bottom) + channel signature tab
    pw, ph = (int(W * 0.56), int(U * 0.105)) if V else (int(W * 0.26), int(U * 0.1))
    x0 = (W - pw) // 2 if V else int(W * 0.03); y0 = int(H * 0.89) if V else int(H * 0.86)
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], ph // 2, fill=(215, 25, 35), outline=(255, 255, 255), width=max(3, U // 400))
    d.text((x0 + pw / 2, y0 + ph * 0.36), 'SUBSCRIBE', font=fB(int(ph * 0.46)), fill=(255, 255, 255), anchor='mm')
    d.text((x0 + pw / 2, y0 + ph * 0.76), 'MORE FOOTBALL STORIES', font=fB(int(ph * 0.24)), fill=(255, 214, 10), anchor='mm')
    sg = '@somewhrightnow'; fs = fO(int(U * 0.018)); sw = d.textlength(sg, font=fs); tx1 = W - int(U * 0.03); ty = int(U * 0.03)
    d.rounded_rectangle([tx1 - sw - int(U * 0.05), ty, tx1, ty + int(U * 0.032)], int(U * 0.012), fill=(12, 13, 18))
    d.rectangle([tx1 - sw - int(U * 0.05), ty, tx1, ty + 3], fill=(255, 214, 10))
    bx = tx1 - sw - int(U * 0.04); d.rounded_rectangle([bx, ty + int(U * 0.009), bx + int(U * 0.018), ty + int(U * 0.024)], 3, fill=(215, 25, 35))
    d.text((tx1 - int(U * 0.008), ty + int(U * 0.017)), sg, font=fs, fill=(225, 226, 232), anchor='rm')
def overlay(d, t, k, lt):
    if t < HOOK:  # opening hook (also the IG/TikTok cover frame)
        y = H * (0.13 if V else 0.16)
        d.text((W / 2, y), 'MAN UNITED.', font=fB(int(U * 0.12)), fill=(255, 255, 255), anchor='mm', stroke_width=int(U * 0.009), stroke_fill=(0, 0, 0))
        d.text((W / 2, y + U * 0.13), '19TH. HOW?', font=fB(int(U * 0.15)), fill=(255, 214, 10), anchor='mm', stroke_width=int(U * 0.01), stroke_fill=(0, 0, 0))
    yl = H * (0.18 if V else 0.2)
    if k == 'p01' and lt > DUR['l01'] - 0.2: label(d, '19TH.', yl, '13 GAMES · 8 POINTS', (255, 60, 60))
    if k == 's03':
        for i, (s, txt) in enumerate([(0.3, 'LIVERPOOL 4–0 UNITED'), (1.6, 'UNITED 0–4 BRENTFORD'), (3.4, 'NEWCASTLE 2–1 UNITED')]):
            if lt > s: d.text((W / 2, yl + i * U * 0.1), txt, font=fB(int(U * 0.085)), fill=(255, 255, 255), anchor='mm', stroke_width=int(U * 0.007), stroke_fill=(0, 0, 0))
    if k == 's04' and lt > 2.2: label(d, 'WORST START IN ~100 YEARS', yl)
    if k == 's06' and lt > 0.3: label(d, 'TODAY · COVENTRY', yl)
    if k == 'end' and lt > 0.2: label(d, RESULT.upper().replace('MAN UTD', 'UNITED'), yl, 'FULL TIME', (255, 214, 10) if WIN else (255, 255, 255))
def frame(t):
    i = max(j for j in range(len(T)) if T[j][0] <= t or j == 0); t0, t1, k, l = T[i]; lt = max(0, t - t0)
    im = frame_of(k, lt, t1 - t0)
    if i > 0 and lt < XF / FPS:  # crossfade from previous scene
        p0, p1, pk, _ = T[i - 1]; im = Image.blend(frame_of(pk, p1 - p0, p1 - p0), im, lt / (XF / FPS))
    ov = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(ov); overlay(d, t, k, lt); caption(d, t); chrome(d, t)
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
def audio():
    sr = 48000; n = int(TOTAL * sr) + sr; vo = np.zeros(n, np.float32)
    for t0, t1, k, l in T:
        w, s = sf.read(f'vo/{l}.wav', dtype='float32')
        if w.ndim > 1: w = w.mean(1)
        w = np.interp(np.arange(int(len(w) * sr / s)) * s / sr, np.arange(len(w)), w).astype(np.float32); i = int(t0 * sr); vo[i:i + len(w)] += w[:n - i]
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', '/home/user/Filmler/_music/Heartbreaking.mp3', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout
    mu = np.frombuffer(raw, np.float32)[:n]; mu = np.pad(mu, (0, n - len(mu)))
    env = np.convolve(np.abs(vo) > 0.01, np.ones(sr // 3) / (sr // 3), 'same'); duck = 1 - 0.65 * np.clip(env * 3, 0, 1)
    fe = int(TOTAL * sr); fade = np.ones(n, np.float32); fade[fe - sr:fe] = np.linspace(1, 0, sr); fade[fe:] = 0
    mix = (vo * 1.0 + mu * 0.22 * duck) * fade; sf.write('logs/mix.wav', np.stack([mix, mix], 1)[:fe], sr)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'logs/mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '48000', 'logs/audio.wav'], check=True)
if __name__ == '__main__':
    os.makedirs('logs', exist_ok=True); os.makedirs('out', exist_ok=True)
    if len(sys.argv) > 2:
        ts = [0.5, T[0][1] - 0.6] + [(a + b) / 2 for a, b, k, l in T[1:]]
        sw = 240 if V else 427; sh = 427 if V else 240
        s = Image.new('RGB', (sw * 7, sh * 2))
        for i, x in enumerate(ts[:14]): s.paste(frame(x).resize((sw, sh)), ((i % 7) * sw, (i // 7) * sh))
        s.save(f'logs/stills_{ORI}.jpg'); print('TOTAL', TOTAL); sys.exit()
    audio()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', 'logs/audio.wav', '-map', '0:v', '-map', '1:a',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-tune', 'animation', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('TOTAL', TOTAL, OUT)
