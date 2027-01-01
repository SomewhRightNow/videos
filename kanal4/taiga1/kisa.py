# taiga1 dikey kisalari (1440x2560, 24 kare/sn) : kisa.py <kurt|torba> ses | kare t1,t2 | yap | kapak    (IG=1 -> Instagram kopyasi)  -> /dev/shm/taiga/cikti/kisa_<ad>.mp4
import sys,os,re,json,difflib,subprocess,numpy as np,soundfile as sf,cv2
sys.path[:0]=['/home/user/Filmler/kanal4/ball1','/home/user/Filmler/_engine/tools','/home/user/Filmler/kanal4/taiga1']; from functools import lru_cache; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import cagri,katman
import importlib.util as iu
def yukle_(n): s=iu.spec_from_file_location(n,f'/home/user/Filmler/kanal4/taiga1/{n}.py'); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
km=yukle_('kisa_metin'); kp=yukle_('kisa_plan'); cv2.setNumThreads(2); W,H,F=1440,2560,24; O='/dev/shm/taiga/cikti'; os.makedirs(O,exist_ok=True); FD='/home/user/Filmler/fonts/'; fn=lru_cache(None)(lambda n,z:ImageFont.truetype(FD+n,z))
AD=sys.argv[1]; m=sys.argv[2]; K=km.K[AD]; IG=os.environ.get('IG')=='1'; CZ=kp.cizelge(AD); tot=kp.KP[AD]['tot']; N=round(tot*F); Z=json.load(open(f'/dev/shm/taiga/kv/{AD}_z.json'))['sat']; KV=f'/dev/shm/taiga/ks_{AD}'
UST='FULL FILM ON YOUTUBE' if IG else 'FULL FILM ON THE CHANNEL'; DUG=dict(dug=('FOLLOW','FOLLOWING'),renk=(0,120,230,255)) if IG else {}
CAG=(tot-3.0,9.)                                                # abone dugmesi son cumlenin ustunde, sona kadar
MUZ=dict(kurt=('Gathering_Darkness',10.),torba=('Relent',8.),cavdar=('Relent',8.))
nr=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def kelime():
    o=[]
    for l,z in zip(K['s'],Z):
        ds=l.split(); ww=z['w']; tm=[None]*len(ds)
        for q in difflib.SequenceMatcher(None,[nr(x) for x in ds],[nr(x[0]) for x in ww],autojunk=False).get_matching_blocks():
            for i in range(q.size): tm[q.a+i]=ww[q.b+i][1]
        for q in range(len(tm)):
            if tm[q] is None:
                j=next((j for j in range(q,len(tm)) if tm[j] is not None),None); e=tm[j] if j is not None else z['b']; p=tm[q-1] if q else z['a']; tm[q]=p+(e-p)/((j-q if j is not None else len(tm)-q)+(1 if q else 0) or 1) if q else z['a']
        o+=list(zip(ds,tm))
    P=[]; c=[]
    for i,(x,y) in enumerate(o):
        c.append((x,y)); nx=o[i+1][1] if i+1<len(o) else tot
        if len(c)<4 and i+1<len(o) and len(re.sub(r'\W','',o[i+1][0]))<4 and o[i+1][0][-1] in '.?!,' and x[-1] not in '.?!,:': continue
        if len(c)>=3 or len(' '.join(q[0] for q in c))>13 or x[-1] in '.?!,:' or nx-y>.9: P.append((c,min(nx,y+1.1))); c=[]
    if c: P.append((c,tot))
    return P
def goz(im,r=20,a=.8): s=Image.new('RGBA',im.size,(0,0,0,0)); s.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v:int(v*a))); s.alpha_composite(im); return s
def boy(t,f,g,z):
    while f(z).getlength(t)>g: z-=4
    return z
