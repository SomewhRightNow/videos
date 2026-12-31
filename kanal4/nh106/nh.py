# nh106 kurgu (1440x2560, 24 kare): nh.py ses | kare t1,t2 | yap | kapak  (IG=1 -> Instagram kopyasi)
import sys,os,re,json,difflib,subprocess,numpy as np,soundfile as sf,cv2
sys.path[:0]=['/home/user/Filmler/kanal4/ball1','/home/user/Filmler/_engine/tools','/home/user/Filmler/kanal4/nh106']
from functools import lru_cache; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import cagri; from metin import K
W,H,F=1440,2560,24; X='/dev/shm/hb'; Z=json.load(open(X+'/kv/nh106_z.json'))['sat']; tot=35.0; N=round(tot*F); IG=os.environ.get('IG')=='1'; m=sys.argv[1]
fn=lru_cache(None)(lambda n,z:ImageFont.truetype('/home/user/Filmler/fonts/'+n,z)); wz=lambda i,k,n=0:[a for q,a,b in Z[i]['w'] if q.lower().startswith(k)][n]
# cekim, kaynak basi, film basi, (yatay odak 0-1)
P=[('t1',0,0),('t2',0,2.33),('30023',1.,4.58,.27),('kalkis',0,6.62),('rota',0,8.2),('7374',2.2,9.92,.5),('4183',.5,11.45,.3),('cok',0,13.4),('samoa',0,17.6),('6909',2.,19.9,.95),('ufuk',0,22.),('cizgi',0,25.25),('gecis',0,28.95),('t3',0,30.45),('45741',9.15,32.2,.78),('t4',0,33.35)]
CZ=[(*p[:3],(P[i+1][2] if i+1<len(P) else tot),p[3] if len(p)>3 else None) for i,p in enumerate(P)]
CAG=(tot-3.1,9.); DUG=dict(dug=('FOLLOW','FOLLOWING'),renk=(0,120,230,255)) if IG else {}; UST='REAL STORIES. EVERY DAY.' if IG else "DON'T MISS THE NEXT ONE"
nr=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
YZ=lambda s:s.replace('twenty twenty-seven','2027').replace('twenty twenty-six','2026').replace('thirty-seven','37').replace('thirty-five','35').replace('fifty minutes','50 minutes')
def kelime():
    o=[]
    for l,z in zip(K['nh106']['s'],Z):
        ds=YZ(l).split(); ww=[]; q=0; w=z['w']                 # sayi okunuslari tek parcaya iner
        for d in ds:
            t={'2027':3,'2026':3,'37':2,'35':2,'50':1}.get(nr(d)); t=t if t else 1
            if q<len(w): ww.append(w[q][1])
            else: ww.append(ww[-1]+.2)
            q+=t
        o+=list(zip(ds,ww))
    R=[]; c=[]
    for i,(x,y) in enumerate(o):
        c.append((x,y)); nx=o[i+1][1] if i+1<len(o) else tot
        if len(c)>=3 or len(' '.join(q[0] for q in c))>13 or x[-1] in '.?!,:' or nx-y>.9: R.append((c,min(nx,y+1.1))); c=[]
    if c: R.append((c,tot))
    return R
KP=kelime()
def goz(im,r=20,a=.8): s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v:int(v*a))); s.alpha_composite(im); return s
def boy(t,f,g,z):
    while f(z).getlength(t)>g: z-=4
    return z
@lru_cache(8)
def altyazi(i,v):
    tx=[re.sub(r'[.,:]+$','',x[0]).upper() for x in KP[i][0]]; f=lambda z:fn('Outfit-Bold.ttf',z); z=boy(' '.join(tx),f,1180,132); im=Image.new('RGBA',(W,z+110),(0,0,0,0)); d=ImageDraw.Draw(im); g=f(z).getlength(' '); x=(W-sum(f(z).getlength(q) for q in tx)-g*(len(tx)-1))/2
    for k,q in enumerate(tx): d.text((x,40),q,font=f(z),fill=(255,196,40,255) if k==v else (255,255,255,255),stroke_width=10,stroke_fill=(8,8,10,255)); x+=f(z).getlength(q)+g
    return np.asarray(goz(im))
@lru_cache(8)
def baslik(S,z0=300,z1=150,ters=False):
    im=Image.new('RGBA',(W,760),(0,0,0,0)); d=ImageDraw.Draw(im); y=30; f=lambda z:fn('BigShoulders-Bold.ttf',z)
    for k,s in enumerate(S): z=boy(s,f,1290,z1 if k else z0); d.text((W/2,y),s,font=f(z),fill=(255,196,40,255) if k and not ters else (143,208,255,255) if k else (255,255,255,255),anchor='ma',stroke_width=13,stroke_fill=(6,6,8,255)); y+=int(z*1.02)
    return np.asarray(goz(im,28,.85))
