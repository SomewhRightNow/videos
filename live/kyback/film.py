# KENAN YILDIZ "HE'S BACK" comeback edit (1440x2560). Source: user upload (640x640 skills edit, Serie A broadcast; its song is replaced).
# 0-4 s B&W intro (injury facts) -> 4.0 drop (flash + HE'S BACK + Kevin MacLeod 'Pump') -> skills in colour. Our plate covers nothing of play;
# name strip covers the source's centre-bottom watermark; small top-right blur (broadcaster logo rule).
import os, subprocess, json, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
R = '/home/user/Filmler'; SRC = '/root/.claude/uploads/6d267fe2-b1a0-5cbc-88cc-48b415cb9ff6/cda4b302-videoplayback.mp4'
SFX = f'{R}/_sfx/sfx-kit/sounds'; MUS = f'{R}/_music/cand/Pump.mp3'
W, H, FPS = 1440, 2560, 30
INTRO, S2 = 4.0, 4.93            # intro length; source time where the colour part starts
SRC_END = 30.40
END = INTRO + (SRC_END - S2)
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (11, 13, 20); GREY = (196, 199, 210); YEL = (255, 206, 0); INK = (12, 13, 18)
PH = 440; GAP = 60; VS = 1440
Y0 = (2330 - (PH + GAP + VS)) // 2; Y1 = Y0 + PH; VY = Y1 + GAP; X0, X1 = 36, W - 36
os.makedirs('build', exist_ok=True)

# crest
cp = f'{R}/_live/crests/111.png'
if not os.path.exists(cp): subprocess.run(['curl', '-s', '-o', cp, 'https://a.espncdn.com/i/teamlogos/soccer/500-dark/111.png'])
def crest(size):
    c = Image.open(cp).convert('RGBA'); c.thumbnail((size, size), Image.LANCZOS); return c

# ---------------- base video: dark bg + processed square video ----------------
blur_box = 'crop=iw*0.08:ih*0.11:iw*0.92:0,boxblur=12:2'
vch = ('deblock=filter=weak:block=4,nlmeans=s=1.6:p=5:r=9,scale=1440:1440:flags=lanczos,cas=0.6,eq=contrast=1.05:saturation=1.1')
fc = (f"[0:v]split[a][b];"
      f"[a]trim=0:{INTRO},setpts=PTS-STARTPTS,{vch},hue=s=0,eq=contrast=1.15:brightness=-0.04[ia];"
      f"[b]trim={S2}:{SRC_END},setpts=PTS-STARTPTS,{vch}[ib];"
      f"[ia][ib]concat=n=2:v=1:a=0,fps={FPS},split[v][vb];[vb]{blur_box}[bl];[v][bl]overlay=W*0.92:0[vv];"
      f"color=c=0x0b0d14:s={W}x{H}:r={FPS}:d={END:.3f}[bg];[bg][vv]overlay=0:{VY}:shortest=1[out]")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-filter_complex', fc, '-map', '[out]', '-t', f'{END:.3f}',
                '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', 'build/base.mp4'], check=True)

