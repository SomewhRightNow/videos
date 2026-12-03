# WHAT IF #2 Messi + Ronaldo same team — horizontal 2560x1440 (from wif1h/film.py). Facts: scenes.py header.
# Images: own Z-Image Turbo renders (img/, ESRGAN x4 -> up/), motion: Wan2.2 TI2V clips (clips/<k>/), VO: Chatterbox (vo/), TR dub (vo_tr/ -> out/*.TR.m4a).
# Music: 'Hero Theme' Kevin MacLeod (incompetech.com) CC BY 4.0.
import os, sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 2560, 1440, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL = (255, 214, 10); WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (12, 13, 18)
LINES = json.load(open('lines.json'))
TOTAL = LINES[-1]['start'] + LINES[-1]['dur'] + 1.2
OUT = 'out/What If Messi and Ronaldo Same Team - 16x9.mp4'
MUSIC = '/home/user/Filmler/_music/Hero Theme.mp3'
Z = 1.16            # working canvas = W*Z so the camera can move
XF = 8              # crossfade frames between scenes
FLASH = {'s04', 's07', 's12'}
from scenes import ALT; ALT = set(ALT)   # alternate timeline: violet grade + WHAT IF badge
# camera per scene: (zoom0, zoom1, dx, dy) — slow push-ins mostly, some pull-outs / drifts
CAM = {}
import itertools
for i, l in enumerate(LINES):
    CAM[l['scene']] = [(1.00, 1.10, 0, 0), (1.10, 1.00, 0.02, 0), (1.00, 1.12, -0.02, 0.01), (1.04, 1.14, 0.02, -0.01)][i % 4]
CAM.update({'s03': (1.0, 1.15, 0, 0), 's12': (1.12, 1.0, 0, 0), 's15': (1.0, 1.12, 0, 0), 's16': (1.0, 1.18, 0, 0)})
IMG, CLIP = {}, {}
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def big(im): return im.resize((int(W * Z), int(H * Z)), Image.LANCZOS)
def still(k):
    if k not in IMG:
        p = f'hd/up/{k}.jpg'
        IMG[k] = big(Image.open(p).convert('RGB'))
    return IMG[k]
def clip_frame(k, lt):  # Wan clip played at 30 fps from the scene start, then holds its last frame
    d = f'hd/clips/{k}'   # raw 16 fps ESRGAN frames, NO motion interpolation (minterpolate warped faces)
    if not os.path.isdir(d): return None
    fs = CLIP.setdefault(k, sorted(os.listdir(d)))
    if not fs: return None
    return big(Image.open(f'{d}/{fs[min(len(fs) - 1, int(lt * 16))]}').convert('RGB')).filter(ImageFilter.UnsharpMask(2, 60, 2))
def scene_img(k, lt, dur):
    src = clip_frame(k, lt) or still(k); z0, z1, dx, dy = CAM.get(k, (1, 1.08, 0, 0)); e = ease(lt / dur)
    z = z0 + (z1 - z0) * e; cw, ch = W * Z / z / Z * 1.0, H * Z / z / Z
    cw, ch = src.width / Z / z * 1.0 * Z / Z, src.height / Z / z
    cw, ch = W / z * 1.0, H / z * 1.0
    cw, ch = cw * 1.0, ch * 1.0
    cx = (src.width - cw) / 2 + dx * W * e; cy = (src.height - ch) / 2 + dy * H * e
    cx = max(0, min(src.width - cw, cx)); cy = max(0, min(src.height - ch, cy))
    return src.crop((int(cx), int(cy), int(cx + cw), int(cy + ch))).resize((W, H), Image.BICUBIC if z > 1.0001 else Image.NEAREST)
