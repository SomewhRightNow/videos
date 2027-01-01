# gunluk kisa kurgusu (1440x2560, 24 kare/sn): kurgu.py ses | kare t1,t2 | yap | kapak    (IG=1 -> Instagram kopyasi)
import sys,os,re,json,difflib,subprocess,numpy as np,soundfile as sf,cv2
sys.path[:0]=['/home/user/Filmler/kanal4/gun01','/home/user/Filmler/kanal4/ball1','/home/user/Filmler/_engine/tools']; from functools import lru_cache; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import cagri
from metin import K as _K; AD='ikiz'; K=_K[AD]; G='/dev/shm/gun01'; W,H,F=1440,2560,24; FD='/home/user/Filmler/fonts/'; fn=lru_cache(None)(lambda n,z:ImageFont.truetype(FD+n,z)); cv2.setNumThreads(2)
m=sys.argv[1]; IG=os.environ.get('IG')=='1'; Z=json.load(open(f'{G}/kv/{AD}_z.json'))['sat']; tot=30.2; N=round(tot*F); KV=f'{G}/{AD}'; O=f'{G}/cikti'; os.makedirs(O,exist_ok=True); SR=48000
# (sahne, giris sn, bas, yatay merkez) ; 'bol' = bolunmus ekran ; rakam = Mixkit
C=[('bol',0,0,0),('p0',0,2.45,0),('27345',20.6,4.46,.58),('24876',6.9,5.75,.36),('47899',.25,7.58,.42),('c1',0,8.60,0),('25488',18.3,10.32,.70),('c2',0,11.95,0),('p1',0,14.15,0),('p2',0,16.52,0),('22238',3.,18.62,.50),('28893',0.5,20.41,.33),('3132',1.,21.69,.5),('38815',9.35,23.62,.42),('c3',0,25.31,0),('bol',tot-28.02,28.02,0)]
CZ=[(a,g,b,(C[i+1][2] if i+1<len(C) else tot),x) for i,(a,g,b,x) in enumerate(C)]
CAG=(tot-3.1,9.); DUG=dict(dug=('FOLLOW','FOLLOWING'),renk=(0,120,230,255)) if IG else {}; UST='MORE TRUE STORIES'
nr=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def kelime():
    o=[]
    for l,z in zip(K['s'],Z):
        ds=l.split(); ww=z['w']; tm=[None]*len(ds)
        for q in difflib.SequenceMatcher(None,[nr(x).split('-')[0] for x in ds],[nr(x[0]) for x in ww],autojunk=False).get_matching_blocks():
            for i in range(q.size): tm[q.a+i]=ww[q.b+i][1]
        for q,x in enumerate(ds):                                # tireli sozcuk (thirty-nine) ilk parcasiyla eslesir
            if tm[q] is None and '-' in x:
                p0=tm[q-1] if q else -1; c=[a for w,a,b in ww if w==nr(x.split('-')[0]) and a>(p0 or -1)]; tm[q]=c[0] if c else None
        for q in range(len(tm)):
            if tm[q] is None:
                j=next((j for j in range(q,len(tm)) if tm[j] is not None),None); e=tm[j] if j is not None else z['b']; p=tm[q-1] if q else z['a']; tm[q]=p+(e-p)/((j-q if j is not None else len(tm)-q)+1) if q else z['a']
        o+=list(zip(ds,tm))
    P=[]; c=[]
    for i,(x,y) in enumerate(o):
        c.append((x,y)); nx=o[i+1][1] if i+1<len(o) else tot
        if len(c)<4 and i+1<len(o) and len(re.sub(r'\W','',o[i+1][0]))<4 and o[i+1][0][-1] in '.?!,' and x[-1] not in '.?!,:': continue
        if len(c)>=3 or len(' '.join(q[0] for q in c))>13 or x[-1] in '.?!,:' or nx-y>.9: P.append((c,min(nx,y+1.1))); c=[]
    if c: P.append((c,tot))
    return P
