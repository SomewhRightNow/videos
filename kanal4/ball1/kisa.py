# ball1 dikey kisa videolar (1440x2560, 24 kare/sn): dikey cizilen 3D sahneler (/dev/shm/ball/sd) + ana filmin sesi zaman araligiyla + kelime altyazi
# kisa.py <dugum|tabela> ses | kare t1,t2 | yap | kapak   -> /dev/shm/ball/cikti/kisa_<ad>.mp4
import sys,os,re,json,difflib,subprocess,numpy as np,soundfile as sf,cv2
sys.path[:0]=['/home/user/Filmler/kanal4/ball1','/home/user/Filmler/_engine/tools']; from PIL import Image,ImageDraw,ImageFont,ImageFilter; from functools import lru_cache
from plan_kisa import cekim; L=json.load(open('/home/user/Filmler/kanal4/ball1/lines_kisa.json')); import dik; from film import MK,V
cv2.setNumThreads(2); W,H,F=1440,2560,24; O='/dev/shm/ball/cikti'; os.makedirs(O,exist_ok=True); FD='/home/user/Filmler/fonts/'; fn=lru_cache(None)(lambda n,z:ImageFont.truetype(FD+n,z)); Z=json.load(open('/dev/shm/ball/zaman_kisa.json'))['sat']
BAS={'dugum':(('HOW DO YOU','CLOSE THIS?'),'YOU CAN\'T','Comfortable_Mystery',24.),'tabela':(('WHAT\'S WRONG','WITH THIS SIGN?'),'AND IT\'S ON EVERY SIGN','Mesmerize',6.)}
SONY={'dugum':'FULL STORY ON THE CHANNEL','tabela':'FULL STORY ON THE CHANNEL'}; KUY=1.5
IG=os.environ.get('IG')=='1'; UST='FULL FILM TODAY ON YOUTUBE' if IG else 'FULL FILM TODAY ON THE CHANNEL'; DUG=dict(dug=('FOLLOW','FOLLOWING'),renk=(0,120,230,255)) if IG else {}
import cagri; CAG={'dugum':[(13.95,2.85),(40.25,3.7)],'tabela':[(32.3,4.0)]}   # abone cagrisi: soru en acikken (basla, sure)
AD=sys.argv[1]; R=dik.KISA[AD]; C=cekim()
# tabela (29.12 'videoyu merakla ac'): T = ek/tabela_7.wav (yeni acilis sesi), E = eski saat. (kaynak, bas, son, sonuna sessizlik, [(sahne,tur,giris,sure)..])
TB=[('T',0,8.30,.75,[('d4','s',1.,3.2),(42355,'m',0,3.45),('d4','s',4.2,2.4)]),('T',8.30,14.72,.10,[('d4c','s',0,6.52)]),('E',53.45,64.3,0,[('d2','s',.35,10.85)]),('E',64.4,70.3,0,[('d3','s',.3,5.9)]),('T',14.90,16.87,.25,[('d4','s',6.65,2.22)]),('E',83.80,91.6,0,[('d4b','s',0,7.8)])]
tot=(sum(b-a+s for _,a,b,s,_ in TB) if AD=='tabela' else sum(q[1]-q[0] for q in R))+KUY; N=round(tot*F)
def cizelge():
    o=[]; t=0
    for q in (TB if AD=='tabela' else R):
        for ad,tur,g,n in (q[4] if AD=='tabela' else dik.parcalar(*q)): o.append([t,t+n,ad,g,tur]); t+=n
    o[-1][1]=tot; return o
CZ=cizelge()
from leke import sil; from kenar import pur,PUR
def kaynak_oku(ad,ss,n,tur):
    w,h=(720,1280) if tur=='s' else (W,H)
    if tur=='s': f=f'/dev/shm/ball/sd/{ad}.mp4'; vf=''
    else: g=MK[ad]; f=f'{V}/{ad}.mp4'; ss+=g[0]; vf=f"crop=ih*9/16:ih:(iw-ih*9/16)*{g[1]}:0,eq=gamma={g[4]}:saturation={g[5]},"
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',f,'-an','-vf',vf+f'fps={F},scale={w}:{h}:flags=lanczos,format=bgr24','-frames:v',str(n),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=w*h*3); s=None
    for i in range(n):
        b=p.stdout.read(w*h*3)
        if len(b)==w*h*3:
            s=np.frombuffer(b,np.uint8).reshape(h,w,3)
            if tur=='s': s=sil(s,18); s=pur(s) if ad in PUR else s; s=cv2.resize(s,(W,H),interpolation=cv2.INTER_LANCZOS4); s=cv2.addWeighted(s,1.55,cv2.GaussianBlur(s,(5,5),0),-.55,0)
        if s is None: raise SystemExit(f'KARE YOK {ad}')
        yield s
    p.stdout.close(); p.wait()
