# ses.py : efekt + ortam + muzik yatagi -> /dev/shm/door/yatak.wav (konusma ayri; vo_mix.py karistirir). Efektler CC0 sfx-kit + kendi sentez (firtina, deniz, pervane, oda, su alti)
import json,sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); from plan import cekim,SON; from film import DEK,DUR
sr=48000; N=int(SON*sr); out=np.zeros(N+4*sr,np.float32); K='/home/user/Filmler/_sfx/sfx-kit/sounds'; Z={z['i']:z for z in json.load(open('/dev/shm/door/zaman.json'))['sat']}
import kurgu; YOK=-999.                                        # kisa surum: cikan soz/cekim -> YOK, o efekt calinmaz
BLOK={13:101,14:101,15:101,16:101,17:101,18:101,22:101,24:102,31:103,43:104,65:105,66:105}
def es(t): v=kurgu.yeni(t); return YOK if v is None else v
DUSEN=[]
def w(i,k,n=0):
    i=i if i in Z else BLOK.get(i,i); h=[a for q,a,b in Z[i]['w'] if q.lower().strip('.,?!"').startswith(k)] if i in Z else []
    if len(h)<=n: DUSEN.append(f'{i}:{k}'); return YOK
    return h[n]
def ek(ad,t,g=.4,d=None,hiz=1.):
    if t<-5: return
    a,r=sf.read(f'{K}/{ad}.wav',dtype='float32',always_2d=True); a=a.mean(1); a=np.interp(np.arange(0,len(a),r/sr*hiz),np.arange(len(a)),a).astype(np.float32)
    if d: a=a[:int(d*sr)].copy(); m=min(2400,len(a)); a[-m:]*=np.linspace(1,0,m)
    k=int(max(0,t)*sr); m=min(len(a),len(out)-k); out[k:k+m]+=a[:m]*g
