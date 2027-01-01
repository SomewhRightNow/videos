"""Salıncak kurgusu: kurgu.py ses | kare t1,t2 | yap | kapak ; EN=2160 (4K) ; KAY=son (çizim klasörü) ; IG=1"""
import sys,os,re,json,math,subprocess,numpy as np,soundfile as sf,cv2
BU='/home/user/Filmler/kanal4/swing1'; sys.path[:0]=[BU,'/home/user/Filmler/kanal4/ball1','/home/user/Filmler/_engine/tools']
from functools import lru_cache; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import cagri,plan,fizik as FZ; from metin import K
G='/dev/shm/swing1'; E=os.environ.get; W=int(E('EN','1440')); H=W*16//9; q_=W/1440; px=lambda v:int(round(v*q_)); F=plan.FPS; tot=plan.SON; N=round(tot*F); IG=E('IG')=='1'; KAY='/dev/shm/sal/'+E('KAY','son'); SR=48000; O=G+'/cikti'; os.makedirs(O,exist_ok=True); os.makedirs(G+'/t',exist_ok=True); cv2.setNumThreads(3)
FD='/home/user/Filmler/fonts/'; fn=lru_cache(None)(lambda n,z:ImageFont.truetype(FD+n,max(8,px(z)))); BS='BigShoulders-Bold.ttf'; OB='Outfit-Bold.ttf'; SARI=(255,196,40,255); BEY=(255,255,255,255)
Z=json.load(open(f'{G}/kv/sal_z.json'))['sat']; DUG=dict(dug=('FOLLOW','FOLLOWING'),renk=(0,120,230,255)) if IG else {}
def cekim(t):
    for a,c,v,f,s in reversed(plan.P):
        if t>=v-1e-6: return a,c,f+(t-v),t-v
def kelime():                                                     # söylenen sözcükler -> altyazı öbekleri
    o=[]
    for l,z in zip(K['sal']['s'],Z):
        ds=l.split(); ww=z['w']; i=0
        for x in ds:
            n=len(re.findall(r"[a-z0-9']+",x.lower().replace('-',' '))); o.append((x,ww[min(i,len(ww)-1)][1])); i+=n
    P=[];c=[]
    for i,(x,y) in enumerate(o):
        c.append((x,y)); nx=o[i+1][1] if i+1<len(o) else tot
        if len(c)>=3 or len(' '.join(a for a,_ in c))>13 or x[-1] in '.?!,' or nx-y>.9: P.append((c,min(nx,c[-1][1]+1.0))); c=[]
    return P
KP=kelime()
def goz(im,r=20,a=.85): s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(px(r))).point(lambda v:int(v*a))); s.alpha_composite(im); return s
@lru_cache(6)
def altyazi(i,v):
    tx=[re.sub(r'[.,:]+$','',x[0]).upper() for x in KP[i][0]]; z=128; f=lambda z:fn(OB,z)
    while f(z).getlength(' '.join(tx))>px(1200): z-=4
    im=Image.new('RGBA',(W,px(z+110)),(0,0,0,0)); d=ImageDraw.Draw(im); g=f(z).getlength(' '); x=(W-f(z).getlength(' '.join(tx)))/2
    for k,t in enumerate(tx): d.text((x,px(40)),t,font=f(z),fill=SARI if k==v else BEY,stroke_width=px(9),stroke_fill=(8,8,10,255)); x+=f(z).getlength(t)+g
    return np.asarray(goz(im))
