# MAÇ SONU ÖZETİ (kullanıcı 27.12 'bunların toplamını ekleyeceğiz, maç sonu özeti diye paylaşacağız'): birden çok gol klibini tek videoda birleştirir.
# Her klip: --clip "<live klasör adı ya da dosya>|<ss>|<to ya da boş>|<GOLCÜ>|<DK>|<SKOR>|<ASİST ya da boş>"
# Gerisi pro.py'ye aynen geçer. Ör: python3 _live/ozet.py mun1 --clip "sf1|3.6||Y. TIELEMANS|47'|1-0|" --clip "pr1|1.5||M. RASHFORD|51'|2-0|B. FERNANDES" -- --league eng.1 --home 360 --away 393 --plate-ext 120
# Klipler arası 0.27 sn beyaz flaş + ses geçişi; klip sesleri önce -16 LUFS'a eşitlenir. Ara dosya /dev/shm'de (disk dolu).
import sys, os, re, json, subprocess
R = '/home/user/Filmler'; av = sys.argv[1:]; cut = av.index('--') if '--' in av else len(av); mine, rest = av[:cut], av[cut + 1:]
name = mine[0]; clips = [mine[i + 1].split('|') for i, a in enumerate(mine) if a == '--clip']; X = 0.27
D = f'{R}/live/{name}'; T = f'/dev/shm/{name}'; os.makedirs(D, exist_ok=True); os.makedirs(T, exist_ok=True)
def run(c, **k): return subprocess.run(c, capture_output=True, text=True, **k)
files, durs, gains = [], [], []
for c in clips:
    f = c[0] if '/' in c[0] else f'{R}/live/{c[0]}/src.mp4'; ss = float(c[1] or 0)
    full = min(float(x) for x in run(['ffprobe', '-v', 'error', '-show_entries', 'stream=duration', '-of', 'csv=p=0', f]).stdout.split() if x[0].isdigit())
    to = min(float(c[2]), full) if c[2] else full; files.append((f, ss)); durs.append(int((to - ss) * 30) / 30)
    e = run(['ffmpeg', '-hide_banner', '-ss', str(ss), '-t', str(durs[-1]), '-i', f, '-vn', '-af', 'loudnorm=print_format=json', '-f', 'null', '-']).stderr
    gains.append(-16 - float(json.loads(e[e.rfind('{'):e.rfind('}') + 1])['input_i']))
ins, fc = [], ''
for i, ((f, ss), du) in enumerate(zip(files, durs)):
    ins += ['-ss', str(ss), '-t', str(du), '-i', f]
    fc += (f"[{i}:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos:out_color_matrix=bt709,crop=1080:1920,setsar=1,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709,settb=1/30,setpts=N[v{i}];"
           f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={gains[i]:.2f}dB,apad,atrim=0:{du}[a{i}];")
starts, t, lv, la = [0.0], durs[0], 'v0', 'a0'
for i in range(1, len(clips)):
    fc += f"[{lv}][v{i}]xfade=transition=fadewhite:duration={X}:offset={t - X:.4f}[xv{i}];[{la}][a{i}]acrossfade=d={X}[xa{i}];"
    starts.append(round(t - X / 2, 3)); t += durs[i] - X; lv, la = f'xv{i}', f'xa{i}'
src = f'{T}/src.mp4'
r = run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', fc.rstrip(';'), '-map', f'[{lv}]', '-map', f'[{la}]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '6', '-c:a', 'pcm_s16le', '-f', 'mov', src])
if r.returncode: sys.exit(r.stderr)
if os.path.lexists(f'{D}/src.mp4'): os.remove(f'{D}/src.mp4')
os.symlink(src, f'{D}/src.mp4')
g = sum([['--goal', f"{s}|{c[3]}|{c[4]}|{c[5]}" + (f'|{c[6]}' if len(c) > 6 and c[6] else '')] for s, c in zip(starts, clips)], [])
print('süre', round(t, 2), 'başlangıçlar', starts, 'ses farkı dB', [round(x, 1) for x in gains], flush=True)
sys.exit(subprocess.run(['python3', f'{R}/_live/pro.py', 'none', name, *g, *rest]).returncode)
