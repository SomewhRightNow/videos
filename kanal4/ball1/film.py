# film.py : ball1 kurgu (2560x1440, 24 kare/sn). film.py parca i n -> /dev/shm/ball/f/p<i>.mp4 ; film.py birlestir ; film.py kare t1,t2,... (deneme kareleri /dev/shm/ball/k/film_<t>.jpg)
# 3D sahne (720p, Blender) buyutme + hafif keskinlik; gercek goruntu kendi hizinda; yazilar HyperFrames PNG; film_finish son gecis
import sys,os,subprocess,json,numpy as np,cv2
sys.path[:0]=['/home/user/Filmler/kanal4/ball1','/home/user/Filmler/_engine/tools']; from kurgu import film,yeni,icinde,SON; from yazi import Y; Y=[dict(y,t=yeni(y['t']),b=yeni(y['b'])) for y in Y if not icinde(y['t'])]; from film_finish import chain; from leke import sil; from kenar import pur,PUR
cv2.setNumThreads(1); W,H,F=2560,1440,24; S='/dev/shm/ball/s'; V='/dev/shm/ball/mk/v'; C=film(); TEMIZ=os.environ.get('TEMIZ')
#        giris sn, kirpma (merkez x,y 0..1 ; oran), renk (gama, doygunluk)
MK={42355:(2.0,.5,.5,1.,1.45,1.),12524:(5.5,.55,.5,1.,1.,.85),12528:(9.0,.45,.45,1.,1.,.9),2925:(1.2,.5,.5,1.,1.1,.95),736:(3.4,.5,.55,1.,1.,.95),24638:(2.6,.42,.55,.92,1.,.30),43488:(8.5,.5,.45,1.,1.08,.95),2923:(7.6,.5,.24,1.,1.35,1.),51012:(.3,.5,.5,1.,1.,.75),32428:(4.0,.5,.5,1.,1.05,.95),12522:(2.0,.5,.5,1.,1.,.9),48151:(.6,.45,.5,1.,1.1,.95),42541:(2.0,.5,.72,1.,1.05,.95)}
HIZ={'d2':2.2}                                                  # hizlandirilan 3D cekim (uzun kalan zemin)
def kaynak(c):
    if c['tur']=='s':
        f=f"{S}/{c['ad']}.mp4"; return f,c['ic'],(f"setpts=PTS/{HIZ[c['ad']]}," if c['ad'] in HIZ else '')
    g=MK[c['ad']]; f=f"{V}/{c['ad']}.mp4"; w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().split(',')[:2])
    cw=min(w,h*16/9)*g[3]; ch=cw*9/16; x=min(max(0,g[1]*w-cw/2),w-cw); y=min(max(0,g[2]*h-ch/2),h-ch); return f,g[0]+c['ic'],f'crop={int(cw)//2*2}:{int(ch)//2*2}:{int(x)}:{int(y)},eq=gamma={g[4]}:saturation={g[5]},'
def oku(c,ilk,n):
    f,ss,vf=kaynak(c); s3=c['tur']=='s'; w,h=(1280,720) if s3 else (W,H)
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f"{ss+ilk/F*HIZ.get(c['ad'],1):.4f}",'-i',f,'-an','-vf',f'{vf}fps={F},scale={w}:{h}:flags=lanczos,format=bgr24','-frames:v',str(n),'-threads','2','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=w*h*3); son=None
    for i in range(n):
        b=p.stdout.read(w*h*3)
        if len(b)==w*h*3:
            son=np.frombuffer(b,np.uint8).reshape(h,w,3)
            if s3: son=sil(son,18); son=pur(son) if c['ad'] in PUR else son; son=cv2.resize(son,(W,H),interpolation=cv2.INTER_LANCZOS4); son=cv2.addWeighted(son,1.55,cv2.GaussianBlur(son,(5,5),0),-.55,0)   # nokta temizligi, buyutme, keskinlik
        elif i<n-3: print('KISA',c['ad'],i,n,flush=True)
        if son is None: raise SystemExit(f"KARE YOK {c['ad']} {ilk}")
        yield son
    p.stdout.close(); p.wait()
ISIK={'a3':(1.55,.80),'a3b':(1.45,.82)}                          # (kazanc, gama): topun ici telefonda da okunsun, delik parlasin
def isik(f,ad):
    if ad not in ISIK: return f
    k,g=ISIK[ad]; x=np.arange(256)/255.; y=(x**(1/g))*k*1.0; y=np.where(y>.72,.72+(1-np.exp(-(y-.72)/.28))*.28,y); return cv2.LUT(f,np.clip(y*255,0,255).astype(np.uint8))
