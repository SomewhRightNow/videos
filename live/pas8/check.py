# checks one finished file: frames, loudness, green match to source, ladder rows opaque, frames around every cut -> contact sheet
import sys, subprocess, numpy as np
from PIL import Image
sys.argv, v = ['x', 'none'], sys.argv[1]
sys.path.insert(0, '/home/user/Filmler/live/pas8'); import build as b
WK = b.WK; out = f'{WK}/out_{v}.mp4'; n = b.CDUR; pts = [0, b.CDUR - 1]; exp = [None, None]
for r in b.VER[v]:
    for i, (a, e, *_ ) in enumerate(b.S[r][5]):
        L = e - a; pts += [n, n + L // 2, n + L - 1]; exp += [(r, a), (r, a + L // 2), (r, e - 1)]; n += L
sel = '+'.join(f'eq(n\\,{p})' for p in pts)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', out, '-vf', f'select={sel},scale=720:1280:flags=area,format=rgb24', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 1280, 720, 3); assert len(fr) == len(pts), (len(fr), len(pts))
need = sorted({x[1] for x in exp if x}); sel = '+'.join(f'eq(n\\,{k-1})' for k in need)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', b.SRC, '-vf', f'select={sel},format=rgb24', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], capture_output=True).stdout
src = dict(zip(need, np.frombuffer(raw, np.uint8).reshape(-1, 1280, 720, 3)))
bad = 0
for p, x, f in zip(pts, exp, fr):
    if not x: continue
    s = src[x[1]][330:700, 280:600].astype(int); o = f[380 + 35:380 + 405, 280:600].astype(int); d = np.abs(s - o).mean()
    if d > 9 and p not in [q for q, y in zip(pts, exp) if y and any(y[1] == c[0] for c in b.S[y[0]][5])]: bad += 1; print('frame mismatch', p, x, round(d, 1))
print('frames expected', n, 'mismatches', bad)
c = 9; rows = (len(fr) + c - 1) // c; sh = Image.new('RGB', (c * 236, rows * 420))
for i, f in enumerate(fr): sh.paste(Image.fromarray(f).resize((232, 412)), ((i % c) * 236, (i // c) * 420))
sh.save(f'{WK}/sheet_{v}.jpg', quality=88)
print(subprocess.run(f"ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets,width,height,avg_frame_rate,color_space:format=duration,size,bit_rate -of default=nw=1 {out} | tr '\\n' ' '; ffmpeg -i {out} -af ebur128=peak=true -vn -f null - 2>&1 | tail -14 | grep -E 'I:|Peak:'", shell=True, capture_output=True, text=True).stdout)
