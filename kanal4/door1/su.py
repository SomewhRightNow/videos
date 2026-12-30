# su.py : hareketli su. Parcaciklar analitik (fener.serpinti ile ayni denklem), kamera verisi /dev/shm/door/s/<ad>/kam.json, derinlik ara.py'den. BGR float kare ustune cizer.
import numpy as np,cv2,ctypes,math,json
C=ctypes.CDLL('/dev/shm/door/su2.so'); fp=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float)); ip=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_int)); c_=np.ascontiguousarray
KAL=3.2
_GU=np.random.default_rng(77).random((32,32,32)).astype(np.float32)
def gurultu(P,f=(.42,.95,2.1),g=(.52,.31,.17)):
    """3B deger gurultusu 0..1 (ortalama .5): sis kutlesini parca parca acmak icin"""
    o=np.zeros(len(P),np.float32)
    for q,(fr,ag) in enumerate(zip(f,g)):
        X=P*fr+11.3*q+100; i=np.floor(X).astype(np.int32); u=(X-i).astype(np.float32); u=u*u*(3-2*u); i&=31; j=(i+1)&31; a=_GU[i[:,0],i[:,1],i[:,2]]*(1-u[:,0])+_GU[j[:,0],i[:,1],i[:,2]]*u[:,0]; b=_GU[i[:,0],j[:,1],i[:,2]]*(1-u[:,0])+_GU[j[:,0],j[:,1],i[:,2]]*u[:,0]; c=_GU[i[:,0],i[:,1],j[:,2]]*(1-u[:,0])+_GU[j[:,0],i[:,1],j[:,2]]*u[:,0]; e=_GU[i[:,0],j[:,1],j[:,2]]*(1-u[:,0])+_GU[j[:,0],j[:,1],j[:,2]]*u[:,0]
        o+=ag*((a*(1-u[:,1])+b*u[:,1])*(1-u[:,2])+(c*(1-u[:,1])+e*u[:,1])*u[:,2])
    return o
class Carpma:
    """dalga t=0'da kuleye arkadan (+Y) carpar; yer(t) -> konum, yaricap, gecerli"""
    def __init__(s,n=900000,tohum=5,guc=1.,acik=112,rmin=.004,rmax=.034,on=7.5):
        R=np.random.default_rng(tohum); J=260; ph=R.normal(0,.42,J)*acik/60; ph=np.clip(ph,-math.radians(acik),math.radians(acik)); us=(20+7.5*R.random(J)**.6)*guc*np.clip(np.cos(ph*.62),.15,1)**.75; out=R.uniform(1.0,6.5,J)+3.2*np.abs(np.sin(ph)); wr=on*np.abs(np.sin(ph))**1.3+R.uniform(0,2,J); te0=.10*np.abs(ph)+R.uniform(0,.30,J); sp=R.uniform(.03,.16,J); w=R.random(J)**1.5+.12; w/=w.sum()
        j=R.choice(J,n,p=w); u=R.random(n); s.vz=us[j]*(1-.80*u**1.25)*(1+R.normal(0,.05,n)); p=ph[j]+R.normal(0,1,n)*sp[j]*.55; s.te=te0[j]+R.uniform(0,.22,n); s.k=.38+R.random(n)*.25; r0=5.3+R.random(n)*2.4; dx,dy=np.sin(p),np.cos(p); yay=1+R.normal(0,.35,n)
        s.x0,s.y0=dx*r0,dy*r0; s.vx=dx*out[j]*yay+np.cos(p)*np.sign(p)*wr[j]*.30; s.vy=dy*out[j]*yay*.5-wr[j]; s.gx,s.gy,s.gz=R.normal(0,1,n)*sp[j]*4.2,R.normal(0,1,n)*sp[j]*3.,R.normal(0,1,n)*sp[j]*3.; s.r=rmin+(rmax-rmin)*R.random(n)**7; s.oy=(R.random(J)**2*1.7+.12)[j].astype(np.float32)
    def sis(s,t): a=np.maximum(t-s.te,0); return s.oy*(.10+.90*np.clip(a/.9,0,1)**1.4)      # yeni kopan su sis degil kutle: sis zamanla acilir, demet demet
    def asin(s,t): return np.clip((t-.45)/1.1,0,1)                # 0: dolu kutle, 1: tul tul parcalanmis sis
    def yer(s,t):
        a=np.maximum(t-s.te,0); e=(1-np.exp(-s.k*a))/s.k; x=s.x0+s.vx*e+s.gx*a; y=s.y0+s.vy*e+s.gy*a; z=7.+s.vz*e-9.81*.4*a*a+s.gz*a; return np.stack([x,y,z],1),s.r*(1-.45*np.clip(a,0,1)),(a>0)&(z>2)&~((np.hypot(x,y)<4.75)&(z>9))
