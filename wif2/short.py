# 60 s VERTICAL cut (IG Reels / TikTok, user 02.12 rule) of WHAT IF #2. Same pro VO lines (skips 2), 9:16 crops of the 2K 3D scenes
# with a face-to-face pan, same pro overlay language as film.py, 'FULL STORY ON YOUTUBE' end card. First frame = title cover (not black).
import os, sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL = (255, 214, 10); ACC = (255, 196, 0); WHITE = (255, 255, 255); RED = (215, 25, 35); GREY = (200, 203, 212)
ALL = json.load(open('lines.json'))
MODE = os.environ.get('MODE', '')
S30 = MODE == 's30'   # user 04.12: 30 s summary Short, 'the rest is on the channel'
PICK = [0, 3, 4, 11, 12, 13, 15] if S30 else [0, 1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 13, 14, 15]
TRIM = {11: 1.26, 15: 1.28} if S30 else {}   # drop 'But here's the thing.' / 'So tell me.' lead-ins
FOC = {'s01': (0.40, 0.62), 's02': (0.42, 0.66), 's03': (0.45, 0.55), 's04': (0.38, 0.64), 's05': (0.38, 0.64), 's06': (0.36, 0.66),
       's07': (0.72, 0.72), 's08': (0.5, 0.5), 's09': (0.44, 0.52), 's12': (0.45, 0.6), 's13': (0.52, 0.52), 's14': (0.62, 0.52),
       's15': (0.3, 0.7), 's16': (0.35, 0.67), 's01b': (0.36, 0.64), 's05b': (0.33, 0.36), 's06b': (0.36, 0.64), 's10b': (0.42, 0.6),
       's11b': (0.45, 0.55), 's16b': (0.4, 0.6), 's14b': (0.45, 0.5), 's07b': (0.5, 0.5)}
LINES, t = [], 0.0
for i in PICK:
    l = dict(ALL[i]); off = TRIM.get(i, 0.0); l['off'] = off
    if off: l['dur'] -= off; l['words'] = [dict(w, s=w['s'] - off, e=w['e'] - off) for w in l['words'] if w['s'] >= off]
    l['start'] = round(t, 3); LINES.append(l); t += l['dur']
END = 2.3 if S30 else 2.6; TOTAL = t + END
SHORTS = MODE in ('shorts', 's30')   # YouTube Shorts copy: fixed SUBSCRIBE pill + 'ON OUR CHANNEL' end card (Reels copy says 'ON YOUTUBE')
OUT = 'out/What If Messi and Ronaldo - Shorts 30s.mp4' if S30 else 'out/What If Messi and Ronaldo - YouTube Shorts.mp4' if SHORTS else 'out/What If Messi and Ronaldo - Reels TikTok 60s.mp4'
TMP = '/dev/shm/w2/' + ('s30' if S30 else 'ys' if SHORTS else 'sp')
CACHE = {}
WHIP = {'s02', 's04', 's06'}
VTOP = {'s04', 's05', 's05b', 's02', 's09'}   # heads near the top edge: no push-in, top-anchored
def src(k, lt):
    d = f'hd/clips/{k}'
    if os.path.isdir(d) and os.listdir(d):
        fs = CACHE.setdefault('c' + k, sorted(os.listdir(d))); return Image.open(f'{d}/{fs[min(len(fs) - 1, int(lt * 16))]}').convert('RGB')
    if k not in CACHE: CACHE[k] = Image.open(f'hd/up/{k}.jpg').convert('RGB')
    return CACHE[k]
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def scene(k, lt, dur):
    im = src(k, lt); e = ease(lt / dur); fx0, fx1 = FOC.get(k, (0.5, 0.5)); fx = fx0 + (fx1 - fx0) * e
    if k in WHIP: fx = fx0 + (fx1 - fx0) * ease((lt - dur / 2) / 0.35 + 0.5)   # two players far apart: hold on one, quick whip to the other (no slow drift over empty grass)
    z = 1.0 + (0.0 if k in VTOP else 0.06) * e; ch = im.height / z; cw = ch * W / H
    cx = min(max(0, fx * im.width - cw / 2), im.width - cw); cy = 0 if k in VTOP else (im.height - ch) / 2
    return im.transform((W, H), Image.AFFINE, (cw / W, 0, cx, 0, ch / H, cy), Image.BICUBIC)
