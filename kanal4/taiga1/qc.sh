#!/bin/bash
# qc.sh <cikti.jpg> <sahne..> : her sahneden 3 kare (basi, orta, son) alt alta
python3 - "$@" <<'P'
import cv2,sys
T=[]
for a in sys.argv[2:]:
    d='sd/' if a.startswith('sd/') else 's/'; v=cv2.VideoCapture('/dev/shm/taiga/'+d+a.replace('sd/','')+'.mp4'); n=int(v.get(7)); R=[]
    for q in (.08,.5,.93):
        v.set(1,int(n*q)); ok,f=v.read(); f=cv2.resize(f,(640,360) if f.shape[1]>f.shape[0] else (360,640),interpolation=cv2.INTER_AREA); R.append(f)
    cv2.putText(R[0],a,(8,30),0,.9,(0,255,255),2); T.append(cv2.hconcat(R))
cv2.imwrite(sys.argv[1],cv2.vconcat(T))
P
