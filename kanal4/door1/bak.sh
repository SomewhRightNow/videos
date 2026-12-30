# bak.sh ad.. : /dev/shm/door/s/<ad>.mp4 -> 4'er karelik serit /dev/shm/k/m2.jpg
python3 - "$@" <<'P'
import cv2,numpy as np,sys
R=[]
for a in sys.argv[1:]:
    d='sd/'+a[2:] if a[:2]=='d:' else 's/'+a; v=cv2.VideoCapture(f'/dev/shm/door/{d}.mp4'); n=int(v.get(7)); I=[]
    for u in (.06,.35,.65,.95):
        v.set(1,int(n*u)); ok,g=v.read(); w=480 if a[:2]!='d:' else 300; h=270 if a[:2]!='d:' else 533; g=cv2.resize(g,(w,h),interpolation=3) if ok else np.zeros((h,w,3),np.uint8); cv2.putText(g,a,(8,22),0,.6,(0,255,255),2); I.append(g)
    R.append(np.hstack(I))
c=1
while len(R)%c: R.append(np.zeros_like(R[0]))
cv2.imwrite('/dev/shm/k/m2.jpg',np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]),[1,88])
P
