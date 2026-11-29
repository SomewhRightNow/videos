import cv2, numpy as np, json
cap = cv2.VideoCapture('src.mp4'); fps = cap.get(5); out = []; i = 0; prev = None
while True:
    ok, f = cap.read()
    if not ok: break
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); H, W = f.shape[:2]
    # ball: bright yellow-green, small
    m = cv2.inRange(hsv, (25, 120, 170), (45, 255, 255)); m[:150] = 0; m[640:] = 0
    n, lab, st, cen = cv2.connectedComponentsWithStats(m); cands = []
    for k in range(1, n):
        a = st[k, 4]; w, h = st[k, 2], st[k, 3]
        if 3 <= a <= 90 and w < 14 and h < 14: cands.append((cen[k][0], cen[k][1], a))
    ball = None
    if cands:
        if prev: cands.sort(key=lambda c: (c[0] - prev[0]) ** 2 + (c[1] - prev[1]) ** 2)
        else: cands.sort(key=lambda c: -c[2])
        ball = cands[0]
        if prev and ((ball[0] - prev[0]) ** 2 + (ball[1] - prev[1]) ** 2) ** 0.5 > 120: ball = None
    if ball: prev = ball
    # city players (light blue shirts)
    mb = cv2.inRange(hsv, (90, 40, 150), (110, 200, 255)); mb[:150] = 0
    mb = cv2.morphologyEx(mb, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n2, l2, s2, c2 = cv2.connectedComponentsWithStats(mb); pl = [(c2[k][0], s2[k][1], s2[k, 4]) for k in range(1, n2) if s2[k, 4] > 40]
    out.append({'t': round(i / fps, 3), 'ball': None if not ball else [round(ball[0]), round(ball[1])], 'city': [[round(p[0]), int(p[1])] for p in pl]})
    i += 1
json.dump(out, open('track.json', 'w'))
for o in out[::4]: print(o['t'], o['ball'], len(o['city']))
