"""Tek çekim kurgu: yalnız yükselirken metre. kurgu2.py ses|yap|kare t,.. ; KAY=son2 EN=1440|2160"""
import sys,os,re,math,subprocess,numpy as np,soundfile as sf,cv2
sys.path[:0]=['/home/user/Filmler/kanal4/swing2','/home/user/Filmler/_engine/tools']; import hareket as H
from functools import lru_cache; from PIL import Image,ImageDraw,ImageFont,ImageFilter
G='/dev/shm/swing2'; E=os.environ.get; W=int(E('EN','1440')); HH=W*16//9; q_=W/1440; px=lambda v:int(round(v*q_)); F=H.FPS; N=963; tot=N/F; KAY=G+'/'+E('KAY','son'); SR=48000; O=G+'/cikti'; os.makedirs(O,exist_ok=True); cv2.setNumThreads(3)
FD='/home/user/Filmler/fonts/'; fn=lru_cache(None)(lambda n,z:ImageFont.truetype(FD+n,max(8,px(z)))); TP=[t-H.BAS for t in H.T0]
def metre(t):    # (değer, görünürlük, tepe vurgusu): dipten sonra belirir, tepede altın olur, inişte söner
    i,u=H._yer(t)
    c=t-TP[i]
    if i and c<.75: return round(H.yuk(TP[i])),min(1,(.75-c)/.25),1.
    if not i and c<1.1: return round(H.yuk(TP[0])),min(1,(1.1-c)/.25),0.
    if math.degrees(H.aci(t)[0])*(1 if i%2==0 else -1)>6: d=H.T0[i+1]-H.BAS-t; return round(H.yuk(t)),min(1,(math.degrees(H.aci(t)[0])*(1 if i%2==0 else -1)-6)/10),max(0,min(1,(.25-d)/.25))
    return 0,0.,0.
@lru_cache(400)
def yazi(h,v):
    im=Image.new('RGBA',(W,px(430)),(0,0,0,0)); d=ImageDraw.Draw(im); c=(255,int(255-58*v),int(255-215*v),255); f=fn('BigShoulders-Bold.ttf',300+36*v); g=fn('BigShoulders-Bold.ttf',130+14*v); s=str(h); w=f.getlength(s)+px(20)+g.getlength('m'); x=(W-w)/2; b=px(350)
    d.text((x,b),s,font=f,fill=c,anchor='ls',stroke_width=px(10),stroke_fill=(8,8,10,240)); d.text((x+f.getlength(s)+px(24),b),'m',font=g,fill=c,anchor='ls',stroke_width=px(9),stroke_fill=(8,8,10,240))
    g_=Image.new('RGBA',im.size,(0,0,0,0)); g_.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(px(24))).point(lambda q:int(q*.7))); g_.alpha_composite(im); return np.asarray(g_)
@lru_cache(2)
def sonraki(_):
    im=Image.new('RGBA',(W,px(330)),(0,0,0,0)); d=ImageDraw.Draw(im); a=fn('BigShoulders-Bold.ttf',92); b=fn('BigShoulders-Bold.ttf',190); d.text((W/2,px(95)),'NEXT STOP',font=a,fill=(255,255,255,255),anchor='ms',stroke_width=px(7),stroke_fill=(8,8,10,240)); d.text((W/2,px(275)),'ISTANBUL',font=b,fill=(255,197,40,255),anchor='ms',stroke_width=px(10),stroke_fill=(8,8,10,240))
    g=Image.new('RGBA',im.size,(0,0,0,0)); g.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(px(22))).point(lambda q:int(q*.7))); g.alpha_composite(im); return np.asarray(g)
def kare(k,f):
    if k>=930: o=sonraki(0); a=min(1,(k-929)/6); y=px(190); f=f.copy(); q=f[y:y+o.shape[0]]; m=o[...,3:].astype(np.float32)/255*a; q[:]=(q*(1-m)+o[...,2::-1]*m+.5).astype(np.uint8); return f
    h,a,v=metre(k/F)
    if a>0: o=yazi(h,round(v,1)); y=px(190); f=f.copy(); q=f[y:y+o.shape[0]]; m=o[...,3:].astype(np.float32)/255*a; q[:]=(q*(1-m)+o[...,2::-1]*m+.5).astype(np.uint8)
    return f
