# 'MATCH PULSE' template (12.12): Real Madrid at the Emirates. Source = user-supplied edit; source scorebug & watermark covered by our own graphics.
import json, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC = "/root/.claude/uploads/a51f7c4d-05c0-5dd8-be4e-48b6b7812e15/1b94c9fa-Real_Madrid_Destroyed_Arsenal_.mp4"
R = '/dev/shm/gx'; FN = '/home/user/Filmler/fonts/'; CR = '/home/user/Filmler/kanal1_anim/mbp_emirates/crests/'
MUS = '/home/user/Filmler/_music/Volatile Reaction.mp3'
OUT = f'{R}/rmars.mp4'; W, H = 1440, 2560; VY = 330; SC = 1440 / 1080
fA = lambda s: ImageFont.truetype(FN + 'Anton-Regular.ttf', s); fB = lambda s: ImageFont.truetype(FN + 'BigShoulders-Bold.ttf', s); fO = lambda s: ImageFont.truetype(FN + 'Outfit-Bold.ttf', s)
YEL = (255, 214, 10); RED = (215, 25, 35); WH = (255, 255, 255); INK = (11, 13, 20); GRN = (60, 230, 120)
DUR = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', SRC], capture_output=True, text=True).stdout)
BUG = json.load(open(f'{R}/bugsegs.json')); BUG[0] = (0.0, BUG[0][1])
GOALS = [(4.7, 0, 1, "2'", 'MBAPPÉ'), (14.6, 0, 2, "4'", 'DIOMANDE'), (22.6, 1, 2, "13'", 'ØDEGAARD'), (31.3, 1, 3, "19'", 'MBAPPÉ'), (41.8, 2, 3, "38'", 'GYÖKERES'), (52.2, 2, 4, "45+3'", 'BELLINGHAM')]
def crest(i, s):
    im = Image.open(f'{CR}{i}.png').convert('RGBA'); im = im.crop(im.getbbox()); r = s / max(im.size); return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
def shadow_text(d, xy, txt, font, fill, anchor='mm', sw=0):
    d.text((xy[0] + 4, xy[1] + 5), txt, font=font, fill=(0, 0, 0, 160), anchor=anchor); d.text(xy, txt, font=font, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(0, 0, 0))

