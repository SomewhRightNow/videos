# katman.py : cizimin ustune 2B katmanlar (film.py + kisa.py ortak). pervane(kare,ad,k): gercek hizda donen bulanik pervane; konum /dev/shm/taiga/<ad>_rotor.json (sahne7.rotoryaz, ROTOR=1 ile cikar)
import os,json,math,numpy as np,cv2
_p={}
def pervane(kare,ad,k,guc=.42,R=5.3,F=24,kat=1.45):             # 3 kanat, ~6.4 dev/sn, 1/48 sn pozlama; ince kanat + cok hafif disk (01.01: eskisi kalin/koyuydu)
    if ad not in _p: f=f'/dev/shm/taiga/{ad}_rotor.json'; f=f if os.path.exists(f) else f'/home/user/taiga_tmp/ek/{ad}_rotor.json'; _p[ad]=json.load(open(f))
    h,w=kare.shape[:2]; P=np.float32(_p[ad][min(max(k,0),len(_p[ad])-1)])*[w,h]; M=cv2.getPerspectiveTransform(np.float32([(R,0),(0,R),(-R,0),(0,-R)]),np.float32(P[:4])); D=cv2.perspectiveTransform(np.float32([[(1.02*R*math.cos(i*.262),1.02*R*math.sin(i*.262)) for i in range(24)]]),M)[0]; x0,y0=np.maximum(D.min(0)-12,0).astype(int); x1,y1=np.minimum(D.max(0)+12,(w,h)).astype(int)
    if x1-x0<4 or y1-y0<4: return kare
    m=np.zeros((y1-y0,x1-x0),np.float32); n=40; bul=2.2*min(1.,(x1-x0)/1400+.35)
    for b in range(3):
        for j in range(n):
            a=2*math.pi*(6.4*k/F+b/3+(j/(n-1)-.5)*.115); g=np.array([(r*math.cos(a)-y*math.sin(a),r*math.sin(a)+y*math.cos(a)) for r,y in ((.35,-.13),(R,-.15),(R,.15),(.35,.13))],np.float32); q=cv2.perspectiveTransform(g[None],M)[0]-[x0,y0]; t=np.zeros(m.shape,np.uint8); cv2.fillConvexPoly(t,np.round(q*16).astype(np.int32),255,cv2.LINE_AA,4); m+=t/255*(.55+.45*math.cos((j/(n-1)-.5)*2.6))
    a=np.clip(cv2.GaussianBlur(m,(0,0),bul)/n*3.1*kat/1.45,0,guc); ds=np.zeros(m.shape,np.uint8); cv2.fillConvexPoly(ds,cv2.convexHull(np.int32(D-[x0,y0])),255,cv2.LINE_AA); a=np.clip(a*.8+cv2.GaussianBlur(ds,(0,0),1.2).astype(np.float32)/255*.07,0,guc)[...,None]; f=kare.copy(); z=f[y0:y1,x0:x1].astype(np.float32); f[y0:y1,x0:x1]=np.clip(z*(1-a)+a*np.float32([58,54,50]),0,255).astype(np.uint8); return f
# namlu alevi (n6): 3B yildiz alevi sabit kaliptan sil + yumusak alev + duman. P kalip (zum katli yerel koordinat), K kose, B kenar, Z zum, N namlu ucu, Y0/Y1 yildizin gorundugu kareler, G ilk alev karesinden baslayan guc
_AL=dict(dik=dict(E=720,P=[(55,150),(130,200),(125,165),(93,42),(112,42),(142,125),(185,195),(190,88),(210,92),(224,150),(224,285),(205,304),(176,302)],K=(200,380),B=240,Z=2,N=(302.5,527.),Y0=10,Y1=14,G0=11,G=(.7,1.,.76,.5,.26),D=12),
 yat=dict(E=1280,P=[(144,254),(250,335),(236,270),(206,98),(222,98),(268,215),(332,318),(355,166),(371,166),(392,250),(398,462),(372,486),(330,492),(286,442)],K=(460,90),B=200,Z=3,N=(586.,248.),Y0=10,Y1=15,G0=10,G=(.75,.95,1.,.62,.36,.18),D=12))
