# gercek_su.py : GERCEK deniz goruntusunu 3D kuleye bindirir (30.12, kullanici: 'sular ekran karti gibi olmamis').
# Kule plakasi (SUSUZ=1: alfa + derinlik) + gercek ufuk/gok (sonsuzda) + 3B uzayda duran gercek dalga/kopuk kartlari (derinlik sinamasi, kirmizi kanal anahtari) + ortak renk.
# Deneme: python3 gercek_su.py <ad> <kare,kare..>  -> /dev/shm/k/g_<ad>_<kare>.jpg
import numpy as np,cv2,json,sys,os,math
KL=os.environ.get('SUHD','/dev/shm/su_hd'); f32=np.float32
def ss(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
class Klip:
    """sirali okur; hiz<1 ise iki kare arasi optik akisla"""
    H={}
    def __init__(s,k): s.v=cv2.VideoCapture(f'{KL}/{k}.mp4'); assert s.v.isOpened(),k; s.f=s.v.get(5); s.n=int(s.v.get(7)); s.i=-1; s.o={}; s.d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); s.a={}
    def kare(s,i):
        i=int(np.clip(i,0,s.n-2))
        if i in s.o: return s.o[i]
        if i<=s.i or i>s.i+40: s.v.set(1,i); s.i=i-1
        while s.i<i:
            ok,g=s.v.read(); s.i+=1
            if not ok: g=s.o[max(s.o)]; break
        s.o[i]=g; [s.o.pop(k) for k in sorted(s.o)[:-4]]; return g
    def al(s,t):
        p=t*s.f; i=int(p); u=p-i; A=s.kare(i)
        if u<.08: return A
        B=s.kare(i+1)
        if u>.92: return B
        if i not in s.a: a,b=[cv2.resize(cv2.cvtColor(x,6),None,fx=.5,fy=.5,interpolation=3) for x in (A,B)]; s.a={i:[cv2.resize(s.d.calc(q,w,None),(A.shape[1],A.shape[0]))*2 for q,w in ((a,b),(b,a))]}
        F,G=s.a[i]; h,w=A.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); a=cv2.remap(A,X-F[...,0]*u,Y-F[...,1]*u,1,borderMode=2); b=cv2.remap(B,X-G[...,0]*(1-u),Y-G[...,1]*(1-u),1,borderMode=2); return cv2.addWeighted(a,1-u,b,u,0)
def klip(k):
    if k not in Klip.H: Klip.H[k]=Klip(k)
    return Klip.H[k]
def renk(f,ex=1.,sat=.35,gam=1.,ton=(.97,1.,1.02),tav=.86):
    """gunesli deniz -> firtina: soluk, koyu, soguk; kopuk tavani tav. f 0..1 BGR"""
    y=f@np.array([.11,.59,.30],f32); y=y[...,None]; f=(y+(f-y)*sat)*np.array(ton[::-1],f32); f=np.clip(f*ex,0,4)**gam; return tav*(1-np.exp(-f/tav*1.15))
