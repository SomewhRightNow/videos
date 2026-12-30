# gercek_su.py : GERCEK deniz goruntusunu 3D kuleye bindirir (30.12, kullanici: 'sular ekran karti gibi olmamis').
# Kule plakasi (SUSUZ=1: alfa + derinlik) + gercek ufuk/gok (sonsuzda) + 3B uzayda duran gercek dalga/kopuk kartlari (derinlik sinamasi, kirmizi kanal anahtari) + ortak renk.
# Deneme: python3 gercek_su.py <ad> <kare,kare..>  -> /dev/shm/k/g_<ad>_<kare>.jpg
import numpy as np,cv2,json,sys,os,math
KL=os.environ.get('SUHD','/dev/shm/su_hd'); f32=np.float32
def ss(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
class Klip:
    """sirali okur; hiz<1 ise iki kare arasi optik akisla"""
    H={}
    def __init__(s,k): s.v=cv2.VideoCapture(f'{KL}/{k}.mp4',cv2.CAP_FFMPEG,[cv2.CAP_PROP_N_THREADS,1]); assert s.v.isOpened(),k; s.f=s.v.get(5); s.n=int(s.v.get(7)); s.i=-1; s.o={}; s.d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); s.a={}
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
def klip(k,kat=0):                                               # kat: ayni klibi kullanan her katman kendi okuyucusuyla SIRALI okur (geri sarma yok)
    if (k,kat) not in Klip.H: Klip.H[k,kat]=Klip(k)
    return Klip.H[k,kat]
_TM={}
def temiz(k,t):
    if (k,t) not in _TM: q=Klip(k); _TM[k,t]=q.kare(int(t*q.f)).copy(); q.v.release()
    return _TM[k,t]
