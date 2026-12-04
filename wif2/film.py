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
# GPU clips where players run/walk towards camera: show the whole frame (z = 1/Z) so heads are never cut at the top
CAM.update({'s02': (1 / Z, 0.9, 0, 0), 's05': (1 / Z, 0.9, 0, 0), 's05b': (1 / Z, 0.92, 0, 0), 's09': (1 / Z, 0.92, 0, 0), 's08b': (1 / Z, 0.92, 0, 0)})
IMG, CLIP = {}, {}
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def fit169(im):  # GPU stills are 1280x736-based (1.74) and HD clips 1280x704 (1.82): centre-crop to 16:9 instead of squashing
    w, h = im.size; r = 16 / 9
    if w / h > r + 0.005: cw = int(round(h * r)); x = (w - cw) // 2; return im.crop((x, 0, x + cw, h))
    if w / h < r - 0.005: ch = int(round(w / r)); y = (h - ch) // 2; return im.crop((0, y, w, y + ch))
    return im
def big(im): return fit169(im).resize((int(W * Z), int(H * Z)), Image.LANCZOS)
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
    # sub-pixel affine sample (integer crops made slow pushes judder)
    return src.transform((W, H), Image.AFFINE, (cw / W, 0, cx, 0, ch / H, cy), Image.BICUBIC)