EKL=[(187,241),(442,502),(882,962)]   # Yufflo'nun göründüğü bölümler: ek/b_, başın içindeyken ek/p_, d=5'te karışım
def oku(k):
    for i,(a,b) in enumerate(EKL):
        if a<=k<=b:
            d=k-a if i==2 else min(k-a,b-k); o=lambda ad: cv2.imread(f'{G}/ek/{ad}_{k:05d}.jpg')
            return o('p') if d<5 else o('b') if d>5 else cv2.addWeighted(o('p'),.45,o('b'),.55,0)
    return cv2.imread(f'{KAY}/{k:05d}.jpg')
def ham(k):
    x=oku(k); x=cv2.resize(x,(W,HH),interpolation=cv2.INTER_LANCZOS4) if x.shape[1]!=W else x; b=cv2.GaussianBlur(x,(0,0),1.3*W/1440); return cv2.addWeighted(x,1.5,b,-.5,0)
m=sys.argv[1]
if m=='kare':
    for t in map(float,sys.argv[2].split(',')): cv2.imwrite(f'{G}/t/m_{t:05.2f}.jpg',kare(round(t*F),ham(round(t*F))))
if m=='yap':
    from film_finish import chain
    v=f'{O}/burj_{W}.mp4'; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{HH}','-r',str(F),'-i','-','-i',G+'/burj_sesli.wav','-filter_complex',re.sub(r'vignette=[^\[]*','null',chain(.5)),'-map','[v]','-map','1:a','-c:v','libx264','-preset',E('PRE','medium'),'-crf','16','-maxrate','60M' if W>1440 else '45M','-bufsize','120M','-g','48','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-shortest','-movflags','+faststart',v+'.t.mp4'],stdin=subprocess.PIPE)
    for k in range(N): p.stdin.write(kare(k,ham(k)).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(v+'.t.mp4',v); print('KISA',v,N)
if m=='ses':       # anlatım yok: rüzgâr + zincir + kalp + geçiş gümlemesi + hafif yükselen müzik (stereo)
    from scipy.signal import butter,sosfilt
    n=int(tot*SR); T=np.arange(n)/SR; rng=np.random.default_rng(3); gr=np.arange(0,tot+.02,.02); V=np.array([abs(H.aci(t)[1])*H.L for t in gr]); V/=V.max(); v=np.interp(T,gr,V); hh=np.interp(T,gr,np.array([H.yuk(t) for t in gr])/H.ENUST); out=np.zeros((n+8*SR,2),np.float32); SX='/home/user/Filmler/_sfx/sfx-kit/sounds'
    def ek(ad,t,g=.4,hiz=1.,pan=0.):
        a,r=sf.read(f'{SX}/{ad}.wav',dtype='float32',always_2d=True); a=a.mean(1); a=np.interp(np.arange(0,len(a),r/SR*hiz),np.arange(len(a)),a).astype(np.float32); k=int(max(0,t)*SR); j=min(len(a),len(out)-k); out[k:k+j,0]+=a[:j]*g*(1-max(0,pan)); out[k:k+j,1]+=a[:j]*g*(1+min(0,pan))
    bp=lambda x,a,b:(lambda y:y/y.std())(sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x))
    for c in(0,1):
        b=rng.normal(size=n); gus=1+.4*np.interp(T,np.linspace(0,tot,int(tot*5)),rng.normal(size=int(tot*5))); out[:n,c]+=((bp(b,70,380)*(.22+.78*v**1.2)+bp(b,380,1500)*(.10*hh+.75*v**1.7)+bp(b,1500,6000)*(.05*hh+.5*v**2.6))*(.13+.87*v**1.3+.12*hh)*gus*.15).astype(np.float32)
    def gic(t,g,f0,pan):   # zincir: metal halka sürtünmesi
        s=np.arange(int(.62*SR))/SR; fr=f0*(1+.22*np.sin(2*np.pi*1.3*s+t)); y=sum(np.sin(2*np.pi*np.cumsum(fr*h_)/SR+h_)/h_**.8 for h_ in(1,2.32,3.87,6.1)); y*=(.5+.5*(rng.random(len(s)//1200+1).repeat(1200)[:len(s)]))*np.hanning(len(s)); y=sosfilt(butter(2,[400,5000],'band',fs=SR,output='sos'),y); k=int(max(0,t)*SR); y=y[:max(0,len(out)-k)]; out[k:k+len(y),0]+=(y*g*(1-max(0,pan))).astype(np.float32); out[k:k+len(y),1]+=(y*g*(1+min(0,pan))).astype(np.float32)
    def tak(t,g,pan):
        for d in(0,.07,.16): s=np.arange(int(.12*SR))/SR; y=sum(np.sin(2*np.pi*f*s)*np.exp(-s*q) for f,q in((1830,60),(2740,75),(4120,95),(640,45))); k=int((t+d)*SR); out[k:k+len(s),0]+=(y*g*(1-max(0,pan))).astype(np.float32)[:max(0,len(out)-k)]; out[k:k+len(s),1]+=(y*g*(1+min(0,pan))).astype(np.float32)[:max(0,len(out)-k)]
    def kalp(t,g):
        for d,ff,gg in((0,58,1.),(.19,48,.7)): s=np.arange(int(.22*SR))/SR; x=(np.sin(2*np.pi*(ff*s+14*(1-np.exp(-s*26))/26))*np.exp(-s*17)*np.minimum(1,s/.004)+.35*np.sin(4*np.pi*ff*s)*np.exp(-s*24))*g*gg; k=int((t+d)*SR); x=x[:max(0,len(out)-k)]; out[k:k+len(x)]+=x[:,None].astype(np.float32)
    for i in range(H.NS):
        g=.5+.5*i/(H.NS-1); dip=next(t for t in np.arange(TP[i]+.5,min(TP[i+1],tot),.005) if H._a(t)*(1 if i%2==0 else -1)>0)
        ek('whooshes/whoosh-slow-hard',dip-.75,.5*g,1.); ek('whooshes/whoosh-fast-hard',dip-.22,.8*g,1.-.04*i,.35 if i%2==0 else -.35); ek('booms-and-bass/boom-drop-soft',dip-.03,.45*g,1.); gic(TP[i+1]-.55,.030,520+30*i,-.4); gic(TP[i+1]+.1,.026,610-15*i,.4); tak(TP[i+1]+.02,.035,.5); tak(TP[i+1]+.28,.022,-.5)
        if i>=1:
            for j in range(3+(i>3)): kalp(TP[i+1]-.9+.62*j,.38+.07*i)
    gic(.05,.03,560,-.3); ek('booms-and-bass/boom-drop-soft',0,.3); ek('risers-and-fallers/riser-2s-soft',TP[H.NS-1]-1.9,.45); ek('booms-and-bass/boom-drop-strong',TP[H.NS-1]+.3,.5)
    MG0=float(E('MGIR','5.5')); ek('risers-and-fallers/riser-2s-soft',MG0-1.95,.40); ek('booms-and-bass/boom-drop-strong',MG0,.55)   # Yufflo sözünü bitirir -> gerilim girer
    # müzik en tepede susar, düşüşte geri patlar
    fx=out[:n]/max(1,np.abs(out[:n]).max()/.95); a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',E('MSS','70.95'),'-t',str(tot),'-i',G+'/muz2.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy(); a/=np.sqrt((a**2).mean())+1e-9; mus=np.zeros((n,2),np.float32); mus[:min(n,len(a))]=a[:n]*.10; mus*=(.6+.4*T/tot)[:,None]; tp=TP[H.NS-1]; MG=float(E('MGIR','5.5')); mus=np.roll(mus,int(MG*SR),0); mus[:int(MG*SR)]=0; mus*=np.interp(T,[0,tp-.75,tp-.35,tp+.55,tp+.75,tot],[1,1,.06,.06,1.5,1.5])[:,None]; mus*=np.interp(T,[MG,MG+.05,tot],[0,1.9,1.55])[:,None]; y=fx+mus; y[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None]; sf.write(G+'/e_ham.wav',y/max(1,np.abs(y).max()/.95),SR)
    def olc(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
    k=-14-olc(G+'/e_ham.wav')
    for _ in range(3): subprocess.run(['ffmpeg','-y','-v','error','-i',G+'/e_ham.wav','-af',f'volume={k}dB,aresample=192000,alimiter=limit=0.84:attack=3:release=80:level=0','-ar',str(SR),G+'/burj.wav'],check=True); k+=-14-olc(G+'/burj.wav')
    y=sf.read(G+'/burj.wav')[0].mean(1); print('LUFS',olc(G+'/burj.wav'),'1 sn düzey',[round(20*np.log10(y[j*SR:(j+1)*SR].std()+1e-6)) for j in range(int(tot))]); print('dip anları',[round(t,1) for t in np.arange(0,tot,.1) if abs(H._a(t))<3],'tepeler',[round(t,1) for t in TP])