@lru_cache(4)
def etiket(t): im=Image.new('RGBA',(W,px(90)),(0,0,0,0)); ImageDraw.Draw(im).text((W/2,px(45)),t,font=fn(OB,38),fill=(255,255,255,225),anchor='mm',stroke_width=px(3),stroke_fill=(8,8,10,200)); return np.asarray(goz(im,12,.7))
@lru_cache(300)
def gosterge(h,v,s):                                             # sol: yükseklik, sağ: hız ; altta sarkaç yayı
    im=Image.new('RGBA',(W,px(330)),(0,0,0,0)); d=ImageDraw.Draw(im); c=(255,int(255-59*s),int(255-215*s),255); st=dict(stroke_width=px(7),stroke_fill=(8,8,10,235))
    d.text((px(90),px(30)),'HEIGHT',font=fn(OB,42),fill=(255,255,255,225),stroke_width=px(4),stroke_fill=(8,8,10,220)); d.text((px(84),px(72)),str(h),font=fn(BS,190),fill=BEY,**st); x=px(84)+fn(BS,190).getlength(str(h)); d.text((x+px(18),px(262)),'M',font=fn(BS,84),fill=BEY,anchor='ls',**st)
    d.text((px(1350),px(30)),'SPEED',font=fn(OB,42),fill=(255,255,255,225),anchor='ra',stroke_width=px(4),stroke_fill=(8,8,10,220)); d.text((px(1350),px(262)),'KM/H',font=fn(BS,84),fill=c,anchor='rs',**st); d.text((px(1350)-fn(BS,84).getlength('KM/H')-px(18),px(72)),str(v),font=fn(BS,190),fill=c,anchor='ra',**st)
    return np.asarray(goz(im,22,.75))
def koy(k,o,y,al=1.,x=0):
    y=int(y); x=int(x); y0=max(0,y); o=o[y0-y:]; q=k[y0:y0+o.shape[0]]; o=o[:q.shape[0]]; x0=max(0,x); o=o[:,x0-x:]; q=q[:,x0:x0+o.shape[1]]; o=o[:,:q.shape[1]]
    if o.size: a=o[...,3:].astype(np.float32)/255*al; q[:]=(q*(1-a)+o[...,2::-1]*a+.5).astype(np.uint8)
ez=lambda x:1-(1-min(1,max(0,x)))**3
CAG=tot-3.5; UST='MORE IMPOSSIBLE RIDES' 
@lru_cache(2)
def sen():
    im=Image.new('RGBA',(px(340),px(250)),(0,0,0,0)); d=ImageDraw.Draw(im); c=px(170); d.text((c,px(60)),'YOU',font=fn(BS,104),fill=SARI,anchor='mm',stroke_width=px(7),stroke_fill=(8,8,10,255)); d.polygon([(c-px(24),px(122)),(c+px(24),px(122)),(c,px(158))],fill=SARI,outline=(8,8,10,255)); return np.asarray(goz(im,10,.8))
IZ={}
def kare(k,f):
    t=k/F; a,c,p,u=cekim(t); f=f.copy(); w=FZ.aci(p)[1]; hiz=round(abs(w)*FZ.L*3.6); h=round(FZ.yuk(p))
    if c in('dis1','dis6','dis3'):
        if a not in IZ: IZ[a]=json.load(open(f'{KAY}/{a}/iz.json')) if os.path.exists(f'{KAY}/{a}/iz.json') else {}
        z=IZ[a].get(str(round(p*F)))
        if z and z[2]>0: koy(f,sen(),z[1]*H-px(178),min(1,u/.15),z[0]*W-px(170))
    koy(f,gosterge(h,hiz,round(max(0,min(1,(hiz-200)/55)),1)),px(230))
    if .2<t<2.5 or 8.7<t<11.9: koy(f,etiket('3D SIMULATION · NO AIR RESISTANCE'),px(150),.95)
    for i,(c_,e) in enumerate(KP):
        if c_[0][1]-.03<=t<e: v=max(x for x in range(len(c_)) if c_[x][1]-.03<=t or x==0); r=ez((t-c_[0][1]+.03)/.12); koy(f,altyazi(i,v),px(1690)+(1-r)*px(26),min(1,.4+r)); break
    if t>=CAG: g=cagri.gir(t-CAG,9.); koy(f,np.asarray(cagri.ciz(W,UST,t-CAG,o=.9,**DUG)),px(620)+(1-g)*px(60),g*(1-min(1,max(0,(t-(tot-.3))/.25))))
    return f