def kelime():                                                   # yazili metin + kelime zamani -> 1-3 kelimelik parcalar
    nr=lambda s:re.sub(r'[^a-z0-9]','',s.lower()); o=[]; t=0
    for a,b,k,sus in ([(a,b,x=='T',s) for x,a,b,s,_ in TB] if AD=='tabela' else [(q[0],q[1],len(q)>2,0) for q in R]):
        for l,z in (zip(KL,KZ) if k else zip(L,Z)):
            if z['b']<a+.4 or z['a']>b-.6: continue
            ds=l[1].split(); ww=z['w']; tm=[None]*len(ds)
            for m in difflib.SequenceMatcher(None,[nr(x) for x in ds],[nr(x[0]) for x in ww],autojunk=False).get_matching_blocks():
                for q in range(m.size): tm[m.a+q]=ww[m.b+q][1]
            for q in range(len(tm)):
                if tm[q] is None:
                    j=next((j for j in range(q,len(tm)) if tm[j] is not None),None); e=tm[j] if j is not None else z['b']; p=tm[q-1] if q else z['a']; tm[q]=p+(e-p)/((j-q if j is not None else len(tm)-q)+1)
            for x,y in zip(ds,tm):
                if a-(.1 if AD=='tabela' else .62)<=y<b-.05: o.append((x,max(t,t+y-a)))
        t+=b-a+sus
    P=[]; c=[]
    for i,(x,y) in enumerate(o):
        c.append((x,y)); nx=o[i+1][1] if i+1<len(o) else tot-KUY+.1
        if len(c)<4 and i+1<len(o) and len(o[i+1][0])<4 and o[i+1][0][-1] in '.?!' and x[-1] not in '.?!,:': continue   # 'can you see it?' bolunmesin
        if len(c)>=3 or len(' '.join(q[0] for q in c))>13 or x[-1] in '.?!,:' or nx-y>.9: P.append((c,min(nx,y+1.1))); c=[]
    return P
KL=[(0,x) for x in ("This is the view from inside a football. One hole left. And somebody out there has to sew it shut.","But a ball like this is sewn from the inside, so their hands are on the wrong side.","And yet, they do it. And once it's closed, you will never find the place.")]; KZ=json.load(open('/dev/shm/ball/zaman_k.json'))['sat'][:3]
if AD=='tabela':                                                # yeni acilis sesinin kelime zamanlari (kz.py ciktisi)
    import ek_vo; KL=ek_vo.B['tabela']; W7=json.load(open('/home/user/Filmler/kanal4/ball1/tabela7.json')); KZ=[dict(a=q[0][1],b=q[-1][2],w=q) for q in W7]
KP=kelime()
def goz(im,r=20,a=.8): s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v:int(v*a))); s.alpha_composite(im); return s
def boy(t,f,g,z):
    while f(z).getlength(t)>g: z-=4
    return z
@lru_cache(6)
def altyazi(i,v):
    c=KP[i][0]; tx=[re.sub(r'[.,:]+$','',x[0]).upper() for x in c]; f=lambda z:fn('Outfit-Bold.ttf',z); z=boy(' '.join(tx),f,1180,132); im=Image.new('RGBA',(W,z+110),(0,0,0,0)); d=ImageDraw.Draw(im); g=f(z).getlength(' '); x=(W-sum(f(z).getlength(q) for q in tx)-g*(len(tx)-1))/2
    for k,q in enumerate(tx): d.text((x,40),q,font=f(z),fill=(255,196,40,255) if k==v else (255,255,255,255),stroke_width=10,stroke_fill=(8,8,10,255)); x+=f(z).getlength(q)+g
    return np.asarray(goz(im))
@lru_cache(4)
def baslik(ad):
    S,a,_,_=BAS[ad]; f=lambda z:fn('BigShoulders-Bold.ttf',z); im=Image.new('RGBA',(W,900),(0,0,0,0)); d=ImageDraw.Draw(im); y=40
    for k,s in enumerate(S): z=boy(s,f,1270,330); d.text((W/2,y),s,font=f(z),fill=(255,255,255,255) if k==0 else (255,196,40,255),anchor='ma',stroke_width=16,stroke_fill=(6,6,8,255)); y+=int(z*.92)
    return np.asarray(goz(im,28,.85))
