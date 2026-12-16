#!/usr/bin/env python3
"""Vertical Short (1440x2560, ~55 s) cut from the finished Christmas 1926 film.
Layout (user rule 'ekrana sığsın'): the whole 16:9 frame in the middle, a blurred darker copy behind,
channel title on top, word-by-word captions under the frame, a hook in the first 2.4 s (first frame is
never black: the span starts after the film's fade-in), an end card 'FULL STORY ON OUR CHANNEL'.
usage: short.py <film.mp4> <out.mp4>
"""
import json, os, subprocess, sys
import soundfile as sf
import numpy as np
from PIL import Image, ImageDraw, ImageFont

P = '/home/user/Filmler/kanal3/xmas1926/film'
SRC, OUT = sys.argv[1], sys.argv[2]
TMP = '/dev/shm/xmshort'; os.makedirs(TMP, exist_ok=True)
W, H = 1440, 2560
FY = 820                      # top of the 16:9 frame (1440x810)
LINES = [1, 2, 4, 5, 6, 12, 13, 26, 30, 31, 32, 41]
END = 2.6                     # end card seconds
FONT = f'{P}/fonts/cond.ttf'

tim = json.load(open(f'{P}/audio/timing.json'))
seg = {s['id']: s for s in tim['segments']}
spans = []
for i in LINES:
    a = seg[i]['start'] - 0.22
    b = seg[i]['end'] + (0.25 if i != 32 else 0.6)
    spans.append((i, a, b))

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-1500:]); sys.exit(1)

# 1) cut the spans and join them (16:9, with the film's own mix)
parts = []
for k, (i, a, b) in enumerate(spans):
    f = f'{TMP}/p{k:02d}.mp4'
    # first span: the film is still fading in from black at its start, so take the picture from 1.0 s
    # (fully up) and hold its first frame for the gap; the audio keeps the real start
    vs = max(a, 1.0) if k == 0 else a
    pad = f',tpad=start_mode=clone:start_duration={vs - a:.3f}' if vs > a else ''
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{vs:.3f}', '-i', SRC, '-ss', f'{a:.3f}', '-i', SRC, '-t', f'{b - a:.3f}',
         '-map', '0:v', '-map', '1:a',
         '-vf', 'scale=1440:810:flags=lanczos,fps=30' + pad, '-af', 'afade=t=in:d=0.05,afade=t=out:st=%.3f:d=0.08' % (b - a - 0.08),
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-c:a', 'pcm_s16le', '-ar', '48000', f])
    parts.append(f)
# end card: hold the last frame of the closing span
last = parts[-1]
run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.1', '-i', last, '-frames:v', '1', f'{TMP}/last.png'])
run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', f'{TMP}/last.png', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
     '-t', str(END), '-vf', 'fps=30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-c:a', 'pcm_s16le', f'{TMP}/end.mp4'])
parts.append(f'{TMP}/end.mp4')
open(f'{TMP}/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/list.txt', '-c:v', 'libx264', '-preset', 'veryfast',
     '-crf', '12', '-c:a', 'pcm_s16le', f'{TMP}/joined.mp4'])
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{TMP}/joined.mp4'],
                           capture_output=True, text=True).stdout)