# ---------------- static layer: plate, signature, name strip, subscribe pill ----------------
def static():
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rounded_rectangle([X0, Y0 + 10, X1, Y1 + 14], 30, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(im)
    d.rounded_rectangle([X0, Y0, X1, Y1], 30, fill=PLATE + (255,))
    # juventus black/white strip on top edge
    strip = Image.new('RGBA', (W, H)); sd = ImageDraw.Draw(strip)
    for k in range(14): sd.rectangle([X0 + k * (X1 - X0) / 14, Y0, X0 + (k + 1) * (X1 - X0) / 14, Y0 + 9], fill=(WHITE if k % 2 else (30, 30, 34)) + (255,))
    mask = Image.new('L', (W, H)); ImageDraw.Draw(mask).rounded_rectangle([X0, Y0, X1, Y1], 30, fill=255)
    im.paste(strip, (0, 0), Image.composite(strip, Image.new('RGBA', (W, H)), mask).split()[3]); d = ImageDraw.Draw(im)
    fl = fO(30); lab = 'BREAKING'; lw = d.textlength(lab, font=fl)
    d.rounded_rectangle([X0 + 36, Y0 + 34, X0 + 36 + lw + 76, Y0 + 88], 27, fill=RED)
    d.ellipse([X0 + 56, Y0 + 52, X0 + 74, Y0 + 70], fill=WHITE); d.text((X0 + 88, Y0 + 61), lab, font=fl, fill=WHITE, anchor='lm')
    d.text((X1 - 40, Y0 + 61), 'SERIE A · JUVENTUS', font=fO(32), fill=GREY, anchor='rm')
    d.line([X0 + 36, Y0 + 116, X1 - 36, Y0 + 116], fill=(255, 255, 255, 34), width=2)
    c = crest(190); im.alpha_composite(c, (X0 + 70, Y0 + 150 + (190 - c.height) // 2)); d = ImageDraw.Draw(im)
    tx = X0 + 300
    d.text((tx, Y0 + 132), 'KENAN YILDIZ', font=fB(150), fill=WHITE)
    d.text((tx + 4, Y0 + 290), 'BACK IN THE SQUAD', font=fB(84), fill=YEL)
    d.line([tx + 4, Y0 + 392, tx + 520, Y0 + 392], fill=YEL, width=6)
    # signature tab
    sg = '@somewhrightnow'; fsg = fO(26); sgw = d.textlength(sg, font=fsg); tx1 = X1 - 28; tx0 = tx1 - sgw - 70; ty0 = Y1 + 2
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE + (235,))
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 6), sg, font=fsg, fill=(225, 226, 232))
    # name strip over the source watermark (src 255-405 x 572-600 of 640 -> x2.25)
    nx0, nx1, ny0, ny1 = 440, 1000, VY + 1262, VY + 1372
    d.rounded_rectangle([nx0, ny0, nx1, ny1], 18, fill=PLATE + (255,)); d.rectangle([nx0, ny0 + 18, nx0 + 12, ny1 - 18], fill=YEL)
    d.rounded_rectangle([nx0 + 34, ny0 + 22, nx0 + 134, ny1 - 22], 14, fill=WHITE)
    d.text((nx0 + 84, (ny0 + ny1) / 2 + 2), '10', font=fB(62), fill=INK, anchor='mm')
    d.text((nx0 + 160, (ny0 + ny1) / 2 + 2), 'K. YILDIZ', font=fB(76), fill=WHITE, anchor='lm')
    # subscribe pill
    pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2370
    d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1 = 'SUBSCRIBE'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    pr = 'NEVER MISS A GOAL'
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(pr, font=f3)) / 2, sy + 96), pr, font=f3, fill=YEL)
    return im
ST = static()

# ---------------- animated layer ----------------
INTRO_TXT = [(0.15, 1.35, 'LEFT FOOT', 'FRACTURE'), (1.35, 2.55, 'SURGERY.', None), (2.55, INTRO, '100+ DAYS', 'OUT.')]
VC = VY + VS / 2
def big(d, y, s, size, col):
    f = fB(size); d.text((W / 2, y), s, font=f, fill=col, anchor='mm', stroke_width=12, stroke_fill=(0, 0, 0))