def kaynak(d,t):
    """kart -> BGR float 0..1 + alfa"""
    g=klip(d['k']).al(d.get('t0',0)+t*d.get('hiz',1.)); h,w=g.shape[:2]; x0,y0,x1,y1=d.get('kes',(0,0,1,1)); g=g[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
    if d.get('ters'): g=g[:,::-1]
    if d.get('br',0)>0: g=cv2.GaussianBlur(g,(0,0),d['br'])
    g=g.astype(f32)/255; h,w=g.shape[:2]; a=np.ones((h,w),f32)
    if d.get('an'):                                              # anahtar: kopuk/sprey yuksek kirmizi, su dusuk
        lo,hi=d['an']; q=g[...,2]; mn=g.min(-1); q=q*.55+mn*.45; a=ss(q,lo,hi)
    if 'temiz' in d:                                             # sabit kamera: temiz kareyle fark = yalniz patlayan su
        c=klip(d['k']).al(d['temiz']); c=c[int(y0*c.shape[0]):int(y1*c.shape[0]),int(x0*c.shape[1]):int(x1*c.shape[1])]; c=(c[:,::-1] if d.get('ters') else c).astype(f32)/255; q=cv2.GaussianBlur(np.maximum(g-c,0).max(-1)+np.maximum(c-g,0).max(-1)*d.get('eksi',.5),(0,0),1.2); a=a*ss(q,*d['fark'])
    if d.get('net'): g=np.clip(cv2.addWeighted(g,1+d['net'],cv2.GaussianBlur(g,(0,0),6),-d['net'],0),0,1)
    X=np.linspace(0,1,w,dtype=f32)[None]; Y=np.linspace(0,1,h,dtype=f32)[:,None]; s,u,al=d.get('yum',(.12,.12,.08))
    n=_gur(h,w,d['k']%97)*d.get('dal',.10)                                         # kenar solmasi dalgali: duz cizgi gorunmesin
    if s: a=a*ss(X+n,0,s)*ss(1-X+n,0,s)
    if u: a=a*ss(Y+n,0,u)
    if al: a=a*ss(1-Y+n,0,al)
    if d.get('ust'):                                             # dalga sirti cizgisi: ustundeki sakin deniz atilir. [(x,y)..] kart icinde
        P=np.array(d['ust'](t) if callable(d['ust']) else d['ust'],f32); yy=np.interp(X[0],P[:,0],P[:,1]).astype(f32)[None]; a=a*ss(Y-yy+n*.5,-d.get('ukat',.03),d.get('ukat',.03))
    if d.get('sirt'): a=a*sirt(g,d)
    return renk(g,d.get('ex',1.),d.get('sat',.35),d.get('gam',1.),d.get('ton',(.97,1.,1.02)),d.get('tav',.86)),a*d.get('op',1.)
_G={}
def _gur(h,w,th):
    k=(h,w,th)
    if k not in _G: R=np.random.default_rng(th); o=sum(cv2.resize(R.random((q,q*2)).astype(f32)-.5,(w,h),interpolation=2)*g for q,g in ((4,.5),(9,.3),(26,.2))); _G[k]=o*2
    return _G[k]
def ray(W,H,F): return np.meshgrid((np.arange(W,dtype=f32)+.5-W/2)/F,-(np.arange(H,dtype=f32)+.5-H/2)/F)
def yerlestir(g,a,O,U,V_,L,R,F,W,H):
    """duzlem karti: O sol-ust kose, U genislik vektoru, V_ asagi vektor (dunya). Donus: BGR, alfa, derinlik (kamera ekseni)"""
    h,w=g.shape[:2]; M=np.stack([U/w,V_/h,O-L],1); C=R.T@M; K=np.array([[F,0,-W/2],[0,-F,-H/2],[0,0,-1.]]); P=np.array([[F,0,-(W/2)],[0,-F,-(H/2)],[0,0,-1.]])@C      # x=F*X/-Z+W/2
    Pi=np.linalg.inv(P); q=cv2.warpPerspective(g,P,(W,H),flags=1 if max(h,w)>900 else 2,borderMode=2); m=cv2.warpPerspective(a,P,(W,H),flags=1,borderMode=0)
    yy=np.arange(H,dtype=f32)[:,None]; xx=np.arange(W,dtype=f32)[None]; s=Pi[2,0]*xx+Pi[2,1]*yy+Pi[2,2]; Z=1/np.where(np.abs(s)<1e-9,1e-9,s)               # P@(u,v,1)=Z*(x,y,1), Z=-Zkam>0 onde
    m=np.where(Z>.05,m,0); return q,m,Z.astype(f32)
def gok_hdr():
    if 'gok' not in _G:
        h=cv2.imread('/dev/shm/door/ph/approaching_storm.hdr',-1); _G['gok']=np.clip(h/(h+np.median(h)*1.3),0,1).astype(f32)
    return _G['gok']
def ciz(C,A,Z,L,R,F,t,S,son=True):
    """C: kule plakasi, on-carpimli BGR 0..255 ; A alfa 0..1 ; Z derinlik ; S: sahne sozlugu (kartlar.py)"""
    H,W=C.shape[:2]; C=C/255.; X,Y=ray(W,H,F); d=np.stack([X,Y,-np.ones_like(X)],-1)@R.T.astype(f32); n=np.sqrt((d*d).sum(-1)); el=d[...,2]/n; az=np.arctan2(d[...,0],d[...,1])   # +Y'ye bakinca az=0
    G=S.get('gok',{}); h=gok_hdr(); hh,hw=h.shape[:2]; mx=((az+math.radians(G.get('az',0)))/(2*math.pi)+.5)%1*(hw-1); my=(.5-np.arcsin(np.clip(el*G.get('sik',1.)+.03,-1,1))/math.pi)*(hh-1); b=cv2.remap(h,mx.astype(f32),my.astype(f32),1,borderMode=1); b=renk(b,G.get('ex',.8),G.get('sat',.35),G.get('gam',1.25),G.get('ton',(.95,1.,1.05)),.9)
    PR=np.array(S.get('pus',(.50,.56,.60))[::-1],f32)
    for k in S['ufuk'] if isinstance(S.get('ufuk'),list) else [S['ufuk']] if S.get('ufuk') else []:       # sonsuzdaki deniz: klibin ufuk satiri kameranin ufkuna oturur
        g,a=kaynak(k,t); h_,w_=g.shape[:2]; aci=math.radians(k.get('aci',70)); u=k.get('ufuk',.3); D=1000.; gw=2*D*math.tan(aci/2); gh=gw*h_/w_*k.get('dik',1.); a0=math.radians(k.get('az',0)); e=np.array([math.cos(a0),-math.sin(a0),0.]); y_=np.array([math.sin(a0),math.cos(a0),0.])
        dz=k.get('alcal',0.); O=y_*D-e*gw/2+np.array([0,0,gh*u-dz*D]); q,m,_=yerlestir(g,a,O,e*gw,np.array([0,0,-gh]),np.zeros(3),R,F,W,H); m=m[...,None]; b=b*(1-m)+q*m
    pu=S.get('ufukpus',(.35,.10))                                # ufuk cizgisinde pus: gok ile deniz birbirine karisir
    if pu: q=(np.exp(-(el/pu[1])**2)*pu[0])[...,None]; b=b*(1-q)+PR*q
    fg=S.get('sis',(.004,18.)); Zp=np.minimum(Z,400.); KL_=[]
    for k in S.get('kart',[]):
        if not (k.get('bas',-9)<=t<=k.get('son',99)): continue
        g,a=kaynak(k,t); h_,w_=g.shape[:2]; e=k['en']; by=k.get('boy') or e*h_/w_; x,y,z=k['yer'](t) if callable(k['yer']) else k['yer']      # yer: alt orta nokta
        if k.get('yat'): r=math.radians(k.get('don',0)); U=np.array([math.cos(r),math.sin(r),0])*e; V_=np.array([math.sin(r),-math.cos(r),0])*by; O=np.array([x,y,z],float)-U/2-V_/2
        else:
            r=math.radians(k.get('don',0)) if 'don' in k else math.atan2(L[0]-x,-(L[1]-y))*k.get('bak',.8); U=np.array([math.cos(r),math.sin(r),0])*e; yt=math.radians(k.get('egik',0)); V_=np.array([math.sin(yt)*math.sin(r)*0,-math.sin(yt),-math.cos(yt)])*by; O=np.array([x,y,z],float)-U/2-V_
        KL_.append((k,)+yerlestir(g,a,O,U,V_,L,R,F,W,H))
    A3=A[...,None]; pk=(1-np.exp(-np.maximum(Zp-fg[1],0)*fg[0]))[...,None]*A3; T=C*(1-pk)+PR*pk
    def bindir(b,k,q,m,Zk,on):
        so=k.get('yumz',1.5); f=(1-np.exp(-np.maximum(np.minimum(Zk,500)-fg[1],0)*fg[0]*k.get('sisk',1.)))[...,None]; q=q*(1-f)+PR*f
        if on: m=m*(1-A*(1-ss(Z-Zk,-so*.2,so)))
        m=m[...,None]; return b*(1-m)+q*m
    KL_.sort(key=lambda x:-x[0].get('sira',np.median(x[3][::40,::40]) if not x[0].get('yat') else 1e6))
    ark=[x for x in KL_ if x[0].get('arka')]; onn=[x for x in KL_ if not x[0].get('arka')]
    for x in ark: b=bindir(b,*x,False)
    bw=cv2.GaussianBlur(b,(0,0),W/160.); T=T+bw*A3*(cv2.GaussianBlur(1-A,(0,0),W/220.)[...,None])*S.get('sar',.45)       # isik sarmasi: parlak kopuk kule kenarina tasar
    b=b*(1-A3)+T
    for x in onn: b=bindir(b,*x,True)
    if not son: return b
    return bitis(b,t,S)
def bitis(b,t,S):
    H,W=b.shape[:2]; r=np.random.default_rng(int(t*24)+7); y=(b@np.array([.11,.59,.30],f32))[...,None]; b=y+(b-y)*S.get('doy',.92); b=b+cv2.GaussianBlur(np.maximum(b-.72,0),(0,0),W/90.)*.35
    X=np.linspace(-1,1,W,dtype=f32)[None]; Y=np.linspace(-1,1,H,dtype=f32)[:,None]; b=b*(1-.22*np.clip((X*X+Y*Y)/2,0,1)**1.3)[...,None]; g=cv2.resize(r.normal(0,1,(H//2,W//2)).astype(f32),(W,H),interpolation=1)[...,None]*.012; return np.clip(b+g*(.4+np.sqrt(np.clip(b,0,1))*.6),0,1)*255
class Kam24:
    def __init__(s,f): d=json.load(open(f)); s.y=np.array(d['y24']); s.b=np.array(d['b24']); s.mm=np.array(d['mm']); s.rf=d['rf']
    def al(s,t): p=min(max(t*24,0),len(s.y)-1.001); i=int(p); u=p-i; R=s.b[i]*(1-u)+s.b[i+1]*u; U,_,V=np.linalg.svd(R); return s.y[i]*(1-u)+s.y[i+1]*u,U@V,float(np.interp(t*s.rf,range(len(s.mm)),s.mm))
if __name__=='__main__':
    import OpenEXR,kartlar; ad=sys.argv[1]; D=f'/dev/shm/door/{"pd" if os.environ.get("DIK") else "p"}/{ad}'; k=Kam24(D+'/kam.json'); B=float(os.environ.get('B','1'))
    for f in map(int,sys.argv[2].split(',')):
        a=cv2.imread(f'{D}/{f:04d}.png',-1).astype(f32); A=a[...,3]/255; C=a[...,:3]*A[...,None]
        for p in OpenEXR.File(f'{D}/{f:04d}.exr').parts:
            for q,v in p.channels.items():
                if q.endswith('Depth.Z'): Z=np.minimum(v.pixels.astype(f32),1e6)
        if B!=1: C=cv2.resize(C,None,fx=B,fy=B,interpolation=2); A=np.clip(cv2.resize(A,None,fx=B,fy=B,interpolation=2),0,1); Z=cv2.resize(Z,None,fx=B,fy=B,interpolation=0)
        t=f/k.rf; L,R,mm=k.al(t); H,W=A.shape; o=ciz(C,A,Z,L,R,mm/36*max(W,H),t,kartlar.S[ad]); cv2.imwrite(f'/dev/shm/k/g_{ad}_{f}.jpg',o,[1,92]); print(ad,f,round(t,2),o.shape)
