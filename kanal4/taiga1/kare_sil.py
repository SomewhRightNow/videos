# kare_sil.py [-y] <ad..> : isikli pencere haclarindaki siyah cakisma karesini (z-fighting) kare kare bulup doldurur ; -y yazar
import cv2,sys,numpy as np,subprocess,shutil
yaz='-y' in sys.argv; S='/dev/shm/taiga/'
def bul(f,W,H):
    g=f.max(2); N,L,S_,C=cv2.connectedComponentsWithStats((g<30).astype(np.uint8)); o=[]
    for i in range(1,N):
        x,y,w,h,a=map(int,S_[i])
        if 3<=w<=44 and 3<=h<=44 and .55<w/h<1.9 and a>.62*w*h and 8<x<W-8-w and 8<y<H-8-h:
            r=f[y-4:y+h+4,x-4:x+w+4].astype(int); q=np.concatenate([r[0],r[-1],r[:,0],r[:,-1]]); 
            if np.percentile(q.max(1),30)>62 and np.median(q[:,2]-q[:,0])>35: o.append((x,y,w,h))
    return o
for ad in [a for a in sys.argv[1:] if a!='-y']:
    p=S+(ad if '/' in ad else 's/'+ad)+'.mp4'; v=cv2.VideoCapture(p); W,H,fps=int(v.get(3)),int(v.get(4)),v.get(5); n=k=0; e=None; ilk=[]; ks=[]
    if yaz: e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-preset','medium','-crf','11','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',p+'.duz.mp4'],stdin=subprocess.PIPE)
    while 1:
        ok,f=v.read()
        if not ok: break
        o=bul(f,W,H)
        if o:
            n+=1; ks.append(k); ilk=ilk or [k,o]; m=np.zeros((H,W),np.uint8)
            for x,y,w,h in o: m[y-3:y+h+3,x-3:x+w+3]=255
            f=cv2.inpaint(f,m,4,cv2.INPAINT_TELEA)
        if e: e.stdin.write(f.tobytes())
        k+=1
    if e: e.stdin.close(); e.wait(); shutil.move(p+'.duz.mp4',p)
    print(ad,k,'kare, bulunan',n,ilk,ks[:3],ks[-3:],flush=True)