def caption(d, words, t):
    cur = [w for w in words if w['s'] <= t + 0.05]
    if not cur: return
    i = len(cur) - 1; c0 = (i // 4) * 4; chunk = words[c0:c0 + 4]
    if t > chunk[-1]['e'] + 0.6 and i == len(words) - 1: return
    txt = ' '.join(w['w'] for w in chunk); f = fO(76)
    while d.textlength(txt, font=f) > W - 200 and f.size > 50: f = fO(f.size - 2)
    tw = d.textlength(txt, font=f); y = 1880
    d.rounded_rectangle([(W - tw) / 2 - 36, y - 62, (W + tw) / 2 + 36, y + 62], 16, fill=(8, 9, 12, 175)); d.text((W / 2, y), txt, font=f, fill=WHITE, anchor='mm')
def subpill(d):   # user 23.11/24.11: fixed red SUBSCRIBE pill all video long, bell + yellow promise line
    w, h = 820, 150; sx = (W - w) / 2; sy = 2330
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 75, fill=RED + (255,), outline=WHITE, width=5)
    bx, by = sx + 92, sy + h / 2 - 4
    d.pieslice([bx - 30, by - 36, bx + 30, by + 24], 180, 360, fill=WHITE); d.rectangle([bx - 30, by - 6, bx + 30, by + 18], fill=WHITE)
    d.polygon([(bx - 30, by + 14), (bx - 42, by + 26), (bx + 42, by + 26), (bx + 30, by + 14)], fill=WHITE); d.ellipse([bx - 9, by + 26, bx + 9, by + 42], fill=WHITE)
    cx = sx + 150 + (w - 190) / 2
    d.text((cx, sy + 52), 'SUBSCRIBE', font=fB(78), fill=WHITE, anchor='mm'); d.text((cx, sy + 112), 'A NEW WHAT IF EVERY WEEK', font=fB(44), fill=YEL, anchor='mm')