class Tepe:
    """dalga dudagindan surekli kopan su; T: dudak noktalari (npy). omur boyunca dogar/olur"""
    sisk=.36                                                    # dudak sisi hafif: dalganin yuzu gorunsun
    def __init__(s,T,n=300000,tohum=2,r=(.004,.030)):
        R=np.random.default_rng(tohum); Q=np.load(T).reshape(-1,3); q=Q[R.integers(0,len(Q),n)]; d=np.abs(R.normal(0,1,(n,3)))**1.6*R.choice([-1,1],(n,3)); s.p=q+d*.8; s.p[:,2]+=np.abs(R.normal(0,1,n))**2*.7; s.v=np.stack([R.normal(0,2.4,n),R.normal(-6,3,n),R.normal(2.2,3,n)],1); s.r=r[0]+(r[1]-r[0])*R.random(n)**4; s.f=R.random(n)
    def yer(s,t):
        a=((s.f+t/1.3)%1)*1.3-.35; p=s.p+s.v*a[:,None]; p[:,2]-=4.*a*a; k=np.clip((a+.35)*8,0,1)*np.clip((.95-a)*4,0,1); return p,s.r*np.sqrt(k),(p[:,2]>1.5)&(k>.05)&~((np.hypot(p[:,0],p[:,1])<4.75)&(p[:,2]>9))
class Fiskiye:
    """kutu icinden (yer +- boy/2) surekli cikan su; hiz vektoru + yayilma; zem: carptigi zemin z (seker). tb: (t0) acilma ani"""
    def __init__(s,yer,hiz,yay=1.,n=120000,omur=1.4,boy=(.2,.2,.2),r=(.004,.02),zem=None,tb=0.,sek=.25,tohum=4,g=9.81,dalga=1.,demet=0.,n_demet=70):
        R=np.random.default_rng(tohum); s.p=np.array(yer)+(R.random((n,3))-.5)*np.array(boy); s.v=np.array(hiz)*(.75+.5*R.random((n,1)))+R.normal(0,1,(n,3))*yay; s.f=R.random(n); s.r=r[0]+(r[1]-r[0])*R.random(n)**5; s.om=omur; s.zem=zem; s.tb=tb; s.sek=sek; s.q=R.random((n,3))-.5; s.g=g
        if demet:                                                # patlama: dalga dalga cikan, parmak parmak ayrilan su demetleri
            kd=R.integers(0,n_demet,n); s.kd=kd; m=R.random((n_demet,3))-.5; o=np.clip(R.gamma(2.,.5,n_demet),.25,2.2); s.f=(1-dalga*(.55*R.random(n)**1.6+.45*R.random(n_demet)[kd]*.6))%1 if dalga<1 else s.f; s.p=np.array(yer)+(m[kd]+.10*R.normal(0,1,(n,3)))*np.array(boy); u=np.array(hiz)*(.55+.75*R.random((n_demet,1)))+R.normal(0,demet,(n_demet,3)); s.v=u[kd]*(.82+.30*R.random((n,1)))+R.normal(0,1,(n,3))*yay; s.dm=o[kd].astype(np.float32); return
        kd=np.floor((s.p[:,0]-s.p[:,0].min())/.9).astype(int)*7+np.floor(s.f*5).astype(int); s.dm=np.clip(R.gamma(1.3,.62,kd.max()+1),.12,2.2)[kd].astype(np.float32)
    def sis(s,t): a=(s.f+t/s.om)%1; return (s.dm*(.05+.80*np.clip(a/.75,0,1)**1.6)).astype(np.float32)      # yeni cikan su damla, yaslanan su sis; demet demet
    def yer(s,t):
        k=np.floor(s.f+t/s.om); a=((s.f+t/s.om)%1)*s.om; p=s.p+s.v*a[:,None]; p[:,2]-=.5*s.g*a*a
        if s.zem is not None:
            d=s.v[:,2]**2+2*s.g*(s.p[:,2]-s.zem); tc=(s.v[:,2]+np.sqrt(np.maximum(d,0)))/s.g; c=a>tc; b=np.where(c,a-tc,0); vz=np.abs(s.v[:,2]-s.g*tc)*s.sek*(.3+np.abs(s.q[:,2])*1.6); p[c]=(s.p+s.v*tc[:,None]+np.stack([s.v[:,0]*.5+s.q[:,0]*4*s.sek*4,s.v[:,1]*.5+s.q[:,1]*4*s.sek*4,vz],1)*b[:,None])[c]; p[c,2]=np.maximum(s.zem+(vz*b-.5*s.g*b*b)[c],s.zem+.01)
        return p,s.r*np.clip((s.om-a)*6,0,1),(t-a>=s.tb)&(p[:,2]>-60)