_T={}
def toz(kare,c,t):                                              # havada suzulen toz (2B, yumusak + odak disi): 3D sahnelerde, yagmurda yok
    if c['tur']!='s' or c['ad'] in ('b5','b6','b8'): return kare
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
def yazi(kare,k):
    if TEMIZ: return kare
    for y in Y:
        i=k-round(y['t']*F)
        if 0<=i<round((y['b']-y['t'])*F):
            q=cv2.imread(f"/dev/shm/ball/yazi/{y['ad']}/frame_{i+1:06d}.png",cv2.IMREAD_UNCHANGED)
            if q is None: continue
            a=q[...,3]; r=np.flatnonzero(a.any(1)); c=np.flatnonzero(a.any(0))
            if not len(r): continue
            kare=golge(kare,a,.84 if y.get('tur')=='soz' else .62)
            s=np.s_[r[0]:r[-1]+1,c[0]:c[-1]+1]; al=a[s][...,None].astype(np.float32)/255; kare=kare.copy() if not kare.flags.writeable else kare; kare[s]=(kare[s]*(1-al)+q[s][...,:3]*al+.5).astype(np.uint8)
    return kare
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32); _r=np.hypot((_xx-W/2)/(W/2),(_yy-H/2)/(H/2))/2**.5; KM=cv2.merge([np.clip(np.cos(np.arctan(_r*.53))**4*255+.5,0,255).astype(np.uint8)]*3); del _yy,_xx,_r
def bitis(s=.8):                                                # film_finish ile ayni gorunum: egri, sicak isik/soguk golge, isima, gren (kenar karartmasi yok)
    return (f"[0:v]format=gbrp,curves=all='0/0 0.25/{.25-.03*s:.3f} 0.75/{.75+.03*s:.3f} 1/1',colorbalance=rs={-.03*s:.3f}:bs={.04*s:.3f}:rh={.02*s:.3f}:bh={-.03*s:.3f},split[base][hl];"
            f"[hl]scale=640:360:flags=area,format=gbrp,lutrgb=r='if(gt(val,225),val,0)':g='if(gt(val,215),val*0.45,0)':b='if(gt(val,230),val*0.25,0)',gblur=sigma={18*s/4:.2f},scale={W}:{H}:flags=bicubic,format=gbrp[glow];"
            f"[base][glow]blend=all_mode=screen:all_opacity={.18*s:.2f},format=yuv420p,noise=c0s={int(5*s)}:c0f=t+u:c1s={int(2*s)}:c1f=t+u:c2s={int(2*s)}:c2f=t+u[v]")
import cagri
CAGRI=[(156.3,4.4,'MORE STORIES LIKE THIS',480,900),(455.2,5.76,"DON'T MISS THE NEXT ONE",480,120)]   # abone cagrisi: basla, sure, yazi, merkez x (sagdan), ust y
def abone(kare,t):
    for s,n,u,x,y in CAGRI:
        if TEMIZ or not s<=t<s+n: continue
        g=cagri.gir(t-s,n if s<400 else 99); o=np.asarray(cagri.ciz(900,u,t-s,.78)); X=W-x-450; Y0=int(y+(1-g)*60); q=kare[Y0:Y0+o.shape[0],X:X+900]; a=o[...,3:].astype(np.float32)/255*g; q[:]=(q*(1-a)+o[...,2::-1]*a+.5).astype(np.uint8)
    return kare
def isle(k,kare):                                               # giris ve cikista kisa isik gecisi
    t=k/F
    kare=abone(yazi(cv2.multiply(kare,KM,scale=1/255.),k).copy(),t)
    if t>SON-.7: kare=(kare*max(0,(SON-t)/.7)).astype(np.uint8)
    return kare
def aralik(k0,k1):
    for c in C:
        a,b=round(c['a']*F),round(c['b']*F); u,v=max(a,k0),min(b,k1)
        if u<v:
            for j,f in enumerate(oku(c,u-a,v-u)): yield u+j,isle(u+j,toz(isik(f,c['ad']),c,(u+j)/F-c['a']))
if __name__=='__main__':
    m=sys.argv[1]; O='/dev/shm/ball/'+('ft' if TEMIZ else 'f'); os.makedirs(O,exist_ok=True); N=round(SON*F)
    if m=='kare':
        for t in map(float,sys.argv[2].split(',')):
            k=int(t*F)
            for _,f in aralik(k,k+1): cv2.imwrite(f'/dev/shm/ball/k/film_{t:g}.jpg',f)
    if m in('parca','on'):                                       # on t0 t1 -> /dev/shm/ball/f/pon.mp4 (on izleme parcasi)
        i,n=(int(sys.argv[2]),int(sys.argv[3])) if m=='parca' else (sys.argv[4] if len(sys.argv)>4 else 'on',0); a,b=(N*i//n,N*(i+1)//n) if n else (round(float(sys.argv[2])*F),round(float(sys.argv[3])*F))
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-filter_complex',bitis(.8),'-map','[v]','-c:v','libx264','-preset','faster','-crf','16','-maxrate','45M','-bufsize','90M','-threads','2','-g','48','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'{O}/p{i}.tmp.mp4'],stdin=subprocess.PIPE)
        for k,f in aralik(a,b): p.stdin.write(f.tobytes())
        p.stdin.close(); p.wait(); os.rename(f'{O}/p{i}.tmp.mp4',f'{O}/p{i}.mp4'); print('PARCA',i,b-a,flush=True)
    if m=='birlestir':
        n=int(sys.argv[2]); open(O+'/l.txt','w').write(''.join(f"file 'p{i}.mp4'\n" for i in range(n))); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i',O+'/l.txt','-c','copy',O+'/v.mp4'],check=True); print('BIRLESTI')