def _alev(kare,k,q_):
    A=_AL[q_]
    if not A['Y0']<=k<=A['D']+38: return kare
    f=kare.copy(); h,w=f.shape[:2]; s=w/A['E']; n=(A['N'][0]*s,A['N'][1]*s)
    if k<=A['Y1']:
        B=A['B']; m=np.zeros((B,B),np.uint8); cv2.fillPoly(m,[np.int32(A['P'])//A['Z']],255); m=cv2.dilate(m,np.ones((9,9),np.uint8)); X0,Y0=(int(v*s) for v in A['K']); b=int(B*s); q=f[Y0:Y0+b,X0:X0+b]; kc=cv2.resize(q,(B,B),interpolation=cv2.INTER_AREA); r=cv2.inpaint(kc,m,5,cv2.INPAINT_TELEA); r=cv2.resize(r,(b,b),interpolation=cv2.INTER_CUBIC); a=cv2.GaussianBlur(cv2.resize(m,(b,b)).astype(np.float32)/255,(0,0),4)[...,None]; q[:]=(q*(1-a)+r*a).astype(np.uint8)
    R=int(300*s); x0,y0=max(0,int(n[0])-R),max(0,int(n[1]-R*1.25)); x1,y1=min(w,int(n[0])+R),min(h,int(n[1]+R*.5)); yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); u=np.float32([-.32,-.947]); dx,dy=(xx-n[0])/s,(yy-n[1])/s; al=dx*u[0]+dy*u[1]; ya=dx*-u[1]+dy*u[0]; q=f[y0:y1,x0:x1].astype(np.float32); i=k-A['G0']
    if 0<=i<len(A['G']):
        g=A['G'][i]; n_=.5+.5*np.sin(al*.11+k*2.1)*np.sin(ya*.26+k*1.3); ge=3.4+.20*np.clip(al,0,None)*(.8+.5*n_); t_=np.clip(al/(104*(.6+.4*g)),0,1.3); gv=np.exp(-(ya/ge)**2)*np.clip(1-t_,0,1)**.7*(al>-3); ha=np.exp(-(ya**2+(al-32)**2)/(2*58**2)); q+=g*(gv[...,None]*np.float32([120,215,300])+ha[...,None]*np.float32([26,74,128]))
    a=max(0,k-A['D'])
    if a:
        s_=13+2.6*a; dum=sum(np.exp(-((ya-11*math.sin(j*2.1+a*.07))**2+(al-30-17*j-1.7*a)**2)/(2*(s_*(.8+.25*j))**2)) for j in range(3))*.34*min(1,a/3)*max(0,1-a/38); q=q*(1-dum[...,None]*.55)+dum[...,None]*np.float32([92,84,80])
    f[y0:y1,x0:x1]=np.clip(q,0,255).astype(np.uint8); return f
alev_dik=lambda f,k:_alev(f,k,'dik')
alev_yat=lambda f,k:_alev(f,k,'yat')
# kisa.py: sahne aydinlatma (gama), telefonda karanlik kalmasin
AY=dict(v1=1.3,v10=1.25,v8=1.6,v2=1.1,kk1=1.14,n4=1.22,n5=1.3,n6=1.2,n3=1.2,n7=1.12,n8=1.2,w13=1.15,g11=1.3,kt2=1.35,kt3=1.25,i2=1.2,i4=1.1,c2=1.2,c3=1.15); _L={}
def aydin(f,ad):
    if ad not in AY: return f
    if ad not in _L: _L[ad]=np.clip(255*(np.arange(256)/255)**(1/AY[ad]),0,255).astype(np.uint8)
    return cv2.LUT(f,_L[ad])
def dikey(f,ad,k): return pervane(f,'t2d',k) if ad=='t2' else alev_dik(aydin(f,ad),k) if ad=='n6' else aydin(f,ad)