class Kamera:
    def __init__(s,f): d=json.load(open(f)); s.L=np.array(d['yer']); s.R=np.array(d['bak']); s.mm=np.array(d['mm']); s.rf=d['rf']; s.od=np.array(d['odak'])
    def al(s,t):
        p=min(max(t*s.rf,0),len(s.L)-1.001); i=int(p); u=p-i; n=len(s.L); g=lambda A:(lambda a,b,c,d:.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))(A[max(i-1,0)],A[i],A[i+1],A[min(i+2,n-1)]); R=g(s.R); U,_,Vt=np.linalg.svd(R); return g(s.L),U@Vt,s.mm[i]*(1-u)+s.mm[i+1]*u,s.od[i]*(1-u)+s.od[i+1]*u
def yum(c):
    for ek in range(3): c=np.moveaxis((lambda q:cv2.blur(q.reshape(q.shape[0],-1),(1,5)).reshape(q.shape))(np.ascontiguousarray(np.moveaxis(c,ek,0))),0,ek)
    return c
def golge(P,yon,gz=(1.1,1.1,1.1),kal=1.):
    """bulut icinde isigin ne kadar gectigi: 3B yogunluk izgarasi + isik yonunde birikim"""
    mn=P.min(0)-1; n=np.minimum(((P.max(0)-mn)/np.array(gz)).astype(int)+2,90 if gz[0]>.9 else 150); J=np.random.default_rng(3).random(P.shape)-.5; q=np.clip(((P-mn)/((P.max(0)+1-mn)/n)+J*1.6).astype(int),0,n-1); g=np.bincount(q[:,0]*n[1]*n[2]+q[:,1]*n[2]+q[:,2],minlength=n.prod()).reshape(n).astype(np.float32); o=[]
    for ek,isa in yon: h=np.flip(g,ek) if isa>0 else g; c=np.cumsum(h,ek)-h*.5; c=np.flip(c,ek) if isa>0 else c; c=yum(c); o.append(np.exp(-c[q[:,0],q[:,1],q[:,2]]*KAL*kal/max(1,len(P)/1000)))
    return o
def parlak(o,n):
    """damla basina (ve demet basina) sabit parlaklik: kopuklu suyun benekli, seritli gorunusu"""
    if not hasattr(o,'_pr'): R=np.random.default_rng(991); kd=getattr(o,'kd',None); o._pr=(.30+2.1*R.random(n)**2.6)*(1. if kd is None else (.45+1.1*R.random(int(kd.max())+1))[kd])
    return o._pr
