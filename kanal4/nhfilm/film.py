# nhfilm kurgu 2560x1440/24: film.py ses | kare t1,t2 | parca k0 k1 cikti | bitir | eksik
import sys,os,re,json,subprocess,numpy as np,soundfile as sf,cv2
sys.path[:0]=['/home/user/Filmler/kanal4/ball1','/home/user/Filmler/_engine/tools','/home/user/Filmler/kanal4/nhfilm']
from functools import lru_cache; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import cagri,birles; from cekimler import C
W,H,F=2560,1440,24; X='/dev/shm/uf'; m=sys.argv[1]; U=[f'u{i}' for i in range(11)]; ARA=.4
Z={u:json.load(open(f'{X}/kv/{u}_z.json')) for u in U}; B={}; T=0
for u in U: B[u]=T; T+=Z[u]['sure']+ARA
tot=round(T-ARA+2.3,2); N=round(tot*F)
# (cekim, film basi, kaynak basi) ; rakam = gercek klip
P=[('a1',0,0),('p1',4.35,0),('k1',7.95,0),('b1',11.95,0),('20061',15.55,1.),('t1',17.45,0),('n1',20.95,0),('rota',23.0,0),('n2',26.0,0),('t2',29.2,0),('51542',32.0,1.5),('cok',35.2,0),('kg',40.6,0),('2876',45.7,2.),('ada',48.3,0),('k3',54.0,0),('30223',57.3,3.),('g1',59.6,0),('g2',65.2,0),('d1',70.0,0),('20341',73.7,1.),('d2',77.3,0),('d3',81.2,0),('g3',84.9,0),('7491',89.0,3.),('bati1',92.3,0),('bati2',97.3,0),('dogu',102.8,0),('b2',107.1,0),('bos',110.7,0),('ufuk',115.5,0),('cizgi',120.3,0),('gecis',124.6,0),('sekil',128.3,0),('2218',134.2,2.),('kay1',137.2,0),('1575',142.9,1.),('1774',146.2,1.),('48732',149.2,1.),('t5',151.3,0),('kay2',154.0,0),('1305',158.5,1.),('1086',162.2,2.),('samoa',166.1,0),('c1',172.5,0),('t6',177.0,0),('dilim',182.0,0),('karsi',187.6,0),('t3',190.1,0),('b3',192.0,0),('ters',193.6,0),('31695',197.0,.2),('t7',200.9,0),('45743',205.2,.6),('e1',208.4,0)]
CZ=[(a,s,(P[i+1][1] if i+1<len(P) else tot),k) for i,(a,s,k) in enumerate(P)]; S0={a:s for a,s,_,_ in CZ}
CAG=[(53.9,4.6,"WANT THE ANSWER? STAY WITH US"),(tot-5.4,9.,"MORE TRUE STORIES LIKE THIS")]
fn=lru_cache(None)(lambda n,z:ImageFont.truetype('/home/user/Filmler/fonts/'+n,z)); ez=lambda x:1-(1-min(1,max(0,x)))**3
def goz(im,r,a): s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v:int(v*a))); s.alpha_composite(im); return s
@lru_cache(64)
def yazi(bs,al='',z0=190,z1=80,r0=(255,255,255,255),r1=(255,196,40,255)):
    f=fn('BigShoulders-Bold.ttf',z0); g=fn('Outfit-Bold.ttf',z1); w=int(max(f.getlength(bs),g.getlength(al) if al else 0))+160; im=Image.new('RGBA',(w,int(z0*1.25+(z1*1.5 if al else 0))+90),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((70,30),bs,font=f,fill=r0,stroke_width=7,stroke_fill=(6,8,12,230))
    if al: d.text((76,40+z0*1.12),al,font=g,fill=r1,stroke_width=5,stroke_fill=(6,8,12,230))
    return np.asarray(goz(im,18,.7))
@lru_cache(2)
def etk(): im=Image.new('RGBA',(520,80),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle([10,10,430,66],10,fill=(8,10,14,150)); d.text((220,38),'3D RECREATION',font=fn('Outfit-Bold.ttf',36),fill=(235,235,235,220),anchor='mm'); return np.asarray(im)
def koy(k,o,x,y,al=1.):
    x,y=int(x),int(y); q=k[max(0,y):y+o.shape[0],max(0,x):x+o.shape[1]]; o=o[max(0,-y):,max(0,-x):][:q.shape[0],:q.shape[1]]; a=o[...,3:].astype(np.float32)/255*al; q[:]=(q*(1-a)+o[...,2::-1]*a+.5).astype(np.uint8)
def w(u,k,n=0,i=None): return B[u]+[a for j,s in enumerate(Z[u]['sat']) if i in(None,j) for q,a,b in s['w'] if re.sub(r'\W','',q.lower()).startswith(k)][n]
ORT='o'
YZ=[(15.65,17.4,('TOKYO','12:50 AM'),110,1030),(26.2,29.1,('LOS ANGELES','5:50 PM'),110,1030),(w('u2','thirty')-.05,40.5,('37 FLIGHTS','INTO LAST YEAR'),130,560),(w('u2','thirty',1)-.05,53.9,('35 MINUTES',''),130,1060),(59.9,65.1,('1522',"MAGELLAN'S LAST SHIP"),1560,960),(134.4,137.1,('2011','ONE COUNTRY CHANGED ITS MIND'),110,1030),(158.8,162.1,('AMERICAN SAMOA',''),110,1090)]
def saat(t):                                                   # dilim: 10:50 -> 17:50, 7 dilim
    a,b=182.6,187.3; k=min(1,max(0,(t-a)/(b-a))); d=round((10*60+50)+420*k); h=d//60; return f"{(h-1)%12+1}:{d%60:02d} {'AM' if h<12 else 'PM'}",f'+{int(7*k+.02)} TIME ZONES'
def ust(k,f):
    t=k/F; f=f.copy()
    for a,b,S,x,y in YZ:
        if a<=t<b: u=min(ez((t-a)/.25),ez((b-t)/.15)); koy(f,yazi(*S),x-(1-u)*50,y,u)
    if 97.6<=t<102.75: v=min(1,(t-97.6)/(w('u4','exactly')+.5-97.6)); g=int(24*60*v); u=ez((t-97.6)/.25); koy(f,yazi(f'{g//60:02d}:{g%60:02d}' if v<1 else '1 DAY','TIME GIVEN AWAY',230,64),110,960,u)
    if 182.2<=t<187.5: q=saat(t); u=min(ez((t-182.2)/.25),ez((187.5-t)/.15)); koy(f,yazi(q[0],q[1],230,72),110,960,u)
    if w('u9','twenty',0,2)-.1<=t<190.05: u=ez((t-w('u9','twenty',0,2)+.1)/.2); koy(f,yazi('-24 HOURS','',230),110,1060,u)
    if any(S0[a]<=t<e for a,_,e,_ in CZ if a in('g1','g2','g3','kg','d1','d2','d3')): koy(f,etk(),2090,40,.9)
    for s,n,y in CAG:
        if s<=t<s+n: g=cagri.gir(t-s,n); koy(f,np.asarray(cagri.ciz(W,y,t-s)),0,1080+(1-g)*60,g)
    if t>tot-.5: f=(f*max(0,(tot-t)/.5)).astype(np.uint8)
    return f
def klip(ad,ss,n):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',f'{X}/v/{ad}.mp4','-an','-vf',f'fps={F},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},unsharp=5:5:.4,format=bgr24','-frames:v',str(n),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=W*H*3); s=None
    for i in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: s=np.frombuffer(b,np.uint8).reshape(H,W,3)
        elif i<n-2: print('KAYNAK KISA',ad,i,n,flush=True)
        yield s
    p.stdout.close(); p.wait()
def kareler(k0=0,k1=N):
    for ad,a,b,g in CZ:
        u,v=round(a*F),round(b*F); p,q=max(u,k0),min(v,k1)
        if p<q: 
            for j,f in enumerate((f for _,f in birles.kareler(ad,p-u,q-u)) if ad in C else klip(ad,g+(p-u)/F,q-p)): yield p+j,ust(p+j,f)
if m=='eksik':
    for ad,a,b,g in CZ:
        n=round((b-a)*F)
        if ad in C: h=len([1 for f in range(0,n,C[ad].get('adim',4)) if not os.path.exists(f'{X}/p/{ad}/{f:04d}.exr')]); h and print(ad,'eksik kare',h)
        else:
            r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{X}/v/{ad}.mp4'],capture_output=True,text=True).stdout.strip(); (not r or float(r)-g<b-a-.06) and print(ad,'sure',r,'gerek',round(b-a+g,2))
if m=='kare':
    I=[]
    for t in map(float,sys.argv[2].split(',')):
        for k,f in kareler(int(t*F),int(t*F)+1): I.append(cv2.resize(f,(853,480),interpolation=cv2.INTER_AREA))
    I+=[I[0]*0]*(-len(I)%3); cv2.imwrite(X+'/k/'+(sys.argv[3] if len(sys.argv)>3 else 'film')+'.jpg',np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]))
