# 1.000 gol kisasi (1440x2560, 24 kare/sn). film.py ses | kare t1,t2.. | yap | kapak   ; IG=1 -> Instagram kopyasi
import sys,os,re,json,subprocess,numpy as np,soundfile as sf,cv2
H0='/home/user/Filmler/'; sys.path[:0]=[H0+'live/goal1000',H0+'kanal4/ball1',H0+'_engine/tools']; from PIL import Image,ImageDraw,ImageFont,ImageFilter; from functools import lru_cache
from plan import C,TOT; from leke import sil; import cagri; cv2.setNumThreads(2); W,H,F=1440,2560,24; G='/dev/shm/g1000'; O=G+'/cikti'; FD=H0+'fonts/'; fn=lru_cache(None)(lambda n,z:ImageFont.truetype(FD+n,z)); IG=os.environ.get('IG')=='1'; N=round(TOT*F); ZM=json.load(open(H0+'live/goal1000/zaman.json')); [x.__setitem__(1,63.6) for x in ZM if x[3]==7 and x[0]=='was']; SA=(255,196,40,255)
DUG=dict(dug=('FOLLOW','FOLLOWING'),renk=(0,120,230,255)) if IG else {}; CAG=[(50.2,3.5,'MORE STORIES LIKE THIS')]; KAP=75.95                       # soru en acikken + kapanis
ETI=[(13.1,2.3,'JOÃO PESSOA · NOV 14, 1969'),(40.65,3.3,'MARACANÃ · NOV 19, 1969'),(61.6,3.6,'BY THE 1995 RECOUNT')]; VUR=[(16.3,1.65,'999'),(47.35,1.55,'1,000')]   # tarih etiketi ; dev sayi
def oku(ad,ss,n,tur):
    if tur=='s': f=f'/dev/shm/ball/sd/{ad}.mp4'; vf=''; w,h=720,1280
    else: f=f'{G}/mk/{ad}.mp4'; w,h=W,H; vf='crop=ih*9/16:ih:0:0,eq=saturation=.42:contrast=1.06:gamma=.92,colorbalance=rm=.06:bm=-.07:rs=.03:bs=-.04,'
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',f,'-an','-vf',vf+f'fps={F},scale={w}:{h}:flags=lanczos,format=bgr24','-frames:v',str(n),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=w*h*3); s=None
    for i in range(n):
        b=p.stdout.read(w*h*3)
        if len(b)==w*h*3:
            s=np.frombuffer(b,np.uint8).reshape(h,w,3)
            if tur=='s': s=sil(s,18); s=cv2.resize(s,(W,H),interpolation=cv2.INTER_LANCZOS4); s=cv2.addWeighted(s,1.55,cv2.GaussianBlur(s,(5,5),0),-.55,0)
        if s is None: raise SystemExit(f'KARE YOK {ad}')
        yield s
    p.stdout.close(); p.wait()
YAZ={'Maracana.':'Maracanã.'}
def kelime():                                                   # 1-3 kelimelik parcalar; whisper'in ayni ana yigdigi kelimeler satir icinde esit yayilir
    o=[]
    for li in range(ZM[-1][3]+1):
        q=[[YAZ.get(x[0],x[0]),x[1],x[2]] for x in ZM if x[3]==li]; i=0
        while i<len(q):
            j=i
            while j+1<len(q) and q[j+1][1]-q[i][1]<.02: j+=1
            if j>i:
                son=q[j+1][1]-.05 if j+1<len(q) else q[j][2]
                if q[i][0]=='Nine' and j+1<len(q): son=q[i][1]+1.72                      # 'nine hundred and ninety-nine' ~1.7 sn
                u=np.cumsum([0]+[len(x[0])+1 for x in q[i:j+1]]); [q[i+k].__setitem__(1,q[i][1]*1.+(son-q[i][1])*u[k]/u[-1]) for k in range(j-i,0,-1)]
            i=j+1
        for a_,b_ in zip(q,q[1:]): b_[1]=max(b_[1],a_[1]+.06)
        o+=[(x[0],x[1],li) for x in q]
    P=[];c=[]
    for i,(x,y,l) in enumerate(o):
        c.append((x,y)); nx=o[i+1][1] if i+1<len(o) else TOT
        if len(c)<4 and i+1<len(o) and len(o[i+1][0])<6 and o[i+1][0][-1] in '.?!' and x[-1] not in '.?!,:': continue      # son kelime tek kalmasin
        if len(c)>=3 or len(' '.join(q[0] for q in c))>13 or x[-1] in '.?!,:' or nx-y>.9: P.append((c,min(nx,y+1.1))); c=[]
    return P