def ham(k):
    t=k/F; a,c,p,u=cekim(t); j=round(p*F); d=f'{KAY}/{a}'; f=f'{d}/{j:05d}.jpg'
    if not os.path.exists(f): q=sorted(x for x in os.listdir(d) if x.endswith('.jpg')); f=d+'/'+min(q,key=lambda x:abs(int(x[:5])-j))
    x=cv2.imread(f); x=cv2.resize(x,(W,H),interpolation=cv2.INTER_LANCZOS4) if x.shape[1]!=W else x; b=cv2.GaussianBlur(x,(0,0),1.3*W/1440); return cv2.addWeighted(x,1.55,b,-.55,0)
m=sys.argv[1]
if m=='kare':
    for t in map(float,sys.argv[2].split(',')): cv2.imwrite(f'{G}/t/k_{t:g}.jpg',kare(round(t*F),ham(round(t*F))))
if m=='yap':
    from film_finish import chain; from concurrent.futures import ThreadPoolExecutor as T
    v=f'{O}/swing{"_ig" if IG else ""}_{W}.mp4'; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',G+'/sal.wav','-filter_complex',re.sub(r'vignette=[^\[]*','null',chain(.6)),'-map','[v]','-map','1:a','-c:v','libx264','-preset',E('PRE','medium'),'-crf','16','-maxrate','60M' if W>1440 else '45M','-bufsize','120M','-g','48','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',v+'.t.mp4'],stdin=subprocess.PIPE)
    for k in range(N): p.stdin.write(kare(k,ham(k)).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(v+'.t.mp4',v); print('KISA',v,N)
if m=='ses':
    from scipy.signal import butter,sosfilt
    n=int(tot*SR); SX='/home/user/Filmler/_sfx/sfx-kit/sounds'; out=np.zeros(n+6*SR,np.float32); rng=np.random.default_rng(3); T_=np.arange(n)/SR
    def ek(ad,t,g=.4,hiz=1.): a,r=sf.read(f'{SX}/{ad}.wav',dtype='float32',always_2d=True); a=a.mean(1); a=np.interp(np.arange(0,len(a),r/SR*hiz),np.arange(len(a)),a).astype(np.float32); k=int(max(0,t)*SR); j=min(len(a),len(out)-k); out[k:k+j]+=a[:j]*g
    # rüzgâr: hıza bağlı şiddet ve tını (fizikten)
    V=np.array([abs(FZ.aci(cekim(t)[2])[1])*FZ.L/72 for t in np.arange(0,tot,.02)]); dis=np.array([.5 if cekim(t)[1] in('dis1','dis6') else .8 if cekim(t)[1]!='pov' else 1. for t in np.arange(0,tot,.02)]); ker=np.hanning(9); V=np.convolve(np.pad(V*1.,4,'edge'),ker/ker.sum(),'valid'); v=np.interp(T_,np.arange(0,tot,.02),V); d=np.interp(T_,np.arange(0,tot,.02),dis)
    b=rng.normal(size=n); al=sosfilt(butter(2,[60,420],'band',fs=SR,output='sos'),b); or_=sosfilt(butter(2,[350,1500],'band',fs=SR,output='sos'),b); ti=sosfilt(butter(2,[1400,5200],'band',fs=SR,output='sos'),b); yel=(1+.35*np.interp(T_,np.linspace(0,tot,int(tot*7)),rng.normal(size=int(tot*7)))); rz=(al/al.std()*(.25+.75*v)+or_/or_.std()*v**1.6*.8+ti/ti.std()*v**2.6*.5)*(.10+.9*v**1.4)*yel*d*.16
    out[:n]+=rz.astype(np.float32)
    # zincir gıcırtısı: yavaş anlarda
    def gic(t,g,f0): s=np.arange(int(.5*SR))/SR; fr=f0*(1+.25*np.sin(2*np.pi*1.6*s)); x=np.sign(np.sin(2*np.pi*np.cumsum(fr*.11)/SR))*.5+.5; y=sum(np.sin(2*np.pi*np.cumsum(fr*h)/SR)/h for h in(1,2.76,5.4))*(.6+.4*x)*np.hanning(len(s)); k=int(t*SR); out[k:k+len(y)]+=(y*g).astype(np.float32)[:max(0,len(out)-k)]
    for t,g,f0 in((.15,.030,620),(1.1,.022,540),(16.2,.03,600),(17.4,.025,690),(18.6,.03,560),(24.6,.02,600)): gic(t,g,f0)
    def kalp(t,g=.5):                                            # kalp atışı: lup-dup
        for dt,ff,gg in((0,58,1.),(.19,48,.7)): s=np.arange(int(.22*SR))/SR; x=np.sin(2*np.pi*(ff*s+14*(1-np.exp(-s*26))/26))*np.exp(-s*17)*np.minimum(1,s/.004); x=x+.35*np.sin(4*np.pi*ff*s)*np.exp(-s*24); q0=int((t+dt)*SR); out[q0:q0+len(x)]+=(x*g*gg).astype(np.float32)[:max(0,len(out)-q0)]
    for t in(.05,.78,1.48,2.14,2.76): kalp(t,.62)
    for t in(16.25,17.05,17.85,18.65,19.4): kalp(t,.72)
    for t in(24.3,24.95,25.6): kalp(t,.5)
    for a,c,vv,f,s in plan.P[1:]: ek('whooshes/whoosh-fast-soft',vv-.1,.16)
    ek('booms-and-bass/boom-drop-strong',.0,.42); ek('risers-and-fallers/riser-2s-soft',7.5,.34); ek('whooshes/whoosh-slow-hard',9.35,.75); ek('whooshes/whoosh-fast-hard',9.85,.9); ek('booms-and-bass/boom-drop-strong',9.95,.62); ek('booms-and-bass/bass-rumble-medium',10.,.45); ek('reverse-whooshes/reverse-whoosh-medium-strong',15.4,.35); ek('booms-and-bass/boom-hit-soft',16.,.4); ek('whooshes/whoosh-slow-medium',21.8,.5); ek('reverse-whooshes/reverse-whoosh-medium-strong',tot-1.,.4); ek('mechanical/mechanical-switch-light',CAG+cagri.BAS,.45,1.2)
    fx=out[:n]/max(1,np.abs(out[:n]).max()/.95); a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',E('MSS','0'),'-t',str(tot),'-i',f'{G}/muz.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); a/=np.sqrt((a**2).mean())+1e-9; mus=np.zeros(n,np.float32); mus[:min(n,len(a))]=a[:n]*.06; e=int(.25*SR); mus[:e]*=np.linspace(0,1,e); mus[-e:]*=np.linspace(1,.1,e)
    y=mus+fx*.9; y/=max(1.,np.abs(y).max()/.95); sf.write(G+'/yatak.wav',y,SR); vo,r=sf.read(f'{G}/kv/sal_s.wav',dtype='float32'); vo=vo.mean(1) if vo.ndim>1 else vo; vo=np.interp(np.arange(0,len(vo),r/SR),np.arange(len(vo)),vo).astype(np.float32); z=np.zeros(n,np.float32); z[:min(n,len(vo))]=vo[:n]; sf.write(G+'/vo.wav',z,SR)
    q=subprocess.run(['/home/user/.ttsvenv/bin/python','/home/user/Filmler/_engine/tools/vo_mix.py','--vo',G+'/vo.wav','--music',G+'/yatak.wav','--dur',f'{tot:.3f}','--out',G+'/sal.wav','--gap',E('GAP','12')],capture_output=True,text=True); print(q.returncode,q.stdout[-420:],q.stderr[-300:])
