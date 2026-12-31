# film.py : taiga1 kurgu (2560x1440, 24 kare/sn). film.py parca i n -> /dev/shm/taiga/f/p<i>.mp4 ; film.py birlestir ; film.py kare t1,t2,... (deneme kareleri /dev/shm/taiga/k/film_<t>.jpg)
# 3D sahne (720p, Blender) buyutme + hafif keskinlik; gercek goruntu kendi hizinda; yazilar HyperFrames PNG; film_finish son gecis
import sys,os,subprocess,json,math,numpy as np,cv2
sys.path[:0]=['/home/user/Filmler/kanal4/taiga1','/home/user/Filmler/_engine/tools']; from plan import cekim as film,SON; from yazi import Y; from film_finish import chain
cv2.setNumThreads(1); W,H,F=2560,1440,24; S='/dev/shm/taiga/s'; V='/dev/shm/taiga/mk/v'; C=film(); TEMIZ=os.environ.get('TEMIZ')
#        giris sn, kirpma (merkez x,y 0..1 ; oran), renk (gama, doygunluk)
MK={35055:(4.,.42,.50,.86,.52,.75),24596:(2.,.45,.5,.92,1.,.7),26581:(3.,.56,.55,.9,.95,.8),35822:(1.2,.52,.52,.96,.90,.55),38516:(4.,.5,.5,1.,.9,.7),24697:(7.,.5,.5,1.,.95,.8),35078:(10.,.4,.5,.95,1.,.85),
 6926:(2.4,.46,.42,.9,.93,.85),16129:(8.,.5,.5,1.,.95,.8),41380:(6.,.5,.5,1.,1.,.8),21856:(6.,.5,.5,1.,.92,.85),7090:(3.,.5,.5,1.,.95,.85),28343:(4.,.5,.5,1.,.95,.7),10086:(10.,.45,.5,1.,.85,.6),11145:(5.,.5,.5,1.,.92,.75),
 10070:(12.,.5,.5,1.,.88,.6),45669:(4.,.5,.5,1.,1.05,.9),46100:(3.,.5,.45,1.,1.15,.8),10244:(15.,.5,.5,1.,.86,.6),6952:(5.,.5,.5,1.,.8,.6),25136:(4.,.5,.5,1.,.88,.7),19240:(6.,.5,.5,1.,.85,.6),27029:(8.,.5,.5,1.,.9,.75),
 4154:(1.,.5,.5,1.,1.,.75),17165:(5.5,.5,.5,1.,.92,.8),34951:(5.,.42,.55,.84,.5,.75),48989:(8.,.5,.5,1.,.9,.75),9773:(.3,.5,.5,1.,.9,.7),34873:(2.,.55,.55,.9,1.15,.8),6965:(5.,.5,.5,1.,.92,.8)}
def kaynak(c):
    if c['tur']=='s':
        return f"{S}/{c['ad']}.mp4",c.get('of',0.),''
    g=MK[c['ad']]; f=f"{V}/{c['ad']}.mp4"; w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().split(',')[:2])
    cw=min(w,h*16/9)*g[3]; ch=cw*9/16; x=min(max(0,g[1]*w-cw/2),w-cw); y=min(max(0,g[2]*h-ch/2),h-ch); return f,g[0],f'crop={int(cw)//2*2}:{int(ch)//2*2}:{int(x)}:{int(y)},eq=gamma={g[4]}:saturation={g[5]},'
_en={}
def en(f):
    if f not in _en: _en[f]=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
    return _en[f]
def oku(c,ilk,n):                                               # 720p 3D: buyut + keskinlestir ; su eklenmis 1440p ve gercek goruntu: oldugu gibi
    f,ss,vf=kaynak(c); s3=c['tur']=='s' and en(f)<2000; w,h=(1280,720) if s3 else (W,H)
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f"{ss+ilk/F:.4f}",'-i',f,'-an','-vf',f'{vf}fps={F},scale={w}:{h}:flags=lanczos,format=bgr24','-frames:v',str(n),'-threads','2','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=w*h*3); son=None
    for i in range(n):
        b=p.stdout.read(w*h*3)
        if len(b)==w*h*3:
            son=np.frombuffer(b,np.uint8).reshape(h,w,3)
            if s3: son=cv2.resize(son,(W,H),interpolation=cv2.INTER_LANCZOS4); son=cv2.addWeighted(son,1.55,cv2.GaussianBlur(son,(5,5),0),-.55,0)
        elif i<n-3: print('KISA',c['ad'],i,n,flush=True)
        if son is None: raise SystemExit(f"KARE YOK {c['ad']} {ilk}")
        yield son
    p.stdout.close(); p.wait()
