# civa.py : e3/e3c icin tasan civa damlalari. Blender karelerinde DEGIL (ara kare tahmini hizli kucuk damlayi cizgiye ceviriyor); 24 fps gercek yol + gercek oda yansimali kure resmi (civa_kure.png), derinlik sinamasi, yer golgesi, hareket bulanikligi
import numpy as np,cv2,os
ZEM=-.99; KURE='/dev/shm/door/civa_kure.png'
class Damla:
    def __init__(s,n,bas,son,aci=(-2.75,-.35),tohum=6,guc=1.):
        R=np.random.default_rng(tohum); vur=np.arange(bas,son,.40); b=R.integers(0,len(vur),n); ba=R.uniform(aci[0],aci[1],len(vur))      # her calkalanmada bir yerden demet demet tasar
        s.a=ba[b]+R.normal(0,.20,n); s.t0=vur[b]+np.abs(R.normal(0,.09,n)); s.r=np.where(R.random(n)<.10,R.uniform(.026,.040,n),R.uniform(.004,.022,n)); s.vo=R.uniform(.30,1.05,n)*guc; s.vz=R.uniform(.35,1.45,n)*guc; s.vt=R.normal(0,.28,n); s.z0=-.165+s.r
        h=s.z0-(ZEM+s.r); s.t1=(s.vz+np.sqrt(s.vz**2+2*9.81*h))/9.81; vi=np.sqrt(s.vz**2+2*9.81*h); s.v2=vi*R.uniform(.12,.24,n); s.t2=2*s.v2/9.81
    def yer(s,t):
        q=t-s.t0; u=np.minimum(q,s.t1); w=np.clip(q-s.t1,0,None); w1=np.minimum(w,s.t2); z=np.where(q<s.t1,s.z0+s.vz*q-4.905*q*q,ZEM+s.r+np.maximum(s.v2*w1-4.905*w1*w1,0)); yol=u+.75*(1-np.exp(-1.5*w))/1.5
        ro=1.075+s.vo*yol; te=s.a+s.vt*yol/1.3; return np.stack([ro*np.cos(te),ro*np.sin(te),z],1),q>0
P_=None
def piramit():
    global P_
    if P_ is None:
        k=cv2.imread(KURE).astype(np.float32); g=k.mean(2,keepdims=True); k=g+(k-g)*.32; k=k/255; k=np.clip(1.28*(k-.42)+.56,0.03,1.1)*np.float32([1.02,1.,.97]); k=np.clip(k*255,0,255).astype(np.float32); n=k.shape[0]; y,x=np.mgrid[:n,:n]; r=np.hypot(x-n/2+.5,y-n/2+.5)/(n/2); a=np.clip((.955-r)/.03,0,1)[...,None].astype(np.float32); m=np.dstack([k*a,a]).astype(np.float32); P_=[m]
        while P_[-1].shape[0]>8: q=P_[-1]; P_.append(cv2.resize(q,(q.shape[1]//2,)*2,interpolation=cv2.INTER_AREA))
    return P_
def bas_(H,W,x,y,R,ry=None):
    """kure resmini (x,y) merkezli R yaricapla yamaya basar -> (x0,y0,yama[4])"""
    ry=ry or R; p=piramit(); m=min(p,key=lambda q:abs(np.log2(q.shape[0]/max(2*R*1.3,8)))); n=m.shape[0]; hx=int(R+3); hy=int(ry+3); x0=int(np.floor(x))-hx; y0=int(np.floor(y))-hy; w,h=2*hx+2,2*hy+2
    sx,sy=n*.955/(2*R),n*.955/(2*ry); M=np.float32([[sx,0,n/2-.5-sx*(x-x0-.5)],[0,sy,n/2-.5-sy*(y-y0-.5)]]); return x0,y0,cv2.warpAffine(m,M,(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_CONSTANT)
def ciz(kare,Z,kam,t,D,K=3,ort=1/170):
    kare=np.array(kare,np.float32,order='C'); H,W=kare.shape[:2]; L,R,mm,od=kam.al(t); F=mm/36*max(W,H)
    def iz(P): c=(P-L)@R; d=-c[:,2]; m=np.maximum(d,.05); return W/2+F*c[:,0]/m,H/2-F*c[:,1]/m,d
    Q=[D.yer(t+(j/(K-1)-.5)*ort) for j in range(K)]; ok=Q[0][1]&Q[-1][1]; E=[iz(q[0]) for q in Q]; x,y,d=E[K//2]; pr=F*D.r/np.maximum(d,.05); ok&=(d>.35)&(x>-80)&(x<W+80)&(y>-80)&(y<H+80)&(pr>.8)
    PO=Q[K//2][0]; yer=PO.copy(); yer[:,2]=ZEM; gx,gy,gd=iz(yer); eg=np.abs(L[2]-ZEM)/np.maximum(np.linalg.norm(L-yer,axis=1),.1)
    for i in np.nonzero(ok)[0]:                                    # yer golgesi
        h=PO[i,2]-ZEM-D.r[i]; k=.62*np.exp(-h*7.)
        if k<.04: continue
        ra=pr[i]*(1.25+h*3); X,Y=int(gx[i]),int(gy[i]); w=int(ra*1.6)+2; a0,b0,a1,b1=max(X-w,0),max(Y-w,0),min(X+w,W),min(Y+w,H)
        if a1<=a0 or b1<=b0: continue
        yy,xx=np.mgrid[b0:b1,a0:a1]; g=np.exp(-(((xx-gx[i])/ra)**2+((yy-gy[i])/(ra*max(eg[i],.25)))**2)*1.6)*k*(np.abs(Z[b0:b1,a0:a1]-gd[i])<.30); kare[b0:b1,a0:a1]*=(1-g)[...,None]
    for i in sorted(np.nonzero(ok)[0],key=lambda i:-d[i]):
        xs=[e[0][i] for e in E]; ys=[e[1][i] for e in E]; R_=pr[i]; ez=np.hypot(xs[-1]-xs[0],ys[-1]-ys[0]); n_=1 if ez<1.2 else int(np.clip(ez/1.6,2,24)); uu=np.linspace(0,1,n_) if n_>1 else [.5]; xs=[xs[0]+(xs[-1]-xs[0])*u for u in uu]; ys=[ys[0]+(ys[-1]-ys[0])*u for u in uu]; kk=range(n_)
        a0,b0=int(min(xs)-R_-5),int(min(ys)-R_-5); a1,b1=int(max(xs)+R_+7),int(max(ys)+R_+7); T=np.zeros((b1-b0,a1-a0,4),np.float32)
        for j in kk: X0,Y0,m=bas_(H,W,xs[j],ys[j],R_); T[Y0-b0:Y0-b0+m.shape[0],X0-a0:X0-a0+m.shape[1]]+=m[:T.shape[0]-(Y0-b0),:T.shape[1]-(X0-a0)]/len(kk)
        c0,e0,c1,e1=max(a0,0),max(b0,0),min(a1,W),min(b1,H)
        if c1<=c0 or e1<=e0: continue
        T=T[e0-b0:e1-b0,c0-a0:c1-a0]*(Z[e0:e1,c0:c1]>d[i]-D.r[i]*1.5)[...,None]; q=kare[e0:e1,c0:c1]; q*=1-T[...,3:]; q+=T[...,:3]
    return kare
KUR={'e3':lambda T:Damla(46,T*.80,T+.2,guc=.8),'e3c':lambda T:Damla(520,-.35,T,tohum=11)}