KP=kelime()
@lru_cache(6)
def altyazi(i,v):
    c=KP[i][0]; tx=[re.sub(r'[.,:]+$','',x[0]).upper() for x in c]; f=lambda z:fn('Outfit-Bold.ttf',z); z=boy(' '.join(tx),f,1180,132); im=Image.new('RGBA',(W,z+110),(0,0,0,0)); d=ImageDraw.Draw(im); g=f(z).getlength(' '); x=(W-sum(f(z).getlength(q) for q in tx)-g*(len(tx)-1))/2
    for k,q in enumerate(tx): d.text((x,40),q,font=f(z),fill=(255,196,40,255) if k==v else (255,255,255,255),stroke_width=10,stroke_fill=(8,8,10,255)); x+=f(z).getlength(q)+g
    return np.asarray(goz(im))
@lru_cache(4)
def baslik(S,z0=330,k2=1):
    f=lambda z:fn('BigShoulders-Bold.ttf',z); im=Image.new('RGBA',(W,900),(0,0,0,0)); d=ImageDraw.Draw(im); y=40
    for k,s in enumerate(S): z=boy(s,f,1270,z0); d.text((W/2,y),s,font=f(z),fill=(255,255,255,255) if k<k2 else (255,196,40,255),anchor='ma',stroke_width=16,stroke_fill=(6,6,8,255)); y+=int(z*.92)
    return np.asarray(goz(im,28,.85))
