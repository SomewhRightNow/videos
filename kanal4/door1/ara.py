# ara.py <ad> <sure> : RF kare/sn (PNG+EXR vektor/derinlik) -> 24 fps; SU varsa 1440p'de hareketli su eklenir. Cikti /dev/shm/door/s/<ad>.mp4   (kopya kaynak: ball1/ara.py)
import sys,glob,os,ctypes,json,numpy as np,cv2,OpenEXR,subprocess
sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); from concurrent.futures import ThreadPoolExecutor
ad=sys.argv[1]; T=float(sys.argv[2]); SZ=os.environ.get('SUSUZ')=='1'; DD='d' if os.environ.get('DIK') else ''; D=f'/dev/shm/door/{"p" if SZ else "s"}{DD}/{ad}'; RF=json.load(open(D+'/kam.json'))['rf']; cv2.setNumThreads(1); KR=[float(x) for x in os.environ['KR'].split(',')] if os.environ.get('KR') else None
import sulu; SU=sulu.SU.get(ad.rstrip('_')); PS=sulu.PUS.get(ad.rstrip('_')); import su as sm,civa; DM=civa.KUR.get(ad.rstrip('_')); DM=DM and DM(T); PV=json.load(open(D+'/kam.json')).get('heli'); import pervane
def vek(f):
    g={}
    for p in OpenEXR.File(f'{D}/{f:04d}.exr').parts:
        for k,v in p.channels.items():
            if '.Vector.' in k: g[k[-1]]=v.pixels
            if k.endswith('Depth.Z'): z=v.pixels.astype(np.float32).copy()
    c=np.ascontiguousarray; return c(np.stack([g['X'],-g['Y']],-1).astype(np.float32)),c(np.stack([-g['Z'],g['W']],-1).astype(np.float32)),c(np.minimum(z,1e6))
F=sorted(int(os.path.basename(x)[:4]) for x in glob.glob(D+'/[0-9]*.exr')); im={}; ve={}; imA={}
def al(f):
    if f not in im:
        g=cv2.imread(f'{D}/{f:04d}.png',-1).astype(np.float32); ve[f]=vek(f)
        if SZ: a_=g[...,3:]/255; hz=GS.huzme(f'{D}/{f:04d}.exr',a_[...,0]); im[f]=np.ascontiguousarray((g[...,:3]*a_ if hz is None else g[...,:3]*a_+hz).astype(np.float32)); imA[f]=np.ascontiguousarray(np.repeat(a_*255,3,-1)); [imA.pop(k) for k in list(imA) if k<f-3]
        else: im[f]=g[...,:3]
        if f==F[0]: ve[f]=(-ve[f][1],)+ve[f][1:]
        if f==F[-1]: ve[f]=(ve[f][0],-ve[f][0],ve[f][2])
        for k in [k for k in im if k<f-3]: im.pop(k); ve.pop(k)
    return im[f],ve[f]
H,W=cv2.imread(f'{D}/{F[0]:04d}.png').shape[:2]; C=ctypes.CDLL('/dev/shm/door/splat.so'); fp=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float)); fl=ctypes.c_float; K3=np.ones((3,3),np.uint8); K9=np.ones((11,11),np.uint8); K5=np.ones((7,7),np.uint8); KNR=ad.rstrip('_') in ('c0','c3','c4','i6a')   # calisma odasi: odak disi kenarlarda tirtik -> dar bantta ortanca
def sac(I,v,u): o=np.empty((H,W,3),np.float32); w=np.empty((H,W),np.float32); z=np.empty((H,W),np.float32); e=np.empty((H,W),np.float32); C.splat(fp(I),fp(v[0]),fp(v[1]),fp(v[2]),H,W,fl(u),fp(o),fp(w),fp(z),fp(e)); return o,w,z,e
def kare(t,I=None):
    p=min(max(t*RF,0),F[-1]-1e-4); k=int(p); u=p-k; A,va=al(k); A=A if I is None else I[k]
    if u<1e-3: return A,va[2]
    B,vb=al(k+1); B=B if I is None else I[k+1]; a=sac(A,va,u); b=sac(B,vb,u-1); o=np.empty((H,W,3),np.float32); m=np.empty((H,W),np.uint8); C.birles(fp(a[0]),fp(a[1]),fp(a[2]),fp(b[0]),fp(b[1]),fp(b[2]),fp(a[3]),fp(b[3]),H*W,fl(u),fp(o),m.ctypes.data_as(ctypes.POINTER(ctypes.c_ubyte)))
    zc=np.minimum(np.minimum(a[2],b[2]),1e5); zm=cv2.medianBlur(zc,5); y=((zc>zm*1.6+.5)).astype(np.uint8)      # yuzeyin acilan araliklarindan sizan arka plan noktalari = delik say
    if y.any():
        n_,l_,s_,_=cv2.connectedComponentsWithStats(y,connectivity=8); y=(s_[:,4]<=6)[l_]&(y>0); m[y]=1; a[2][y]=b[2][y]=zm[y]
    if m.any():
        g=(1-m).astype(np.float32)
        for r in (3,5,9,21,61,181):
            s=cv2.blur(g,(r,r)); d=cv2.blur(o*(g[...,None]),(r,r)); q=(m>0)&(s>.02); o[q]=(d[q]/s[q][:,None]); m[q]=0
            if not m.any(): break
            g=(1-m).astype(np.float32)
    zz=np.minimum(a[2],b[2]); z=np.minimum(zz,1e5); j=((cv2.dilate(z,K3)-cv2.erode(z,K3))>.05*z+.01).astype(np.uint8); j=cv2.dilate(j,K9); C.leke(fp(o),j.ctypes.data_as(ctypes.POINTER(ctypes.c_ubyte)),H,W,fl(14),2,2)
    if KNR: e3=cv2.dilate(((cv2.dilate(z,K3)-cv2.erode(z,K3))>.05*z+.01).astype(np.uint8),K5)>0; o[e3]=cv2.GaussianBlur(cv2.medianBlur(o,5),(3,3),0)[e3]
    q=zz>1e8
    if q.any(): zz=np.where(q,cv2.erode(np.where(q,1e9,zz).astype(np.float32),K9),zz)
    return o,np.minimum(zz,1e6)
