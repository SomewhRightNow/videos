# THE JANITOR — 30 s vertical edit (1440x2560, 30 fps). Inputs: hd/out/up (stills), hd/out/clips (Wan 16 fps frames), vo/, words.json.
# Stills -> depth_parallax (2.5D), clips -> raw 16 fps frames (no interpolation), film_finish, word captions + hook, VO + music + CC0 SFX, -14 LUFS.
import json, os, subprocess, sys, numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
sys.path.insert(0, P); from script import L
W, H, FPS = 1440, 2560, 30
T = '/home/user/Filmler/_engine/tools'; SFX = '/home/user/Filmler/_sfx/sfx-kit/sounds'
os.makedirs('build/seg', exist_ok=True)
words = {int(k): v for k, v in json.load(open('words.json')).items()}
dur = [float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'vo/{i:02d}.wav'], capture_output=True, text=True).stdout) for i in range(len(L))]
LEAD, GAP, TAIL = 0.30, 0.28, 1.4
GAPS = {3: 0.45, 5: 0.35}  # small breath before the reveal and after the backstory
start = []; t = LEAD
for i, d in enumerate(dur): start.append(t); t += d + GAPS.get(i, GAP)
END = start[-1] + dur[-1] + TAIL
def wt(i, w, k=0):  # absolute start time of the k-th occurrence of word w in line i
    n = 0
    for x in words[i]:
        if x[0].lower().strip('.,!?') == w:
            if n == k: return start[i] + x[1]
            n += 1
    raise KeyError((i, w))
# shot list: (start time, kind, key, extra)
cut = [
 (0, 'clip', 's01', dict(a=1)),
 (start[1], 'clip', 's02', dict(a=1)),
 (wt(1, 'in') - 0.05, 'still', 's03', dict(move='dolly', amt=0.8)),
 (start[2], 'clip', 's04', dict(a=1)),
 (wt(2, 'brought') - 0.1, 'still', 's05', dict(move='dolly', amt=0.9)),
 (start[3] - 0.1, 'still', 's06', dict(move='dolly', amt=1.2)),
 (start[4], 'still', 's07', dict(move='dolly', amt=0.7)),
 (wt(4, 'sat') - 0.1 - 1.72, 'clip', 's07', dict(a=22)),
 (wt(4, 'sat') - 0.1, 'still', 's08', dict(move='dolly', amt=1.0)),
 (start[5], 'still', 's10', dict(move='dolly', amt=0.9)),
 (wt(5, 'he', 1) - 0.1, 'clip', 's09', dict(a=1)),
 (start[6] - 0.05, 'clip', 's11_alt', dict(a=1)),
 (start[7] - 0.05, 'still', 's12', dict(move='dolly', amt=0.8)),
]
segs = []
for j, (t0, kind, key, ex) in enumerate(cut):
    t1 = cut[j + 1][0] if j + 1 < len(cut) else END
    segs.append(dict(t0=t0, t1=t1, kind=kind, key=key, **ex))
for s in segs: print(f"{s['key']:8s} {s['t0']:6.2f}-{s['t1']:6.2f} ({s['t1']-s['t0']:.2f}s) {s['kind']}")
print('END', round(END, 2))

def render(j):
    s = segs[j]; d = s['t1'] - s['t0']; out = f'build/seg/{j:02d}.mp4'
    if os.path.exists(out) and os.environ.get('REDO') != '1': return out
    if s['kind'] == 'still':
        subprocess.run(['python3', f'{T}/depth_parallax.py', f"hd/out/up/{s['key']}.jpg", out, '--w', str(W), '--h', str(H), '--dur', f'{d + 0.1:.3f}',
                        '--fps', str(FPS), '--move', s['move'], '--amt', str(s['amt'])], check=True, capture_output=True)
    else:
        a = s['a']; nf = 49 - a + 1; need = int(np.ceil(d * 16)) + 2
        hold = max(0, need - nf)  # hold the last frame if the clip is shorter than the shot
        vf = (f"scale={W}:{H}:flags=lanczos,tpad=stop_mode=clone:stop_duration={hold / 16 + 0.2:.3f},fps={FPS}")
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '16', '-start_number', str(a), '-i', f"hd/out/clips/{s['key']}/f_%03d.jpg",
                        '-vf', vf, '-t', f'{d + 0.1:.3f}', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', out], check=True)
    return out
