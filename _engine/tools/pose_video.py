# Pose skeleton video from a driving clip (DWPose via rtmlib, CPU onnxruntime). Models: HF yzd-v/DWPose (yolox_l.onnx, dw-ll_ucoco_384.onnx).
# Usage: python3 pose_video.py in.mp4 out_pose.mp4 [--track-x 0.5]  -> black bg skeleton (OpenPose colours) + keypoints .npy; picks the person nearest --track-x
import sys, numpy as np, cv2
from rtmlib import Wholebody, draw_skeleton
M = '/dev/shm/dwp/'
src, dst = sys.argv[1], sys.argv[2]
tx = float(sys.argv[sys.argv.index('--track-x') + 1]) if '--track-x' in sys.argv else 0.5
wb = Wholebody(det=M + 'yolox_l.onnx', det_input_size=(640, 640), pose=M + 'dw-ll_ucoco_384.onnx', pose_input_size=(288, 384), backend='onnxruntime', device='cpu')
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS); w = int(cap.get(3)); h = int(cap.get(4))
out = cv2.VideoWriter(dst, cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h)); KP = []; prev = None
while True:
    ok, fr = cap.read()
    if not ok: break
    kp, sc = wb(fr)
    if len(kp):
        c = kp[:, :17, :].mean(1)  # body centre per person
        ref = prev if prev is not None else np.array([tx * w, h / 2])
        i = int(np.argmin(((c - ref) ** 2).sum(1))); prev = c[i]
        kp, sc = kp[i:i + 1], sc[i:i + 1]
    KP.append(kp[0] if len(kp) else np.zeros((133, 2)))
    canvas = np.zeros_like(fr)
    if len(kp): canvas = draw_skeleton(canvas, kp, sc, openpose_skeleton=False, kpt_thr=0.3)
    out.write(canvas)
out.release(); np.save(dst.rsplit('.', 1)[0] + '_kp.npy', np.array(KP)); print('frames', len(KP), 'fps', fps)