def gurultu(t0,t1,lo,hi,g,fi=.12,fo=.12,tohum=1,mod=None):
    if t0<-5 or t1<=t0+.05: return
    t0=max(0,t0); m=int((t1-t0)*sr); u=-(-m//4800)*4800; x=np.random.default_rng(tohum).standard_normal(u,np.float32); Fq=np.fft.rfft(x); fr=np.fft.rfftfreq(u,1/sr); Fq*=1/(1+(lo/np.maximum(fr,1))**4)/(1+(fr/hi)**4); x=np.fft.irfft(Fq,u)[:m]; x/=np.sqrt((x**2).mean())+1e-9
    e=np.minimum(1,np.arange(m)/(fi*sr))*np.minimum(1,(m-np.arange(m))/(fo*sr))
    if mod is not None: e=e*mod(t0+np.arange(m)/sr)
    k=int(t0*sr); out[k:k+m]+=(x*e*g*.12).astype(np.float32)[:len(out)-k]
from collections import defaultdict
C=cekim(); B=defaultdict(lambda:(YOK,YOK),{c['ad']:(c['a'],c['b']) for c in C}); q_=np.sin; P=2*np.pi
dalg=lambda h,d,f=0.: (lambda s:1-d+d*(.5+.5*q_(P*h*s+f+1.3*q_(P*h*.37*s))))
def pervane(a,b,g,uzak=False):
    p=lambda s:.25+.75*np.maximum(0,q_(P*13.2*s))**3
    gurultu(a,b,55,240 if uzak else 520,.62*g,.12,.12,3,p); gurultu(a,b,60,150,.25*g,.12,.12,4)
    if not uzak: gurultu(a,b,900,3200,.16*g,.12,.12,5,p); gurultu(a,b,1900,2300,.05*g,.12,.12,6)
def ort(k,a,b,s):
    a-=.06; b+=.06
    if k in 'Ss': g=1. if k=='S' else .5; gurultu(a,b,45,330,.62*g,tohum=s,mod=dalg(.16,.35)); gurultu(a,b,420,3400,.24*g,tohum=s+1,mod=dalg(.23,.55,1.)); gurultu(a,b,3500,9500,.085*g,tohum=s+2,mod=dalg(.4,.6,2.))
    if k=='I': gurultu(a,b,32,150,.55,tohum=s,mod=dalg(.19,.5)); gurultu(a,b,150,520,.13,tohum=s+1,mod=dalg(.27,.6,1.))
    if k=='R': gurultu(a,b,60,230,.07,tohum=s)
    if k in 'Cc': g=1. if k=='C' else .55; gurultu(a,b,160,1300,.24*g,tohum=s,mod=dalg(.13,.6)); gurultu(a,b,1800,7000,.07*g,tohum=s+1,mod=dalg(.13,.75,.8))
    if k=='U': gurultu(a,b,28,210,.55,tohum=s,mod=dalg(.21,.4))
    if k=='W': gurultu(a,b,180,900,.17,tohum=s,mod=dalg(.21,.6)); gurultu(a,b,60,200,.16,tohum=s+1)
    if k=='T': gurultu(a,b,28,66,.46,.2,.2,s,dalg(.5,.35)); gurultu(a,b,5200,9800,.016,.2,.2,s+1,dalg(.3,.7))
    if k=='H': pervane(a,b,1.)
    if k=='h': pervane(a,b,.55,True)
ORT='''a1 S|a2 Ih|a3 S|a4 S|a5h Hs|a5 Hs|a6 R|48525 C|a7 I|a8 S|a9 s|b1 W|1932 C|b2 C|48824 C|b3 c|1089 c|b4 C|b4b c|45239 C|b5 s|b6 C|b7 C|21114 R|c0 R|c2 U|c1 R|c3 R|c6 R|48524 C|46423 R|c4 R|d0 R|d1 R|d2 C|9666 R|d3 c|47822 C|6973 C|d4 c|c5 R|d7 s|d6 c|e1 C|c7 R|e2 c|48918 W|e3 I|e3b S|e3c I|e4 I|e4b S|e4c S|e5 I|e6a s|e6 C|43603 c|34741 R|e7 R|e8 R|e9 R|f1 s|f2a I|f2b I|f2d I|f2c I|f3a I|f3b C|f4a s|f4b s|f4c S|f4d U|f5 I|f6c R|f6a R|f6b R|20749 W|f7 I|f8b S|f8a I|f9 I|f10 W|f11a S|f11c I|f11b S|f12 I|f13 s|15504 W|45241 W|g1 S|g2b S|g2 I|g3 I|g4 Hs|g4b HS|g5 Hs|g6a Sh|g6l Ih|g6r Sh|g7 Ih|h1 T|h2 T|h3 T|h4 T|h4p T|h5a T|h5b T|h5c T|h6 S|h7a R|h7b R|h8 T|h9 S|h10b s|h10 s|h11 I|i1 S|i1b s|i2b I|i2 I|i3 S|i4b R|i4a R|i4c S|i5 R|i6a R|i6 R|i7 U|i8 R|i10 S|i9 C|i11 R|j1 I|j2a R|j2b c|j3 S|j4 s|j5 Ih|j6 s'''
O={x.split()[0]:x.split()[1] for x in ORT.replace('\n','|').split('|')}
for n,c in enumerate(C):
    k=str(c['ad']); assert k in O,('ortam yok',k)
    for h in O[k]: ort(h,c['a'],c['b'],100+7*n)
for p,c in zip(C,C[1:]):
    if c['tur']!=p['tur']: ek('whooshes/whoosh-fast-soft',c['a']-.10,.09)
bs=lambda ad,d=0.:YOK if ad not in B or d>B[ad][1]-B[ad][0]+.4 else B[ad][0]+d
def patla(t,g=1.): ek('impacts/impact-heavy-hard',t,.5*g); ek('booms-and-bass/boom-drop-strong',t,.42*g); gurultu(t-.05,t+2.2,120,4200,.95*g,.05,2.,int(t*7))                       # dalga carpar
def damla(t,g=.3,h=1.): ek('everyday-props/props-drip',t,g,hiz=h)
def tik(t,g=.3,h=1.): ek('mechanical/mechanical-switch-light',t,g,hiz=h)
# acilis
ek('cinematic-hits/cinematic-thunder-massive',0,.34); ek('booms-and-bass/boom-hit-soft',w(0,'second'),.46); ek('reverse-whooshes/reverse-whoosh-medium-strong',bs('a3',-.9),.28); patla(w(1,'water')-.1,.62); ek('booms-and-bass/boom-drop-soft',w(1,'see'),.36)
for k,d in enumerate(DEK): ek('mechanical/mechanical-shutter-heavy',d-.02,.62); ek('mechanical/mechanical-ratchet-light',d+.12,.16)
ek('whooshes/whoosh-slow-medium',bs('a6',.5),.30); ek('data/data-countup-medium',w(3,'million')-.3,.24); ek('risers-and-fallers/riser-2s-soft',w(3,'life')-1.9,.26); ek('booms-and-bass/bass-sub-drop-medium',w(3,'life'),.44)
for i,k in ((4,'right'),(4,'why'),(5,'third')): ek('impacts/impact-deep-firm',w(i,k)-.04,.34)
[ek('foley/foley-wood-touch',bs('a7',.4+.52*k),.24,hiz=.7) for k in range(11)]; ek('mechanical/mechanical-latch-heavy',w(4,'open')-.1,.4,hiz=.7); patla(bs('a8',1.4),.7); ek('cinematic-hits/cinematic-metal-big',w(5,'wrong'),.26); ek('booms-and-bass/boom-hit-strong',w(5,'wrong'),.42)
# kaya
ek('whooshes/whoosh-slow-soft',bs('b1'),.26); ek('impacts/impact-deep-soft',w(6,'jument') if any(q.lower().startswith('jument') for q,_,_ in Z[6]['w']) else es(61.2),.34); ek('data/data-countup-short',w(8,'thirty')-.1,.24); [ek('impacts/impact-deep-soft',bs('b3',4.+.28*k),.12) for k in range(10)]
ek('mechanical/mechanical-slider-heavy',bs('b4',2.6),.40,hiz=.4); gurultu(bs('b4',2.6),bs('b4',4.6),70,600,.6,.1,1.2,41,lambda s:.5+.5*q_(P*7*s)); [ek('mechanical/mechanical-switch-light',bs('b4b',.3+.45*k),.22) for k in range(3)]; patla(bs('b5',3.),.55); ek('digital/digital-power-down',bs('b7',3.4),.18); ek('booms-and-bass/boom-hit-soft',w(12,'changed'),.40)
# vasiyet
ek('booms-and-bass/boom-hit-strong',w(13,'died'),.44); ek('foley/foley-paper-slide',bs('c1',.4),.34); [ek('money/'+m,bs('c3',.6+.55*k),.12) for k,m in enumerate(['money-coin-drop']*0)]; [ek('impacts/impact-light-hard',bs('c3',.5+.34*k),.10,hiz=1.5+.05*k) for k in range(16)]; ek('shimmers/shimmer-medium-soft',bs('c6',.4),.24)
[tik(bs(46423,.25*k),.16,1.4) for k in range(12)]; ek('impacts/impact-deep-firm',w(16,'catch'),.38); ek('whooshes/whoosh-slow-medium',w(17,'money'),.30); [ek('impacts/impact-medium-firm',bs('d0',.45+.3*k),.16,hiz=.9+.03*k) for k in range(7)]
[ek('interface/'+x,0,0.) for x in ()]; [ek('impacts/impact-light-firm',bs('d1',3.9+.17*k),.22,hiz=.95+.012*k) for k in range(17)]; ek('booms-and-bass/boom-hit-soft',w(20,'year'),.38); patla(bs('d2',4.2),.45); gurultu(bs(9666),bs('d3'),900,5200,.40,.1,.2,51,lambda s:.75+.25*q_(P*31*s)); patla(bs(47822,1.2),.7); [ek('impacts/impact-deep-soft',bs('d4',1.+.72*k),.18,hiz=.85+.03*k) for k in range(11)]
[ek('foley/foley-paper-touch',bs('c5',.4+.5*k),.42) for k in range(6)]; tik(w(23,'do'),.2); ek('mechanical/mechanical-ratchet-heavy',bs('d6',1.6),.24,hiz=.7); ek('booms-and-bass/boom-drop-strong',w(24,'smaller'),.44)
# titreme
ek('mechanical/mechanical-switch-heavy',bs('e1',1.),.44); ek('shimmers/shimmer-long-soft',bs('e1',1.1),.24); ek('impacts/impact-heavy-firm',bs('c7',1.5),.42); ek('risers-and-fallers/riser-2s-soft',w(26,'winter')-1.9,.28); ek('cinematic-hits/cinematic-thunder-big',w(26,'came'),.42)
def sars(a,b,g=.6):
    if a<-5: return
    gurultu(a,b,24,95,g,.3,.4,int(a),lambda s:.45+.55*np.abs(q_(P*3.7*s))); [ek('foley/foley-glass-touch',a+.3+.41*k,.14,hiz=.9+.07*(k%3)) for k in range(int((b-a)/.41)-1)]
sars(w(27,'whole'),B['e3b'][1],.7); patla(bs('e3b',.8),.9); sars(*B['e3c'],.6); gurultu(w(27,'slops'),w(27,'floor')+.8,900,5200,.20,.2,.8,61); ek('foley/foley-glass-slide',bs('e4',.8),.4); ek('impacts/impact-heavy-hard',bs('e4',1.2),.5); [ek('foley/foley-glass-touch',bs('e4',1.25+.11*k),.34,hiz=1.1+.09*(k%5)) for k in range(16)]; gurultu(*B['e4b'],600,6500,.42,.2,.3,62)
ek('foley/foley-wood-slide',bs('e5',1.2),.6,hiz=.35); ek('impacts/impact-deep-hard',bs('e5',2.2),.46); ek('booms-and-bass/boom-hit-soft',w(29,'time'),.36); ek('mechanical/mechanical-slider-heavy',bs('e6',2.),.34,hiz=.5); ek('mechanical/mechanical-slider-heavy',bs('e6',5.4),.34,hiz=.45)
gurultu(bs(34741),bs('e7',3.4),260,3400,.50,.15,.6,63,lambda s:.7+.3*q_(P*27*s)); gurultu(bs('e7'),bs('e7',3.8),50,180,.6,.2,.6,64,lambda s:.6+.4*q_(P*19*s)); ek('whooshes/whoosh-slow-medium',bs('e8',.3),.3); ek('cinematic-hits/cinematic-metal-big',w(31,'tight'),.30); ek('cinematic-hits/cinematic-metal-massive',w(31,'planet')-.1,.34); ek('booms-and-bass/bass-sub-drop-medium',w(32,'way'),.36)
# icerisi
patla(bs('f1',3.),.4); ek('shimmers/shimmer-medium-soft',bs('f2a',.6),.16); ek('booms-and-bass/boom-hit-soft',w(34,'looking'),.30); sars(*B['f2c'],.7); [ek('writing-and-drawing/writing-chalk-tick',bs('f3a',.25+.085*k),.30,hiz=.9+.02*(k%6)) for k in range(20)]; [ek('writing-and-drawing/writing-chalk-tick',bs('f3a',2.5+.085*k),.26,hiz=1.1) for k in range(10)]; patla(bs('f3b',3.2),.5)
[ek('mechanical/mechanical-ratchet-heavy',bs('f4a',.4+1.3*k),.22,hiz=.8) for k in range(6)]; ek('impacts/impact-medium-hard',w(36,'snapped'),.6,hiz=1.3); ek('swishes-and-zips/swish-hard' if False else 'whooshes/whoosh-fast-hard',w(36,'snapped')+.06,.4); gurultu(bs('f4c',.1),B['f4c'][1]-.4,300,2600,.45,1.6,.1,71); ek('everyday-props/props-splash',B['f4c'][1]-.42,.7); patla(B['f4c'][1]-.42,.5); gurultu(bs('f4d'),bs('f4d',2.2),200,1500,.42,.05,1.8,72)
[ek('foley/foley-fabric-slide',bs('f6c',.3+.62*k),.34) for k in range(5)]; ek('shimmers/shimmer-short-soft',bs('f6a',.6),.18); ek('booms-and-bass/boom-hit-soft',w(38,'oil'),.36); sars(*B['f7'],.7); patla(bs('f8b',2.),.8); ek('impacts/impact-heavy-hard',w(40,'went')-.3,.4); [ek('impacts/impact-medium-firm',bs('f8a',.5+.7*k),.24,hiz=.8) for k in range(4)]
gurultu(*B['f9'],24,80,.5,1.,1.,73,lambda s:.4+.6*np.abs(q_(P*.55*s))); [ek('booms-and-bass/bass-808-short',bs('f9',.5+1.1*k),.18) for k in range(7)]; ek('foley/foley-fabric-slide',bs('f10',1.),.3,hiz=.6); ek('risers-and-fallers/riser-2s-strong',bs('f11a',.6),.30); patla(w(43,'top')-.05,1.); gurultu(*B['f11c'],250,3600,.75,.2,.4,74); gurultu(*B['f11b'],300,4200,.45,.2,.5,75)
gurultu(*B['f12'],120,1400,.32,.3,.4,76,dalg(.6,.5)); ek('mechanical/mechanical-latch-heavy',w(44,'open')-.05,.6,hiz=.65); gurultu(w(44,'door'),bs('f13',5.),180,2800,.7,.3,2.4,77); ek('booms-and-bass/boom-hit-soft',w(45,'now') if any(q.lower().startswith('now') for q,_,_ in Z[45]['w']) else YOK,.34)
# firtina gunu
ek('cinematic-hits/cinematic-thunder-massive',bs(15504,.7),.55); ek('whooshes/whoosh-slow-hard',bs('g1',-.3),.30); patla(w(46,'thirty'),.9); patla(bs('g2b',2.4),.9); ek('foley/foley-glass-slide',w(47,'broken'),.4); gurultu(*B['g2'],150,1700,.42,.2,.3,81,dalg(.5,.5)); [ek('foley/foley-wood-touch',bs('g2',1.+1.4*k),.34,hiz=.6) for k in range(5)]; [ek('foley/foley-wood-touch',bs('g3',.5+.6*k),.2,hiz=.75) for k in range(12)]
patla(bs('g4b',3.4),.6); ek('booms-and-bass/boom-hit-soft',w(50,'hears'),.40); ek('impacts/impact-deep-firm',w(51,'rescue'),.36); ek('impacts/impact-deep-firm',w(51,'see'),.36); [ek('foley/foley-wood-touch',bs('g7',.3+.46*k),.34,hiz=.72) for k in range(11)]; ek('risers-and-fallers/riser-4s-strong',w(52,'opens')-3.9,.34); ek('mechanical/mechanical-latch-heavy',w(52,'opens'),.65,hiz=.6); ek('foley/foley-wood-slide',w(52,'opens')+.15,.6,hiz=.5)
# saat durur
patla(bs('h1',.1),.7); [tik(w(53,'stop')-1.6+.4*k,.4,1.1) for k in range(4)]; ek('risers-and-fallers/faller-1s-strong',w(53,'stop')-.2,.44); ek('booms-and-bass/boom-drop-strong',w(53,'clock'),.6); ek('whooshes/whoosh-slow-soft',bs('h2'),.24); ek('reverse-whooshes/reverse-whoosh-long-strong',bs('h3',-1.6),.34); ek('cinematic-hits/cinematic-slam-massive',w(55,'hit')-.03,.5); ek('impacts/impact-deep-firm',w(56,'gone'),.3)
[ek('whooshes/whoosh-medium-soft',bs('h4p',.2+.25*k),.12) for k in range(4)]; ek('shimmers/shimmer-short-soft',w(56,'faces'),.2); ek('booms-and-bass/boom-hit-soft',w(57,'shadow'),.36); ek('whooshes/whoosh-slow-hard',w(57,'around')-.6,.3); ek('booms-and-bass/bass-sub-drop-medium',w(57,'man'),.4); [ek('booms-and-bass/bass-808-short',bs('h5c',.2+.95*k),.30) for k in range(6)]; ek('risers-and-fallers/riser-1s-strong',w(58,'half')-1.,.36); patla(w(58,'half')+.4,.85)
ek('foley/foley-wood-touch',bs('h7a',.6),.5,hiz=.5); ek('risers-and-fallers/riser-1s-soft',w(59,'eighteen')-1.,.3); ek('cinematic-hits/cinematic-metal-massive',w(59,'eighteen')-.02,.6); ek('impacts/impact-deep-hard',w(59,'eighteen'),.6); ek('reverse-whooshes/reverse-whoosh-long-strong',DUR-2.,.42); ek('mechanical/mechanical-shutter-heavy',DUR-.02,.85); ek('booms-and-bass/bass-sub-drop-short',DUR+.05,.4)
gurultu(es(625.1),w(61,'shut'),200,4200,.42,.02,.3,91); patla(w(61,'shut')+.14,1.05); gurultu(w(61,'shut')+.10,w(61,'shut')+2.0,160,5200,.8,.10,.9,92); ek('mechanical/mechanical-latch-heavy',w(61,'shut')-.06,.7,hiz=.6); ek('impacts/impact-heavy-hard',w(61,'shut')-.04,.8); ek('booms-and-bass/boom-drop-strong',w(61,'shut'),.55); [ek('foley/foley-wood-touch',bs('h10b',t_),.28,hiz=.6) for t_ in (1.65,3.40,3.72)]; [damla(bs('h11',.3+.55*k),.34,.8+.1*k) for k in range(5)]
# neden ayakta
patla(bs('i1',3.),.75); ek('booms-and-bass/boom-hit-strong',w(64,'snap'),.4); [ek('digital/digital-blip-subtle',bs('i2',.4+.6*k),.24) for k in range(4)]; ek('digital/digital-power-up',bs('i2b',.4),.16); patla(w(66,'hit'),1.); [ek('foley/foley-plastic-touch',w(67,'four')-.2+.22*k,.5,hiz=.9) for k in range(4)]; gurultu(*B['i4a'],700,3600,.18,.1,.3,95,lambda s:.3+.7*(q_(P*3.7*s)>0)); sars(w(67,'shivered'),w(67,'quiet'),.5)
ek('cinematic-hits/cinematic-metal-big',w(68,'cables'),.32); [ek('foley/foley-paper-touch',bs('i6a',.2+.4*k),.34) for k in range(8)]; [ek('impacts/impact-deep-firm',bs('i6',.62*4.07+.04*k),.30) for k in range(3)]; ek('booms-and-bass/boom-drop-strong',w(69,'one'),.42); [ek('foley/foley-wood-slide',bs('i7',1.+1.5*k),.22,hiz=.3) for k in range(5)]; ek('cinematic-hits/cinematic-metal-big',bs('i7',5.6),.26); ek('digital/digital-power-down',bs('i8',1.2),.28); ek('booms-and-bass/boom-hit-soft',w(71,'there'),.42)
patla(bs('i10',2.4),.6); [ek('mechanical/mechanical-slider-heavy',bs('i9',.6+1.7*k),.24,hiz=.45) for k in range(4)]; [tik(bs('i11',.2+.25*k),.20,1.7) for k in range(13)]
# son
[ek('mechanical/mechanical-switch-heavy',bs('j1',1.+1.1*k),.36,hiz=.9-.03*k) for k in range(6)]; ek('mechanical/mechanical-latch-heavy',w(73,'photograph'),.4,hiz=.7); [ek('shimmers/shimmer-short-soft',bs('j2b',.6+1.5*k),.26) for k in range(3)]; patla(bs('j3',3.6),.8); ek('booms-and-bass/boom-hit-soft',w(76,'open'),.4); ek('booms-and-bass/boom-hit-soft',w(77,'helicopter'),.34); tik(SON-7.4+1.15,.4,1.2); ek('impacts/impact-deep-soft',w(77,'what',1) if sum(q.lower().startswith('what') for q,_,_ in Z[77]['w'])>1 else 775.4,.34)
fx=out[:N].copy(); fx/=max(1.,np.abs(fx).max()/.92); sf.write('/dev/shm/door/fx.wav',fx,sr)
_a=lambda i:Z[i]['a']; _b=lambda i:Z[i]['b']
M=[('Interloper',0.,_a(6)+1.,72.,0.),('Lost_Frontier',_a(6)-.4,_a(101)+.6,40.,0.),('Rising_Tide',_a(101)-.7,_a(25)+.6,0.,-.5),('With_the_Sea',_a(25)-.6,_a(27)+.8,30.,0.),('Oppressive_Gloom',_a(27)-.6,_a(33)+.9,0.,0.),('Ossuary_7_-_Resolve',_a(33)-.6,_a(104)+.6,20.,-.5),('Anxiety',_a(104)-.6,_a(46)+.5,0.,-.5),('Stormfront',_a(46)-.6,w(53,'clock')+.1,0.,.5),('The_Dread',w(53,'clock')+.9,es(625.1),0.,-1.),('Heart_of_Nowhere',_a(61)+3.6,_a(64)+1.2,0.,0.),('Ossuary_7_-_Resolve',_a(64)-.4,_a(73)+1.,104.,-.5),('Heart_of_Nowhere',_a(73)-.4,SON,62.,.5)]
mus=np.zeros(N,np.float32)
def yukle(ad,ss,d,db):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f'/dev/shm/door/muz/{ad}.mp3','-ac','1','-ar',str(sr),'-af','acompressor=threshold=-26dB:ratio=2.2:attack=30:release=400','-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); assert len(a)>d*sr*.98,(ad,len(a)/sr,d); return a/(np.sqrt((a**2).mean())+1e-9)*.10*10**(db/20)
for ad,a,b,ss,db in M:
    x=yukle(ad,ss,b-a,db); m=len(x); fo=.25 if ad in('Stormfront','The_Dread') else 2.; e=np.minimum(1,np.arange(m)/(1.6*sr if a>0 else .2*sr))*np.minimum(1,(m-np.arange(m))/(fo*sr)); k=int(a*sr); q=min(m,N-k); mus[k:k+q]+=(x*e)[:q]
for t,d in ((w(0,'second')+.2,.7),(w(3,'life')+.1,.7),(w(101,'days')+.2,.5),(w(24,'smaller')+.1,.6),(w(34,'shakes')+.3,.5),(w(44,'door')+.1,.5),(w(55,'hit')+.1,.6)):                     # sessizlik anlari
    if t<-5: continue
    a,b=int(t*sr),int((t+d)*sr); r=int(.22*sr); g=np.ones(N,np.float32); g[a:b]=.18; g[a-r:a]=np.linspace(1,.18,r); g[b:b+r]=np.linspace(.18,1,r); mus*=g
mus[-int(2.5*sr):]*=np.linspace(1,0,int(2.5*sr)); y=mus+fx*.85; y/=max(1.,np.abs(y).max()/.95); sf.write('/dev/shm/door/yatak.wav',y,sr); print('dusen',' '.join(DUSEN)); print('yatak',round(len(y)/sr,1),'fx tepe',round(float(np.abs(fx).max()),2),'fx rms',round(float(20*np.log10(np.sqrt((fx**2).mean()))),1),'muz rms',round(float(20*np.log10(np.sqrt((mus**2).mean()))),1))