PENCERE=dict(w2=(4695,6.,.62)); _pb={}                          # yesil pencere yerine gercek bulut klibi: (klip, giris sn, bulaniklik katsayisi)
def pencere(kare,c,t):
    ad=c['ad']
    if ad not in PENCERE: return kare
    kl,ss,bl=PENCERE[ad]
    if ad not in _pb:
        n=round((c['b']-c['a'])*F)+2; r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f'{V}/{kl}.mp4','-an','-vf',f'setpts=1.6*PTS,fps={F},scale=1280:720,format=bgr24','-frames:v',str(n),'-f','rawvideo','-'],capture_output=True).stdout; _pb[ad]=np.frombuffer(r,np.uint8).reshape(-1,720,1280,3)
    B=_pb[ad]; k=min(len(B)-1,int(t*F)); T=c['b']-c['a']; z=1.12; dx=(.5-t/T)*90; M=np.float32([[2*z,0,W/2-1280*z+dx],[0,2*z,H/2-720*z+190]]); arka=cv2.warpAffine(B[k],M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); arka=cv2.GaussianBlur(arka,(0,0),5).astype(np.float32)*np.float32([1.12,1.06,1.02])+10
    f=kare.astype(np.float32); rb=np.maximum(f[...,0],f[...,2]); g=f[...,1]; m=np.clip((g-rb*1.02-10)/46,0,1); m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]; q=f.copy(); q[...,1]=np.minimum(g,rb*1.03)                  # yesil sizintisini al
    return np.clip(q*(1-m)+arka*m,0,255).astype(np.uint8)
GOK=dict(r2=(9680,.5,(184,178,170),.95)); _gb={}                  # duz gri 3D gogun yerine gercek bulut: (klip, giris, gok rengi BGR, guc)
def gok(kare,c,t):
    ad=c['ad']
    if ad not in GOK: return kare
    kl,ss,rk,guc=GOK[ad]
    if ad not in _gb:
        n=round((c['b']-c['a'])*F)+2; r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f'{V}/{kl}.mp4','-an','-vf',f'fps={F},scale=1280:720,format=bgr24','-frames:v',str(n),'-f','rawvideo','-'],capture_output=True).stdout; _gb[ad]=np.frombuffer(r,np.uint8).reshape(-1,720,1280,3)
    B=_gb[ad]; b=cv2.resize(B[min(len(B)-1,int(t*F))],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); g0=np.median(kare[40:200,200:-200].reshape(-1,3),0).astype(np.float32); f=kare.astype(np.float32)
    L=f.mean(2); Lg=float(g0.mean()); sert=(np.abs(f-g0).max(2)<12).astype(np.uint8); sert=cv2.morphologyEx(sert,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); yak=cv2.dilate(sert,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(47,47)))
    m=np.clip((L-48)/(Lg-4-48),0,1)*yak*(np.abs(f[...,2]-f[...,0]+float(g0[0]-g0[2])*np.clip(L/Lg,0,1))<20); m=np.maximum(m,sert)[...,None]*guc; b=b/np.float32(rk)*g0*.90; q=f-m*g0+m*b; q=np.where((m>.12),np.minimum(q,np.maximum(b*1.04,40)),q); return np.clip(q,0,255).astype(np.uint8)
