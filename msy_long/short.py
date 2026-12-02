# 60 s VERTICAL cut of the long Messi-Yamal film for Instagram Reels / TikTok (user 02.12). Same VO lines, 9:16 full-screen crops
# of the upscaled 16:9 scenes (focus/pan per scene), word captions, 'FULL STORY ON YOUTUBE' end card. First frame NOT black (IG cover).
import os, sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1440, 2560, 30
F = '/home/user/Filmler/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
YEL = (255, 214, 10); WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (12, 13, 18)
ALL = json.load(open('lines.json'))
PICK = [0, 1, 2, 4, 3, 13, 17, 18, 21, 22, 24, 25, 26, 28, 29]
FOC = {'s01': (0.5, 0.5), 's02': (0.62, 0.62), 's03': (0.55, 0.55), 's05': (0.5, 0.5), 's04': (0.5, 0.5), 's14': (0.5, 0.5), 's18': (0.3, 0.42),
       's19': (0.5, 0.5), 's22': (0.4, 0.6), 's23': (0.22, 0.78), 's25': (0.55, 0.5), 's26': (0.45, 0.5), 's27': (0.4, 0.4), 's29': (0.4, 0.5), 's30': (0.6, 0.5)}
LINES, t = [], 0.0
for i in PICK:
    l = dict(ALL[i]); l['start'] = round(t, 3); LINES.append(l); t += l['dur']
END = 2.4; TOTAL = t + END
OUT = 'out/Messi Yamal - Reels TikTok 60s.mp4'
CACHE = {}
def src(k, lt):
    d = f'clips/{k}'
    if os.path.isdir(d) and os.listdir(d):
        fs = CACHE.setdefault('c' + k, sorted(os.listdir(d))); return Image.open(f'{d}/{fs[min(len(fs) - 1, int(lt * FPS))]}').convert('RGB')
    if k not in CACHE: CACHE[k] = Image.open(f'up/{k}.png' if os.path.exists(f'up/{k}.png') else f'img/{k}.png').convert('RGB')
    return CACHE[k]
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def scene(k, lt, dur):
    im = src(k, lt); e = ease(lt / dur); fx0, fx1 = FOC.get(k, (0.5, 0.5)); fx = fx0 + (fx1 - fx0) * e
    z = 1.0 + 0.08 * e; ch = im.height / z; cw = ch * W / H
    cx = min(max(0, fx * im.width - cw / 2), im.width - cw); cy = (im.height - ch) / 2
    return im.crop((int(cx), int(cy), int(cx + cw), int(cy + ch))).resize((W, H), Image.BICUBIC)
def caption(d, words, t):
    cur = [w for w in words if w['s'] <= t + 0.05]
    if not cur: return
    i = len(cur) - 1; c0 = (i // 3) * 3; chunk = words[c0:c0 + 3]
    if t > chunk[-1]['e'] + 0.5 and i == len(words) - 1: return
    f = fB(140); parts = [(w['w'].upper(), YEL if j == i - c0 else WHITE) for j, w in enumerate(chunk) if w['s'] <= t + 0.05]
    tw = sum(d.textlength(p + ' ', font=f) for p, _ in parts)
    while tw > W - 120 and f.size > 70: f = fB(f.size - 6); tw = sum(d.textlength(p + ' ', font=f) for p, _ in parts)
    x = (W - tw) / 2
    for p, col in parts: d.text((x, 1800), p, font=f, fill=col, stroke_width=12, stroke_fill=(0, 0, 0)); x += d.textlength(p + ' ', font=f)
def chrome(d):
    fb = fO(36); lab = 'FOOTBALL STORIES'; bw = d.textlength(lab, font=fb) + 44
    d.rounded_rectangle([60, 128, 60 + bw, 190], 14, fill=YEL); d.text((82, 135), lab, font=fb, fill=(10, 10, 14))
    sg = '@somewhrightnow'; fs = fO(28); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 76; ty0 = 150
    d.rounded_rectangle([tx0, ty0 - 18, tx1, ty0 + 48], 20, fill=PLATE); d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 48, ty0 + 34], 7, fill=RED)
    d.polygon([(tx0 + 28, ty0 + 15), (tx0 + 28, ty0 + 29), (tx0 + 39, ty0 + 22)], fill=WHITE); d.text((tx0 + 58, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
def frame(t):
    if t >= TOTAL - END:   # end card on the last scene, darkened
        im = scene('s30', LINES[-1]['dur'], LINES[-1]['dur']).filter(ImageFilter.GaussianBlur(10)); im = Image.eval(im, lambda v: int(v * 0.35)); d = ImageDraw.Draw(im)
        d.text((W / 2, 1050), 'FULL STORY', font=fB(190), fill=WHITE, anchor='mm'); d.text((W / 2, 1250), 'ON YOUTUBE', font=fB(190), fill=YEL, anchor='mm')
        d.text((W / 2, 1450), '@somewhrightnow', font=fO(64), fill=WHITE, anchor='mm'); chrome(d); return im
    j = max(k for k, l in enumerate(LINES) if l['start'] <= t) if t >= 0 else 0; ln = LINES[j]; lt = t - ln['start']
    im = scene(ln['scene'], lt, ln['dur'])
    if j > 0 and lt < 0.15 and ln['scene'] in ('s14', 's26', 's27'): im = Image.blend(im, Image.new('RGB', (W, H), WHITE), 0.7 * (1 - lt / 0.15))
    d = ImageDraw.Draw(im); caption(d, [dict(w, s=w['s'] + ln['start'], e=w['e'] + ln['start']) for w in ln['words']], t); chrome(d)
    return im
if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        ts = [l['start'] + l['dur'] * 0.6 for l in LINES] + [TOTAL - 1]; s = Image.new('RGB', (180 * 8, 320 * 2))
        [s.paste(frame(x).resize((180, 320)), ((i % 8) * 180, (i // 8) * 320)) for i, x in enumerate(ts)]; s.save('logs/short_stills.jpg'); sys.exit()
    if sys.argv[1] == 'part':
        i, n = int(sys.argv[2]), int(sys.argv[3]); N = int(TOTAL * FPS); a, b = N * i // n, N * (i + 1) // n
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', f'logs/sp_{i}.mp4'], stdin=subprocess.PIPE)
        for k in range(a, b): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); sys.exit()
    if sys.argv[1] == 'mux':
        n = int(sys.argv[2]); open('logs/sp.txt', 'w').write(''.join(f"file 'sp_{i}.mp4'\n" for i in range(n)))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'logs/sp.txt', '-c', 'copy', 'logs/sv.mp4'], check=True)
        ins = ['-i', 'logs/sv.mp4', '-ss', '20', '-i', '/home/user/Filmler/_music/Inspired.mp3'] + sum([['-i', l['file']] for l in LINES], [])
        fc = f'[1:a]atrim=0:{TOTAL},volume=0.14,afade=t=out:st={TOTAL - 2}:d=2[m];' + ''.join(f'[{i + 2}:a]adelay={int(l["start"] * 1000)}:all=1[v{i}];' for i, l in enumerate(LINES))
        fc += '[m]' + ''.join(f'[v{i}]' for i in range(len(LINES))) + f'amix=inputs={len(LINES) + 1}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]'
        subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(TOTAL), '-movflags', '+faststart', OUT], check=True); print('done', round(TOTAL, 1))