# 1) static frame: top plate + bottom band + signature chip over source watermark
def static():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, VY), fill=INK + (255,)); d.rectangle((0, VY - 8, W, VY), fill=YEL + (255,))
    d.rounded_rectangle((60, 54, 470, 112), 12, fill=RED + (255,)); d.text((265, 83), 'CHAMPIONS LEAGUE · 9 DEC', font=fO(30), fill=WH, anchor='mm')
    d.text((60, 140), 'REAL MADRID', font=fA(108), fill=WH, anchor='lt'); d.text((60, 140 + 112), 'AT THE EMIRATES', font=fA(60), fill=YEL, anchor='lt')
    im.alpha_composite(crest(359, 150), (W - 400, 120)); d.text((W - 242, 195), 'vs', font=fB(64), fill=WH, anchor='mm'); im.alpha_composite(crest(86, 150), (W - 205, 120))
    # signature tab hanging from plate
    tw = 360; x1 = W - 60; x0 = x1 - tw; d.rounded_rectangle((x0, VY - 8, x1, VY + 58), 14, fill=INK + (235,)); d.rectangle((x0, VY - 8, x1, VY + 4), fill=YEL + (255,))
    d.polygon([(x0 + 26, VY + 18), (x0 + 26, VY + 44), (x0 + 48, VY + 31)], fill=RED); d.text((x0 + 62, VY + 31), '@somewhrightnow', font=fO(26), fill=WH, anchor='lm')
    # cover source watermark (TAHAX, output ~x652-817 y1818-1861) with our own chip
    d.rounded_rectangle((598, 1796, 872, 1884), 22, fill=INK + (238,)); d.rectangle((598, 1796, 610, 1884), fill=YEL + (255,))
    d.text((742, 1840), 'MATCH PULSE', font=fB(44), fill=WH, anchor='mm')
    vb = VY + int(1400 * SC); d.rectangle((0, vb, W, H), fill=INK + (255,)); d.rectangle((0, vb, W, vb + 8), fill=YEL + (255,))
    d.text((W / 2, vb + 78), '6 GOALS · ONE HALF · NOBODY SAW IT COMING', font=fB(50), fill=WH, anchor='mm')
    # subscribe pill
    pw, ph = 760, 150; px = (W - pw) // 2; py = H - ph - 60
    d.rounded_rectangle((px, py, px + pw, py + ph), ph // 2, fill=RED + (255,))
    bx, by = px + 92, py + ph // 2; d.ellipse((bx - 30, by - 34, bx + 30, by + 22), fill=WH); d.rectangle((bx - 30, by - 4, bx + 30, by + 18), fill=WH); d.ellipse((bx - 9, by + 16, bx + 9, by + 34), fill=WH)
    d.text((px + pw / 2 + 40, py + 56), 'SUBSCRIBE', font=fA(72), fill=WH, anchor='mm'); d.text((px + pw / 2 + 40, py + 116), 'NEVER MISS A GOAL', font=fO(30), fill=YEL, anchor='mm')
    im.save(f'{R}/st.png')

# 2) score card covering source scorebug (shown only while the source bug is on screen)
CX0, CY0, CX1, CY1 = 296, VY + 64, 1144, VY + 486
def card(a, r, mn, nm, hot):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((CX0, CY0, CX1, CY1), 34, fill=(12, 14, 22, 250)); d.rounded_rectangle((CX0, CY0, CX1, CY0 + 14), 7, fill=YEL + (255,))
    d.text(((CX0 + CX1) / 2, CY0 + 60), 'MATCH PULSE', font=fO(34), fill=(170, 176, 190), anchor='mm')
    im.alpha_composite(crest(359, 170), (CX0 + 50, CY0 + 110)); im.alpha_composite(crest(86, 170), (CX1 - 50 - 170, CY0 + 110))
    sc = f'{a}-{r}'; col = GRN if hot else WH
    shadow_text(d, ((CX0 + CX1) / 2, CY0 + 200), sc, fA(190), col)
    d.text(((CX0 + CX1) / 2, CY0 + 330), f'{mn}  {nm}' if nm else "KICK-OFF", font=fB(58), fill=YEL, anchor='mm')
    d.text((CX0 + 135, CY1 - 40), 'ARS', font=fB(44), fill=WH, anchor='mm'); d.text((CX1 - 135, CY1 - 40), 'RMA', font=fB(44), fill=WH, anchor='mm')
    return im

# 3) hook
def hook():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    shadow_text(d, (W / 2, 1180), '6 GOALS.', fA(230), WH, sw=6); shadow_text(d, (W / 2, 1430), 'ONE HALF.', fA(230), YEL, sw=6)
    im.save(f'{R}/hook.png')

static(); hook()
states = [(0.0, 0, 0, '', '', False)]
for t, a, r, mn, nm in GOALS: states.append((t, a, r, mn, nm, True)); states.append((t + 1.2, a, r, mn, nm, False))
for i, (t, a, r, mn, nm, hot) in enumerate(states): card(a, r, mn, nm, hot).save(f'{R}/card{i}.png')
bug_en = '+'.join(f'between(t,{max(0, a - 0.12):.2f},{b + 0.12:.2f})' for a, b in BUG)
inputs = ['-i', SRC, '-i', f'{R}/st.png', '-i', f'{R}/hook.png'] + sum([['-i', f'{R}/card{i}.png'] for i in range(len(states))], [])
fc = f"color=c=0x0b0d14:s={W}x{H}:r=60:d={DUR:.3f}[bg];[0:v]scale={W}:{int(1400 * SC)},setsar=1[v];[bg][v]overlay=0:{VY}:shortest=1[b0];[b0][1:v]overlay=0:0[b1];"
last = 'b1'
for i, st in enumerate(states):
    t0 = st[0]; t1 = states[i + 1][0] if i + 1 < len(states) else DUR + 1
    fc += f"[{last}][{3 + i}:v]overlay=0:0:enable='between(t,{t0:.2f},{t1 - 0.001:.3f})*({bug_en})'[c{i}];"; last = f'c{i}'
fc += f"[{last}][2:v]overlay=0:0:enable='between(t,0,1.9)'[h];"
fl = '+'.join(f'between(t,{t:.2f},{t + 0.07:.2f})' for t, *_ in GOALS)
fc += f"[h]drawbox=x=0:y={VY}:w={W}:h={int(1400 * SC)}:color=white@0.55:t=fill:enable='{fl}'[vo];"
fc += f"[{3 + len(states)}:a]atrim=0:{DUR:.3f},afade=t=in:d=0.3,afade=t=out:st={DUR - 1.5:.2f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11,volume=-2.3dB[ao]"
cmd = ['ffmpeg', '-y', '-v', 'error'] + inputs + ['-i', MUS, '-filter_complex', fc, '-map', '[vo]', '-map', '[ao]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-maxrate', '45M', '-bufsize', '90M',
       '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', '-t', f'{DUR:.3f}', OUT]
subprocess.run(cmd, check=True); print('OK', OUT)