def ciz(kare,Z,kam,t,uret,poz=1.,izsn=1/75,sisg=1.,on=(.40,.52,.62),ust=(.70,.82,.92),arka=(.42,.60,.70),amb=(.29,.40,.47),kapi=None,fdof=0.,K=6,dam=1.,sisr=1.,asi=0.,gf=1.,par=0.,gz=1.1,kal=1.):
    """uret: [(nesne, zaman)]; kare BGR float32 0..255; Z ayni boyda derinlik"""
    H,W=kare.shape[:2]; L,R,mm,od=kam.al(t); F=mm/36*max(W,H); A=[];B=[];r=[];sk=[];er=[];pr=[]
    for o,tt in uret: a,ra,ok=o.yer(tt); b,_,ok2=o.yer(tt+izsn); q=ok&ok2; A.append(a[q]); B.append(b[q]); r.append(ra[q]); pr.append(parlak(o,len(a))[q]); er.append(np.full(int(q.sum()),o.asin(tt) if hasattr(o,'asin') else 0.,np.float32)); sk.append(o.sis(tt)[q].astype(np.float32) if hasattr(o,'sis') else np.full(int(q.sum()),getattr(o,'sisk',1.),np.float32))
    A=np.concatenate(A); B=np.concatenate(B); r=np.concatenate(r); sk=np.concatenate(sk); er=np.concatenate(er)
    if len(A)<50: return np.array(kare,np.float32,order='C')             # henuz su yok
    tr=golge(A,((2,1),(1,-1),(1,1)),(gz,)*3,kal)
    def iz(P): c=(P-L)@R; d=-c[:,2]; m=np.maximum(d,.05); return np.stack([W/2+F*c[:,0]/m,H/2-F*c[:,1]/m],1),d
    a,d=iz(A); b,_=iz(B); I=np.array(amb)[None]+np.array(ust)[None]*tr[0][:,None]+np.array(on)[None]*tr[1][:,None]*.8+np.array(arka)[None]*tr[2][:,None]
    if kapi: g=np.array(kapi[0]); q=((A-g)**2).sum(1); kg=kapi[1]*(np.clip((kapi[3]-t)/(kapi[3]-kapi[2]),0,1) if len(kapi)>2 else 1); I=I+np.array([1.,.55,.22])[None]*(kg/(q+2.)**1.45*(A[:,1]<-4))[:,None]
    if par: I=I*((1-par)+par*np.concatenate(pr))[:,None]
    I=(1-np.exp(-I*poz*1.05))*250; I=I[:,::-1]; ok=(d>.6)&(a[:,0]>-60)&(a[:,0]<W+60)&(a[:,1]>-60)&(a[:,1]<H+60)
    if ok.sum()<50: return np.array(kare,np.float32,order='C')
    # sis (1/8 cozunurluk, derinlik dilimleri)
    if sisg>0:
        s=np.flatnonzero(ok|((d>.6)&(np.abs(a[:,0]-W/2)<W)&(np.abs(a[:,1]-H/2)<H)))[::9]; e=np.quantile(d[s],np.linspace(0,1,K+1)); dl=np.clip(np.searchsorted(e,d[s])-1,0,K-1); s=s[np.argsort(-d[s])]; dl=np.clip(np.searchsorted(e,d[s])-1,0,K-1).astype(np.int32); h,w=H//8,W//8; o=np.zeros((K,h,w,4),np.float32); R_=np.clip(1.25*sisr*F/d[s]/8,1.5,60).astype(np.float32); al=sisg*sk[s]*.045*np.clip(d[s]/9,0,1); es=np.maximum(er[s],asi); gk=1.
        if es.max()>.01: g_=gurultu(A[s]*gf*np.float32([1.,1.,.55])/(.75+.55*es)[:,None]-(np.float32([0,0,-1.6*gf*t]) if asi else 0)); k_=np.clip((g_-(.18+.36*es))/.16,0,1); k_=k_*k_*(3-2*k_); al=al*(1-es*(1-k_)*1.)*(1-.30*es); R_=(R_*(1-.38*es)).astype(np.float32); gk=(1+np.clip(es*3,0,1)*1.9*(g_-.5))[:,None]
        al=np.clip(al,0,1).astype(np.float32)
        C.sis(fp(c_((a[s]/8).astype(np.float32))),fp(R_),fp(al),fp(c_(np.clip(I[s]*.86*gk,0,250).astype(np.float32))),ip(c_(dl)),len(s),fp(o),h,w)
        kare=np.array(kare,np.float32,order='C'); u=c_(np.stack([cv2.resize(o[k],(W//2,H//2),interpolation=cv2.INTER_CUBIC) for k in range(K)])); md=c_(((e[:-1]+e[1:])/2).astype(np.float32)); ge=c_((1/np.maximum(1.2,(e[1:]-e[:-1])*.5)).astype(np.float32)); Zs=c_(cv2.GaussianBlur(cv2.resize(np.minimum(Z[::2,::2],500).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR),(3,3),0)); C.sisbin(fp(u),fp(md),fp(ge),K,H//2,W//2,fp(kare),fp(Zs),H,W)
    kare=c_(kare.astype(np.float32)); i=np.flatnonzero(ok); i=i[np.argsort(-d[i])]; rp=r[i]*F/d[i]*dam; rp=np.where(rp>1.7,1.7+(rp-1.7)*.42,rp); al=(.34+.50*np.clip(rp/2.2,0,1)-.30*np.clip((rp-2.2)/4,0,1)).astype(np.float32)
    if fdof: co=np.abs(1/d[i]-1/od)*fdof*F*.5; al*=(rp**2+.2)/((rp+co)**2+.2); rp=rp+co
    C.cizgi(fp(c_(a[i].astype(np.float32))),fp(c_(b[i].astype(np.float32))),fp(c_(d[i].astype(np.float32))),fp(c_(rp.astype(np.float32))),fp(c_(al.astype(np.float32))),fp(c_(I[i].astype(np.float32))),len(i),fp(kare),fp(c_(Z.astype(np.float32))),H,W); return kare