if os.environ.get('AUDIO_ONLY') != '1':
    with ThreadPoolExecutor(2) as ex: files = list(ex.map(render, range(len(segs))))

    # exact-frame concat
    lst = open('build/list.txt', 'w')
    fr = [round(s['t0'] * FPS) for s in segs] + [round(END * FPS)]
    for j, f in enumerate(files):
        n = fr[j + 1] - fr[j]
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-frames:v', str(n), '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', '-r', str(FPS), f'build/seg/c{j:02d}.mp4'], check=True)
        lst.write(f"file 'seg/c{j:02d}.mp4'\n")
    lst.close()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'build/list.txt', '-c', 'copy', 'build/cat.mp4'], check=True)
    subprocess.run(['python3', f'{T}/film_finish.py', 'build/cat.mp4', 'build/fin.mp4', '--strength', '0.6'], check=True)

    # ---------------- overlays: hook + word captions ----------------
    FB = '/home/user/Filmler/fonts/Anton-Regular.ttf'
    fcap = ImageFont.truetype(FB, 118); fhook = ImageFont.truetype(FB, 132); FONTS = {z: ImageFont.truetype(FB, z) for z in (118, 104, 92, 82)}
    chunks = []  # (t0, t1, [(word, ws, we)])
    for i in range(len(L)):
        ws = [(w[0], start[i] + w[1], start[i] + w[2]) for w in words[i]]
        k = 0
        while k < len(ws):
            c = ws[k:k + 3]
            if len(c) == 3 and c[1][0].endswith((',', '.')): c = c[:2]
            chunks.append(c); k += len(c)
    spans = []
    for n, c in enumerate(chunks):
        nxt = chunks[n + 1][0][1] if n + 1 < len(chunks) else END
        spans.append((c[0][1] - 0.05, min(nxt, c[-1][2] + 0.6), c))
    def stroke_text(d, xy, txt, font, fill, sw=9):
        d.text(xy, txt, font=font, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0))
    def overlay(t):
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        if t < 2.5:  # hook (first frame = cover)
            a = 255 if t < 2.2 else int(255 * (2.5 - t) / 0.3)
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); e = ImageDraw.Draw(lay)
            l1, l2 = 'HE WAS "JUST"', 'THE JANITOR...'
            for k, (s, col) in enumerate([(l1, (255, 255, 255)), (l2, (255, 214, 0))]):
                bw = e.textlength(s, font=fhook); stroke_text(e, ((W - bw) / 2, 300 + k * 160), s, fhook, col, 10)
            lay.putalpha(Image.fromarray((np.array(lay.split()[3]) * (a / 255)).astype(np.uint8))); im = Image.alpha_composite(im, lay); d = ImageDraw.Draw(im)
        for (a0, a1, c) in spans:
            if a0 <= t < a1:
                txt = [w[0].upper() for w in c]; fc_ = fcap; sp = 28
                for sz in (118, 104, 92, 82):
                    fc_ = FONTS[sz]; widths = [d.textlength(q, font=fc_) for q in txt]; tot = sum(widths) + sp * (len(txt) - 1)
                    if tot < W - 140: break
                x = (W - tot) / 2; y = int(H * 0.70)
                pop = min(1.0, (t - a0) / 0.08)
                act = max([k for k, q in enumerate(c) if q[1] - 0.03 <= t] or [0])
                for k, ((w, ws, we), s, bw) in enumerate(zip(c, txt, widths)):
                    col = (255, 214, 0) if k == act else (255, 255, 255)
                    stroke_text(d, (x, y + (1 - pop) * 14), s, fc_, col, 10); x += bw + sp
                break
        return im
    cmd_in = ['ffmpeg', '-v', 'error', '-i', 'build/fin.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    cmd_out = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-tune', 'animation', '-pix_fmt', 'yuv420p', 'build/ov.mp4']
    pi = subprocess.Popen(cmd_in, stdout=subprocess.PIPE); po = subprocess.Popen(cmd_out, stdin=subprocess.PIPE)
    n = 0
    while True:
        b = pi.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        fr_im = Image.frombytes('RGB', (W, H), b).convert('RGBA')
        po.stdin.write(Image.alpha_composite(fr_im, overlay(n / FPS)).convert('RGB').tobytes()); n += 1
    po.stdin.close(); po.wait(); print('frames', n)


# ---------------- audio ----------------
inputs, filt = [], []
for i in range(len(L)):
    inputs += ['-i', f'vo/{i:02d}.wav']; filt.append(f'[{i}:a]aresample=48000,adelay={int(start[i] * 1000)}:all=1[v{i}]')
vo_mix = ''.join(f'[v{i}]' for i in range(len(L))) + f'amix=inputs={len(L)}:normalize=0[vo]'
sfx = [  # (file, time, gain dB)
 ('whooshes/whoosh-slow-soft', segs[1]['t0'] - 0.4, -14), ('whooshes/whoosh-medium-soft', segs[3]['t0'] - 0.2, -16),
 ('risers-and-fallers/riser-2s-soft', segs[7]['t0'] - 2.0, -16), ('impacts/impact-deep-firm', segs[7]['t0'], -10),
 ('booms-and-bass/boom-drop-soft', segs[8]['t0'], -12), ('whooshes/whoosh-medium-soft', segs[10]['t0'] - 0.2, -16),
]
base = len(L)
for k, (f, tt, g) in enumerate(sfx):
    inputs += ['-i', f'{SFX}/{f}.wav']; filt.append(f'[{base + k}:a]aresample=48000,volume={g}dB,adelay={int(max(0, tt) * 1000)}:all=1[s{k}]')
mus = len(L) + len(sfx)
inputs += ['-i', '/home/user/Filmler/_music/story/Touching_Moments_Two_-_Higher.mp3']
filt.append(f'[{mus}:a]aresample=48000,atrim=0:{END:.2f},afade=t=out:st={END - 1.5:.2f}:d=1.5,volume=-17dB[mu]')
filt.append(f'[vo]apad,atrim=0:{END:.3f},asplit[vo1][vo2]'); filt.append('[mu][vo2]sidechaincompress=threshold=0.04:ratio=4:attack=20:release=400[mud]')
filt.append(vo_mix)
filt.append('[vo1][mud]' + ''.join(f'[s{k}]' for k in range(len(sfx))) + f'amix=inputs={2 + len(sfx)}:normalize=0,atrim=0:{END:.3f}[mx]')
fc = ';'.join(filt)
subprocess.run(['ffmpeg', '-y', '-v', 'error', *inputs, '-filter_complex', fc, '-map', '[mx]', '-ar', '48000', '-ac', '2', 'build/mix_raw.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', 'build/mix.wav'], check=True)
os.makedirs('out', exist_ok=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/ov.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '16',
                '-maxrate', '45M', '-bufsize', '90M', '-preset', 'slow', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709',
                '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'out/The Janitor.mp4'], check=True)
print('OUT', os.path.abspath('out/The Janitor.mp4'))