if m=='ses':
    sr=48000; out=np.zeros(int((tot+6)*sr),np.float32); SK='/home/user/Filmler/_sfx/sfx-kit/sounds'; E={a:e for a,_,e,_ in CZ}; R=np.random.default_rng(4)
    def kat(x,t,g): k=int(max(0,t)*sr); n=min(len(x),len(out)-k); out[k:k+n]+=(x[:n]*g).astype(np.float32)
    def ek(ad,t,g,hiz=1.): a,r=sf.read(f'{SK}/{ad}.wav',dtype='float32',always_2d=True); a=a.mean(1); kat(np.interp(np.arange(0,len(a),r/sr*hiz),np.arange(len(a)),a),t,g)
    def gur(ad,lo,hi,g,fi=.25,fo=.25,th=None):
        a,b=S0[ad],E[ad]; n=int((b-a+.15)*sr); x=np.random.default_rng(th or int(a*10)).standard_normal(n); Q=np.fft.rfft(x); fr=np.fft.rfftfreq(n,1/sr); Q*=1/(1+(lo/np.maximum(fr,1))**4)/(1+(fr/hi)**4); x=np.fft.irfft(Q,n); x/=x.std(); s=np.arange(n)/sr; kat(x*np.minimum(1,s/fi)*np.minimum(1,(s[-1]-s)/fo),a,g*.12)
    def dalga(ad,g): a,b=S0[ad],E[ad]; n=int((b-a+.3)*sr); x=np.random.default_rng(int(a)).standard_normal(n); Q=np.fft.rfft(x); fr=np.fft.rfftfreq(n,1/sr); x=np.fft.irfft(Q/(1+(fr/650)**2)/(1+(90/np.maximum(fr,1))**4),n); x/=x.std(); s=np.arange(n)/sr; kat(x*(.55+.45*np.sin(s*1.9+a))*np.minimum(1,s/.4)*np.minimum(1,(s[-1]-s)/.4),a,g*.12)
    def tik(a,b):
        t=a
        while t<b:
            for _ in range(3): n=int(.028*sr); s=np.arange(n)/sr; x=R.standard_normal(n)*np.exp(-s*260)+.6*np.sin(2*np.pi*R.uniform(900,1500)*s)*np.exp(-s*190); kat(x,t+R.uniform(0,.05),R.uniform(.05,.11))
            t+=1/13
        ek('mechanical/mechanical-switch-light',b,.34,.9)
    for a,g in dict(a1=.6,p1=.5,k1=.75,b1=.5,n1=.9,n2=.9,k3=.9,b2=.55,c1=.5,b3=.5,e1=.6,dogu=.4,ufuk=.4,gecis=.5,karsi=.6,kg=.5).items(): gur(a,80,1500 if a!='kg' else 420,g)
    for a,g in dict(g1=.45,g2=.3,g3=.45).items(): dalga(a,g)
    dalga('7491',.7); dalga('30223',.5); dalga('1086',.6); dalga('1774',.4); dalga('20341',.4); dalga('1575',.35); dalga('2876',.35)
    for a,d in(('t1',.1),('t1',2.6),('t2',.1),('t2',.8),('t5',.75),('t6',3.9),('t3',.15),('t7',.1),('t7',2.6)): tik(S0[a]+d,S0[a]+d+.95)
    for a in('k1','b1','20061','n1','n2','51542','cok','2876','k3','g1','20341','bati1','dogu','b2','2218','1575','48732','1305','c1','b3','ters','45743','e1'): ek('whooshes/whoosh-fast-soft',S0[a]-.1,.12)
    ek('booms-and-bass/boom-drop-strong',.02,.4); ek('booms-and-bass/boom-hit-soft',w('u0','last')-.02,.4)
    [ek('whooshes/whoosh-fast-soft',S0['cok']+.18*k,.06,1.2+.05*k) for k in range(12)]
    for j in range(2): ek('writing-and-drawing/'+sorted(os.listdir(SK+'/writing-and-drawing'))[0][:-4],S0['d1']+.3+j*1.6,.3)
    ek('everyday-props/props-page-turn',S0['d1']-.05,.3); ek('everyday-props/props-page-turn',S0['d3']+.1,.35)
    ek('booms-and-bass/boom-hit-soft',S0['d2']+2.6,.4); ek('risers-and-fallers/riser-2s-soft',S0['ufuk']-1.8,.36); ek('booms-and-bass/boom-drop-strong',S0['ufuk']+.35,.45); ek('shimmers/shimmer-medium-soft',S0['ufuk']+.35,.24)
    for t in(S0['cizgi']+.9,S0['cizgi']+3.,S0['kay2']+1.6,S0['samoa']+2.6,S0['samoa']+5.): ek('impacts/impact-deep-soft',t,.3)
    [ek('data/data-tick',182.6+(i+1)*.67,.3) for i in range(7)]; ek('data/data-countup-long',97.8,.16); ek('booms-and-bass/boom-hit-soft',w('u4','exactly'),.35); ek('risers-and-fallers/riser-2s-soft',S0['karsi']-.4,.28); ek('booms-and-bass/boom-drop-strong',w('u9','twenty',0,2),.4)
    ek('celebration/celebration-fireworks',S0['45743']+.1,.3)
    for s,n,_ in CAG: ek('mechanical/mechanical-switch-light',s+cagri.BAS,.4,1.2)
    fx=out[:int(tot*sr)]; fx=fx/max(1.,np.abs(fx).max()/.9)
    def muz(p,ss,d): a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',p,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); return a/(np.sqrt((a**2).mean())+1e-9)*.10
    mu=np.zeros(len(fx),np.float32)
    for p,ss,a,b in(('m_DreamsBecomeReal.mp3',0,0,103.5),('m_CrossingtheChasm.mp3',4,102,tot)):
        x=muz(f'{X}/{p}',ss,b-a); s=np.arange(len(x))/sr; x*=np.minimum(1,s/(.05 if a==0 else 1.5)+1e-3)*np.minimum(1,(s[-1]-s)/1.8); k=int(a*sr); n=min(len(x),len(mu)-k); mu[k:k+n]+=x[:n]
    y=mu+fx*.85; y/=max(1.,np.abs(y).max()/.95); sf.write(X+'/yatak.wav',y,sr); q=np.zeros(len(fx),np.float32)
    for u in U: v,r=sf.read(f'{X}/kv/{u}_s.wav',dtype='float32'); v=np.interp(np.arange(0,len(v),r/sr),np.arange(len(v)),v); k=int(B[u]*sr); q[k:k+len(v)]+=v[:len(q)-k]
    sf.write(X+'/vo.wav',q,sr); q=subprocess.run(['/home/user/.ttsvenv/bin/python','/home/user/Filmler/_engine/tools/vo_mix.py','--vo',X+'/vo.wav','--music',X+'/yatak.wav','--dur',str(tot),'--out',X+'/mix.wav','--gap','13'],capture_output=True,text=True,env={**os.environ,'HF_HUB_OFFLINE':'1'}); print(q.returncode,q.stdout[-500:],q.stderr[-300:])
if m=='parca':
    from film_finish import chain
    k0,k1=int(sys.argv[2]),min(N,int(sys.argv[3])); o=sys.argv[4]; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-filter_complex',re.sub(r'vignette=[^\[]*','null',chain(.6)),'-map','[v]','-c:v','libx264','-preset','veryfast','-crf','16','-maxrate','45M','-bufsize','90M','-g','48','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],stdin=subprocess.PIPE)
    for k,f in kareler(k0,k1): p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); print('PARCA',k0,k1,flush=True)
if m=='sure': print(tot,N); [print(a,s,round(e-s,2)) for a,s,e,_ in CZ if e-s>6.4]