KP=kelime()
def goz(im,r=20,a=.8): s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v:int(v*a))); s.alpha_composite(im); return s
def boy(t,f,g,z):
    while f(z).getlength(t)>g: z-=4
    return z
@lru_cache(6)
def altyazi(i,v):
    c=KP[i][0]; tx=[re.sub(r'[.,:]+$','',x[0]).upper().replace('A.M','AM') for x in c]; f=lambda z:fn('Outfit-Bold.ttf',z); z=boy(' '.join(tx),f,1180,132); im=Image.new('RGBA',(W,z+110),(0,0,0,0)); d=ImageDraw.Draw(im); g=f(z).getlength(' '); x=(W-sum(f(z).getlength(q) for q in tx)-g*(len(tx)-1))/2
    for k,q in enumerate(tx): d.text((x,40),q,font=f(z),fill=(255,196,40,255) if k==v else (255,255,255,255),stroke_width=10,stroke_fill=(8,8,10,255)); x+=f(z).getlength(q)+g
    return np.asarray(goz(im))
@lru_cache(8)
def dev(S,z0=300,renk=(255,255,255,255),ikinci=(255,196,40,255)):
    f=lambda z:fn('BigShoulders-Bold.ttf',z); im=Image.new('RGBA',(W,int(z0*len(S)*.95)+130),(0,0,0,0)); d=ImageDraw.Draw(im); y=40
    for k,s in enumerate(S): z=boy(s,f,1270,z0); d.text((W/2,y),s,font=f(z),fill=renk if not k else ikinci,anchor='ma',stroke_width=16,stroke_fill=(6,6,8,255)); y+=int(z*.92)
    return np.asarray(goz(im,28,.85))