def caption(d, words, t):
    if t < 1.8: return   # cover text owns the lower third
    cur = [w for w in words if w['s'] <= t + 0.05]
    if not cur: return
    i = len(cur) - 1; c0 = (i // 3) * 3; chunk = words[c0:c0 + 3]
    if t > chunk[-1]['e'] + 0.5 and i == len(words) - 1: return
    f = fB(104); parts = [(w['w'].upper(), YEL if j == i - c0 else WHITE) for j, w in enumerate(chunk) if w['s'] <= t + 0.05]
    tw = sum(d.textlength(p + ' ', font=f) for p, _ in parts)
    while tw > W - 120 and f.size > 70: f = fB(f.size - 6); tw = sum(d.textlength(p + ' ', font=f) for p, _ in parts)
    x = (W - tw) / 2; y = 1170
    for p, col in parts:
        d.text((x, y), p, font=f, fill=col, stroke_width=12, stroke_fill=(0, 0, 0)); x += d.textlength(p + ' ', font=f)
def chrome(d, t, alt):
    fb = fO(40); lab = 'WHAT IF?  #2'; bw = d.textlength(lab, font=fb) + 48
    d.rounded_rectangle([70, 64, 70 + bw, 132], 16, fill=YEL); d.text((94, 72), lab, font=fb, fill=(10, 10, 14))
    sg = '@somewhrightnow'; fs = fO(32); sw = d.textlength(sg, font=fs); tx1 = W - 70; tx0 = tx1 - sw - 84; ty0 = 76
    d.rounded_rectangle([tx0, ty0 - 12, tx1, ty0 + 56], 22, fill=PLATE); d.rounded_rectangle([tx0 + 18, ty0 + 10, tx0 + 54, ty0 + 36], 8, fill=RED)
    d.polygon([(tx0 + 31, ty0 + 15), (tx0 + 31, ty0 + 31), (tx0 + 43, ty0 + 23)], fill=WHITE); d.text((tx0 + 66, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    if alt:
        f = fB(110); txt = 'WHAT IF...?'; tw = d.textlength(txt, font=f)
        d.rounded_rectangle([(W - tw) / 2 - 40, 60, (W + tw) / 2 + 40, 196], 30, fill=(110, 40, 190)); d.text((W / 2, 130), txt, font=f, fill=WHITE, anchor='mm')
    w, h = 470, 96; sx = W - 70 - w; sy = H - 64 - h
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 48, fill=RED, outline=WHITE, width=3)
    d.text((sx + w / 2, sy + 34), 'SUBSCRIBE', font=fB(54), fill=WHITE, anchor='mm'); d.text((sx + w / 2, sy + 74), 'A NEW WHAT IF EVERY WEEK', font=fB(30), fill=YEL, anchor='mm')

# --- word-timed hits (cinematic-film rule: every number/stamp lands on the spoken word) + cover frame (STORY_CRAFT)
def wt(scene, word):
    for l in LINES:
        if l['scene'] == scene:
            for w in l['words']:
                if w['w'].lower().strip('.,?!').startswith(word.lower()): return l['start'] + w['s']
            return l['start']
    return 0
HITS = [  # (kind, t, big, small, colour)
    ('num', wt('s02', 'thirty'), '30+', 'MEETINGS · NEVER TEAMMATES', WHITE),
    ('num', wt('s03', 'thirteen'), '13', "BALLON D'ORS · MESSI 8 + RONALDO 5", YEL),
    ('stamp', wt('s13', 'twentieth'), 'DEC 20', 'LA BOMBONERA · TEVEZ FAREWELL', YEL),
    ('stamp', wt('s13', 'reportedly'), 'MESSI: YES', '(REPORTEDLY)', (90, 220, 120)),
    ('stamp', wt('s14', 'ronaldo'), 'RONALDO: ?', 'WAITING FOR AL-NASSR PERMISSION', (255, 120, 60)),
]
def draw_hits(d, t):
    for kind, t0, big, small, col in HITS:
        lt = t - t0; end = [l['start'] + l['dur'] for l in LINES if l['start'] <= t0][-1]; hold = min(3.2, end - t0)
        if lt < 0 or lt > hold: continue
        sc = 1.0 + 0.35 * max(0.0, 1 - lt / 0.12)  # slam in, hold, fade
        fb = fB(int((300 if kind == 'num' else 190) * sc)); fs = fO(54)
        cx, cy = (W * 0.73, H * 0.52) if kind == 'num' else ((W * 0.27, H * 0.30) if big.startswith('RONALDO') else (W * 0.72, H * 0.36 + (150 if big.startswith('MESSI') else 0)))
        if kind == 'stamp':
            bw = max(d.textlength(big, font=fb), d.textlength(small, font=fs)) + 90; bh = fb.size + 120
            d.rounded_rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], 26, fill=PLATE, outline=col, width=8)
        d.text((cx, cy - 30), big, font=fb, fill=col, anchor='mm', stroke_width=0 if kind == 'stamp' else 12, stroke_fill=(0, 0, 0))
        d.text((cx, cy + fb.size * 0.5 + (10 if kind == 'stamp' else 30)), small, font=fs, fill=WHITE, anchor='mm', stroke_width=0 if kind == 'stamp' else 6, stroke_fill=(0, 0, 0))