def koy(k,o,y,al=1.): y=int(y); q=k[max(0,y):y+o.shape[0]]; o=o[max(0,-y):][:q.shape[0]]; a=o[...,3:].astype(np.float32)/255*al; q[:]=(q*(1-a)+o[...,2::-1]*a+.5).astype(np.uint8)
ez=lambda x:1-(1-min(1,max(0,x)))**3
ETI=[(4.62,8.2,('TOKYO','12:50 AM · JAN 1, 2027'),300,150,False),(9.96,13.4,('LOS ANGELES','5:50 PM · DEC 31, 2026'),270,150,True),(wz(2,'thirty')-.05,17.55,('37 FLIGHTS',),330,150,False),(wz(2,'thirty',1)-.05,19.85,('35 MINUTES',),330,150,False)]
GR=(np.clip((np.arange(1500,H)-1500)/260,0,1)*.93)[:,None,None]
def kare(k,f):
    t=k/F; f=f.copy()
    if t<2.33: koy(f,baslik(('LANDS LAST YEAR?',),260),150)
    for a,b,S,z0,z1,te in ETI:
        if a<=t<b: u=min(ez((t-a)/.2),ez((b-t)/.12)); koy(f,baslik(S,z0,z1,te),270+(1-u)*30,u)
    if t>=33.3: g=GR; f[1500:]=(f[1500:]*(1-g*min(1,(t-33.3)/.1))).astype(np.uint8)
    if t>=4.55:
        for i,(c,e) in enumerate(KP):
            if c[0][1]-.03<=t<e: v=max(q for q in range(len(c)) if c[q][1]-.03<=t or q==0); u=ez((t-c[0][1]+.03)/.12); koy(f,altyazi(i,v),1800 if 25.2<t<29 else 1720,min(1,.4+u)); break
    s,n=CAG
    if t>=s: g=cagri.gir(t-s,n); koy(f,np.asarray(cagri.ciz(W,UST,t-s,**DUG)),2030+(1-g)*70,g)
    return f
def oku(ad,ss,n,ox):
    vf=f'fps={F},scale=-2:{H}:flags=lanczos,crop={W}:{H}:(iw-{W})*{ox}:0,unsharp=5:5:.6,eq=contrast=1.06:saturation=.95' if ox is not None else f'scale={W}:{H}:flags=lanczos,unsharp=5:5:.5'
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',f'{X}/v/{ad}.mp4','-an','-vf',vf+',format=bgr24','-frames:v',str(n),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=W*H*3); s=None
    for i in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: s=np.frombuffer(b,np.uint8).reshape(H,W,3)
        elif i<n-2: print('KAYNAK KISA',ad,i,n,flush=True)
        yield s
    p.stdout.close(); p.wait()
def kareler(k0=0,k1=N):
    for ad,g,a,b,ox in CZ:
        u,v=round(a*F),round(b*F); p,q=max(u,k0),min(v,k1)
        if p<q:
            for j,f in enumerate(oku(ad,g+(p-u)/F,q-p,ox)): yield p+j,kare(p+j,f)
if m=='kare':
    I=[]
    for t in map(float,sys.argv[2].split(',')):
        for k,f in kareler(int(t*F),int(t*F)+1): I.append(cv2.resize(f,(405,720),interpolation=cv2.INTER_AREA))
    I+=[I[0]*0]*(-len(I)%6); cv2.imwrite(X+'/k/kurgu.jpg',np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]))
