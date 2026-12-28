"""TEK FOTOĞRAFTAN GERÇEK 3D KAMERA HAREKETİ (28.12) — MoGe-2 (Microsoft, MIT) metrik derinlik + odak uzaklığı -> doğru perspektif; isteğe bağlı gerçek el kamerası (handheld.py).
Kurulum: bash /home/user/Filmler/setup_film12.sh moge   (model 140 MB, CPU'da kare başına ~birkaç sn, sonra render hızlı)
/home/user/.ttsvenv/bin/python moge_move.py in.jpg out.mp4 --w 2560 --h 1440 --dur 5 --move dolly|truck|orbit|rise --amt 1 --shake investigation --shake-amt .5
depth_parallax.py'den farkı: derinlik gerçek ölçekli (yakın-uzak oranı uydurma değil), kamera hareketi piksel kaydırma değil geometrik."""
import sys, argparse, subprocess, os
R = '/dev/shm/film12'; sys.path[:0] = [f'{R}/MoGe', f'{R}/py', os.path.dirname(os.path.abspath(__file__))]
import numpy as np, cv2, torch; from moge.model.v2 import MoGeModel; from handheld import warp
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('dst')
for n, t, d in (('w', int, 2560), ('h', int, 1440), ('dur', float, 5), ('fps', int, 30), ('move', str, 'dolly'), ('amt', float, 1.), ('shake', str, ''), ('shake-amt', float, .5), ('depth-out', str, ''), ('threads', int, 4)): ap.add_argument('--' + n, type=t, default=d)
A = ap.parse_args(); torch.set_num_threads(A.threads); im = cv2.imread(A.src); h, w = im.shape[:2]; ta = A.w / A.h
if w / h > ta: k = int(h * ta); im = im[:, (w - k) // 2:(w - k) // 2 + k]
else: k = int(w / ta); im = im[(h - k) // 2:(h - k) // 2 + k]
im = cv2.resize(im, (A.w, A.h), interpolation=cv2.INTER_LANCZOS4); sw = 1024 if ta >= 1 else int(1024 * ta); s = cv2.resize(im, (sw, round(sw / ta)), interpolation=cv2.INTER_AREA)
m = MoGeModel.from_pretrained(f'{R}/moge2.pt').eval().float()
with torch.inference_mode(): o = m.infer(torch.tensor(s[:, :, ::-1].copy() / 255., dtype=torch.float32).permute(2, 0, 1), use_fp16=False)
d = o['depth'].numpy(); mk = o['mask'].numpy() & np.isfinite(d); f = float(o['intrinsics'][0, 0]) * A.w; far = np.percentile(d[mk], 98) * 1.5
q = 1 / np.where(mk, np.clip(d, np.percentile(d[mk], .5), far), far); near = np.percentile(q[mk], 97); q = np.clip(q / near, 0, 1.15).astype(np.float32)  # ters derinlik; 1 = en yakın yüzey
q = cv2.dilate(q, np.ones((3, 3))); q = cv2.resize(q, (A.w, A.h), interpolation=cv2.INTER_CUBIC); q = cv2.GaussianBlur(q, (0, 0), A.w / 700)
if A.depth_out: cv2.imwrite(A.depth_out, (np.clip(q, 0, 1) * 255).astype('uint8'))
print('derinlik oranı (uzak/yakın)', round(float(near * far), 1), 'görüş açısı', round(float(np.degrees(2 * np.arctan(A.w / 2 / f))), 1), flush=True)
yy, xx = np.mgrid[0:A.h, 0:A.w].astype(np.float32); cx, cy = A.w / 2, A.h / 2; n = int(A.dur * A.fps)
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{A.w}x{A.h}', '-r', str(A.fps), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', A.dst], stdin=subprocess.PIPE)
piv = float(np.median(q))
for i in range(n):
    e = i / max(1, n - 1); e = e * .7 + (e * e * (3 - 2 * e)) * .3; a = A.amt; c = e - .5
    tz = {'dolly': .16 * e, 'orbit': .05 * e}.get(A.move, .03) * a; tx = {'truck': .055 * c, 'orbit': .06 * c}.get(A.move, 0) * a * A.w; ty = (.05 * c if A.move == 'rise' else 0) * a * A.h; pv = piv if A.move == 'orbit' else 0
    sx, sy = xx, yy; z0 = 1.05 + .02 * a * (A.move != 'dolly')
    for _ in range(3):  # ters eşleme: hedef piksel -> kaynak piksel (derinlik kaynakta okunur, 3 tur yeter)
        Q = cv2.remap(q, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); g = z0 / (1 - np.minimum(tz * Q, .6)); sx = cx + (xx - cx) / g - tx * (Q - pv); sy = cy + (yy - cy) / g - ty * (Q - pv)
    fr = cv2.remap(im, sx, sy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    if A.shake: fr = warp(fr, i / A.fps, A.shake, A.shake_amt)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('ok', A.dst, n, 'kare')