KJ=json.load(open(D+'/kam.json')); GER=bool(KJ.get('y24')) and not os.environ.get('ESKI')
if GER:                                                          # gercek 24 fps kamera + derinlik: her piksel dogru yere yeniden izdusurulur; nesne hareketi vektorun kalani
    Y24=np.array(KJ['y24']); B24=np.array(KJ['b24']); MM=np.array(KJ['mm']); BY=max(W,H); X_,Y_=np.meshgrid(np.arange(W,dtype=np.float32)+.5-W/2,-(np.arange(H,dtype=np.float32)+.5-H/2)); 
    def kam24(t): p=min(max(t*24,0),len(Y24)-1.001); i=int(p); u=p-i; R=B24[i]*(1-u)+B24[i+1]*u; U,_,Vt=np.linalg.svd(R); return Y24[i]*(1-u)+Y24[i+1]*u,U@Vt
    def goz(k): f=MM[min(k,len(MM)-1)]/36*BY; return f
    SC=ctypes.CDLL('/dev/shm/door/su2.so')
    def bagil(k,t,ek=None,u=0.):                                  # k. karenin pikselleri t anindaki kamerada: yer degistirme (piksel) + nesne hareketi*u
        f0=goz(k); y0,R0=kam24(k/RF); y1,R1=kam24(t); f1=float(np.interp(t*RF,range(len(MM)),MM)/36*BY); M=np.ascontiguousarray((R1.T@R0).astype(np.float32)); o=np.ascontiguousarray((R1.T@(y0-y1)).astype(np.float32)); n=np.empty((H,W,2),np.float32); SC.izdus(fp(ve[k][2]),fl(f0),fl(f1),fp(M),fp(o),fp(ek) if ek is not None else None,fl(u),H,W,fp(n)); return n
    ka={}
    def kalan(k,yon):                                             # nesnenin kendi hareketi (vektor - kamera payi)
        if (k,yon) not in ka:
            d=(ve[k][1] if yon>0 else ve[k][0])-bagil(k,(k+yon)/RF); d[np.abs(d).max(-1)<.12]=0; d[ve[k][2]>9e4]=0; ka[(k,yon)]=np.ascontiguousarray(d,np.float32)
            for q in [q for q in ka if abs(q[0]-k)>3]: ka.pop(q,None)
        return ka[(k,yon)]
    BOS=np.zeros((H,W,2),np.float32); _sac=sac; NB={}                 # renk ve alfa gecisi ayni yer degistirmeyi kullanir
    def sac(I,v,u):
        k=next(q for q in list(im) if ve[q] is v); t=(k+u)/RF; ck=(k,round(t,5)); n=NB.get(ck); n=bagil(k,t,kalan(k,1 if u>0 else -1),abs(u)) if n is None else n; NB[ck]=n; [NB.pop(q,None) for q in list(NB)[:-24]]; return _sac(I,(BOS,n,v[2]),1.)