if m=='ses':
    sr=48000; out=np.zeros(int((tot+4)*sr),np.float32); SK='/home/user/Filmler/_sfx/sfx-kit/sounds'; B={c[0]:c[2] for c in CZ}; E={c[0]:c[3] for c in CZ}
    def kat(x,t,g): k=int(max(0,t)*sr); n=min(len(x),len(out)-k); out[k:k+n]+=(x[:n]*g).astype(np.float32)
    def ek(ad,t,g,hiz=1.): a,r=sf.read(f'{SK}/{ad}.wav',dtype='float32',always_2d=True); a=a.mean(1); kat(np.interp(np.arange(0,len(a),r/sr*hiz),np.arange(len(a)),a),t,g)
    def gur(a,b,lo,hi,g,fi=.15,fo=.15,th=1):                   # bant gurultu: motor / ruzgar
        n=int((b-a)*sr); x=np.random.default_rng(th).standard_normal(n); Q=np.fft.rfft(x); fr=np.fft.rfftfreq(n,1/sr); Q*=1/(1+(lo/np.maximum(fr,1))**4)/(1+(fr/hi)**4); x=np.fft.irfft(Q,n); x/=x.std(); s=np.arange(n)/sr; kat(x*np.minimum(1,s/fi)*np.minimum(1,(s[-1]-s)/fo),a,g*.12)
    R=np.random.default_rng(4)
    def tik(a,b,son=None):                                     # yaprak sesleri
        t=a
        while t<b:
            for _ in range(3): n=int(.028*sr); s=np.arange(n)/sr; x=R.standard_normal(n)*np.exp(-s*260)+.6*np.sin(2*np.pi*R.uniform(900,1500)*s)*np.exp(-s*190); kat(x,t+R.uniform(0,.05),R.uniform(.05,.11))
            t+=1/13
        if son: [ek('mechanical/mechanical-switch-light',t0,.34,.9) for t0 in son]
    tik(0,1.45,(.8,1.4)); tik(B['t2'],B['t2']+1.45,(B['t2']+.8,B['t2']+1.4)); tik(B['t3']+.3,B['t3']+1.4,(B['t3']+1.3,)); tik(B['t4'],tot-.02)
    ek('booms-and-bass/boom-drop-strong',.02,.4); ek('booms-and-bass/boom-hit-soft',wz(0,'twenty',1)-.02,.4)
    gur(B['30023'],B['kalkis'],200,900,.12,th=2); gur(B['kalkis'],B['rota'],70,1700,.75,.3,.3,3); gur(B['rota'],B['7374'],120,700,.25,th=4); gur(B['7374'],B['4183'],70,2200,.7,.1,.3,5); gur(B['4183'],B['cok'],150,700,.12,th=6); gur(B['6909'],B['ufuk'],90,600,.5,th=7); gur(B['ufuk'],B['cizgi'],90,800,.42,th=8); gur(B['gecis'],B['t3'],90,1400,.6,.1,.1,9)
    [ek('whooshes/whoosh-fast-soft',B[a]-.1,.14) for a in ('30023','kalkis','rota','7374','samoa','6909','45741')]; [ek('whooshes/whoosh-fast-soft',B['cok']+.18*k,.07,1.2+.05*k) for k in range(9)]
    ek('risers-and-fallers/riser-2s-soft',wz(4,'line')-2.,.36); ek('booms-and-bass/boom-drop-strong',wz(4,'line'),.42); ek('shimmers/shimmer-medium-soft',wz(4,'line'),.24); ek('impacts/impact-deep-soft',B['cizgi']+.9,.3); ek('impacts/impact-deep-soft',B['cizgi']+2.45,.3)
    ek('reverse-whooshes/reverse-whoosh-medium-soft',B['t3']-.5,.3) if os.path.exists(SK+'/reverse-whooshes/reverse-whoosh-medium-soft.wav') else None
    for d in (0,.35,.7): kat(np.random.default_rng(int(d*99)).standard_normal(int(.7*sr))*np.exp(-np.arange(int(.7*sr))/sr*6),B['45741']+.1+d,.09)
    ek('mechanical/mechanical-switch-light',CAG[0]+cagri.BAS,.4,1.2); fx=out[:int(tot*sr)]; fx=fx/max(1.,np.abs(fx).max()/.9)
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',os.environ.get('MB','0'),'-t',str(tot),'-i',X+'/muz.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32); mu=np.zeros(len(fx),np.float32); mu[:len(a)]=a[:len(fx)]; mu*=.10/(np.sqrt((mu**2).mean())+1e-9); y=mu+fx*.85; y/=max(1.,np.abs(y).max()/.95); sf.write(X+'/yatak.wav',y,sr)
    v,r=sf.read(X+'/kv/nh106_s.wav',dtype='float32'); v=np.interp(np.arange(0,len(v),r/sr),np.arange(len(v)),v); q=np.zeros(len(fx),np.float32); q[:len(v)]=v[:len(q)]; sf.write(X+'/vo.wav',q,sr)
    q=subprocess.run(['/home/user/.ttsvenv/bin/python','/home/user/Filmler/_engine/tools/vo_mix.py','--vo',X+'/vo.wav','--music',X+'/yatak.wav','--dur',str(tot),'--out',X+'/mix.wav','--gap','13'],capture_output=True,text=True); print(q.returncode,q.stdout[-500:],q.stderr[-300:])
if m=='yap':
    from film_finish import chain
    v=f'{X}/nh106{"_ig" if IG else ""}.mp4'; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',X+'/mix.wav','-filter_complex',re.sub(r'vignette=[^\[]*','null',chain(.6)),'-map','[v]','-map','1:a','-c:v','libx264','-preset','fast','-crf','16','-maxrate','45M','-bufsize','90M','-g','48','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-ar','48000','-t',str(tot),'-movflags','+faststart',v],stdin=subprocess.PIPE)
    for k,f in kareler(): p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); print('BITTI',v,N)
if m=='kapak':
    f=cv2.resize(cv2.imread(X+'/k/kapak.png'),(W,H),interpolation=cv2.INTER_LANCZOS4); koy(f,baslik(('LANDS LAST YEAR?',),260),150); cv2.imwrite(X+'/kapak_nh106.jpg',cv2.resize(f,(1080,1920),interpolation=cv2.INTER_AREA),[1,93])