@lru_cache(2)
def son(ad):
    s=SONY[ad]; f=fn('Outfit-Bold.ttf',62); w=int(f.getlength(s))+150; im=Image.new('RGBA',(W,190),(0,0,0,0)); d=ImageDraw.Draw(im); x=(W-w)//2; d.rounded_rectangle([x,30,x+w,150],60,fill=(255,255,255,245)); d.polygon([(x+42,66),(x+42,114),(x+82,90)],fill=(220,30,30,255)); d.text((x+104,90),s,font=f,fill=(12,12,14,255),anchor='lm'); return np.asarray(goz(im,16,.6))
def koy(k,o,y,al=1.,dy=0):
    y=int(y+dy); q=k[y:y+o.shape[0]]; a=o[...,3:].astype(np.float32)/255*al; q[:]=(q*(1-a)+o[...,2::-1]*a+.5).astype(np.uint8)
ez=lambda x:1-(1-min(1,max(0,x)))**3
def kare(k,f):
    t=k/F; f=f.copy()
    if t<2.5: koy(f,baslik(AD),235,1. if t<2.2 else max(0,1-(t-2.2)/.3))
    for i,(c,e) in enumerate(KP):
        if c[0][1]-.03<=t<e and t>=(2.5 if AD=='dugum' else 2.5):
            v=max(q for q in range(len(c)) if c[q][1]-.03<=t or q==0); u=ez((t-c[0][1]+.03)/.12); koy(f,altyazi(i,v),1640,min(1,.4+u),(1-u)*26); break
    for s,n in CAG[AD]:
        if s<=t<s+n: g=cagri.gir(t-s,n); koy(f,np.asarray(cagri.ciz(W,UST,t-s,**DUG)),300,g,(1-g)*-70)
    s=tot-KUY-.95
    if t>=s: g=cagri.gir(t-s,99); koy(f,np.asarray(cagri.ciz(W,UST,t-s,sari="DON'T MISS IT",**DUG)),270,g,(1-g)*-70)
    return f
def kareler(k0=0,k1=N):
    for a,b,ad,ss,tur in CZ:
        u,v=round(a*F),round(b*F); p,q=max(u,k0),min(v,k1)
        if p<q:
            for j,f in enumerate(kaynak_oku(ad,ss+(p-u)/F,q-p,tur)): yield p+j,kare(p+j,f)