def cover(d, t):
    if t > 1.8: return
    f1 = fB(210); f2 = fB(150)
    d.text((W / 2, H * 0.62), 'MESSI + RONALDO', font=f1, fill=WHITE, anchor='mm', stroke_width=14, stroke_fill=(0, 0, 0))
    d.text((W / 2, H * 0.62 + 190), 'SAME TEAM?', font=f2, fill=YEL, anchor='mm', stroke_width=12, stroke_fill=(0, 0, 0))
def idx(t):
    j = 0
    for k, l in enumerate(LINES):
        if l['start'] <= t: j = k
    return j
def base(j, t):
    l = LINES[j]; dur = (LINES[j + 1]['start'] if j + 1 < len(LINES) else TOTAL) - l['start']
    return scene_img(l['scene'], max(0, t - l['start']), dur + XF / FPS)
def frame(t):
    j = idx(t); ln = LINES[j]; lt = t - ln['start']; im = base(j, t)
    if j > 0 and lt < XF / FPS and ln['scene'] not in FLASH: im = Image.blend(base(j - 1, t), im, ease(lt * FPS / XF))
    if ln['scene'] in FLASH and lt < 0.15: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.7 * (1 - lt / 0.15))
    alt = ln['scene'] in ALT
    if alt: im = Image.blend(im, Image.new('RGB', (W, H), (90, 40, 170)), 0.22)
    d = ImageDraw.Draw(im)
    caption(d, [dict(w, s=w['s'] + ln['start'], e=w['e'] + ln['start']) for w in ln['words']], t); chrome(d, t, alt); draw_hits(d, t); cover(d, t)
    if t > TOTAL - 1.0: im = Image.eval(im, lambda v, q=(TOTAL - t) / 1.0: int(v * max(0, q)))
    return im

def build_sfx():
    cues = []
    for i, l in enumerate(LINES[1:], 1): cues.append({'type': 'whoosh', 't': l['start'] - 0.12, 'gain': 0.45})
    for kind, t0, *_ in HITS: cues.append({'type': 'impact' if kind == 'num' else 'stamp', 't': t0, 'gain': 0.9})
    for k in ('s04', 's12'):
        t0 = [l['start'] for l in LINES if l['scene'] == k][0]; cues += [{'type': 'riser', 't': t0 - 1.6, 'dur': 1.6, 'gain': 0.6}, {'type': 'boom', 't': t0, 'gain': 0.8}]
    cues.append({'type': 'ticks', 't': wt('s03', 'thirteen') - 0.5, 'gain': 0.5})
    cues.append({'type': 'shimmer', 't': [l['start'] for l in LINES if l['scene'] == 's09'][0], 'gain': 0.5})
    json.dump({'duration': TOTAL, 'cues': cues}, open('sfx_cues.json', 'w'))
    subprocess.run(['python3', '/home/user/Filmler/_skills/cinematic-film/scripts/build_sfx.py', '--project', '.'], check=True)