KP=kelime()
def goz(im,r=20,a=.8): s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v:int(v*a))); s.alpha_composite(im); return s
def boy(t,f,g,z):
    while f(z).getlength(t)>g: z-=4
    return z
@lru_cache(6)
def altyazi(i,v):
    c=KP[i][0]; tx=[re.sub(r'[.,:]+$','',x[0]).upper() for x in c]; f=lambda z:fn('Outfit-Bold.ttf',z); z=boy(' '.join(tx),f,1180,132); im=Image.new('RGBA',(W,z+110),(0,0,0,0)); d=ImageDraw.Draw(im); g=f(z).getlength(' '); x=(W-sum(f(z).getlength(q) for q in tx)-g*(len(tx)-1))/2
    for k,q in enumerate(tx): d.text((x,40),q,font=f(z),fill=SA if k==v else (255,255,255,255),stroke_width=10,stroke_fill=(8,8,10,255)); x+=f(z).getlength(q)+g
    return np.asarray(goz(im))
@lru_cache(4)
def dev(S,z0=330,h=900,renk=((255,255,255,255),SA)):
    f=lambda z:fn('BigShoulders-Bold.ttf',z); im=Image.new('RGBA',(W,h),(0,0,0,0)); d=ImageDraw.Draw(im); y=40
    for k,s in enumerate(S): z=boy(s,f,1270,z0); d.text((W/2,y),s,font=f(z),fill=renk[min(k,1)],anchor='ma',stroke_width=16,stroke_fill=(6,6,8,255)); y+=int(z*.92)
    return np.asarray(goz(im,28,.85))
@lru_cache(4)
def etiket(s):
    f=fn('Outfit-Bold.ttf',62); w=int(f.getlength(s))+130; im=Image.new('RGBA',(W,190),(0,0,0,0)); d=ImageDraw.Draw(im); x=(W-w)//2; d.rounded_rectangle([x,35,x+w,145],16,fill=(250,248,242,255)); d.rounded_rectangle([x,35,x+26,145],12,fill=(214,24,30,255)); d.rectangle([x+14,35,x+26,145],fill=(214,24,30,255)); d.text((x+72,90),s,font=f,fill=(14,14,16,255),anchor='lm'); return np.asarray(goz(im,16,.6))