@lru_cache(4)
def etiket(t): f=fn('Outfit-Bold.ttf',46); im=Image.new('RGBA',(W,110),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((W/2,50),t,font=f,fill=(255,255,255,235),anchor='mm',stroke_width=4,stroke_fill=(8,8,10,220)); return np.asarray(goz(im,14,.7))
@lru_cache(2)
def rozet():                                                     # altin 'OLDER' rozeti
    w,h=720,270; im=Image.new('RGBA',(w+120,h+120),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle([60,60,60+w,60+h],54,fill=(255,190,30,255),outline=(255,255,255,255),width=10); d.text((60+w/2,60+h/2-6),'OLDER',font=fn('BigShoulders-Bold.ttf',250),fill=(18,14,6,255),anchor='mm'); return goz(im,24,.9)
def koy(k,o,y,al=1.,x=0):
    y=int(y); x=int(x); y0=max(0,y); o=o[y0-y:]; q=k[y0:y0+o.shape[0]]; o=o[:q.shape[0]]; x0=max(0,x); o=o[:,x0-x:]; q=q[:,x0:x0+o.shape[1]]; o=o[:,:q.shape[1]]; a=o[...,3:].astype(np.float32)/255*al; q[:]=(q*(1-a)+o[...,2::-1]*a+.5).astype(np.uint8)
ez=lambda x:1-(1-min(1,max(0,x)))**3; yum=lambda x:(lambda u:u*u*(3-2*u))(min(1,max(0,x)))
def konum(t):                                                    # rozet 0=ust 1=alt ; basta ustten alta, sonda alttan uste (dongu)
    return yum((t-.22)/.45) if t<10 else 1-yum((t-(tot-.62))/.42)
wz=lambda i,k,n=0:[a for q,a,b in Z[i]['w'] if q.startswith(k)][n]
ETI=[(wz(2,'one'),wz(2,'one')+1.5,('1:39 AM',)),(wz(3,'ten'),14.15,('2:10 AM?',)),(wz(5,'twenty'),wz(5,'before')+.2,('29 MIN EARLIER',)),(wz(7,'november'),23.55,('NOVEMBER',)),(wz(8,'one')-.05,28.0,('1:00 AM AGAIN',))]
def bol(f,t):
    f[H//2-7:H//2+7]=(30,190,255); koy(f,dev(('BORN 1ST',),230),150); koy(f,dev(('BORN 2ND',),230),1300)
    u=konum(t); sk=1+.10*np.sin(np.pi*u); r=rozet().resize((int(840*sk),int(390*sk)),Image.BICUBIC).rotate(16*np.sin(np.pi*u)*(1 if t<10 else -1),resample=Image.BICUBIC,expand=True); c=580+1160*u; koy(f,np.asarray(r),c-r.size[1]/2,1.,(W-r.size[0])/2+220*np.sin(np.pi*u))
def kare(k,f,ad):
    t=k/F; f=f.copy()
    if ad=='bol': bol(f,t)
    for a,b,S in ETI:
        if a-.05<=t<b: u=min(ez((t-a+.05)/.18),ez((b-t)/.15)); koy(f,dev(S,300 if len(S)==1 else 250),300+(1-u)*30,u)
    if t>=2.45:
        for i,(c,e) in enumerate(KP):
            if c[0][1]-.03<=t<e: v=max(q for q in range(len(c)) if c[q][1]-.03<=t or q==0); u=ez((t-c[0][1]+.03)/.12); koy(f,altyazi(i,v),(1690 if ad not in ('bol','c1','c2','c3','p2') else 1960)+(1-u)*26,min(1,.4+u)); break
    if 2.6<=t<4.4: koy(f,etiket('TRUE STORY · 3D RECREATION'),330,.9*min(1,(t-2.6)/.3,(4.4-t)/.3))
    if 4.55<=t<7.5: koy(f,etiket('TRUE STORY · ILLUSTRATIVE FOOTAGE'),330,.9*min(1,(t-4.55)/.3,(7.5-t)/.3))
    s,n=CAG
    if t>=28.02: g=cagri.gir(t-28.02,n); koy(f,np.asarray(cagri.ciz(W,UST,t-28.02,o=.95,**DUG)),690+(1-g)*60,g*(1-yum((t-(tot-.75))/.2)))
    return f
def akis(f,ss,vf,w,h,n,filt=''):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',f,'-an','-vf',vf+',format=bgr24','-frames:v',str(n),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=w*h*3); s=None
    for i in range(n):
        b=p.stdout.read(w*h*3); s=np.frombuffer(b,np.uint8).reshape(h,w,3) if len(b)==w*h*3 else s; assert s is not None,(f,ss); yield s
    p.stdout.close(); p.wait()
def klip(i,ss,n,w,h,cx,ek='eq=contrast=1.04:saturation=.92'): yield from akis(f'{G}/v/{i}.mp4',ss,f"fps={F},scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}:(iw-{w})*{cx}:0,unsharp=5:5:.6,{ek}",w,h,n)
def oku(ad,ss,n,cx):
    if ad=='bol':
        a=klip('14470',1.+ss,n,W,H//2,.40); b=klip('14269',9.+ss,n,W,H//2,.25)
        for x,y in zip(a,b): yield np.vstack([x,y])
    elif ad=='38815':                                            # yatay saat: tam en, siyah zemin
        for no,x in enumerate(akis(f'{G}/v/{ad}.mp4',ss,f'fps={F},scale=1440:810:flags=lanczos,unsharp=5:5:.6',W,810,n)):
            y=np.zeros((H,W,3),np.uint8)+np.uint8([12,14,18]); q=x.astype(np.float32); q[597:700,:125]=q[597:700,420:545]; q[618:700,1215:]=q[618:700,985:1210] if ss+no/F>10.72 else q[618:700,1215:]; g=np.ones((810,1,1),np.float32); g[:140,0,0]=np.linspace(0,1,140); g[655:695,0,0]=np.linspace(1,0,40); g[695:]=0; y[790:1600]=(q*g+y[790:1600]*(1-g)).astype(np.uint8); yield y
    elif ad=='27345':                                            # pembe bileklik -> mavi (videoda iki erkek kardes)
        for x in klip(ad,ss,n,W,H,cx):
            h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV); a=((h[...,0]>152)&(h[...,1]>48)).astype(np.float32); a=cv2.GaussianBlur(a,(0,0),3)[...,None]; z=h.copy(); z[...,0]=104; z=cv2.cvtColor(z,cv2.COLOR_HSV2BGR); yield (x*(1-a)+z*a).astype(np.uint8)
    elif ad.isdigit(): yield from klip(ad,ss,n,W,H,cx,'eq=contrast=1.06:saturation=.9:brightness=-.02' if ad!='24876' else 'eq=contrast=1.08:saturation=.75')
    else:
        q=sorted(x for x in os.listdir(f'{G}/s/{ad}') if x.endswith('.png')); k=round(ss*F)
        for i in range(n):
            j=min(k+i,len(q)-1); x=cv2.imread(f'{G}/s/{ad}/{q[j]}'); x=cv2.resize(x,(W,H),interpolation=cv2.INTER_LANCZOS4); yield cv2.addWeighted(x,1.5,cv2.GaussianBlur(x,(5,5),0),-.5,0)
def kareler(k0=0,k1=N):
    for ad,g,a,b,cx in CZ:
        u,v=round(a*F),round(b*F); p,q=max(u,k0),min(v,k1)
        if p<q:
            for j,f in enumerate(oku(ad,g+(p-u)/F,q-p,cx)): yield p+j,kare(p+j,f,ad)
if m=='kare':
    for t in map(float,sys.argv[2].split(',')):
        for k,f in kareler(int(t*F),int(t*F)+1): cv2.imwrite(f'{G}/t/k_{t:g}.jpg',f)
if m=='yap':
    from film_finish import chain
    v=f'{O}/{AD}{"_ig" if IG else ""}.mp4'; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',KV+'.wav','-filter_complex',re.sub(r'vignette=[^\[]*','null',chain(.8)),'-map','[v]','-map','1:a','-c:v','libx264','-preset','medium','-crf','16','-maxrate','45M','-bufsize','90M','-g','48','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',v+'.t.mp4'],stdin=subprocess.PIPE)
    for k,f in kareler(): p.stdin.write(f.tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(v+'.t.mp4',v); print('KISA',v,N)
if m=='ses':
    n=int(tot*SR); out=np.zeros(n+6*SR,np.float32); SX='/home/user/Filmler/_sfx/sfx-kit/sounds'; B={}; [B.setdefault(a,b) for a,g,b,e,x in CZ]
    def ek(ad,t,g=.4,hiz=1.):
        a,r=sf.read(f'{SX}/{ad}.wav',dtype='float32',always_2d=True); a=a.mean(1); a=np.interp(np.arange(0,len(a),r/SR*hiz),np.arange(len(a)),a).astype(np.float32); k=int(max(0,t)*SR); q=min(len(a),len(out)-k); out[k:k+q]+=a[:q]*g
    def tik(t,g=.3,f=2600):                                      # saat tiki
        s=np.arange(int(.05*SR))/SR; x=(np.sin(2*np.pi*f*s)*np.exp(-s*190)+.6*np.sin(2*np.pi*f*.43*s)*np.exp(-s*120)).astype(np.float32); k=int(t*SR); out[k:k+len(x)]+=x*g
    for a,g,b,e,x in CZ[1:]: ek('whooshes/whoosh-fast-soft',b-.10,.12)
    ek('booms-and-bass/boom-drop-strong',.02,.44); ek('whooshes/whoosh-slow-medium',.18,.30); ek('impacts/impact-deep-firm',.66,.42); ek('booms-and-bass/boom-hit-soft',wz(0,'why'),.3)
    [tik(B['p0']+.45+.085*i,.22,1500) for i in range(7)]; [tik(B['c1']+.25+i*.5,.3) for i in range(3)]; ek('impacts/impact-deep-soft',wz(2,'one'),.36)
    [tik(B['c2']+.15+1.65*(i/22)**.9,.16+.08*(i%2)) for i in range(23)]; ek('impacts/impact-deep-firm',wz(3,'ten'),.32); [tik(B['p1']+1.30+.085*i,.30,1500) for i in range(6)]; ek('booms-and-bass/boom-drop-soft',wz(4,'one'),.42)
    [tik(B['p2']+.15+.085*i,.2,1500) for i in range(6)]; ek('booms-and-bass/boom-hit-soft',wz(5,'twenty'),.4); ek('booms-and-bass/bass-rumble-short',B['28893'],.34); [tik(B['28893']+.15+i*.5,.34) for i in range(2)]; ek('risers-and-fallers/riser-2s-soft',B['38815']-.35,.30)
    ek('foley/foley-wood-touch',B['38815']+10.70-9.35,.7,1.6); tik(B['38815']+10.72-9.35,.5,1100); ek('reverse-whooshes/reverse-whoosh-medium-strong',B['c3']-.1,.30); [tik(B['c3']+.12+1.63*i/26,.22) for i in range(27)]; ek('booms-and-bass/boom-drop-strong',wz(8,'one'),.55); ek('impacts/impact-heavy-hard',wz(8,'one'),.26)
    ek('whooshes/whoosh-slow-medium',tot-.62,.26); ek('mechanical/mechanical-switch-light',28.02+cagri.BAS,.4,1.2)
    fx=out[:n]; fx=fx/max(1.,np.abs(fx).max()/.92); a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',os.environ.get('MSS','4'),'-t',str(tot),'-i',f'{G}/muz.mp3','-ac','1','-ar',str(SR),'-af','acompressor=threshold=-26dB:ratio=2.2:attack=30:release=400','-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); a/=np.sqrt((a**2).mean())+1e-9; mus=np.zeros(n,np.float32); mus[:min(n,len(a))]=a[:n]*.10; e=int(.2*SR); mus[:e]*=np.linspace(0,1,e); mus[-e:]*=np.linspace(1,.2,e)
    y=mus+fx*.85; y/=max(1.,np.abs(y).max()/.95); sf.write(KV+'_yatak.wav',y,SR); vo,r=sf.read(f'{G}/kv/{AD}_s.wav',dtype='float32'); vo=vo.mean(1) if vo.ndim>1 else vo; vo=np.interp(np.arange(0,len(vo),r/SR),np.arange(len(vo)),vo).astype(np.float32); v=np.zeros(n,np.float32); v[:min(n,len(vo))]=vo[:n]; sf.write(KV+'_vo.wav',v,SR)
    q=subprocess.run(['/home/user/.ttsvenv/bin/python','/home/user/Filmler/_engine/tools/vo_mix.py','--vo',KV+'_vo.wav','--music',KV+'_yatak.wav','--dur',f'{tot:.3f}','--out',KV+'.wav','--gap','13'],capture_output=True,text=True); print(q.returncode,q.stdout[-420:],q.stderr[-300:])
if m=='kapak':
    f=next(oku('bol',.2,1,0)).copy(); f=cv2.convertScaleAbs(f,alpha=1.05,beta=4); f[H//2-7:H//2+7]=(30,190,255); koy(f,dev(('BORN 1ST',),260),200); koy(f,dev(('BORN 2ND',),260),1310); r=rozet(); r=r.resize((int(r.size[0]*1.2),int(r.size[1]*1.2)),Image.BICUBIC).rotate(-7,resample=Image.BICUBIC,expand=True); koy(f,np.asarray(r),1830-r.size[1]/2,1.,(W-r.size[0])/2); cv2.imwrite(f'{O}/{AD}_kapak.jpg',cv2.resize(f,(1080,1920),interpolation=cv2.INTER_AREA),[1,93])
