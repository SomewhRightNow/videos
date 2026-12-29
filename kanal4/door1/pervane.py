# pervane.py : helikopter ana + kuyruk pervanesi; Blender karelerinde DEGIL (yari saydam disk ara kare tahmininde noktalaniyordu). kam.json 'heli' = govde matrisi (RF kare/sn); 24 fps gercek devir + ortucu acik kalma suresi kadar bulanik pala, derinlik sinamasi
import numpy as np,cv2
OM=40.8; OR=95.                                                  # rad/sn: ana ~390 d/dk, kuyruk
DISK=[dict(o=(0,0,1.62),x=(1,0,0),y=(0,1,0),r0=.25,r1=5.35,c=.40,n=3,w=OM,guc=2.1),dict(o=(.15,7.25,1.0),x=(0,1,0),y=(0,0,1),r0=.06,r1=.95,c=.18,n=2,w=OR,guc=1.7)]
def govde(M,t,rf):
    p=min(max(t*rf,0),len(M)-1.001); i=int(p); u=p-i; n=len(M); a,b,c,d=(np.array(M[j]) for j in (max(i-1,0),i,i+1,min(i+2,n-1))); return .5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)
def ciz(kare,Z,kam,t,M,renk=(40,36,32),SS=2,ort=1/40):
    kare=np.ascontiguousarray(kare,np.float32).copy(); H,W=kare.shape[:2]; L,R,mm,od=kam.al(t); F=mm/36*max(W,H); G=govde(M,t,kam.rf); A=G[:3,:3]; ol=np.linalg.norm(A[:,0])
    for D in DISK:
        o=G[:3,3]+A@np.array(D['o'],float); ex=A@np.array(D['x'],float)/ol; ey=A@np.array(D['y'],float)/ol; n=np.cross(ex,ey); r1=D['r1']*ol; q=np.linspace(0,2*np.pi,72); P=o+r1*(np.cos(q)[:,None]*ex+np.sin(q)[:,None]*ey); c=(P-L)@R; d=-c[:,2]
        if (d<.3).any(): continue
        X=W/2+F*c[:,0]/d; Y=H/2-F*c[:,1]/d; x0,x1,y0,y1=max(int(X.min())-3,0),min(int(X.max())+4,W),max(int(Y.min())-3,0),min(int(Y.max())+4,H)
        if x1-x0<2 or y1-y0<2: continue
        sx=1 if (x1-x0)*(y1-y0)>1.2e6 else SS; sy=4 if y1-y0<260 else sx                    # yandan bakista ince: dikeyde sik ornek
        gx=(np.arange((x1-x0)*sx)+.5)/sx+x0; gy=(np.arange((y1-y0)*sy)+.5)/sy+y0; gx,gy=np.meshgrid((gx-W/2)/F,-(gy-H/2)/F); yon=R@np.stack([gx.ravel(),gy.ravel(),-np.ones(gx.size)]); pay=yon.T@n; pay=np.where(np.abs(pay)<1e-6,1e-6,pay); s=((o-L)@n)/pay; h=L+s[:,None]*yon.T-o; u,v=h@ex/ol,h@ey/ol; r=np.hypot(u,v)
        th=np.arctan2(v,u); sw=D['w']*ort; ca=D['c']/np.maximum(r,.12); adim=2*np.pi/D['n']; de=(th-D['w']*t+adim/2)%adim-adim/2; ov=np.minimum(np.clip((sw+ca)/2-np.abs(de),0,None)+np.clip((sw+ca)/2-(adim-np.abs(de)),0,None),np.minimum(ca,sw)*1.6)/sw
        al=1-(1-np.clip(ov,0,.96))**D['guc']; al*=np.clip((D['r1']-r)/.05,0,1)*np.clip((r-D['r0'])/.05,0,1)*(s>.3); uc=np.clip((r-D['r1']*.93)/.1,0,1)*(D['r1']>2)                   # pala ucu acik renk (guvenlik seridi)
        S=(y1-y0,sy,x1-x0,sx); al=al.reshape(S); dd=s.reshape(S).mean((1,3)); uc=(uc.reshape(S)*al).mean((1,3)); a_=al.mean((1,3)); dd=np.where(a_>0,np.nanmedian(s[(r<D['r1'])&(s>0)]) if ((r<D['r1'])&(s>0)).any() else 1e9,dd) if False else dd
        a_*=(Z[y0:y1,x0:x1]>dd-.05); uc*=(Z[y0:y1,x0:x1]>dd-.05); k=kare[y0:y1,x0:x1]; ren=np.float32(renk)[None,None]+(np.float32((150,160,165))-np.float32(renk))[None,None]*(uc/np.maximum(a_,1e-3)*.55)[...,None]; k+= (ren-k)*a_[...,None].astype(np.float32)
    return kare