m=sys.argv[2]
if m=='ses':
    vo,sr=sf.read('/dev/shm/ball/vo.wav'); fx,s2=sf.read('/dev/shm/ball/fx_kisa.wav'); assert sr==s2,(sr,s2); vo=vo if vo.ndim>1 else np.stack([vo]*2,1); fx=fx if fx.ndim>1 else np.stack([fx]*2,1); A=[];B=[]
    vk,_=sf.read('/dev/shm/ball/vo_k.wav'); fk,_=sf.read('/dev/shm/ball/fx.wav'); assert _==sr; vk=vk if vk.ndim>1 else np.stack([vk]*2,1); fk=fk if fk.ndim>1 else np.stack([fk]*2,1)
    for a,b,*k in ([] if AD=='tabela' else R):
        for S_,D_ in ((vk if k else vo,A),(fk if k else fx,B)): q=S_[int(a*sr):int(a*sr)+round((b-a)*sr)].copy(); n=int(.012*sr); q[:n]*=np.linspace(0,1,n)[:,None]; q[-n:]*=np.linspace(1,0,n)[:,None]; D_.append(q)
    if AD=='tabela':                                            # T: yeni ses + levha ortam sesi (71.62'den) ; saha klibine 79.0'in sesi
        vt,s7=sf.read('/dev/shm/ball/ek/tabela_7.wav'); vt=np.interp(np.arange(int(len(vt)*sr/s7))*s7/sr,np.arange(len(vt)),vt); g_=lambda x:np.sqrt((x[abs(x)>.02]**2).mean()); vt*=g_(vo[int(53.5*sr):int(70*sr),0])/g_(vt); vt=np.stack([vt]*2,1); kp=lambda q,m=.012:(q.__setitem__(slice(0,int(m*sr)),q[:int(m*sr)]*np.linspace(0,1,int(m*sr))[:,None]),q.__setitem__(slice(-int(m*sr),None),q[-int(m*sr):]*np.linspace(1,0,int(m*sr))[:,None]),q)[2]
        for x,a,b,s,SH in TB:
            q=(vt if x=='T' else vo)[int(a*sr):int(a*sr)+round((b-a)*sr)].copy(); A.append(np.concatenate([kp(q),np.zeros((round(s*sr),2))]))
            if x=='E': B.append(kp(fx[int(a*sr):int(a*sr)+round((b-a)*sr)].copy(),.03))
            else:
                for i,(c,_,g,m) in enumerate(SH): z0=79.0 if c==42355 else 71.62+(g if i else 0); B.append(kp(fx[int(z0*sr):int(z0*sr)+round(m*sr)].copy(),.06))
    n=int(tot*sr); vo=np.zeros((n,2)); fx=np.zeros((n,2)); a=np.concatenate(A)[:n]; b=np.concatenate(B)[:n]; vo[:len(a)]=a; fx[:len(b)]=b; ad,ss=BAS[AD][2:]; import glob; ck,s3=sf.read('/home/user/Filmler/_sfx/sfx-kit/sounds/interface/click-button-medium.wav'); ck=ck.mean(1) if ck.ndim>1 else ck; ck=np.interp(np.arange(int(len(ck)*sr/s3))*s3/sr,np.arange(len(ck)),ck); ck=ck/abs(ck).max()*.34
    for s in [q[0] for q in CAG[AD]]+[tot-KUY-.95]: j=int((s+cagri.BAS)*sr); e=ck[:max(0,n-j)]; fx[j:j+len(e)]+=e[:,None]
    g=glob.glob(f'/dev/shm/ball/muz/{ad}*')[0]
    mz=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(tot),'-i',g,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)[:n].astype(np.float64); y=np.zeros((n,2)); y[:len(mz)]=mz; k=int(1.2*sr); y[-k:]*=np.linspace(1,0,k)[:,None]; y*=.10/max(1e-6,np.sqrt((y**2).mean())); y+=fx*.8
    sf.write(f'/dev/shm/ball/ks_{AD}_vo.wav',vo,sr); sf.write(f'/dev/shm/ball/ks_{AD}_yatak.wav',y/max(1,abs(y).max()),sr)
    r=subprocess.run(['python3','/home/user/Filmler/_engine/tools/vo_mix.py','--vo',f'/dev/shm/ball/ks_{AD}_vo.wav','--music',f'/dev/shm/ball/ks_{AD}_yatak.wav','--dur',f'{tot:.3f}','--out',f'/dev/shm/ball/ks_{AD}.wav','--gap','14'],capture_output=True,text=True); print(AD,round(tot,2),r.stdout[-200:],r.stderr[-300:])
if m=='kare':
    for t in map(float,sys.argv[3].split(',')):
        for k,f in kareler(int(t*F),int(t*F)+1): cv2.imwrite(f'/dev/shm/ball/k/ks_{AD}_{t:g}.jpg',f)
if m=='yap':
    from film_finish import chain
    v=f'{O}/kisa_{AD}{"_ig" if IG else ""}.mp4'; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',f'/dev/shm/ball/ks_{AD}.wav','-filter_complex',re.sub(r'vignette=[^\[]*','null',chain(.8)),'-map','[v]','-map','1:a','-c:v','libx264','-preset','medium','-crf','16','-maxrate','45M','-bufsize','90M','-g','48','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',v+'.t.mp4'],stdin=subprocess.PIPE)
    for k,f in kareler(): p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); os.replace(v+'.t.mp4',v); print('KISA',AD,N)
KAP={'dugum':('a3',3.0,('NOW SEW','IT SHUT'),1700),'tabela':('d4',5.6,('SPOT THE','MISTAKE'),1590)}   # sahne, an, yazi, y (IG izgarasi ortadaki 3:4'u gosterir: y 320-2240)
if m=='kapak':
    ad,t,S,y=KAP[AD]; f=next(kaynak_oku(ad,t,1,'s')); f=cv2.convertScaleAbs(f,alpha=1.12,beta=6); im=Image.new('RGBA',(W,820),(0,0,0,0)); d=ImageDraw.Draw(im); g=lambda z:fn('BigShoulders-Bold.ttf',z); q=30
    for k,s in enumerate(S): z=boy(s,g,1240,360); d.text((W/2,q),s,font=g(z),fill=(255,255,255,255) if k==0 else (255,196,40,255),anchor='ma',stroke_width=18,stroke_fill=(6,6,8,255)); q+=int(z*.92)
    koy(f,np.asarray(goz(im,30,.9))[:H-y],y); cv2.imwrite(f'{O}/kapak_kisa_{AD}.jpg',cv2.resize(f,(1080,1920),interpolation=cv2.INTER_AREA),[1,93]); print('KAPAK',AD)