hz={}
def tek(i,HV):
    k=int(min(i/24*RF,F[-1]-1e-4)); al(k)
    if k not in hz: hz[k]=float(np.percentile(np.maximum(np.abs(ve[k][0]).max(-1),np.abs(ve[k][1]).max(-1))[::3,::3],99.6))*RF/24*.5
    q=1 if hz[k]<1. or os.environ.get('Q1') else 3 if hz[k]<3.2 else 5 if hz[k]<6 else min(11,2*int(hz[k]*.4)+1); ts=[i/24+(j/(q-1)-.5)*.5/24 if q>1 else i/24 for j in range(q)]
    for t in ts: k=int(min(max(t*RF,0),F[-1]-1e-4)); al(k); al(k+1)
    R=list(HV.map(kare,ts)); s=sum(x[0] for x in R)/q
    if SZ:
        AL=sum(x[0] for x in HV.map(lambda t:kare(t,imA),ts))/q; bu=lambda x:cv2.resize(x,(W*2,H*2),interpolation=cv2.INTER_CUBIC); AL=np.clip(bu(AL[...,0])/255,0,1); b=cv2.resize(s,(W*2,H*2),interpolation=cv2.INTER_LANCZOS4); b=np.clip(cv2.addWeighted(b,1.5,cv2.GaussianBlur(b,(5,5),0),-.5,0),0,255*AL[...,None]); Z=cv2.resize(R[q//2][1],(W*2,H*2),interpolation=cv2.INTER_NEAREST); t=i/24; L,Rk,mm=GK.al(t); s=GS.ciz(b,AL,Z,L,Rk,mm/36*max(W,H)*2,t,SK)
        if PV: s=pervane.ciz(s.astype(np.float32),Z,kam,t,PV)
        return s if s.dtype==np.uint8 else np.clip(s+.5,0,255).astype(np.uint8)
    if PS: Z0=np.minimum(cv2.GaussianBlur(np.minimum(R[q//2][1],400.),(5,5),0),400.); k_=(1-np.exp(-np.maximum(Z0-PS[2],0)*PS[1]))[...,None]; s=s*(1-k_)+np.array(PS[0][::-1],np.float32)*255*k_
    if SU or DM or PV:
        Z=R[q//2][1]; b=cv2.resize(s,(W*2,H*2),interpolation=cv2.INTER_LANCZOS4); b=np.clip(cv2.addWeighted(b,1.55,cv2.GaussianBlur(b,(5,5),0),-.55,0),0,255); Z=cv2.resize(Z,(W*2,H*2),interpolation=cv2.INTER_NEAREST); t=i/24; s=civa.ciz(b,Z,kam,t,DM) if DM else sm.ciz(b,Z,kam,t,[(o,g(t)) for o,g in uret],**SU.get('ek',{})) if SU else b
        if PV: s=pervane.ciz(s,Z,kam,t,PV)
    return np.clip(s+.5,0,255).astype(np.uint8)
if SZ:
    if os.environ.get('DONUK'): sys.path.insert(0,os.environ['DONUK'])      # arala.py'nin dondurdugu kopya: is surerken kartlar.py degisse de parcalar ayni kalir
    import gercek_su as GS,kartlar; SK=kartlar.S[ad.rstrip('_')]; GK=GS.Kam24(D+'/kam.json')
if SU or DM or PV: kam=sm.Kamera(D+'/kam.json')
if SU and not SZ: uret=[(getattr(sm,n)(*[x.replace('@',ad.rstrip('_')) if isinstance(x,str) else x for x in a],**k),(lambda t,b=b,h=h:b+h*t)) for n,a,k,b,h in SU['uret']]
HV=ThreadPoolExecutor(2)
if KR:
    for t in KR: cv2.imwrite(f'/dev/shm/door/k/{ad}_{t:g}.png',tek(round(t*24),HV))
    print('KARELER',ad,KR); sys.exit()
n=int(round(T*24)); k=2 if SU or DM or PV or SZ else 1; CK=f'/dev/shm/door/s{DD}/{ad}'; PA=os.environ.get('PARCA'); i0,i1=[int(x) for x in PA.split(',')] if PA else (0,n); CK+=f'.{i0:04d}' if PA else ''; os.makedirs(os.path.dirname(CK),exist_ok=True); o=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W*k}x{H*k}','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-threads','2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',f'{CK}.tmp.mp4'],stdin=subprocess.PIPE)
for i in (range(i0,i1) if PA else range(n)): o.stdin.write(tek(i,HV).tobytes())
o.stdin.close(); o.wait(); os.rename(f'{CK}.tmp.mp4',f'{CK}.mp4'); print('ARA',ad,n,'kare',flush=True)