import ctypes as _c
if not os.path.exists('/dev/shm/door/hizli2.so'): os.system('cd /home/user/Filmler/kanal4/door1 && gcc -Ofast -march=native -fopenmp -shared -fPIC -o /dev/shm/door/hizli2.so hizli.c -lm')
_Z=_c.CDLL('/dev/shm/door/hizli2.so'); _f=_c.c_float; _p=lambda a:a.ctypes.data_as(_c.c_void_p); _d=lambda a:np.ascontiguousarray(a,f32)
def renk(f,ex=1.,sat=.35,gam=1.,ton=(.97,1.,1.02),tav=.86):
    f=_d(f); o=np.empty_like(f); _Z.renk(_p(f),_p(o),_c.c_long(f.size//3),_f(ex),_f(sat),_f(gam),_f(ton[2]),_f(ton[1]),_f(ton[0]),_f(tav)); return o
def renk_eski(f,ex=1.,sat=.35,gam=1.,ton=(.97,1.,1.02),tav=.86):
    """gunesli deniz -> firtina: soluk, koyu, soguk; kopuk tavani tav. f 0..1 BGR"""
    y=f@np.array([.11,.59,.30],f32); y=y[...,None]; f=(y+(f-y)*sat)*np.array(ton[::-1],f32); f=np.clip(f*ex,0,4)**gam; return tav*(1-np.exp(-f/tav*1.15))
def kaynak(d,t):
    """kart -> BGR float 0..1 + alfa"""
    g=klip(d['k'],id(d)).al(d.get('t0',0)+t*d.get('hiz',1.)); h,w=g.shape[:2]; x0,y0,x1,y1=d.get('kes',(0,0,1,1)); g=g[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
    if d.get('ters'): g=g[:,::-1]
    if d.get('br',0)>0: g=cv2.GaussianBlur(g,(0,0),d['br'])
    g=g.astype(f32)/255; h,w=g.shape[:2]; a=np.ones((h,w),f32)
    if d.get('an'):                                              # anahtar: kopuk/sprey yuksek kirmizi, su dusuk
        lo,hi=d['an']; q=g[...,2]; mn=g.min(-1); q=q*.55+mn*.45; a=ss(q,lo,hi)
    if 'temiz' in d:                                             # sabit kamera: temiz kareyle fark = yalniz patlayan su
        c=temiz(d['k'],d['temiz']); c=c[int(y0*c.shape[0]):int(y1*c.shape[0]),int(x0*c.shape[1]):int(x1*c.shape[1])]; c=(c[:,::-1] if d.get('ters') else c).astype(f32)/255; q=cv2.GaussianBlur(np.maximum(g-c,0).max(-1)+np.maximum(c-g,0).max(-1)*d.get('eksi',.5),(0,0),1.2); a=a*ss(q,*d['fark'])
    if d.get('net'): g=np.clip(cv2.addWeighted(g,1+d['net'],cv2.GaussianBlur(g,(0,0),6),-d['net'],0),0,1)
    X=np.linspace(0,1,w,dtype=f32)[None]; Y=np.linspace(0,1,h,dtype=f32)[:,None]; s,u,al=d.get('yum',(.12,.12,.08))
    n=_gur(h,w,int(d['k'])%97)*d.get('dal',.10)                                         # kenar solmasi dalgali: duz cizgi gorunmesin
    if s: a=a*ss(X+n,0,s)*ss(1-X+n,0,s)*ss(X,0,s*.8)*ss(1-X,0,s*.8)      # sinirda kesin sifir
    if u: a=a*ss(Y+n,0,u)*ss(Y,0,u*.8)
    if al: a=a*ss(1-Y+n,0,al)*ss(1-Y,0,al*.6)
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
def serit(k,t,L,R,F,W,H,Zl,g,a):
    """serit: gercek selale goruntusu 3B akis yolu boyunca bukulur (pencereden/kapidan dolan su). yol(s)->merkez (n,3), yan: yan vektor(s), en: genislik(s). Nokta nokta serpilir, derinlik sinanir. Donus: BGR(on-carpimli), alfa, Z"""
    h,w=g.shape[:2]; M,N=k.get('or',(1100,520)); S_=np.linspace(0,1,M,dtype=f32); W_=np.linspace(-.5,.5,N,dtype=f32); P=np.asarray(k['yol'](S_,t),f32); Y=np.asarray(k['yan'](S_) if callable(k['yan']) else np.broadcast_to(k['yan'],(M,3)),f32); en=np.asarray(k['en'](S_) if callable(k['en']) else np.full(M,k['en']),f32)
    bk=k.get('boyk',1.); bk=bk(t) if callable(bk) else bk; nz=_gur(M,N,k.get('th',3))*min(1.,bk*1.1)**1.5; nd=np.cross(np.gradient(P,axis=0),Y); nd/=np.linalg.norm(nd,axis=1,keepdims=True)+1e-9; bm=k.get('kub',.18)*en; Q=P[:,None]+Y[:,None]*(W_[None,:,None]*en[:,None,None])+nd[:,None]*((np.sqrt(np.maximum(.25-W_**2,0))[None]*2*bm[:,None]+nz*k.get('por',.10)*en[:,None])[...,None])
    ak=k.get('ak',0.); vv=(S_*bk+ak*t)%2; vv=1-np.abs(1-vv); im=cv2.remap(g,np.broadcast_to((W_+.5)*(w-1),(M,N)).astype(f32),np.broadcast_to((vv*(h-1))[:,None],(M,N)).astype(f32),1); al=cv2.remap(a,np.broadcast_to((W_+.5)*(w-1),(M,N)).astype(f32),np.broadcast_to((vv*(h-1))[:,None],(M,N)).astype(f32),1)
    ke=k.get('kenar',.22); al=al*ss(.5-np.abs(W_)[None]+nz*k.get('kdal',.22),0,ke)*ss(S_,0,k.get('bas0',.04))[:,None]*ss(1-S_[:,None]+nz*.25,0,k.get('son0',.12)/max(bk,.4)); y=im.mean(-1); al=al*ss(y,*k.get('kes_',(.10,.42))) if k.get('kes_',1) else al
    C=(Q-L.astype(f32))@R.astype(f32); z=-C[...,2]; ok=z>.05; x=C[...,0]/np.where(ok,z,1)*F+W/2; yy=-C[...,1]/np.where(ok,z,1)*F+H/2; xi=np.floor(x-.5).astype(np.int32); yi=np.floor(yy-.5).astype(np.int32); fx=x-.5-xi; fy=yy-.5-yi; ok&=(xi>=0)&(xi<W-1)&(yi>=0)&(yi<H-1); xi,yi,fx,fy,z,al=[q[ok] for q in (xi,yi,fx,fy,z,al)]; im=im[ok]; vis=ss(Zl[yi,xi]-z,-.12,.10); al=al*vis
    B=np.zeros((H*W,5),f32); w_=np.zeros(H*W,f32)
    for dx,dy in ((0,0),(1,0),(0,1),(1,1)):
        ww=(fx if dx else 1-fx)*(fy if dy else 1-fy); j=(yi+dy)*W+xi+dx; w_+=np.bincount(j,ww,H*W).astype(f32)
        for c in range(3): B[:,c]+=np.bincount(j,ww*al*im[:,c],H*W).astype(f32)
        B[:,3]+=np.bincount(j,ww*al,H*W).astype(f32); B[:,4]+=np.bincount(j,ww*z,H*W).astype(f32)
    B=B.reshape(H,W,5); w_=w_.reshape(H,W); bl=lambda q:cv2.GaussianBlur(q,(0,0),1.1); n=np.maximum(bl(w_),.025)[...,None]; B=bl(B)/n; return B[...,:3],np.clip(B[...,3],0,1),np.where(w_>.05,B[...,4],1e6)
def sar_az(a): return (a+math.pi)%(2*math.pi)-math.pi
def gok_hdr():
    if 'gok' not in _G:
        h=cv2.imread('/dev/shm/door/ph/approaching_storm.hdr',-1); _G['gok']=np.clip(h/(h+np.median(h)*1.3),0,1).astype(f32)
    return _G['gok']
def kesit_temizle(C,A,Z,L,R,F,W,H,su):
    """kaya kesiti plakasi: kesit duzleminin arkasinda kalan suyun altindaki kaya ustu silinir (yerine gercek deniz gorunur), kesitteki su kutlesi derinlikle koyulasir"""
    x,y=ray(W,H,F); z=np.minimum(Z,900); wy=(x*R[1,0]+y*R[1,1]-R[1,2])*z+L[1]; wz=(x*R[2,0]+y*R[2,1]-R[2,2])*z+L[2]; wx=(x*R[0,0]+y*R[0,1]-R[0,2])*z+L[0]
    m=((wy>.25)&(wz<su+.35)&(np.abs(wx)>7.5)&(A>0)).astype(f32); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),1.)[...,None]
    b,r=C[...,0],C[...,2]; c=((b-r*1.18>10)&(b>18)&(wy<.25)&(wz<su+.6)&(np.abs(wx)>7.5)).astype(f32); q_=max(5,W//230)|1; c=cv2.dilate(cv2.erode(c,np.ones((q_,q_),np.uint8)),np.ones((q_+2,q_+2),np.uint8))*(b-r*1.1>0); c=cv2.GaussianBlur(c.astype(f32),(0,0),1.2); kat=np.clip(.50+(wz-su)*.045,.10,.50); g=C.mean(-1); D=np.stack([g*.98,g*.92,g*.62],-1); c=c[...,None]; C=C*(1-c)+D*kat[...,None]*c
    return _d(C*(1-m)),_d(A*(1-m[...,0]))
def ciz(C,A,Z,L,R,F,t,S,son=True):
    """C: kule plakasi, on-carpimli BGR 0..255 ; A alfa 0..1 ; Z derinlik ; S: sahne sozlugu (kartlar.py). Deniz/gok/kart yarim boyda (kaynak zaten 720p), kule ve bitis tam boyda."""
    HH,WW=C.shape[:2]; yr=2 if WW*HH>2.5e6 else 1; H,W=HH//yr,WW//yr; Rf=_d(R); C,A,Z=_d(C),_d(A),_d(Z)
    if S.get('suz') is not None: C=C.copy(); A=A.copy(); _Z.suz(WW,HH,_f(F),_p(Rf),_p(_d(L)),_f(S['suz']),_f(t),_p(Z),_p(C),_p(A))     # su kesimi: kaidenin deniz altinda kalan kismi gorunmez, kenar calkantili
    if S.get('kesit'): C,A=kesit_temizle(C,A,Z,L,R,F,WW,HH,S['kesit'])
    F=F/yr; Al=cv2.resize(A,(W,H),interpolation=3) if yr>1 else A; Zl=Z[::yr,::yr]; el,az,td_=[np.empty((H,W),f32) for _ in range(3)]; _Z.goz(W,H,_f(F),_p(Rf),_p(el),_p(az),_p(td_))   # +Y'ye bakinca az=0
    G=S.get('gok',{}); k=G.get('klip')
    if not k: h=gok_hdr(); hh,hw=h.shape[:2]; mx=((az+math.radians(G.get('az',0)))/(2*math.pi)+.5)%1*(hw-1); my=(.5-np.arcsin(np.clip(np.maximum(el,-.02)*G.get('sik',1.)+G.get('kay',.24),-1,1))/math.pi)*(hh-1); b=cv2.remap(h,mx.astype(f32),my.astype(f32),1,borderMode=1); b=renk(b,G.get('ex',.8),G.get('sat',.35),G.get('gam',1.25),G.get('ton',(.95,1.,1.05)),.9)
    # gercek firtina bulutu klibi (hareketli gok): alt satir = ufuk, aynali doseme
    if k:
        g,_=kaynak(k,t); h_,w_=g.shape[:2]; aci=math.radians(k.get('aci',75)); u0=sar_az(az-math.radians(k.get('az',AZ[0]+k.get('kaz',0))))/aci+.5; u0=np.abs((u0+1)%2-1)*(w_-1); e_=np.maximum(np.arcsin(np.clip(el,-1,1)),0)*(w_/aci)*k.get('dik',1.); v0=(h_-1)-np.abs((e_/(h_-1)+1)%2-1)*(h_-1); b=cv2.remap(g,u0.astype(f32),v0.astype(f32),1,borderMode=2)
    PR=np.array(S.get('pus',(.50,.56,.60))[::-1],f32)
    for k in S['ufuk'] if isinstance(S.get('ufuk'),list) else [S['ufuk']] if S.get('ufuk') else []:       # sonsuzdaki deniz: klibin ufuk satiri kameranin ufkuna oturur
        g,a=kaynak(k,t); h_,w_=g.shape[:2]; aci=math.radians(k.get('aci',70)); u0=sar_az(az-math.radians(k.get('az',AZ[0]+k.get('kaz',0))))/aci+.5+k.get('sag',0.)*t; u0=np.abs((u0+1)%2-1)*(w_-1); td=td_+k.get('alcal',0.); kd=(w_/aci)*k.get('dik',1.)      # silindir: aynali doseme -> kenar yok; td=tan(yukseklik)
        v0=k.get('ufuk',.3)*h_-np.where(td<0,td*kd/(1-td*k.get('bas_',1.1)),td*kd); m=cv2.remap(a,u0.astype(f32),np.clip(v0,-1,h_-1).astype(f32),1,borderMode=cv2.BORDER_CONSTANT); m=np.where(v0<0,0,m)*ss(-td,-.010,.004); m=m[...,None]; q=cv2.remap(g,u0.astype(f32),np.clip(v0,0,h_-1.01).astype(f32),1,borderMode=2); b=b*(1-m)+q*m
    pu=S.get('ufukpus',(.35,.10))                                # ufuk cizgisinde pus: gok ile deniz birbirine karisir
    if pu: q=(np.exp(-(el/pu[1])**2)*pu[0])[...,None]; b=b*(1-q)+PR*q
    fg=S.get('sis',(.004,18.)); KL_=[]
    for k in S.get('kart',[]):
        if not (k.get('bas',-9)<=t<=k.get('son',99)): continue
        g,a=kaynak(k,t); h_,w_=g.shape[:2]
        for u_,v_ in (('bas',1),('son',-1)):                      # yumusak giris/cikis
            if u_ in k and 'gec' in k: a=a*float(np.clip((t-k[u_])*v_/k['gec'],0,1))
        if 'yol' in k: q,m,Zk=serit(k,t,L,R,F,W,H,Zl,g*np.array(k.get('isik',(1,1,1))[::-1],f32),a); KL_.append((k,q/np.maximum(m,1e-3)[...,None],m*k.get('ops',1.),Zk)); continue
        e=k['en']; by=k.get('boy') or e*h_/w_; by=by(t) if callable(by) else by; x,y,z=k['yer'](t) if callable(k['yer']) else k['yer']      # yer: alt orta nokta
        if k.get('yat'): r=math.radians(k.get('don',0)); U=np.array([math.cos(r),math.sin(r),0])*e; V_=np.array([math.sin(r),-math.cos(r),0])*by; O=np.array([x,y,z],float)-U/2-V_/2
        else:
            r=math.radians(k.get('don',0)) if 'don' in k else math.atan2(L[0]-x,-(L[1]-y))*k.get('bak',.8); U=np.array([math.cos(r),math.sin(r),0])*e; yt=math.radians(k.get('egik',0)); V_=np.array([0.,-math.sin(yt),-math.cos(yt)])*by; O=np.array([x,y,z],float)-U/2-V_
        KL_.append((k,)+yerlestir(g,a,O,U,V_,L,R,F,W,H))
    def sis_(k,q,Zk): f=(1-np.exp(-np.maximum(np.minimum(Zk,500)-fg[1],0)*fg[0]*k.get('sisk',1.)))[...,None]; return q*(1-f)+PR*f
    KL_.sort(key=lambda x:-x[0].get('sira',float(np.median(x[3][::40,::40])) if not x[0].get('yat') else 1e6))
    Fq=np.zeros_like(b); Ft=np.ones((H,W,1),f32)
    for k,q,m,Zk in KL_:
        q=sis_(k,q,Zk)
        if k.get('arka'): m=m[...,None]; b=b*(1-m)+q*m
        else: so=k.get('yumz',1.5); m=(m if 'yol' in k else m*(1-Al*(1-ss(Zl-Zk,-so*.2,so))))[...,None]; Fq=Fq*(1-m)+q*m; Ft=Ft*(1-m)
    bu=lambda x,q=1:_d(x) if yr==1 else cv2.resize(_d(x),(WW,HH),interpolation=q)
    sar=cv2.GaussianBlur(b,(0,0),W/160.)*(cv2.GaussianBlur(1-Al,(0,0),W/220.)[...,None])*S.get('sar',.45)       # isik sarmasi: parlak kopuk kule kenarina tasar
    o=np.empty((HH,WW,3),f32); B_=bu(b,2); S_=bu(sar); Q_=bu(Fq); T_=bu(Ft[...,0]); _Z.bindir(_c.c_long(HH*WW),_p(B_),_p(S_),_p(Q_),_p(T_),_p(C),_p(A),_p(Z),_p(_d(PR)),_f(fg[0]),_f(fg[1]),_f(S.get('kex',1.)),_f(S.get('doy',.95)),_f(S.get('poz',1.22)),_p(o)); return bitis(o,t,S)
_TA=[cv2.randn(np.empty((800,1400),f32),0,1) for _ in range(6)] if cv2.setRNGSeed(7) is None else 0
def bitis(b,t,S):
    """parlama + kose karartma + film tanesi -> uint8"""
    H,W=b.shape[:2]; r=np.random.default_rng(int(t*24)+7); k=cv2.resize(b,(W//4,H//4),interpolation=3); bl=_d(cv2.resize(cv2.GaussianBlur(np.maximum(k-.72,0),(0,0),W/360.),(W,H),interpolation=1)); h,w=H//2,W//2; n=_TA[int(r.integers(6))]; n=n if h<=800 else np.tile(n.T,(1,2))[:1400,:1600]; y,x=int(r.integers(n.shape[0]-h+1)),int(r.integers(n.shape[1]-w+1)); g=_d(cv2.resize(n[y:y+h,x:x+w][::int(r.integers(2))*2-1],(W,H),interpolation=1)); o=np.empty((H,W,3),np.uint8); _Z.son(W,H,_p(_d(b)),_p(bl),_p(g),_p(o)); return o
def huzme(yol,A):
    """isik huzmesi gibi saydam-yayan yuzeyler PNG'de (alfa 0) kaybolur: EXR'deki dogrusal isigi geri verir. BGR 0..255 toplanacak katman ya da None"""
    import OpenEXR
    c=[v.pixels for p in OpenEXR.File(yol).parts for q,v in p.channels.items() if q.endswith('Combined')]
    if not c: return None
    L=c[0][...,:3].astype(f32)[...,::-1]; w=cv2.dilate(A.astype(f32),np.ones((3,3),np.uint8))<.02
    if ((L.max(-1)>.02)&w).mean()<.0008: return None
    return cv2.GaussianBlur(255*(1-np.exp(-np.clip(L,0,8)*1.1)),(0,0),1.)*cv2.GaussianBlur(w.astype(f32),(0,0),1.)[...,None]
AZ=[0.]
class Kam24:
    def __init__(s,f):
        d=json.load(open(f)); s.y=np.array(d['y24']); s.b=np.array(d['b24']); s.mm=np.array(d['mm']); s.rf=d['rf']; f=-s.b[len(s.b)//2][:,2]; AZ[0]=math.degrees(math.atan2(f[0],f[1])) if abs(f[2])<.93 else 0.      # cekimin ortasindaki bakis yonu: ufuk/bulut doseme dikisi kadraj disinda kalsin
    def al(s,t): p=min(max(t*24,0),len(s.y)-1.001); i=int(p); u=p-i; R=s.b[i]*(1-u)+s.b[i+1]*u; U,_,V=np.linalg.svd(R); return s.y[i]*(1-u)+s.y[i+1]*u,U@V,float(np.interp(t*s.rf,range(len(s.mm)),s.mm))
if __name__=='__main__':
    import OpenEXR,kartlar; ad=sys.argv[1]; D=f'/dev/shm/door/{"pd" if os.environ.get("DIK") else "p"}/{ad}'; k=Kam24(D+'/kam.json'); B=float(os.environ.get('B','1'))
    for f in map(int,sys.argv[2].split(',')):
        a=cv2.imread(f'{D}/{f:04d}.png',-1).astype(f32); A=a[...,3]/255; C=a[...,:3]*A[...,None]; hz=huzme(f'{D}/{f:04d}.exr',A); C=C if hz is None else C+hz
        for p in OpenEXR.File(f'{D}/{f:04d}.exr').parts:
            for q,v in p.channels.items():
                if q.endswith('Depth.Z'): Z=np.minimum(v.pixels.astype(f32),1e6)
        if B!=1: C=cv2.resize(C,None,fx=B,fy=B,interpolation=2); A=np.clip(cv2.resize(A,None,fx=B,fy=B,interpolation=2),0,1); Z=cv2.resize(Z,None,fx=B,fy=B,interpolation=0)
        t=f/k.rf; L,R,mm=k.al(t); H,W=A.shape; o=ciz(C,A,Z,L,R,mm/36*max(W,H),t,kartlar.S[ad]); cv2.imwrite(f'/dev/shm/k/g_{ad}_{f}.jpg',o,[1,92]); print(ad,f,round(t,2),o.shape)