GREY = (200, 203, 212); ACC = (255, 196, 0)
HOOK = 2.4
def caption(d, words, t):  # documentary subtitle: sentence case, phrase chunks, translucent band
    if t < HOOK: return
    cur = [w for w in words if w['s'] <= t + 0.05]
    if not cur: return
    i = len(cur) - 1; c0 = (i // 7) * 7; chunk = words[c0:c0 + 7]
    if t > chunk[-1]['e'] + 0.6 and i == len(words) - 1: return
    txt = ' '.join(w['w'] for w in chunk); f = fO(62)
    while d.textlength(txt, font=f) > W - 700 and f.size > 44: f = fO(f.size - 2)
    tw = d.textlength(txt, font=f); y = H - 230
    d.rounded_rectangle([(W - tw) / 2 - 34, y - 52, (W + tw) / 2 + 34, y + 52], 14, fill=(8, 9, 12, 170))
    d.text((W / 2, y), txt, font=f, fill=WHITE, anchor='mm')
def chrome(d, t, alt):
    f1 = fB(46); f2 = fO(34); a = 'WHAT IF?'; b = 'EPISODE 2'
    aw = d.textlength(a, font=f1) + 44; bw = d.textlength(b, font=f2) + 44; x, y = 70, 66
    d.rectangle([x, y, x + aw, y + 66], fill=ACC); d.text((x + aw / 2, y + 33), a, font=f1, fill=(10, 10, 14), anchor='mm')
    d.rectangle([x + aw, y, x + aw + bw, y + 66], fill=(10, 11, 15, 215)); d.text((x + aw + bw / 2, y + 34), b, font=f2, fill=WHITE, anchor='mm')
    if alt:  # alternate-timeline marker, slim, under the tag
        g = fO(30); s2 = 'ALTERNATE TIMELINE'; sw = d.textlength(s2, font=g)
        d.rectangle([x, y + 78, x + sw + 70, y + 124], fill=(10, 11, 15, 200)); d.ellipse([x + 20, y + 92, x + 38, y + 110], fill=(170, 110, 255))
        d.text((x + 52, y + 101), s2, font=g, fill=(215, 200, 255), anchor='lm')
    sg = '@somewhrightnow'; fs = fO(32); sw = d.textlength(sg, font=fs); tx1 = W - 70; tx0 = tx1 - sw - 84; ty0 = 76
    d.rounded_rectangle([tx0, ty0 - 12, tx1, ty0 + 56], 10, fill=(10, 11, 15, 215)); d.rounded_rectangle([tx0 + 18, ty0 + 10, tx0 + 54, ty0 + 36], 8, fill=RED)
    d.polygon([(tx0 + 31, ty0 + 15), (tx0 + 31, ty0 + 31), (tx0 + 43, ty0 + 23)], fill=WHITE); d.text((tx0 + 66, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    w, h = 470, 96; sx = W - 70 - w; sy = H - 64 - h
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 48, fill=RED)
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
    ('num', wt('s02', 'thirty'), '30+', 'MEETINGS AS RIVALS · NEVER TEAMMATES', ACC, 820),   # lower: keeps Ronaldo's face clear in s02
    ('num', wt('s03', 'thirteen'), '13', "BALLON D'ORS COMBINED · MESSI 8, RONALDO 5", ACC),
    ('stamp', wt('s13', 'twentieth'), 'DEC 20', 'TEVEZ FAREWELL MATCH · LA BOMBONERA', ACC),
    ('stamp', wt('s13', 'reportedly'), 'MESSI: IN', 'REPORTEDLY ACCEPTED THE INVITE', (90, 220, 120)),
    ('stamp', wt('s14', 'ronaldo'), 'RONALDO: ?', 'NEEDS AL-NASSR PERMISSION', (255, 120, 60)),
]
def draw_hits(d, t):  # broadcast data cards: slide in from the right edge, accent bar, number + label
    slot = 0
    for kind, t0, big, small, col, *yo in HITS:
        lt = t - t0; end = [l['start'] + l['dur'] for l in LINES if l['start'] <= t0][-1]; hold = min(3.4, end - t0 + 0.3)
        if lt < 0 or lt > hold: continue
        e = ease(lt / 0.28) * (1 - ease((lt - hold + 0.25) / 0.25))
        fb = fB(150 if kind == 'num' else 104); fs = fO(38)
        bw = max(d.textlength(big, font=fb), d.textlength(small, font=fs)) + 110; bh = fb.size + 120
        x1 = W - 70 + (1 - e) * (bw + 80); x0 = x1 - bw; y0 = (yo[0] if yo else 300) + slot * (bh + 24); slot += 1
        d.rectangle([x0, y0, x1, y0 + bh], fill=(10, 11, 15, 225)); d.rectangle([x0, y0, x0 + 12, y0 + bh], fill=col)
        d.text((x0 + 56, y0 + 24), big, font=fb, fill=col if kind == 'stamp' else WHITE)
        d.line([(x0 + 56, y0 + fb.size + 46), (x1 - 40, y0 + fb.size + 46)], fill=(70, 72, 82), width=2)
        d.text((x0 + 56, y0 + fb.size + 62), small, font=fs, fill=GREY)
def cover(d, t):  # cold-open hook (user 04.12: grab people from the first second)
    if t > HOOK: return
    a = 1.0 if t < HOOK - 0.4 else max(0, (HOOK - t) / 0.4); A = int(255 * a)
    y = H * 0.70; f0 = fO(60); f1 = fB(200); f2 = fO(62)
    d.rectangle([0, y - 190, W, y + 185], fill=(8, 9, 12, int(165 * a)))
    d.line([(0, y - 190), (W, y - 190)], fill=ACC + (A,), width=5)
    d.text((W / 2, y - 125), 'MESSI & RONALDO', font=f0, fill=WHITE + (A,), anchor='mm')
    d.text((W / 2, y), 'NEVER TEAMMATES.', font=f1, fill=WHITE + (A,), anchor='mm')
    d.text((W / 2, y + 128), 'THAT COULD CHANGE ON DEC 20', font=f2, fill=ACC + (A,), anchor='mm')
def idx(t):
    j = 0
    for k, l in enumerate(LINES):
        if l['start'] <= t: j = k
    return j
def base(j, t):  # lines > 3 s cut to their B shot halfway (shot variety), short crossfade
    l = LINES[j]; dur = (LINES[j + 1]['start'] if j + 1 < len(LINES) else TOTAL) - l['start']; k = l['scene']; lt = max(0, t - l['start'])
    if dur > 2.9 and os.path.exists(f'hd/up/{k}b.jpg'):
        h = dur / 2
        if lt < h: return scene_img(k, lt, h + XF / FPS)
        b = scene_img(k + 'b', lt - h, dur - h + XF / FPS)
        return Image.blend(scene_img(k, lt, h + XF / FPS), b, ease((lt - h) * FPS / XF)) if lt - h < XF / FPS else b
    return scene_img(k, lt, dur + XF / FPS)
def frame(t):
    j = idx(t); ln = LINES[j]; lt = t - ln['start']; im = base(j, t)
    if j > 0 and lt < XF / FPS and ln['scene'] not in FLASH: im = Image.blend(base(j - 1, t), im, ease(lt * FPS / XF))
    if ln['scene'] in FLASH and lt < 0.15: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.7 * (1 - lt / 0.15))
    alt = ln['scene'] in ALT
    if alt: im = Image.blend(im, Image.new('RGB', (W, H), (60, 30, 120)), 0.10)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    caption(d, [dict(w, s=w['s'] + ln['start'], e=w['e'] + ln['start']) for w in ln['words']], t); chrome(d, t, alt); draw_hits(d, t); cover(d, t)
    im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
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
def mix(files, starts, out, fit=None):  # music ducks under the narration (sidechain), sfx on top
    ins = ['-i', MUSIC, '-i', 'audio/sfx.wav'] + sum([['-i', f] for f in files], [])
    fc = f'[0:a]atrim=0:{TOTAL},volume=0.24,afade=t=in:d=1,afade=t=out:st={TOTAL - 2.5}:d=2.5[m0];[1:a]volume=0.55[fx];'
    for i, (f, s) in enumerate(zip(files, starts)):
        tempo = fit[i] if fit else 1.0
        fc += f'[{i + 2}:a]' + (f'atempo={tempo:.3f},' if tempo > 1.001 else '') + f'adelay={int(s * 1000)}:all=1[v{i}];'
    fc += ''.join(f'[v{i}]' for i in range(len(files))) + f'amix=inputs={len(files)}:normalize=0,asplit=2[vo][sc];'
    fc += '[m0][sc]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=450:makeup=1[md];'
    fc += '[md][fx][vo]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '[a]', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', str(TOTAL), out], check=True)
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'stills':
        os.makedirs('logs', exist_ok=True)
        ts = [l['start'] + l['dur'] * 0.6 for l in LINES]; s = Image.new('RGB', (384 * 5, 216 * 3))
        s = Image.new('RGB', (384 * 4, 216 * 4)); [s.paste(frame(x).resize((384, 216)), ((i % 4) * 384, (i // 4) * 216)) for i, x in enumerate(ts[:16])]; s.save('logs/stills.jpg'); sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == 'part':   # parallel render: part i n -> logs/part_i.mp4
        i, n = int(sys.argv[2]), int(sys.argv[3]); N = int(TOTAL * FPS); a, b = N * i // n, N * (i + 1) // n
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-crf', '10', '-minrate', '24M', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', f'/dev/shm/w2/part_{i}.mp4'], stdin=subprocess.PIPE)
        for k in range(a, b): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == 'concat':
        n = int(sys.argv[2]); open('/dev/shm/w2/parts.txt', 'w').write(''.join(f"file 'part_{i}.mp4'\n" for i in range(n)))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', '/dev/shm/w2/parts.txt', '-c', 'copy', '/dev/shm/w2/video.mp4'], check=True)
    TR = not (len(sys.argv) > 1 and sys.argv[-1] == 'en')
    if len(sys.argv) == 1 or sys.argv[1] == 'video':
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', '/dev/shm/w2/video.mp4'], stdin=subprocess.PIPE)
        for n in range(int(TOTAL * FPS)): p.stdin.write(frame(n / FPS).tobytes())
        p.stdin.close(); p.wait()
    # EN mix -> final mp4 ; TR dub -> separate m4a (same timeline, lines tempo-fitted to their slot)
    os.makedirs('audio', exist_ok=True); build_sfx()
    mix([l['file'] for l in LINES], [l['start'] for l in LINES], 'logs/en.m4a')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '/dev/shm/w2/video.mp4', '-i', 'logs/en.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', OUT], check=True)
    if not TR: print('en done', round(TOTAL, 2)); sys.exit()
    import soundfile as sf
    trf, dur = [], []
    for i, l in enumerate(LINES):
        f = f'vo_tr/{i}t.wav'
        if not os.path.exists(f):
            import numpy as np; a, sr = sf.read(f'vo_tr/{i}.wav', dtype='float32'); nz = np.where(np.abs(a) > 0.01)[0]; sf.write(f, a[max(0, nz[0] - 400): nz[-1] + 1200], sr)
        d = sf.info(f).duration; trf.append(f); dur.append(d)
    # sequential fit: a line may start after its EN slot (prev end + 0.08); the tempo is spread over the remaining lines (cap 1.22)
    st, fit, cur = [], [], 0.0; ends = [LINES[i + 1]['start'] for i in range(len(LINES) - 1)] + [TOTAL - 0.6]
    for i, l in enumerate(LINES):
        s0 = max(l['start'], cur + 0.08); rest = sum(dur[i:]); room = ends[-1] - s0 - 0.08 * (len(LINES) - i - 1)
        tp = min(1.22, max(1.0, dur[i] / max(0.1, ends[i] - s0 - 0.08), rest / room))
        st.append(s0); fit.append(tp); cur = s0 + dur[i] / tp
    print('tr end', round(cur, 2), 'of', round(TOTAL, 2), 'max tempo', round(max(fit), 2))
    mix(trf, st, OUT.replace('.mp4', '.TR.m4a'), fit)
    print('done', round(TOTAL, 2))