def alev(kare,c,k):                                             # n6: 3D yildiz alevi sil, yerine yumusak namlu alevi + duman (k = sahne karesi)
    if c['ad']!='n6' or not 9<=k<=46: return kare
    h,w=kare.shape[:2]; f=kare.copy(); D=_al
    if 9<=k<=16:
        kc=cv2.resize(kare[:int(h*.62)],(w//4,int(h*.62)//4),interpolation=cv2.INTER_AREA); L=kc.min(2); nb,lb,st,ce=cv2.connectedComponentsWithStats((L>205).astype(np.uint8)); A=[i for i in range(1,nb) if 60<st[i,4]<9000 and st[i,3]>.55*st[i,2]]
        if k==15 or not A: A=[]
        if A:
            i=max(A,key=lambda i:st[i,4]*(L[lb==i].mean()-200)); m=(lb==i); ys,xs=np.nonzero(m); D['n']=(float(xs[ys>ys.max()-4].mean())*4,float(ys.max())*4); D['m']=m
        if 'm' in D and k<=15:
            m=cv2.dilate(D['m'].astype(np.uint8),np.ones((9,9),np.uint8)); y0,y1=max(0,int(D['n'][1]/4)-70),min(kc.shape[0],int(D['n'][1]/4)+14); x0,x1=max(0,int(D['n'][0]/4)-60),min(kc.shape[1],int(D['n'][0]/4)+60); r=cv2.inpaint(kc[y0:y1,x0:x1],m[y0:y1,x0:x1],5,cv2.INPAINT_TELEA); r=cv2.resize(r,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); a=cv2.GaussianBlur(cv2.resize(m[y0:y1,x0:x1].astype(np.float32),None,fx=4,fy=4),(0,0),5)[...,None]; q=f[y0*4:y1*4,x0*4:x1*4]; q[:]=(q*(1-a)+r*a).astype(np.uint8)
    if 'n' not in D: return f
    nx,ny=D['n']; R=420; x0,y0=int(nx)-R,int(ny)-R-140; X0,Y0=max(0,x0),max(0,y0); X1,Y1=min(w,x0+2*R),min(h,y0+2*R); yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(np.float32); u=np.float32([-.17,-.985]); dx,dy=xx-nx,yy-ny; al=dx*u[0]+dy*u[1]; ya=dx*-u[1]+dy*u[0]; q=f[Y0:Y1,X0:X1].astype(np.float32); g=max(0.,1-(k-10)/4.2) if k>=10 else .7
    if k<=14:
        n_=.5+.5*np.sin(al*.055+k*2.1)*np.sin(ya*.13+k*1.3); ge=6+.20*np.clip(al,0,None)*(.8+.5*n_); t_=np.clip(al/(190*(.6+.4*g)),0,1.3); govde=np.exp(-(ya/ge)**2)*np.clip(1-t_,0,1)**.7*(al>-6); hale=np.exp(-((ya)**2+(al-60)**2)/(2*105**2))
        q+=g*(govde[...,None]*np.float32([120,215,300])+hale[...,None]*np.float32([26,74,128]))
    a=max(0,k-11); s_=26+5.2*a; dum=sum(np.exp(-((ya-22*math.sin(j*2.1+a*.07))**2+(al-60-34*j-3.2*a)**2)/(2*(s_*(.8+.25*j))**2)) for j in range(3))*.34*min(1,a/3)*max(0,1-a/36); q=q*(1-dum[...,None]*.55)+dum[...,None]*np.float32([92,84,80]); f[Y0:Y1,X0:X1]=np.clip(q,0,255).astype(np.uint8); return f
_al={}
def pervane(kare,c,k):                                          # w1: gercek hizda donen bulanik pervane (3 kanat, ~6.4 dev/sn, 1/48 sn pozlama) ; k = sahne karesi
    if c['ad']!='w1' or not os.path.exists('/dev/shm/taiga/w1_rotor.json'): return kare
    if 'p' not in _pv: _pv['p']=json.load(open('/dev/shm/taiga/w1_rotor.json'))
    h,w=kare.shape[:2]; P=np.float32(_pv['p'][min(max(k,0),len(_pv['p'])-1)])*[w,h]; R=5.3; M=cv2.getPerspectiveTransform(np.float32([(R,0),(0,R),(-R,0),(0,-R)]),np.float32(P[:4])); D=cv2.perspectiveTransform(np.float32([[(1.02*R*math.cos(i*.262),1.02*R*math.sin(i*.262)) for i in range(24)]]),M)[0]; x0,y0=np.maximum(D.min(0)-12,0).astype(int); x1,y1=np.minimum(D.max(0)+12,(w,h)).astype(int); m=np.zeros((y1-y0,x1-x0),np.float32); n=40
    for b in range(3):
        for j in range(n):
            a=2*math.pi*(6.4*k/F+b/3+(j/(n-1)-.5)*.115); g=np.array([(r*math.cos(a)-y*math.sin(a),r*math.sin(a)+y*math.cos(a)) for r,y in ((.35,-.17),(R,-.20),(R,.20),(.35,.17))],np.float32); q=cv2.perspectiveTransform(g[None],M)[0]-[x0,y0]; t=np.zeros(m.shape,np.uint8); cv2.fillConvexPoly(t,np.round(q*16).astype(np.int32),255,cv2.LINE_AA,4); m+=t/255*(.55+.45*math.cos((j/(n-1)-.5)*2.6))
    a=np.clip(cv2.GaussianBlur(m,(0,0),2.2)/n*3.1,0,.62)[...,None]; f=kare.copy(); z=f[y0:y1,x0:x1].astype(np.float32); f[y0:y1,x0:x1]=np.clip(z*(1-a)+a*np.float32([58,54,50]),0,255).astype(np.uint8); return f
_pv={}
_ay={k:np.clip(255*(np.arange(256)/255)**(1/g),0,255).astype(np.uint8) for k,g in dict(n0=1.24,c9=1.5,s4=1.5,n3=1.18,i1=1.28,w12=1.38,c10=1.3,s1=1.15,d9=1.25,c6=1.25,e6=1.2,c12=1.3,n6=1.2,d11=1.25,w8=1.15,d4=1.12,c4=1.15,l8=1.12,n5=1.2,n8=1.2,w10=1.2,e5=1.2,w13=1.15,d6=1.12,e3=1.15,e4=1.1,n7=1.12,g8=1.15,l2=1.3,r8=1.12,g11=1.3,i2=1.1,i3=1.12,r6=1.12).items()}   # sahne aydinlatma (gama): telefonda karanlik kalmasin
def itis(kare,c,t):                                             # n0: aydinlat + kamera durunca yavas yaklasma
    if c['ad'] not in _ay: return kare
    kare=cv2.LUT(kare,_ay[c['ad']])
    if c['ad']!='n0': return kare
    u=max(0.,min(1.,(t-2.6)/3.7)); z=1+.075*u*u*(3-2*u)*1.
    if z<1.0005: return kare
    X,Y_=W*.5,H*.40; return cv2.warpAffine(kare,np.float32([[z,0,X*(1-z)],[0,z,Y_*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def kiyafet(kare,c):                                            # w6: ziyaretcilerin mavi/sari kiyafetini notr kahve-gri tona cek (karin maviligine dokunmaz)
    if c['ad'] not in ('w6',): return kare
    f=kare.astype(np.float32); g=(f*np.float32([.114,.587,.299])).sum(2,keepdims=True); return np.clip(g+(f-g)*.72,0,255).astype(np.uint8)      # PC kumasi duzeldi (31.12): yalniz hafif soldur
IC=set('n4 g11 i1 i2 i3 i4 r1 r5 r8 l1 l2 l4 l5 l8 d2 d6 d10 d11 c2 c3 c4 c5 c6 c8 c9 c10 c11 c12 w3 w5 w8 w12 e4'.split())   # toz: yalniz ic mekan
KAR=dict(n2=1.,n3=.8,n5=.9,n6=.7,n7=.8,n8=.9,w13=.9,d4=1.,d5=.5,c13=.5,c14=.8,w1=.35,w7=.4,w11b=.6,e1=1.,e2=.8,e3=.8,e3b=.8,e5=1.1,e6=1.2,d1=1.2); GECE=set('n2 n3 n5 n6 n7 n8 w13 d4 c14 e1 e2 e3 e3b e5 e6 w11b'.split())   # dusen kar (2B, uc derinlik): miktar
_K={}
def kar(kare,c,t):
    g=KAR.get(c['ad'])
    if not g or c['tur']!='s': return kare
    if c['ad'] not in _K:
        R=np.random.default_rng(sum(map(ord,c['ad']))*31); L=[]
        for n,r0,r1,h0,h1,op in ((150,1.4,2.6,110,190,150),(60,2.8,5.0,230,370,120),(9,13,26,560,820,34)):
            for _ in range(int(n*g)): L.append((R.uniform(0,W),R.uniform(0,H),R.uniform(r0,r1),R.uniform(h0,h1),R.uniform(-.24,.02),R.uniform(0,6.3),R.uniform(.5,1.5),op*R.uniform(.6,1.)))
        _K[c['ad']]=L
    k=(.62 if c['ad'] in GECE else 1.); f=kare.copy(); rk=np.array([1.,.93,.84],np.float32) if c['ad'] in GECE else np.ones(3,np.float32)
    for x,y,r,h,e,fz,hz,op in _K[c['ad']]:
        Y_=(y+h*t)%(H+120)-60; X=(x+e*h*t+(7+r)*np.sin(hz*t*1.7+fz))%(W+120)-60; q=int(r*2.4)+2; a,b=int(X),int(Y_)
        if a-q<0 or b-q<0 or a+q+1>W or b+q+1>H: continue
        xx=np.arange(-q,q+1,dtype=np.float32); d=((xx-(X-a))[None]**2+((xx-(Y_-b))[:,None]/1.18)**2)/(r*r); m=(np.exp(-d*.9) if r<8 else 1/(1+np.exp((d-1.3)*4)))*op*k
        p=f[b-q:b+q+1,a-q:a+q+1].astype(np.float32); p+=m[...,None]*rk*(1-p/275).clip(0,1); f[b-q:b+q+1,a-q:a+q+1]=np.clip(p,0,255)
    return f
ISIK={35055:(.47,.60),34951:(.40,.70)}; _iz={}                              # gece hava cekiminde uzaktaki tek pencere: goruntuye optik akisla baglanir
def iz(c):
    ad=c['ad']; p=f'/dev/shm/taiga/iz_{ad}.json'
    if ad not in _iz:
        if not os.path.exists(p):
            n=round((c['b']-c['a'])*F)+2; f,ss,vf=kaynak(c); r=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.4f}','-i',f,'-an','-vf',f"{vf.split(',eq=')[0]},eq=contrast=1.6,fps={F},scale=960:540,format=gray",'-frames:v',str(n),'-f','rawvideo','-'],capture_output=True).stdout; G=np.frombuffer(r,np.uint8).reshape(-1,540,960)
            x,y=ISIK[ad][0]*960,ISIK[ad][1]*540; o=[(x,y)]; g0=np.stack(np.meshgrid(np.arange(-90,91,18),np.arange(-60,61,15)),-1).reshape(-1,1,2).astype(np.float32)
            for A,B in zip(G,G[1:]):
                P0=g0+np.float32([x,y]); P1,st,_=cv2.calcOpticalFlowPyrLK(A,B,P0,None,winSize=(31,31),maxLevel=3); d=(P1-P0)[st[:,0]==1].reshape(-1,2); m=np.median(d,0) if len(d) else (0,0); x+=float(m[0]); y+=float(m[1]); o.append((x,y))
            q=np.array(o); k=np.ones(9)/9; q=np.stack([np.convolve(np.pad(q[:,i],4,'edge'),k,'valid') for i in (0,1)],1); json.dump((q/[960,540]).tolist(),open(p+'.t','w')); os.rename(p+'.t',p)
        _iz[ad]=json.load(open(p))
    return _iz[ad]
def isik(kare,c,t):
    if c['ad'] not in ISIK: return kare
    L=iz(c); x,y=L[min(len(L)-1,int(t*F))]; X,Y_=x*W,y*H; f=kare.copy(); q=300; a,b=int(X),int(Y_); a=min(max(a,q),W-q-1); b=min(max(b,q),H-q-1); xx=np.arange(-q,q+1,dtype=np.float32); d2=((xx-(X-a))[None]**2+(xx-(Y_-b))[:,None]**2)
    u=.88+.08*math.sin(t*7.3)+.05*math.sin(t*12.9+1.); m=(np.exp(-d2/(2*4.6**2))*255+np.exp(-d2/(2*20**2))*95+np.exp(-d2/(2*88**2))*46)*u; p=f[b-q:b+q+1,a-q:a+q+1].astype(np.float32); p+=m[...,None]*np.array([.30,.66,1.],np.float32); f[b-q:b+q+1,a-q:a+q+1]=np.clip(p,0,255); return f
_T={}
def toz(kare,c,t):                                              # havada suzulen toz (2B, yumusak + odak disi): 3D sahnelerde, yagmurda yok
    if c['ad'] not in IC: return kare
    if c['ad'] not in _T:
        R=np.random.default_rng(sum(map(ord,c['ad']))*7+len(c['ad'])); n=44; ac=R.uniform(-.5,.5)+np.pi*R.integers(0,2); _T[c['ad']]=[(R.uniform(-60,W+60),R.uniform(-60,H+60),(sp:=(R.uniform(8,26) if k>5 else R.uniform(26,60)))*np.cos(ac+R.normal()*.5),sp*np.sin(ac+R.normal()*.5)-R.uniform(0,8),(R.uniform(1.3,2.9) if k>5 else R.uniform(11,24)),(R.uniform(50,150) if k>5 else R.uniform(9,20)),R.uniform(0,6.3),R.uniform(.5,1.7)) for k in range(n)]
    f=kare.copy()
    for x,y,vx,vy,r,g,fz,hz in _T[c['ad']]:
        X=x+vx*t+9*np.sin(hz*t+fz); Y=y+vy*t+7*np.cos(hz*.8*t+fz); q=int(r*2.6)+2; a,b=int(X),int(Y)
        if a-q<0 or b-q<0 or a+q+1>W or b+q+1>H: continue
        xx=np.arange(-q,q+1,dtype=np.float32); d=((xx-(X-a))[None]**2+(xx-(Y-b))[:,None]**2)/(r*r); m=np.exp(-d*.9) if r<6 else 1/(1+np.exp((d-1.4)*5)); m*=g*(.55+.45*np.sin(hz*2.1*t+fz*3)); p=f[b-q:b+q+1,a-q:a+q+1].astype(np.float32); p+=m[...,None]*np.array([.62,.84,1.],np.float32)*(1-p/330); f[b-q:b+q+1,a-q:a+q+1]=np.clip(p,0,255)
    return f
def golge(kare,a,guc=.62):                                              # yazinin arkasina yumusak koyuluk (her zeminde okunsun)
    m=cv2.resize(a,(W//16,H//16),interpolation=cv2.INTER_AREA).astype(np.float32)/255; m=cv2.dilate(m,np.ones((7,9),np.uint8)); m=cv2.GaussianBlur(cv2.copyMakeBorder(m,24,24,24,24,cv2.BORDER_REPLICATE),(0,0),6.5)[24:-24,24:-24]; m=np.clip(m*1.15,0,1)*guc
    r=np.flatnonzero((m>.004).any(1)); c=np.flatnonzero((m>.004).any(0))
    if not len(r): return kare
    s=np.s_[r[0]*16:r[-1]*16+16,c[0]*16:c[-1]*16+16]; g=cv2.resize(m[r[0]:r[-1]+1,c[0]:c[-1]+1],((c[-1]-c[0]+1)*16,(r[-1]-r[0]+1)*16),interpolation=cv2.INTER_CUBIC); kare=kare.copy(); kare[s]=(kare[s]*(1-np.clip(g,0,1)[...,None])+.5).astype(np.uint8); return kare
from functools import lru_cache
_bil=lru_cache(None)(lambda ad:json.load(open(f'/dev/shm/taiga/yazi/{ad}/bilgi.json')))
_png=lru_cache(2)(lambda ad,h,j:cv2.imread(f'/dev/shm/taiga/yazi/{ad}/{h}_{j:04d}.png',cv2.IMREAD_UNCHANGED))
def yazi(kare,k):
    if TEMIZ: return kare
    for y in Y:
        i=k-round(y['t']*F)
        if 0<=i<round((y['b']-y['t'])*F):
            B=_bil(y['ad']); j=min(i,B['g']-1) if i<B['c'] else i; q=_png(y['ad'],'g' if j<B['g'] else 'c',j)
            if q is None: raise SystemExit(f"YAZI KARESI YOK {y['ad']} {j}")
            a=q[...,3]; r=np.flatnonzero(a.any(1)); c=np.flatnonzero(a.any(0))
            if not len(r): continue
            kare=golge(kare,a,.84 if y.get('tur') in ('soz','isim') else .62)
            s=np.s_[r[0]:r[-1]+1,c[0]:c[-1]+1]; al=a[s][...,None].astype(np.float32)/255; kare=kare.copy() if not kare.flags.writeable else kare; kare[s]=(kare[s]*(1-al)+q[s][...,:3]*al+.5).astype(np.uint8)
    return kare
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32); _r=np.hypot((_xx-W/2)/(W/2),(_yy-H/2)/(H/2))/2**.5; KM=cv2.merge([np.clip(np.cos(np.arctan(_r*.53))**4*255+.5,0,255).astype(np.uint8)]*3); del _yy,_xx,_r
def bitis(s=.8):                                                # film_finish ile ayni gorunum: egri, sicak isik/soguk golge, isima, gren (kenar karartmasi yok)
    return (f"[0:v]format=gbrp,curves=all='0/0 0.25/{.25-.03*s:.3f} 0.75/{.75+.03*s:.3f} 1/1',colorbalance=rs={-.03*s:.3f}:bs={.04*s:.3f}:rh={.02*s:.3f}:bh={-.03*s:.3f},split[base][hl];"
            f"[hl]scale=640:360:flags=area,format=gbrp,lutrgb=r='if(gt(val,225),val,0)':g='if(gt(val,215),val*0.45,0)':b='if(gt(val,230),val*0.25,0)',gblur=sigma={18*s/4:.2f},scale={W}:{H}:flags=bicubic,format=gbrp[glow];"
            f"[base][glow]blend=all_mode=screen:all_opacity={.18*s:.2f},format=yuv420p,noise=c0s={int(5*s)}:c0f=t+u:c1s={int(2*s)}:c1f=t+u:c2s={int(2*s)}:c2f=t+u[v]")
import cagri
CAGRI=[(34.9,3.9,'MORE TRUE STORIES LIKE THIS',480,900),(503.45,6.4,"FIND OUT HOW THIS WINTER ENDS",480,900)]   # abone cagrisi: basla, sure, yazi, merkez x (sagdan), ust y
def abone(kare,t):
    for s,n,u,x,y in CAGRI:
        if TEMIZ or not s<=t<s+n: continue
        g=cagri.gir(t-s,n); o=np.asarray(cagri.ciz(900,u,t-s,.78)); X=W-x-450; Y0=int(y+(1-g)*60); q=kare[Y0:Y0+o.shape[0],X:X+900]; a=o[...,3:].astype(np.float32)/255*g; q[:]=(q*(1-a)+o[...,2::-1]*a+.5).astype(np.uint8)
    return kare
def isle(k,kare,yz=True):                                               # giris ve cikista kisa isik gecisi
    t=k/F
    kare=cv2.multiply(kare,KM,scale=1/255.); kare=abone(yazi(kare,k).copy() if yz else kare,t)
    if t>SON-.7: kare=(kare*max(0,(SON-t)/.7)).astype(np.uint8)
    return kare
def aralik(k0,k1):
    for c in C:
        a,b=round(c['a']*F),round(c['b']*F); u,v=max(a,k0),min(b,k1)
        if u<v:
            for j,f in enumerate(oku(c,u-a,v-u)): yield u+j,isle(u+j,isik(kar(toz(gok(pencere(pervane(alev(kiyafet(itis(f,c,(u+j)/F-c['a']),c),c,u+j-a+round(c['of']*F)),c,u+j-a+round(c['of']*F)),c,(u+j)/F-c['a']),c,(u+j)/F-c['a']),c,(u+j)/F-c['a']),c,(u+j)/F-c['a']),c,(u+j)/F-c['a']))
if __name__=='__main__':
    m=sys.argv[1]; O='/dev/shm/taiga/'+('ft' if TEMIZ else 'f'); os.makedirs(O,exist_ok=True); N=round(SON*F)
    if m=='kare':
        for t in map(float,sys.argv[2].split(',')):
            k=int(t*F)
            for _,f in aralik(k,k+1): cv2.imwrite(f'/dev/shm/taiga/k/film_{t:g}.jpg',f)
    if m in('parca','on'):                                       # on t0 t1 -> /dev/shm/taiga/f/pon.mp4 (on izleme parcasi)
        i,n=(int(sys.argv[2]),int(sys.argv[3])) if m=='parca' else (sys.argv[4] if len(sys.argv)>4 else 'on',0); a,b=(N*i//n,N*(i+1)//n) if n else (round(float(sys.argv[2])*F),round(float(sys.argv[3])*F))
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-filter_complex',bitis(.8),'-map','[v]','-c:v','libx264','-preset','veryfast','-crf','17','-maxrate','28M','-bufsize','56M','-threads','2','-g','48','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'{O}/p{i}.tmp.mp4'],stdin=subprocess.PIPE)
        for k,f in aralik(a,b): p.stdin.write(f.tobytes())
        p.stdin.close(); p.wait(); os.rename(f'{O}/p{i}.tmp.mp4',f'{O}/p{i}.mp4'); print('PARCA',i,b-a,flush=True)
    if m=='birlestir':
        n=int(sys.argv[2]); open(O+'/l.txt','w').write(''.join(f"file 'p{i}.mp4'\n" for i in range(n))); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',O+'/l.txt','-c','copy',O+'/v.mp4'],check=True); print('BIRLESTI')