def chrome(d):
    if SHORTS: subpill(d)
    f1 = fB(52); f2 = fO(38); a, b = 'WHAT IF?', 'EPISODE 2'; aw = d.textlength(a, font=f1) + 44; bw = d.textlength(b, font=f2) + 44; x, y = 60, 150
    d.rectangle([x, y, x + aw, y + 74], fill=ACC); d.text((x + aw / 2, y + 37), a, font=f1, fill=(10, 10, 14), anchor='mm')
    d.rectangle([x + aw, y, x + aw + bw, y + 74], fill=(10, 11, 15, 215)); d.text((x + aw + bw / 2, y + 38), b, font=f2, fill=WHITE, anchor='mm')
    sg = '@somewhrightnow'; fs = fO(30); sw = d.textlength(sg, font=fs); tx1 = W - 60; tx0 = tx1 - sw - 80; ty0 = 166
    d.rounded_rectangle([tx0, ty0 - 16, tx1, ty0 + 52], 10, fill=(10, 11, 15, 215)); d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 50, ty0 + 36], 7, fill=RED)
    d.polygon([(tx0 + 28, ty0 + 15), (tx0 + 28, ty0 + 31), (tx0 + 40, ty0 + 23)], fill=WHITE); d.text((tx0 + 62, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
SPLIT = 2.65   # = s01 -> s01b switch; first frame is the IG/TikTok cover (never black)
def panel(im, fx, fy, cwf, t, ph):  # face crop for one half of the split, slow push-in
    w, h = im.size; z = 1 + 0.05 * ease(t / SPLIT); cw = w * cwf / z; ch = cw * ph / W
    x0 = min(max(0, fx * w - cw / 2), w - cw); y0 = min(max(0, fy * h - ch * 0.42), h - ch)
    return im.transform((W, ph), Image.AFFINE, (cw / W, 0, x0, 0, ch / ph, y0), Image.BICUBIC)
def split(t):
    im = src('s01', t); c = Image.new('RGB', (W, H))
    c.paste(panel(im, *SPL['top'], t, 1280), (0, 0)); c.paste(panel(im, *SPL['bot'], t, 1280), (0, 1280))
    return c
SPL = {'top': (0.60, 0.16, 0.36), 'bot': (0.41, 0.31, 0.36)}   # Ronaldo (head near the top edge) / Messi
def cover(d, t):
    if t > SPLIT: return
    A = int(255 * (1.0 if t < SPLIT - 0.35 else max(0, (SPLIT - t) / 0.35))); y = 1280
    d.rectangle([0, y - 190, W, y + 190], fill=(8, 9, 12, int(200 * A / 255)))
    d.line([(0, y - 190), (W, y - 190)], fill=ACC + (A,), width=6); d.line([(0, y + 190), (W, y + 190)], fill=ACC + (A,), width=6)
    d.text((W / 2, y - 122), 'MESSI & RONALDO', font=fO(64), fill=WHITE + (A,), anchor='mm')
    f = fB(200)
    while d.textlength('NEVER TEAMMATES.', font=f) > W - 140: f = fB(f.size - 4)
    d.text((W / 2, y + 2), 'NEVER TEAMMATES.', font=f, fill=WHITE + (A,), anchor='mm')
    d.text((W / 2, y + 128), 'THAT COULD CHANGE ON DEC 20', font=fO(60), fill=ACC + (A,), anchor='mm')
def frame(t):
    if t >= TOTAL - END:
        im = scene('s16', 3, 3).filter(ImageFilter.GaussianBlur(10)); im = Image.eval(im, lambda v: int(v * 0.35))
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        d.text((W / 2, 1050), 'FULL STORY', font=fB(190), fill=WHITE, anchor='mm'); d.text((W / 2, 1250), 'ON OUR CHANNEL' if SHORTS else 'ON YOUTUBE', font=fB(170 if SHORTS else 190), fill=ACC, anchor='mm')
        d.text((W / 2, 1450), '@somewhrightnow', font=fO(64), fill=WHITE, anchor='mm'); chrome(d)
        return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    j = max(k for k, l in enumerate(LINES) if l['start'] <= t); ln = LINES[j]; lt = t - ln['start']
    k = ln['scene']; dur = ln['dur']
    if dur > 2.9 and os.path.exists(f'hd/up/{k}b.jpg'):   # B shot halfway (same rule as film.py)
        h = dur / 2
        if lt < h: im = scene(k, lt, h)
        else:
            im = scene(k + 'b', lt - h, dur - h)
            if lt - h < 0.27: im = Image.blend(scene(k, lt, h), im, ease((lt - h) / 0.27))
    else: im = scene(k, lt, dur)
    if t < SPLIT: im = split(t)
    if j > 0 and lt < 0.15 and ln['scene'] in ('s04', 's07', 's13'): im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.7 * (1 - lt / 0.15))
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if t >= SPLIT: caption(d, [dict(w, s=w['s'] + ln['start'], e=w['e'] + ln['start']) for w in ln['words']], t)
    chrome(d); cover(d, t)
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        ts = [0.5] + [l['start'] + l['dur'] * 0.6 for l in LINES] + [TOTAL - 1]; s = Image.new('RGB', (180 * 8, 320 * 2))
        [s.paste(frame(x).resize((180, 320)), ((i % 8) * 180, (i // 8) * 320)) for i, x in enumerate(ts[:16])]; s.save(f'logs/short{MODE}_stills.jpg'); print(round(TOTAL, 1)); sys.exit()
    if sys.argv[1] == 'part':
        i, n = int(sys.argv[2]), int(sys.argv[3]); N = int(TOTAL * FPS); a, b = N * i // n, N * (i + 1) // n
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-tune', 'animation', '-crf', '14', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p', f'{TMP}_{i}.mp4'], stdin=subprocess.PIPE)
        for k in range(a, b): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); sys.exit()
    if sys.argv[1] == 'mux':
        n = int(sys.argv[2]); open(TMP + '.txt', 'w').write(''.join(f"file '{TMP}_{i}.mp4'\n" for i in range(n)))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', TMP + '.txt', '-c', 'copy', TMP + 'v.mp4'], check=True)
        ins = ['-i', TMP + 'v.mp4', '-i', '/home/user/Filmler/_music/Hero Theme.mp3'] + sum([['-ss', str(l['off']), '-i', l['file']] for l in LINES], [])
        fc = f'[1:a]atrim=0:{TOTAL},volume=0.24,afade=t=out:st={TOTAL - 2}:d=2[m0];' + ''.join(f'[{i + 2}:a]adelay={int(l["start"] * 1000)}:all=1[v{i}];' for i, l in enumerate(LINES))
        fc += ''.join(f'[v{i}]' for i in range(len(LINES))) + f'amix=inputs={len(LINES)}:normalize=0,asplit=2[vo][sc];[m0][sc]sidechaincompress=threshold=0.02:ratio=5:attack=30:release=450[md];'
        fc += '[md][vo]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]'
        subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(TOTAL), '-movflags', '+faststart', OUT], check=True); print('done', round(TOTAL, 1))
