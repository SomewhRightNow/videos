# ara.py <ad> [sure] : RF kare/sn cizimi (PNG + EXR vektor) -> 24 fps, gercek hareket vektoruyle iki yonlu carpitma + 180 derece hareket bulanikligi. Cikti /dev/shm/ball/s/<ad>.mp4
import sys,glob,os,numpy as np,cv2,OpenEXR,subprocess
ad=sys.argv[1]; RF=int(os.environ.get('RF','8')); T=float(sys.argv[2]); D=f'/dev/shm/ball/s/{ad}'; cv2.setNumThreads(2); N=int(os.environ.get('MB','5'))
def vek(f):
    c=OpenEXR.File(f'{D}/{f:04d}.exr').channels(); g={}
    for k,v in c.items():
        if '.Vector.' in k or k.endswith('Vector'): p=v.pixels; g[k.split('.')[-1]]=p
    if any(getattr(v,'ndim',2)==3 for v in g.values()): a=next(v for v in g.values() if v.ndim==3); return a[...,:2].astype(np.float32),a[...,2:4].astype(np.float32)
    return np.stack([g['X'],g['Y']],-1).astype(np.float32),np.stack([g['Z'],g['W']],-1).astype(np.float32)
F=sorted(int(os.path.basename(x)[:4]) for x in glob.glob(D+'/[0-9]*.exr')); im={}; ve={}
def al(f):
    if f not in im:
        im[f]=cv2.imread(f'{D}/{f:04d}.png').astype(np.float32); ve[f]=vek(f)
        for k in [k for k in im if k<f-2]: im.pop(k); ve.pop(k)
    return im[f],ve[f]
H,W=cv2.imread(f'{D}/{F[0]:04d}.png').shape[:2]; X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def kare(t):
    p=min(max(t*RF,0),F[-1]-1e-4); k=int(p); u=p-k; A,(ap,an)=al(k); 
    if u<1e-3: return A
    B,(bp,bn)=al(k+1)                                           # Blender vektoru: XY = onceki kareye, ZW = sonraki kareye piksel farki; y yukari
    fa=an*np.float32([1,-1])*SG[1]; fb=bp*np.float32([1,-1])*SG[0]
    def geri(fl,m):                                             # hedef piksel -> kaynak piksel (sabit nokta)
        gx,gy=X-fl[...,0]*m,Y-fl[...,1]*m
        for _ in range(3): q=cv2.remap(fl,gx,gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); gx,gy=X-q[...,0]*m,Y-q[...,1]*m
        return gx,gy,q
    ax,ay,qa=geri(fa,u); bx,by,qb=geri(fb,1-u); a=cv2.remap(A,ax,ay,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); b=cv2.remap(B,bx,by,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    ea=np.abs(qa+cv2.remap(fb,ax+qa[...,0],ay+qa[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)).sum(-1); eb=np.abs(qb+cv2.remap(fa,bx+qb[...,0],by+qb[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)).sum(-1)
    wa=(1-u)*np.exp(-ea/3)+1e-3*(1-u)+1e-6; wb=u*np.exp(-eb/3)+1e-3*u+1e-6; w=cv2.GaussianBlur((wa/(wa+wb)).astype(np.float32),(5,5),0)[...,None]; return a*w+b*(1-w)
def deneme(sg):
    global SG; SG=sg; k=F[len(F)//2]; A,(ap,an)=al(k); B,(bp,bn)=al(k+1); f=an*np.float32([1,-1])*sg[1]; w=cv2.remap(B,X+f[...,0],Y+f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); g=bp*np.float32([1,-1])*sg[0]; v=cv2.remap(A,X+g[...,0],Y+g[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return float(np.abs(w-A).mean()),float(np.abs(v-B).mean()),float(np.abs(A-B).mean())
best=[(min((1,-1),key=lambda s:deneme((s,1))[1])),(min((1,-1),key=lambda s:deneme((1,s))[0]))]; SG=tuple(best); print(ad,'isaret',SG,'hata(ileri,geri,yok)',[round(x,2) for x in deneme(SG)],flush=True)
n=int(round(T*24)); o=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',f'{D}.mp4'],stdin=subprocess.PIPE)
for i in range(n):
    s=sum(kare(i/24+(j/(N-1)-.5)*.5/24 if N>1 else i/24) for j in range(N))/N; o.stdin.write(np.clip(s+.5,0,255).astype(np.uint8).tobytes())
o.stdin.close(); o.wait(); print('ARA',ad,n,'kare',flush=True)
