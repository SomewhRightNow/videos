# STORY SHORT (ZelvaStudio-style: illustrated scenes + narrator + word-by-word yellow captions).
# Neymar's 500th career goal: free kick 62', Vitória 2-3 Santos, Barradão, 29.11.2026. 826 games; Santos/PSG/Barcelona/Brazil.
# Sources: Itatiaia, Band, Yahoo Sports, BNews, ESPN 401841332. Images: our own Z-Image Turbo renders (img/). Music: Kevin MacLeod 'Investigations'.
# Pipeline: vo.py (Chatterbox per line) -> words.json (faster-whisper word times) -> this script (Ken Burns / optional Wan clips, captions, mix).
import os, sys, json, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL = (255, 214, 10); WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (12, 13, 18)
LINES = json.load(open('lines.json'))          # [{scene, text, file, start, dur, words:[{w,s,e}]}]
TOTAL = LINES[-1]['start'] + LINES[-1]['dur'] + 1.0
# camera move per scene: (zoom0, zoom1, dx, dy) in fractions
CAM = {'s1': (1.00, 1.10, 0, 0.02), 's2': (1.08, 1.00, 0.02, 0), 's3': (1.00, 1.12, 0, -0.03), 's4': (1.05, 1.15, 0, 0.02), 's5': (1.00, 1.18, 0, 0),
       's6': (1.10, 1.02, -0.03, 0), 's7': (1.15, 1.00, 0, 0), 's8': (1.00, 1.10, 0, -0.02), 's9': (1.00, 1.08, 0, 0.03)}
IMG, CLIP = {}, {}
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def still(k):
    if k not in IMG:
        p = f'img/{k}.png' if os.path.exists(f'img/{k}.png') else 'img/s1.png'
        im = Image.open(p).convert('RGB').resize((int(W * 1.2), int(H * 1.2)), Image.LANCZOS)
        IMG[k] = im.filter(ImageFilter.UnsharpMask(1.6, 50, 2))
    return IMG[k]
def clip_frame(k, u):  # optional Wan subtle-motion clip: clips/<k>/f_XXXX.png (already QC'd)
    d = f'clips/{k}'
    if not os.path.isdir(d): return None
    fs = CLIP.setdefault(k, sorted(os.listdir(d)))
    if not fs: return None
    im = Image.open(f'{d}/{fs[min(len(fs) - 1, int(u * len(fs)))]}').convert('RGB')
    return im.resize((int(W * 1.2), int(H * 1.2)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 50, 2))
def scene_img(k, u):
    src = clip_frame(k, u) or still(k); z0, z1, dx, dy = CAM.get(k, (1, 1.08, 0, 0)); e = ease(u)
    z = z0 + (z1 - z0) * e; cw, ch = src.width / z / 1.2 * 1.2 / 1.0, src.height / z
    cw = src.width / z; ch = src.height / z
    cx = (src.width - cw) / 2 + dx * src.width * e; cy = (src.height - ch) / 2 + dy * src.height * e
    cx = max(0, min(src.width - cw, cx)); cy = max(0, min(src.height - ch, cy))
    return src.crop((int(cx), int(cy), int(cx + cw), int(cy + ch))).resize((W, H), Image.LANCZOS)
def caption(d, words, t):
    # show the current 1-3 word chunk, the spoken word highlighted in yellow, others white; big, heavy outline
    cur = [w for w in words if w['s'] <= t + 0.05]
    if not cur: return
    i = len(cur) - 1; c0 = (i // 3) * 3; chunk = words[c0:c0 + 3]
    if t > chunk[-1]['e'] + 0.6 and i == len(words) - 1: return
    f = fB(150); parts = [(w['w'].upper(), YEL if j == i - c0 else WHITE) for j, w in enumerate(chunk) if w['s'] <= t + 0.05]
    tw = sum(d.textlength(p + ' ', font=f) for p, _ in parts)
    while tw > W - 120 and f.size > 70: f = fB(f.size - 6); tw = sum(d.textlength(p + ' ', font=f) for p, _ in parts)
    x = (W - tw) / 2; y = 1780
    for p, col in parts:
        d.text((x, y), p, font=f, fill=col, stroke_width=12, stroke_fill=(0, 0, 0)); x += d.textlength(p + ' ', font=f)
EP = int(os.environ.get('EP', '1'))
def chrome(d):
    fb = fO(34); lab = f'FOOTBALL STORIES  #{EP}'; bw = d.textlength(lab, font=fb) + 44
    d.rounded_rectangle([60, 128, 60 + bw, 188], 14, fill=YEL); d.text((82, 136), lab, font=fb, fill=(10, 10, 14))
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 70; ty0 = 150
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE); d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED)
    d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE); d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    w, h = 760, 130; sx = (W - w) / 2; sy = 2400
    d.rounded_rectangle([sx, sy, sx + w, sy + h], 65, fill=RED, outline=WHITE, width=4)
    f1 = fB(64); f3 = fB(40); t1, t2 = 'SUBSCRIBE', 'A NEW STORY EVERY DAY'; t1w = d.textlength(t1, font=f1); bx = sx + (w - t1w) / 2
    d.text((bx, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (w - d.textlength(t2, font=f3)) / 2, sy + 80), t2, font=f3, fill=YEL)
def frame(t):
    L = [l for l in LINES if l['start'] <= t] or LINES[:1]; ln = L[-1]
    u = (t - ln['start']) / max(0.1, ln['dur']); im = scene_img(ln['scene'], min(1, max(0, u)))
    if ln['scene'] in ('s7', 's8') and 0 <= t - ln['start'] < 0.15: im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.6 * (1 - (t - ln['start']) / 0.15))
    d = ImageDraw.Draw(im)
    words = [dict(w, s=w['s'] + ln['start'], e=w['e'] + ln['start']) for w in ln['words']]
    caption(d, words, t); chrome(d)
    if t > TOTAL - 0.5: im = Image.eval(im, lambda v, q=(TOTAL - t) / 0.5: int(v * max(0, q)))
    return im
if __name__ == '__main__':
    if len(sys.argv) > 1:
        ts = [l['start'] + l['dur'] * 0.6 for l in LINES]; s = Image.new('RGB', (180 * len(ts), 320))
        [s.paste(frame(x).resize((180, 320)), (i * 180, 0)) for i, x in enumerate(ts)]; s.save('logs/stills.jpg'); sys.exit()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', 'logs/video.mp4'], stdin=subprocess.PIPE)
    for n in range(int(TOTAL * FPS)): p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close(); p.wait()
    ins = ['-i', 'logs/video.mp4', '-i', '/home/user/Filmler/_music/Investigations.mp3'] + sum([['-i', l['file']] for l in LINES], [])
    fc = f'[1:a]atrim=0:{TOTAL},volume=0.16,afade=t=out:st={TOTAL - 1.2}:d=1.2[m];' + ''.join(f'[{i + 2}:a]adelay={int(l["start"] * 1000)}:all=1[v{i}];' for i, l in enumerate(LINES))
    fc += '[m]' + ''.join(f'[v{i}]' for i in range(len(LINES))) + f'amix=inputs={len(LINES) + 1}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                    '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-t', str(TOTAL), '-movflags', '+faststart', 'out/Neymar 500 Story.mp4'], check=True)
    print('done', TOTAL)
