# bozuk.py [klasor=s] : ara kare hatasi taramasi (benek, kopuk parca). Her sahnede 16x9 kutuda ince ayrinti (Laplace) zamana gore ani artiyorsa yazar -> /dev/shm/taiga/k/bozuk_<klasor>.jpg en supheli kareler
import sys,os,glob,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1); K=sys.argv[1] if len(sys.argv)>1 else 's'; AT=set(sys.argv[2:])
def tara(f):
    v=cv2.VideoCapture(f); L=[]; w,h=(640,360) if v.get(3)>v.get(4) else (360,640)
    while 1:
        ok,a=v.read()
        if not ok: break
        g=cv2.resize(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); l=np.abs(cv2.Laplacian(g,cv2.CV_32F)); L.append(cv2.resize(l,(16,9) if w>h else (9,16),interpolation=cv2.INTER_AREA))
    L=np.array(L); n=len(L)
    if n<9: return os.path.basename(f),0,0,n
    p=np.pad(L,((4,4),(0,0),(0,0)),'edge'); med=np.median(np.stack([p[i:i+n] for i in range(9)]),0); r=(L-med)/(med+1.2); s=np.sort(r.reshape(n,-1),1)[:,-3:].mean(1); k=int(s.argmax()); return os.path.basename(f),float(s[k]),k,n
F=[f for f in sorted(glob.glob(f'/dev/shm/taiga/{K}/*.mp4')) if not AT or os.path.basename(f)[:-4] in AT]
with ThreadPoolExecutor(int(os.environ.get('N','2'))) as e: R=sorted(e.map(tara,F),key=lambda r:-r[1])
print(*(f'{a[:-4]}:{s:.1f}@{k}/{n}' for a,s,k,n in R)); T=[]
for a,s,k,n in R[:12]:
    v=cv2.VideoCapture(f'/dev/shm/taiga/{K}/{a}'); v.set(1,k); q=v.read()[1]; q=cv2.resize(q,(640,360) if q.shape[1]>q.shape[0] else (300,533),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{a[:-4]} {k}/{n} {s:.1f}',(6,28),0,.8,(0,255,255),2); T.append(q)
m=3 if T[0].shape[1]>T[0].shape[0] else 6; T+=[T[0]*0]*(-len(T)%m); cv2.imwrite(f'/dev/shm/taiga/k/bozuk_{K}.jpg',cv2.vconcat([cv2.hconcat(T[i:i+m]) for i in range(0,len(T),m)]))