@lru_cache(1)
def imza():
    s='@somewhrightnow'; f=fn('Outfit-Bold.ttf',34); w=int(f.getlength(s))+92; im=Image.new('RGBA',(w+20,84),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle([10,10,10+w,72],18,fill=(12,12,16,190)); d.polygon([(32,27),(32,55),(56,41)],fill=(230,30,34,255)); d.text((70,41),s,font=f,fill=(255,255,255,235),anchor='lm'); return np.asarray(im)
def koy(k,o,y,al=1.,dy=0,x=0):
    y=int(y+dy); y=max(0,y); q=k[y:y+o.shape[0],x:x+o.shape[1]]; o=o[:q.shape[0]]; a=o[...,3:].astype(np.float32)/255*al; q[:]=(q*(1-a)+o[...,2::-1]*a+.5).astype(np.uint8)
ez=lambda x:1-(1-min(1,max(0,x)))**3
def pop(o,p):                                                   # dev sayi: buyuyup oturur
    s=1+.35*(1-ez(p/.16)); 
    if s<1.005: return o
    h,w=o.shape[:2]; M=np.float32([[s,0,w/2*(1-s)],[0,s,h/2*(1-s)]]); return cv2.warpAffine(o,M,(w,h),flags=cv2.INTER_LINEAR)
def BAS(c=[]):                                                 # acilis basligi: kafanin ustunde kalir
    if not c: c.append(cv2.resize(dev(('WHY IS HE','IN GOAL?')),None,fx=.80,fy=.80,interpolation=cv2.INTER_AREA))
    return c[0]
def kare(k,f):
    t=k/F; f=f.copy(); koy(f,imza(),118,.9,x=54)
    if t<2.55: koy(f,BAS(),158,1. if t<2.25 else max(0,1-(t-2.25)/.3),x=144)
    for i,(c,e) in enumerate(KP):
        if c[0][1]-.03<=t<e and t>=2.5: v=max(q for q in range(len(c)) if c[q][1]-.03<=t or q==0); u=ez((t-c[0][1]+.03)/.12); koy(f,altyazi(i,v),1640,min(1,.4+u),(1-u)*26); break
    for s,n,x in ETI:
        if s<=t<s+n: g=cagri.gir(t-s,n); koy(f,etiket(x),300,g,(1-g)*-60)
    for s,n,x in VUR:
        if s<=t<s+n: g=cagri.gir(t-s,n); koy(f,pop(dev((x,),620,820,(SA,SA)),t-s),250,min(1,g*1.4))
    for s,n,u in CAG:
        if s<=t<s+n: g=cagri.gir(t-s,n); koy(f,np.asarray(cagri.ciz(W,u,t-s,**DUG)),280,g,(1-g)*-70)
    if t>=KAP: g=cagri.gir(t-KAP,99); koy(f,np.asarray(cagri.ciz(W,'THE COUNTDOWN IS ON',t-KAP,sari="DON'T MISS IT",**DUG)),270,g,(1-g)*-70)
    return f
def kareler(k0=0,k1=N):
    for a,b,ad,tur,ss,_ in C:
        u,v=round(a*F),round(b*F); p,q=max(u,k0),min(v,k1)
        if p<q:
            for j,f in enumerate(oku(ad,ss+(p-u)/F,q-p,tur)): yield p+j,kare(p+j,f)
def yukle(f,sr,ss=0,sn=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(sn)] if sn else [])+['-i',f,'-ac','2','-ar',str(sr),'-f','f32le','-']; return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
m=sys.argv[1]
if m=='ses':
    vo,sr=sf.read(G+'/vo.wav'); n=int(TOT*sr); v=np.zeros((n,2)); v[:min(n,len(vo))]=np.stack([vo]*2,1)[:n]; fx=np.zeros((n,2)); K=H0+'_sfx/sfx-kit/sounds/'; X=G+'/sfx/'
    from scipy.signal import butter,sosfilt
    def ek(f,t,g,bas=0,sn=None,gi=.02,ci=.15,lp=None,tepe=True):
        y=yukle(f,sr,bas,sn); y=y/(abs(y).max()+1e-9) if tepe else y/(np.sqrt((y**2).mean())+1e-9)*.18
        if lp: y=sosfilt(butter(4,lp,output='sos',fs=sr),y,axis=0)
        a=min(len(y)//2,int(gi*sr)); b=min(len(y)//2,int(ci*sr)); y[:a]*=np.linspace(0,1,a)[:,None]; y[len(y)-b:]*=np.linspace(1,0,b)[:,None]; j=int(t*sr); e=y[:max(0,n-j)]; fx[j:j+len(e)]+=e*g
    def yat(f,a,b,g,gi=.25,ci=.35,lp=None,bas=0):               # ortam: gerekirse capraz gecisle dongu
        y=yukle(f,sr,bas); L=int((b-a)*sr); x=int(.4*sr); o=y
        while len(o)<L: q=o[-x:]*np.linspace(1,0,x)[:,None]+y[:x]*np.linspace(0,1,x)[:,None]; o=np.concatenate([o[:-x],q,y[x:]])
        sf.write(G+'/_y.wav',np.clip(o[:L],-1,1),sr); ek(G+'/_y.wav',a,g,gi=gi,ci=ci,lp=lp,tepe=False)
    yat(X+'2111.mp3',0,8.05,.55,gi=.02); yat(X+'436.mp3',8.05,13.0,.5,lp=420); ek(K+'whooshes/whoosh-slow-soft.wav',3.2,.16); ek(K+'booms-and-bass/boom-hit-soft.wav',6.75,.32)
    ek(K+'foley/foley-paper-slide.wav',12.95,.30); ek(K+'impacts/impact-light-firm.wav',14.14,.30); ek(X+'2099.mp3',15.58,.55); ek(K+'whooshes/whoosh-fast-soft.wav',16.1,.25); yat(X+'3022.mp3',16.2,20.75,1.0,gi=.06); yat(X+'2110.mp3',18.0,20.7,.6)
    ek(K+'booms-and-bass/boom-drop-soft.wav',20.6,.30); yat(X+'2111.mp3',20.7,27.4,.28); yat(X+'463.mp3',27.35,30.75,1.05,gi=.3,ci=.25); ek(X+'1438.mp3',30.9,.22); ek(K+'booms-and-bass/boom-hit-soft.wav',35.0,.32)
    ek(K+'foley/foley-paper-touch.wav',35.75,.28); ek(K+'impacts/impact-light-firm.wav',39.8,.32); yat(X+'2110.mp3',40.45,44.2,.62); yat(X+'432.mp3',44.1,48.9,.62); yat(X+'462.mp3',46.2,49.1,.8,ci=.5)
    for i,q in enumerate((49.5,50.1,50.62,51.3,51.9,52.4,53.1)): ek(X+('1365.mp3','1364.mp3')[i%2],q,.13)
    ek(K+'foley/foley-paper-slide.wav',55.35,.34); ek(K+'booms-and-bass/boom-hit-medium.wav',55.9,.42)
    for i in range(4): ek(X+'1364.mp3',59.5+4.1+i*.16+.2,.34)
    ek(K+'booms-and-bass/boom-hit-medium.wav',64.32,.42); yat(X+'436.mp3',65.5,69.6,.32,lp=900); ek(K+'cinematic-hits/cinematic-drum-big.wav',68.5,.30); yat(X+'2111.mp3',69.6,75.1,.6)
    for q in (.12,.24,.36): ek(X+'1364.mp3',69.6+5.52*q,.22)
    yat(X+'2111.mp3',75.0,TOT,.22,lp=700)
    for s in [q[0] for q in CAG]+[KAP]: ek(H0+'_sfx/sfx-kit/sounds/interface/click-button-medium.wav',s+cagri.BAS,.32)
    mz=yukle(G+'/marty.mp3',sr,20,TOT)[:n]; y=np.zeros((n,2)); y[:len(mz)]=mz; k=int(.7*sr); y[-k:]*=np.linspace(1,0,k)[:,None]; w=int(3*sr); q=np.concatenate([[0],np.cumsum((y**2).mean(1))]); i=np.arange(n); a_,b_=np.maximum(0,i-w//2),np.minimum(n,i+w//2); e=np.sqrt((q[b_]-q[a_])/(b_-a_))+1e-4; y*=(.10/np.maximum(e,.004))[:,None]; y+=fx*.62
    sf.write(G+'/k_vo.wav',v,sr); sf.write(G+'/k_yatak.wav',y/max(1,abs(y).max()),sr); r=subprocess.run(['python3',H0+'_engine/tools/vo_mix.py','--vo',G+'/k_vo.wav','--music',G+'/k_yatak.wav','--dur',f'{TOT:.3f}','--out',G+'/k.wav','--gap','13'],capture_output=True,text=True); print(r.stdout[-300:],r.stderr[-300:])
if m=='kare':
    for t in map(float,sys.argv[2].split(',')):
        for k,f in kareler(int(t*F),int(t*F)+1): cv2.imwrite(f'{G}/kr_{t:g}.jpg',cv2.resize(f,(720,1280),interpolation=cv2.INTER_AREA))
if m=='yap':                                                    # iki parca halinde kosut cizilebilir: yap <k0> <k1> <ad>
    from film_finish import chain
    v=f'{O}/goal1000{"_ig" if IG else ""}.mp4'; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',G+'/k.wav','-filter_complex',re.sub(r'vignette=[^\[]*','null',chain(.8)),'-map','[v]','-map','1:a','-c:v','libx264','-preset','medium','-crf','16','-maxrate','45M','-bufsize','90M','-g','48','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',v+'.t.mp4'],stdin=subprocess.PIPE)
    for k,f in kareler(): p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); os.replace(v+'.t.mp4',v); print('FILM',v,N)

if m=='kapak':                                                  # kapak: soru birakir, basligi tekrar etmez, sag alt kose bos
    for ad,sah,t,yz,y0 in (('A','p1',float(os.environ.get('KA','1.6')),(('WRONG',330),('POSITION?',330)),120),('B','p3',float(os.environ.get('KB','3.4')),(('STUCK',330),('ON 999',330)),110)):
        f=next(oku(sah,t,1,'s')); ky={'A':330,'B':350}[ad]; f=cv2.warpAffine(f,np.float32([[1,0,0],[0,1,ky]]),(W,H),borderMode=cv2.BORDER_REFLECT_101).astype(np.float32); y=np.linspace(0,1,H)[:,None,None]; f*=1-.72*np.clip((.36-y)/.22,0,1); f=np.clip(f*1.16,0,255).astype(np.uint8).copy()
        im=Image.fromarray(f[:,:,::-1]).convert('RGBA'); yy=y0
        for k,(q,z) in enumerate(yz):
            g=lambda n:fn('BigShoulders-Bold.ttf',n); z=boy(q,g,1300,460); L=Image.new('RGBA',(W,z+160),(0,0,0,0)); d=ImageDraw.Draw(L); d.text((W/2,50),q,font=g(z),fill=((255,255,255,255),SA)[k],anchor='ma',stroke_width=18,stroke_fill=(6,6,8,255)); L=goz(L,30,.9); im.alpha_composite(L,(0,yy)); yy+=int(z*.90)
        im=im.convert('RGB').resize((1080,1920),Image.LANCZOS); im.save(f'{O}/kapak_goal1000_{ad}.jpg',quality=94)
