# Finance Riddle Shorts: AutoClip (zero-key plan) cuts + reframes 9:16 and burns captions; this adds our layer on top at 1440x2560:
# opening hook (first 2.4 s), number cards at the right moments, small logo, end card 'FULL STORY ON OUR CHANNEL'.
# usage: python3 shorts.py <autoclip_out.mp4> <clip_id>
import json, os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
here = os.path.dirname(os.path.abspath(__file__))
g = {'__file__': f'{here}/film.py'}
exec(open(f'{here}/film.py').read().split('if __name__')[0], g)
L, CARD, card_img = g['L'], g['CARD'], g['card_img']
W, H = 1440, 2560
PLAN = json.load(open(os.environ.get('PLAN', '/dev/shm/acplan/plan.json')))
F = '/home/user/Filmler/fonts/'
LOGO = '/home/user/Filmler/kanal2/brand/logo_800x800.png'
HOOK = {'money_from_nothing': ('YOUR BANK JUST', 'CREATED MONEY?'), 'goldsmith_trick': ('THE TRICK BEHIND', 'EVERY BANK'),
        'germany_1923': ('$1 = 4.2 TRILLION', 'MARKS. HOW?'), 'who_owns_us_debt': ('$40 TRILLION DEBT.', "IT'S NOT CHINA.")}

src, cid = sys.argv[1], sys.argv[2]
clip = next(c for c in PLAN['clips'] if c['id'] == cid)
segs = clip.get('scenes') or [{'start': clip['start'], 'end': clip['end']}]
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
T = f'/dev/shm/ma/sh_{cid}'; os.makedirs(T, exist_ok=True)


def to_clip(t):  # source time -> clip time
    off = 0
    for s in segs:
        if s['start'] <= t < s['end']:
            return off + t - s['start']
        off += s['end'] - s['start']
    return None


def text_png(lines, path, size=150):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(F + 'Anton-Regular.ttf', size)
    y = 760
    d.rectangle([0, y - 60, W, y + len(lines) * (size + 40) + 40], fill=(6, 8, 12, 215))
    for i, s in enumerate(lines):
        col = (255, 214, 0) if i == len(lines) - 1 else (255, 255, 255)
        d.text((W // 2, y + i * (size + 40)), s, font=f, fill=col, anchor='ma', stroke_width=6, stroke_fill=(0, 0, 0))
    im.save(path)


ins, flt = ['-i', src], ['[0:v]scale=1440:2560:flags=lanczos,setsar=1[b0]']
k = 0
def add(path, a, b, x=0, y=0):
    global k
    ins.extend(['-loop', '1', '-t', f'{dur:.2f}', '-i', path]); n = len(ins) // 2 - 1 if False else None
    idx = sum(1 for v in ins if v == '-i') - 1
    flt.append(f"[b{k}][{idx}:v]overlay={x}:{y}:enable='between(t,{a:.2f},{b:.2f})'[b{k + 1}]"); k += 1

# hook
text_png(HOOK[cid], f'{T}/hook.png'); add(f'{T}/hook.png', 0, 2.4)
# cards
for l in L:
    c = CARD.get(l['id'])
    if not c:
        continue
    a = to_clip(l['start'] + .15)
    if a is None:
        continue
    b = a + l['dur'] + .4
    im = card_img(c[0], c[1], c[2]); Image.fromarray(im).save(f'{T}/c{l["id"]}.png')
    add(f'{T}/c{l["id"]}.png', a, min(b, dur), (W - im.shape[1]) // 2, 300)
# logo (top-right, small)
lg = Image.open(LOGO).convert('RGBA').resize((150, 150)); m = Image.new('L', (150, 150), 0); ImageDraw.Draw(m).ellipse([0, 0, 149, 149], fill=255)
lg.putalpha(m); lg.save(f'{T}/logo.png'); add(f'{T}/logo.png', 0, dur, W - 200, 90)
# end card
text_png(['FULL STORY', 'ON OUR CHANNEL'], f'{T}/end.png', 140); add(f'{T}/end.png', dur - 2.6, dur)
out = f'/dev/shm/ma/short_{cid}.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(flt), '-map', f'[b{k}]', '-map', '0:a',
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p',
                '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
                '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', f'{dur:.2f}', '-movflags', '+faststart', out], check=True)
print(out, round(dur, 1))
