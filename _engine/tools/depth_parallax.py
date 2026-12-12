# 2.5D "3D Ken Burns" for stills (12.12): Depth Anything V2 Small (ONNX, HF onnx-community/depth-anything-v2-small, Apache-2.0) -> per-pixel
# parallax camera move (dolly in / truck / orbit). Near objects move more than the background = real depth feel, unlike flat zoom.
# Usage: python3 depth_parallax.py in.jpg out.mp4 --w 1440 --h 2560 --dur 4 --fps 30 --move dolly|truck|orbit --amt 1.0 [--depth-out d.png]
import sys, argparse, subprocess, numpy as np, cv2, onnxruntime as ort
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--w', type=int, default=1440); ap.add_argument('--h', type=int, default=2560); ap.add_argument('--dur', type=float, default=4); ap.add_argument('--fps', type=int, default=30)
ap.add_argument('--move', default='dolly'); ap.add_argument('--amt', type=float, default=1.0); ap.add_argument('--depth-out'); ap.add_argument('--model', default='/dev/shm/dav2/model.onnx')
A = ap.parse_args()
img = cv2.imread(A.src); H0, W0 = img.shape[:2]
# cover-crop to target aspect first
ta = A.w / A.h
if W0 / H0 > ta: nw = int(H0 * ta); img = img[:, (W0 - nw) // 2:(W0 - nw) // 2 + nw]
else: nh = int(W0 / ta); img = img[(H0 - nh) // 2:(H0 - nh) // 2 + nh]
img = cv2.resize(img, (A.w, A.h), interpolation=cv2.INTER_LANCZOS4)
s = ort.InferenceSession(A.model, providers=['CPUExecutionProvider'])
iw, ih = 518, int(round(518 / ta / 14)) * 14 if ta < 1 else 518
if ta >= 1: ih, iw = 518, int(round(518 * ta / 14)) * 14
x = cv2.resize(img, (iw, ih))[:, :, ::-1].astype(np.float32) / 255
x = ((x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]).transpose(2, 0, 1)[None].astype(np.float32)
d = s.run(None, {s.get_inputs()[0].name: x})[0].squeeze()
d = cv2.resize(d, (A.w, A.h), interpolation=cv2.INTER_CUBIC); d = (d - np.percentile(d, 2)) / (np.percentile(d, 98) - np.percentile(d, 2) + 1e-6)
d = np.clip(d, 0, 1); d = cv2.GaussianBlur(d, (0, 0), A.w / 250)  # soften edges -> less tearing
if A.depth_out: cv2.imwrite(A.depth_out, (d * 255).astype(np.uint8))
n = int(A.dur * A.fps); yy, xx = np.mgrid[0:A.h, 0:A.w].astype(np.float32); cx, cy = A.w / 2, A.h / 2
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{A.w}x{A.h}', '-r', str(A.fps), '-i', '-',
                      '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', A.dst], stdin=subprocess.PIPE)
for i in range(n):
    t = i / max(1, n - 1); e = t * t * (3 - 2 * t)  # smoothstep ease
    if A.move == 'dolly':   # push in: near pixels grow faster
        z = 1 + A.amt * e * (0.05 + 0.10 * d)
        mx = cx + (xx - cx) / z; my = cy + (yy - cy) / z
    elif A.move == 'truck': # sideways: near pixels slide more
        z = 1.06; sh = A.amt * (e - 0.5) * A.w * 0.035 * (0.3 + d)
        mx = cx + (xx - cx) / z - sh; my = cy + (yy - cy) / z
    else:                   # orbit: sideways + slight push
        z = 1.05 + 0.04 * A.amt * e * d; sh = A.amt * np.sin((e - 0.5) * np.pi) * A.w * 0.03 * (d - 0.5)
        mx = cx + (xx - cx) / z - sh; my = cy + (yy - cy) / z
    fr = cv2.remap(img, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('ok', A.dst, n, 'frames')