def anim(t):
    im = ST.copy(); d = ImageDraw.Draw(im)
    for a, b, l1, l2 in INTRO_TXT:
        if a <= t < b:
            k = min(1, (t - a) / 0.12); s = int(200 * (1.25 - 0.25 * k))
            if l2: big(d, VC - 110, l1, s, WHITE); big(d, VC + 100, l2, s, RED)
            else: big(d, VC, l1, s, WHITE)
    if INTRO <= t < INTRO + 2.0:   # drop
        k = min(1, (t - INTRO) / 0.14); s = int(260 * (1.35 - 0.35 * k))
        a = 1 if t < INTRO + 1.75 else (INTRO + 2.0 - t) / 0.25
        lay = Image.new('RGBA', (W, H)); ld = ImageDraw.Draw(lay); big(ld, VC, "HE'S BACK.", s, YEL)
        lay.putalpha(Image.fromarray((np.array(lay.split()[3]) * a).astype(np.uint8))); im.alpha_composite(lay); d = ImageDraw.Draw(im)
    if t >= INTRO + 0.3:  # context flag between video and pill, slides in from left
        k = min(1, (t - INTRO - 0.3) / 0.35); k = 1 - (1 - k) ** 3
        txt = 'JUVENTUS vs MONZA · TONIGHT'; f = fB(68); tw = d.textlength(txt, font=f); fw = tw + 120
        fx = (W - fw) / 2 - (1 - k) * (W + fw) / 1.5; fy0 = VY + VS + 52
        d.polygon([(fx, fy0), (fx + fw, fy0), (fx + fw - 30, fy0 + 104), (fx - 30, fy0 + 104)], fill=YEL)
        d.text((fx + fw / 2 - 15, fy0 + 54), txt, font=f, fill=INK, anchor='mm')
    if t >= END - 2.2:   # closing line
        k = min(1, (t - END + 2.2) / 0.14); s = int(190 * (1.25 - 0.25 * k))
        big(d, VC - 470, 'THE NO.10', s, WHITE); big(d, VC - 290, 'IS BACK', s, YEL)
    fl = None
    if INTRO <= t < INTRO + 0.16: fl = 1 - (t - INTRO) / 0.16       # white flash on the drop
    return im, fl
n = int(round(END * FPS))
pi = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', 'build/base.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
po = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', 'build/ov.mp4'], stdin=subprocess.PIPE)
i = 0
while True:
    b = pi.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    fr = Image.frombytes('RGB', (W, H), b).convert('RGBA'); ov, fl = anim(i / FPS); fr.alpha_composite(ov)
    if fl:
        wv = Image.new('RGBA', (W, H)); ImageDraw.Draw(wv).rectangle([0, VY, W, VY + VS], fill=(255, 255, 255, int(235 * fl))); fr.alpha_composite(wv)
    po.stdin.write(fr.convert('RGB').tobytes()); i += 1
po.stdin.close(); po.wait(); print('frames', i)

# ---------------- audio ----------------
ins, fl_ = [], []
def add(path, t, g, extra=''):
    ins.extend(['-i', path]); k = len(ins) // 2 - 1
    fl_.append(f'[{k}:a]aresample=48000,{extra}volume={g}dB,adelay={int(t * 1000)}:all=1[x{k}]')
add(f'{SFX}/booms-and-bass/bass-rumble-long.wav', 0.0, -8, f'atrim=0:{INTRO},afade=t=out:st={INTRO - 0.4}:d=0.4,')
for tt in (0.15, 1.35, 2.55): add(f'{SFX}/cinematic-hits/cinematic-drum-big.wav', tt, -6)
add(f'{SFX}/risers-and-fallers/riser-2s-strong.wav', INTRO - 2.0, -10)
add(f'{SFX}/cinematic-hits/cinematic-slam-massive.wav', INTRO, -4)
add(MUS, INTRO, -3, f'atrim=start=1.334,asetpts=PTS-STARTPTS,afade=t=out:st={END - INTRO - 1.6:.2f}:d=1.6,')
add(f'{SFX}/whooshes/whoosh-fast-medium.wav', END - 2.35, -12)
mix = ''.join(f'[x{k}]' for k in range(len(fl_))) + f'amix=inputs={len(fl_)}:normalize=0,atrim=0:{END:.3f}[m]'
subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', ';'.join(fl_ + [mix]), '-map', '[m]', '-ac', '2', 'build/mix_raw.wav'], check=True)
lj = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'build/mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
mj = json.loads(lj[lj.rfind('{'):lj.rfind('}') + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={mj['input_i']}:measured_TP={mj['input_tp']}:measured_LRA={mj['input_lra']}:measured_thresh={mj['input_thresh']}:offset={mj['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/mix_raw.wav', '-af', ln, '-ar', '48000', 'build/mix.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/ov.mp4', '-i', 'build/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '16',
                '-maxrate', '45M', '-bufsize', '90M', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', 'kyback.mp4'], check=True)
print('OUT', os.path.abspath('kyback.mp4'))
