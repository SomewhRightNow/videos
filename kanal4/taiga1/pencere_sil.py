# pencere_sil.py <sahne> <kare> x,y[;x,y..] [esik] : verilen karede yeri soylenen siyah kose karelerini ileri-geri izler, yolu duzgun egriye oturtur ve HER karede ayni kutuyu doldurur (titreme olmaz)
import cv2,sys,numpy as np,subprocess,shutil
ad,K0,Pt=sys.argv[1],int(sys.argv[2]),[tuple(map(float,q.split(','))) for q in sys.argv[3].split(';')]; E=int(sys.argv[4]) if len(sys.argv)>4 else 30; p=f'/dev/shm/taiga/{ad if "/" in ad else "s/"+ad}.mp4'
v=cv2.VideoCapture(p); fps=v.get(5); F=[]
while 1:
    ok,f=v.read()
    if not ok: break
    F.append(f)
H,W=F[0].shape[:2]; n=len(F)
def bul(f,x,y,R=9):
    X0,Y0=max(0,int(x)-26),max(0,int(y)-26); r=f[Y0:int(y)+26,X0:int(x)+26]
    if r.size==0: return None
    m=cv2.morphologyEx((r.max(2)<E).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); N,L,St,C=cv2.connectedComponentsWithStats(m); o=None
    for i in range(1,N):
        w,h=St[i][2:4]; d=np.hypot(C[i][0]+X0-x,C[i][1]+Y0-y)
        if 5<=w<=26 and 5<=h<=26 and d<R and (o is None or d<o[0]): o=(d,C[i][0]+X0,C[i][1]+Y0,w,h)
    return o and o[1:]
T=[]
for x,y in Pt:
    B={}
    for yon in (range(K0,n),range(K0-1,-1,-1)):
        px,py,vx,vy=x,y,0.,0.
        for k in yon:
            o=bul(F[k],px+vx,py+vy)
            if o: vx,vy=.7*vx+.3*(o[0]-px),.7*vy+.3*(o[1]-py); px,py=o[:2]; B[k]=o
            else: px+=vx; py+=vy
    ks=np.array(sorted(B)); A=np.array([B[k] for k in ks]); d=3 if len(ks)>20 else 1; fx,fy=np.polyfit(ks,A[:,0],d),np.polyfit(ks,A[:,1],d); T.append((fx,fy,np.percentile(A[:,2],90)/2+2.5,np.percentile(A[:,3],90)/2+2.5)); print((x,y),'bulunan',len(ks),'/',n,'sapma',round(float(np.abs(np.polyval(fx,ks)-A[:,0]).max()),1),round(float(np.abs(np.polyval(fy,ks)-A[:,1]).max()),1),'kutu',T[-1][2:])
e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-preset','medium','-crf','11','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',p+'.duz.mp4'],stdin=subprocess.PIPE)
for k,f in enumerate(F):
    M=np.zeros((H,W),np.uint8)
    for fx,fy,w,h in T:
        x,y=np.polyval(fx,k),np.polyval(fy,k); a,b=max(0,int(round(x-w))),max(0,int(round(y-h))); M[b:max(b,int(round(y+h))),a:max(a,int(round(x+w)))]=255
    e.stdin.write(cv2.inpaint(f,M,4,cv2.INPAINT_TELEA).tobytes())
e.stdin.close(); e.wait(); shutil.move(p+'.duz.mp4',p)