def mix(files, starts, out, fit=None):
    ins = ['-i', MUSIC, '-i', 'audio/sfx.wav'] + sum([['-i', f] for f in files], []); fc = f'[0:a]atrim=0:{TOTAL},volume=0.13,afade=t=in:d=1,afade=t=out:st={TOTAL - 2.5}:d=2.5[m0];[1:a]volume=0.55[fx];[m0][fx]amix=inputs=2:normalize=0[m];'
    for i, (f, s) in enumerate(zip(files, starts)):
        tempo = fit[i] if fit else 1.0
        fc += f'[{i + 2}:a]' + (f'atempo={tempo:.3f},' if tempo > 1.001 else '') + f'adelay={int(s * 1000)}:all=1[v{i}];'
    fc += '[m]' + ''.join(f'[v{i}]' for i in range(len(files))) + f'amix=inputs={len(files) + 1}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '[a]', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(TOTAL), out], check=True)
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'stills':
        os.makedirs('logs', exist_ok=True)
        ts = [l['start'] + l['dur'] * 0.6 for l in LINES]; s = Image.new('RGB', (384 * 5, 216 * 3))
        s = Image.new('RGB', (384 * 4, 216 * 4)); [s.paste(frame(x).resize((384, 216)), ((i % 4) * 384, (i // 4) * 216)) for i, x in enumerate(ts[:16])]; s.save('logs/stills.jpg'); sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == 'part':   # parallel render: part i n -> logs/part_i.mp4
        i, n = int(sys.argv[2]), int(sys.argv[3]); N = int(TOTAL * FPS); a, b = N * i // n, N * (i + 1) // n
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-crf', '10', '-minrate', '24M', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', f'logs/part_{i}.mp4'], stdin=subprocess.PIPE)
        for k in range(a, b): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == 'concat':
        n = int(sys.argv[2]); open('logs/parts.txt', 'w').write(''.join(f"file 'part_{i}.mp4'\n" for i in range(n)))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'logs/parts.txt', '-c', 'copy', 'logs/video.mp4'], check=True)
    TR = not (len(sys.argv) > 1 and sys.argv[-1] == 'en')
    if len(sys.argv) == 1 or sys.argv[1] == 'video':
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', 'logs/video.mp4'], stdin=subprocess.PIPE)
        for n in range(int(TOTAL * FPS)): p.stdin.write(frame(n / FPS).tobytes())
        p.stdin.close(); p.wait()
    # EN mix -> final mp4 ; TR dub -> separate m4a (same timeline, lines tempo-fitted to their slot)
    os.makedirs('audio', exist_ok=True); build_sfx()
    mix([l['file'] for l in LINES], [l['start'] for l in LINES], 'logs/en.m4a')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'logs/video.mp4', '-i', 'logs/en.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', OUT], check=True)
    if not TR: print('en done', round(TOTAL, 2)); sys.exit()
    import soundfile as sf
    trf, fit = [], []
    for i, l in enumerate(LINES):
        f = f'vo_tr/{i}t.wav'
        if not os.path.exists(f):
            import numpy as np; a, sr = sf.read(f'vo_tr/{i}.wav', dtype='float32'); nz = np.where(np.abs(a) > 0.01)[0]; sf.write(f, a[max(0, nz[0] - 400): nz[-1] + 1200], sr)
        slot = ((LINES[i + 1]['start'] if i + 1 < len(LINES) else TOTAL - 0.5) - l['start']) - 0.12
        d = sf.info(f).duration; trf.append(f); fit.append(min(1.3, max(1.0, d / slot)))
    mix(trf, [l['start'] for l in LINES], OUT.replace('.mp4', '.TR.m4a'), fit)
    print('done', round(TOTAL, 2))
