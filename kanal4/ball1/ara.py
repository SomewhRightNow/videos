# ara.py <ad> [sure] : RF kare/sn cizimi (PNG + EXR vektor) -> 24 fps, gercek hareket vektoruyle iki yonlu carpitma + 180 derece hareket bulanikligi. Cikti /dev/shm/ball/s/<ad>.mp4
import sys,glob,os,ctypes,numpy as np,cv2,OpenEXR,subprocess
ad=sys.argv[1]; RF=int(os.environ.get('RF','8')); T=float(sys.argv[2]); D=f'/dev/shm/ball/{"sd" if os.environ.get("DIK") else "s"}/{ad}'; cv2.setNumThreads(2); N=int(os.environ.get('MB','5'))
def vek(f):
    g={}
    for p in OpenEXR.File(f'{D}/{f:04d}.exr').parts:
        for k,v in p.channels.items():
            if '.Vector.' in k: g[k[-1]]=v.pixels
            if k.endswith('Depth.Z'): z=v.pixels.astype(np.float32).copy()
    c=np.ascontiguousarray; return c(np.stack([g['X'],-g['Y']],-1).astype(np.float32)),c(np.stack([-g['Z'],g['W']],-1).astype(np.float32)),c(np.minimum(z,1e6))
F=sorted(int(os.path.basename(x)[:4]) for x in glob.glob(D+'/[0-9]*.exr')); im={}; ve={}
def al(f):
    if f not in im:
        im[f]=cv2.imread(f'{D}/{f:04d}.png').astype(np.float32); ve[f]=vek(f)
        if f==F[0]: ve[f]=(-ve[f][1],)+ve[f][1:]
        if f==F[-1]: ve[f]=(ve[f][0],-ve[f][0],ve[f][2])
        for k in [k for k in im if k<f-2]: im.pop(k); ve.pop(k)
    return im[f],ve[f]
H,W=cv2.imread(f'{D}/{F[0]:04d}.png').shape[:2]; X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
C=ctypes.CDLL('/dev/shm/ball/splat3.so'); fp=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float)); fl=ctypes.c_float
def sac(I,v,u): o=np.empty((H,W,3),np.float32); w=np.empty((H,W),np.float32); z=np.empty((H,W),np.float32); e=np.empty((H,W),np.float32); C.splat(fp(I),fp(v[0]),fp(v[1]),fp(v[2]),H,W,fl(u),fp(o),fp(w),fp(z),fp(e)); return o,w,z,e
def kare(t):
    p=min(max(t*RF,0),F[-1]-1e-4); k=int(p); u=p-k; A,va=al(k)
    if u<1e-3: return A
    B,vb=al(k+1); a=sac(A,va,u); b=sac(B,vb,u-1); o=np.empty((H,W,3),np.float32); m=np.empty((H,W),np.uint8); C.birles(fp(a[0]),fp(a[1]),fp(a[2]),fp(b[0]),fp(b[1]),fp(b[2]),fp(a[3]),fp(b[3]),H*W,fl(u),fp(o),m.ctypes.data_as(ctypes.POINTER(ctypes.c_ubyte)))
    if m.any():                                                 # kalan bosluk: buyuyen komsu ortalamasi
        g=(1-m).astype(np.float32)
        for r in (3,5,9,21,61,181):
            s=cv2.blur(g,(r,r)); d=cv2.blur(o*(g[...,None]),(r,r)); q=(m>0)&(s>.02); o[q]=(d[q]/s[q][:,None]); m[q]=0
            if not m.any(): break
            g=(1-m).astype(np.float32)
    return o
n=int(round(T*24)); o=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','10','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',f'{D}.tmp.mp4'],stdin=subprocess.PIPE)
for i in range(n):
    s=sum(kare(i/24+(j/(N-1)-.5)*.5/24 if N>1 else i/24) for j in range(N))/N; o.stdin.write(np.clip(s+.5,0,255).astype(np.uint8).tobytes())
o.stdin.close(); o.wait(); os.rename(f'{D}.tmp.mp4',f'{D}.mp4'); print('ARA',ad,n,'kare',flush=True)