@lru_cache(1)
def etiket(): f=fn('Outfit-Bold.ttf',52); im=Image.new('RGBA',(W,110),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((W/2,50),'3D RECREATION',font=f,fill=(255,255,255,235),anchor='mm',stroke_width=4,stroke_fill=(8,8,10,220)); return np.asarray(goz(im,14,.7))
def koy(k,o,y,al=1.,dy=0): y=int(y+dy); q=k[y:y+o.shape[0]]; o=o[:q.shape[0]]; a=o[...,3:].astype(np.float32)/255*al; q[:]=(q*(1-a)+o[...,2::-1]*a+.5).astype(np.uint8)
ez=lambda x:1-(1-min(1,max(0,x)))**3
T0={}                                                          # soz icindeki buyuk rakam/etiket: (bas,bit,satirlar)
wz=lambda i,k,n=0:[a for q,a,b in Z[i]['w'] if q.lower().startswith(k)][n]
ETI=dict(kurt=lambda:[(wz(2,'hundred'),wz(2,'away')+.35,('150 MILES','TO ANYONE'))],torba=lambda:[(wz(0,'forty'),wz(0,'guess')-.05,('40 YEARS',))],cavdar=lambda:[(wz(6,'eighteen'),wz(6,'and')-.05,('18','GRAINS')),(wz(7,'four'),wz(7,'before')+.25,('4 YEARS',))])[AD]()
def kare(k,f):
    t=k/F; f=f.copy()
    if t<2.1: koy(f,baslik(K['bas']),235,1. if t<1.85 else max(0,1-(t-1.85)/.25))
    for a,b,S in ETI:
        if a-.05<=t<b: u=min(ez((t-a+.05)/.18),ez((b-t)/.15)); koy(f,baslik(S,300,1),300,u,(1-u)*30)
    for i,(c,e) in enumerate(KP):
        if c[0][1]-.03<=t<e and t>=1.95: v=max(q for q in range(len(c)) if c[q][1]-.03<=t or q==0); u=ez((t-c[0][1]+.03)/.12); koy(f,altyazi(i,v),1640,min(1,.4+u),(1-u)*26); break
    if 2.15<=t<6.2: u=min(1,(t-2.15)/.3,(6.2-t)/.3); koy(f,etiket(),330,.9*u)
    s,n=CAG
    if t>=s: g=cagri.gir(t-s,n); koy(f,np.asarray(cagri.ciz(W,UST,t-s,**DUG)),300,g,(1-g)*-70)
    return f
FK=dict(xpen=(362.15,.50),xorm=(177.0,.46))                   # insansiz/temiz film ani (taiga5 ana kopya /dev/shm/ks/film.mp4): (film sn, yatay merkez 0..1) -> dikey kirpma
def oku(ad,ss,n):
    if ad in FK:
        t0,cx=FK[ad]; p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{t0+ss:.3f}','-i','/dev/shm/ks/film.mp4','-an','-vf',f'crop=810:1440:{int(cx*2560-405)}:0,scale={W}:{H}:flags=lanczos,unsharp=5:5:.7,format=bgr24','-frames:v',str(n),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=W*H*3)
        for i in range(n):
            b=p.stdout.read(W*H*3); assert len(b)==W*H*3,(ad,i,n); yield np.frombuffer(b,np.uint8).reshape(H,W,3)
        p.stdout.close(); p.wait(); return
    if ad.isdigit():
        p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',f'/dev/shm/taiga/mk/v/{ad}.mp4','-an','-vf',f'fps={F},scale=-2:{H}:flags=lanczos,crop={W}:{H},unsharp=5:5:.7,eq=contrast=1.05:saturation=.8,format=bgr24','-frames:v',str(n),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=W*H*3); s=None
        for i in range(n):
            b=p.stdout.read(W*H*3); s=np.frombuffer(b,np.uint8).reshape(H,W,3) if len(b)==W*H*3 else s; yield s
        p.stdout.close(); p.wait(); return
    f=f"{os.environ.get('SD','/dev/shm/taiga/sd')}/{ad}.mp4"; en=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',')); w,h=(en,en*16//9); p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{ss:.4f}','-i',f,'-an','-vf',f'fps={F},format=bgr24','-frames:v',str(n),'-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=w*h*3); s=None
    for i in range(n):
        b=p.stdout.read(w*h*3)
        if len(b)==w*h*3:
            s=np.frombuffer(b,np.uint8).reshape(h,w,3)
            if w<W: s=cv2.resize(s,(W,H),interpolation=cv2.INTER_LANCZOS4); s=cv2.addWeighted(s,1.55,cv2.GaussianBlur(s,(5,5),0),-.55,0)
        elif i<n-3: print('KISA KAYNAK',ad,i,n,flush=True)
        if s is None: raise SystemExit(f'KARE YOK {ad}')
        yield s
    p.stdout.close(); p.wait()
def kareler(k0=0,k1=N):
    for ad,g,a,b in CZ:
        u,v=round(a*F),round(b*F); p,q=max(u,k0),min(v,k1)
        if p<q:
            for j,f in enumerate(oku(ad,g+(p-u)/F,q-p)): yield p+j,kare(p+j,katman.dikey(f,ad,round(g*F)+p-u+j))
if m=='kare':
    for t in map(float,sys.argv[3].split(',')):
        for k,f in kareler(int(t*F),int(t*F)+1): cv2.imwrite(f'/dev/shm/taiga/k/ks_{AD}_{t:g}.jpg',f)
if m=='ses': import kisa_ses; kisa_ses.yap(AD,CZ,tot,Z,CAG[0]+cagri.BAS,MUZ[AD],KV)
if m=='yap':
    from film_finish import chain
    v=f'{O}/kisa_{AD}{"_ig" if IG else ""}.mp4'; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',KV+'.wav','-filter_complex',re.sub(r'vignette=[^\[]*','null',chain(.8)),'-map','[v]','-map','1:a','-c:v','libx264','-preset','medium','-crf','16','-maxrate','45M','-bufsize','90M','-g','48','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',v+'.t.mp4'],stdin=subprocess.PIPE)
    for k,f in kareler(): p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); os.replace(v+'.t.mp4',v); print('KISA',AD,N)
KAP=dict(kurt=('kk1',1.4,('WHO IS','IT FOR?'),1690),torba=('kt1',1.3,('WHAT IS','THIS?'),1690),cavdar=('v0',3.2,('WHY GUARD','ONE PLANT?'),1690))
if m=='kapak':
    ad,t,S,y=KAP[AD]; f=next(oku(ad,t,1)); f=cv2.convertScaleAbs(f,alpha=1.22,beta=10); koy(f,baslik(S,350),y); cv2.imwrite(f'{O}/kapak_kisa_{AD}.jpg',cv2.resize(f,(1080,1920),interpolation=cv2.INTER_AREA),[1,93]); print('KAPAK',AD)
