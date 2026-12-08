# GOALS OF THE NIGHT derlemesi (08.12): her gol kaynağın ilk hali (filtre yok, sadece ölçek), üstte gol atan takımın arması + isim·dk + skor.
# Orijinal ses, segment başına -14 LUFS; segmentler arası 0.12 sn beyaz flaş. Çıktı: out/gotn.mp4 (1440x2560)
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
R = '/home/user/Filmler'; D = f'{R}/live/gotn'; os.makedirs(f'{D}/seg', exist_ok=True); os.makedirs(f'{D}/out', exist_ok=True)
S = f'{D}/src/'
G = [  # frikik başta, sonra gönderim sırası; golden sonra en fazla ~2 sn: dosya, ss, to, crest, üst, alt, gol no, flaş
    (S + '2130407759988633943.mp4', 1, 7.5, 369, "WILL LANKSHEAR · 41'", 'WEST HAM 0-1 MIDDLESBROUGH', 1, 0),   # vuruş ~4.8
    (S + '2130418699513512091.mp4', 6, 13.2, 83, "RAPHINHA · 78'", 'BARCELONA 2-1 MAN CITY', 2, 1),         # gol ~12.5
    (S + '2130405136333971877.mp4', 0, 7.5, 83, "FERMÍN LÓPEZ · 34'", 'BARCELONA 1-0 MAN CITY', 3, 1),       # gol ~5.3
    (S + '2130403725802086536.mp4', 0, 4.2, 360, "MASON MOUNT · 33'", 'MAN UNITED 1-0 LEIPZIG', 4, 1),       # atak + gol ~2.6
    (S + '2130403725802086536.mp4', 10.3, 12.5, 360, "MASON MOUNT · 33'", 'MAN UNITED 1-0 LEIPZIG', 4, 0),   # sevinç (arası kesik)
    (S + '2130424608847458537.mp4', 0, 10, 362, "LEON GORETZKA · 35'", 'ASTON VILLA 1-0 PSG', 5, 1),        # 0-5.5 UCL YAYINI (gol) + taraftar
]
N = 5; W, H = 1440, 2560
F = f'{R}/fonts/'; fB = lambda s: ImageFont.truetype(F + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(F + 'Outfit-Bold.ttf', s)
WHITE = (255, 255, 255); RED = (215, 25, 35); PLATE = (12, 13, 18); GREY = (190, 192, 200)

def overlay(k, crest, top, bot, vertical, VY, vh):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    P = 150 if 'Goretzka'.upper() in top else 0  # Goretzka: kaynak yazısı ~500-650px -> plaka aşağı, tam örter
    d.rounded_rectangle([24, 150 + P, W - 24, 520 + P], 34, fill=PLATE + (255,))
    # crest of the scoring team on a light disc
    cx, cy, r = 190, 335 + P, 140
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 246, 250))
    c = Image.open(f'{D}/crest/{crest}.png').convert('RGBA'); c.thumbnail((200, 200), Image.LANCZOS)
    im.alpha_composite(c, (cx - c.width // 2, cy - c.height // 2))
    tx = (360 + W - 60) / 2; mw = W - 60 - 360 - 30
    lab = f'GOALS OF THE NIGHT  ·  {k + 1}/{N}'
    d.text((tx, 205 + P), lab, font=fO(40), fill=GREY, anchor='mm')
    f = fB(140)
    while d.textlength(top, font=f) > mw: f = fB(f.size - 4)
    d.text((tx, 330 + P), top, font=f, fill=WHITE, anchor='mm')
    f2 = fB(92)
    while d.textlength(bot, font=f2) > mw: f2 = fB(f2.size - 4)
    d.text((tx, 450 + P), bot, font=f2, fill=WHITE, anchor='mm')
    sg = '@somewhrightnow'; fs = fO(26); sw = d.textlength(sg, font=fs); tx1 = W - 64; tx0 = tx1 - sw - 70; ty0 = 540 + P if vertical else VY + vh + 40
    d.rounded_rectangle([tx0, ty0 - 20, tx1, ty0 + 46], 20, fill=PLATE + (230,))
    d.rounded_rectangle([tx0 + 16, ty0 + 10, tx0 + 46, ty0 + 32], 7, fill=RED); d.polygon([(tx0 + 27, ty0 + 15), (tx0 + 27, ty0 + 27), (tx0 + 37, ty0 + 21)], fill=WHITE)
    d.text((tx0 + 56, ty0 + 6), sg, font=fs, fill=(225, 226, 232))
    pw, ph = 900, 160; sx = (W - pw) / 2; sy = 2370 if vertical else 2340
    d.rounded_rectangle([sx, sy, sx + pw, sy + ph], 80, fill=RED, outline=WHITE, width=4)
    f1 = fB(76); f3 = fB(48); t1, t2 = 'SUBSCRIBE', 'NEVER MISS A GOAL'; t1w = d.textlength(t1, font=f1); bx = sx + (pw - t1w - 80) / 2; by = sy + 24
    d.ellipse([bx, by + 6, bx + 48, by + 54], fill=WHITE); d.rectangle([bx + 3, by + 31, bx + 45, by + 54], fill=WHITE); d.rectangle([bx - 5, by + 50, bx + 53, by + 58], fill=WHITE); d.ellipse([bx + 17, by + 56, bx + 31, by + 68], fill=WHITE)
    d.text((bx + 80, sy + 6), t1, font=f1, fill=WHITE); d.text((sx + (pw - d.textlength(t2, font=f3)) / 2, sy + 96), t2, font=f3, fill=WHITE)
    p = f'{D}/seg/ov{k}.png'; im.save(p); return p

def seg(k):
    src, ss, to, crest, top, bot, num, fla = G[k]
    pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'json', src], capture_output=True, text=True).stdout)['streams'][0]
    w0, h0 = pr['width'], pr['height']; vertical = h0 / w0 > 1.5
    if vertical: VW, vh, VX, VY = W, H, 0, 0
    else:
        vh = round(W * h0 / w0 / 2) * 2; VW, VX = W, 0; VY = max(600, (H - vh) // 2 - 60)
        if vh > 1640: vh = 1640; VW = round(vh * w0 / h0 / 2) * 2; VX = (W - VW) // 2; VY = 570
    ov = overlay(num - 1, crest, top, bot, vertical, VY, vh); dur = to - ss
    tr = ['-ss', str(ss), '-t', str(dur)]
    lj = subprocess.run(['ffmpeg', '-hide_banner', *tr, '-i', src, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(lj[lj.rfind('{'):lj.rfind('}') + 1])
    ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000,aformat=channel_layouts=stereo"
    fl = 'fade=t=in:st=0:d=0.12:color=white,' if fla else ''
    if vertical:
        vf = f'[0:v]fps=30,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1[v];[v][1:v]overlay=0:0,{fl}format=yuv420p[o]'
    else:
        vf = f'color=c=0x0b0c10:s={W}x{H}:r=30[bg];[0:v]fps=30,scale={VW}:{vh}:flags=lanczos,setsar=1[v];[bg][v]overlay={VX}:{VY}:shortest=1[b];[b][1:v]overlay=0:0,{fl}format=yuv420p[o]'
    out = f'{D}/seg/s{k}.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *tr, '-i', src, '-i', ov, '-filter_complex', vf, '-map', '[o]', '-map', '0:a', '-af', ln, '-t', str(dur),
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-maxrate', '45M', '-bufsize', '90M', '-r', '30', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                    '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-ac', '2', out], check=True)
    print('seg', k, vertical, dur)

if __name__ == '__main__':
    if sys.argv[1:2] == ['seg']: seg(int(sys.argv[2])); sys.exit()
    if sys.argv[1:2] == ['join']:
        n = int(sys.argv[2]) if len(sys.argv) > 2 else len(G); out = f'{D}/out/' + ('gotn.mp4' if n == len(G) else 'gotn_safe.mp4')
        with open(f'{D}/seg/list.txt', 'w') as fh: fh.writelines(f"file 's{k}.mp4'\n" for k in range(n))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{D}/seg/list.txt', '-c', 'copy', '-movflags', '+faststart', out], check=True)
        print(out)
