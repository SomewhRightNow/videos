#!/bin/bash
# toplu.sh ad:kare ... -> /dev/shm/k/m.jpg (3 sutun)
cd /home/user/Filmler/kanal4/door1; for a in "$@"; do echo ${a/:/ }; done | xargs -P ${PP:-3} -L1 sh -c 'python3 gercek_su.py $0 $1 2>&1 | grep -E "Error" | sed "s/^/$0 /"'
python3 - "$@" <<'P'
import cv2,numpy as np,sys,os
I=[]
for a in sys.argv[1:]:
    n,f=a.split(':'); p=f'/dev/shm/k/g_{n}_{f}.jpg'; g=cv2.imread(p) if os.path.exists(p) else np.zeros((720,1280,3),np.uint8); s=640/g.shape[1] if g.shape[1]>g.shape[0] else 360/g.shape[1]; g=cv2.resize(g,None,fx=s,fy=s,interpolation=3); cv2.putText(g,a,(8,22),0,.6,(0,255,255),1); I.append(g)
n=3 if I[0].shape[1]>I[0].shape[0] else 5
while len(I)%n: I.append(np.zeros_like(I[0]))
cv2.imwrite('/dev/shm/k/m.jpg',np.vstack([np.hstack(I[k:k+n]) for k in range(0,len(I),n)]),[1,87])
P