# 2) word timings: whisper word timestamps on each line's clean take
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8')
words, t0 = [], 0.0
for (i, a, b) in spans:
    au, sr = sf.read(f'{P}/audio/lines/seg{i:02d}.wav', dtype='float32')
    if au.ndim > 1: au = au.mean(1)
    from scipy.signal import resample_poly
    au16 = resample_poly(au, 1, sr // 16000).astype('float32') if sr != 16000 else au
    sg, _ = m.transcribe(au16, word_timestamps=True, beam_size=5, language='en')
    off = t0 + (seg[i]['start'] - a)
    # the take's own leading silence is already inside narration timing: align first word to line start
    ws = [w for s in sg for w in s.words]
    if ws:
        lead = ws[0].start
        for w in ws:
            words.append((off + w.start - lead, off + w.end - lead, w.word.strip()))
    t0 += b - a

# 3) ASS captions: chunks of up to 3 words, the spoken word in yellow
def ts(x):
    h = int(x // 3600); mi = int(x % 3600 // 60); s = x % 60
    return f'{h}:{mi:02d}:{s:05.2f}'
chunks, cur = [], []
for w in words:
    cur.append(w)
    if len(cur) == 3 or w[2].endswith(('.', '?', '!', ',', ':')):
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
ev = []
for ch in chunks:
    for k, (a, b, t) in enumerate(ch):
        nb = ch[k + 1][0] if k + 1 < len(ch) else b + 0.15
        txt = ' '.join(('{\\c&H28D6FF&}' + x[2].upper() + '{\\c&HFFFFFF&}') if j == k else x[2].upper() for j, x in enumerate(ch))
        ev.append(f'Dialogue: 0,{ts(a)},{ts(max(nb, a + 0.08))},Cap,,0,0,0,,{txt}')
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Bebas Neue,150,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,7,3,8,60,60,{FY + 810 + 110},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(ev) + '\n'
open(f'{TMP}/cap.ass', 'w').write(ass)

# 4) graphics: top title (always), hook (first 2.4 s), end card, subscribe pill
def font(s): return ImageFont.truetype(FONT, s)
def shadow(d, xy, txt, f, fill, anchor='mm', sh=8):
    d.text((xy[0] + sh, xy[1] + sh), txt, font=f, fill=(0, 0, 0, 200), anchor=anchor)
    d.text(xy, txt, font=f, fill=fill, anchor=anchor)
top = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(top)
d.text((W // 2, 300), 'FOUR GENERATIONS AGO', font=font(92), fill=(226, 178, 72, 255), anchor='mm')
d.line([(W // 2 - 420, 360), (W // 2 + 420, 360)], fill=(226, 178, 72, 200), width=4)
shadow(d, (W // 2, 560), 'CHRISTMAS 1926', font(210), (255, 255, 255, 255))
# subscribe pill
pw, ph, py = 860, 150, H - 330
d.rounded_rectangle([W // 2 - pw // 2, py, W // 2 + pw // 2, py + ph], ph // 2, fill=(200, 20, 20, 255))
d.text((W // 2, py + ph // 2 - 22), 'SUBSCRIBE', font=font(92), fill=(255, 255, 255, 255), anchor='mm')
d.text((W // 2, py + ph // 2 + 42), 'A NEW STORY FROM 100 YEARS AGO', font=font(44), fill=(255, 214, 40, 255), anchor='mm')
top.save(f'{TMP}/top.png')
hook = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(hook)
d.rectangle([0, FY - 10, W, FY + 820], fill=(0, 0, 0, 70))
shadow(d, (W // 2, FY + 250), 'CANDLES ON THE TREE.', font(140), (255, 255, 255, 255))
shadow(d, (W // 2, FY + 420), 'LEAD ON THE BRANCHES.', font(140), (255, 255, 255, 255))
shadow(d, (W // 2, FY + 590), 'POISON IN THE PUNCH.', font(140), (255, 70, 60, 255))
hook.save(f'{TMP}/hook.png')
endc = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(endc)
d.rectangle([0, 0, W, H], fill=(10, 8, 6, 170))
shadow(d, (W // 2, 1120), 'FULL STORY', font(230), (255, 255, 255, 255))
shadow(d, (W // 2, 1330), 'ON OUR CHANNEL', font(150), (255, 214, 40, 255))
endc.save(f'{TMP}/endcard.png')

# 5) compose
fc = (f"[0:v]split=2[a][b];"
      f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=40:3,eq=brightness=-0.22:saturation=0.8[bg];"
      f"[bg][b]overlay=0:{FY}[v1];"
      f"[v1][1:v]overlay=0:0[v2];"
      f"[v2][2:v]overlay=0:0:enable='lt(t,2.4)'[v3];"
      f"[v3]ass={TMP}/cap.ass:fontsdir={P}/fonts[v4];"
      f"[v4][3:v]overlay=0:0:enable='gte(t,{dur - END:.3f})'[v5];"
      f"[0:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[au]")
run(['ffmpeg', '-v', 'error', '-y', '-i', f'{TMP}/joined.mp4', '-loop', '1', '-i', f'{TMP}/top.png', '-loop', '1', '-i', f'{TMP}/hook.png',
     '-loop', '1', '-i', f'{TMP}/endcard.png', '-filter_complex', fc, '-map', '[v5]', '-map', '[au]', '-t', f'{dur:.3f}',
     '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M', '-pix_fmt', 'yuv420p',
     '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-r', '30',
     '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', OUT])
print(OUT, round(dur, 2), 's')
