# ses.py : efekt + ortam + muzik yatagi -> /dev/shm/taiga/yatak.wav (konusma ayri; vo_mix.py karistirir). Efektler CC0 sfx-kit + kendi sentez (ruzgar, kar adimi, ates, kus, pervane, tren, tufek yankisi)
import json,sys,subprocess,numpy as np,soundfile as sf
sys.path[:0]=['/home/user/Filmler/kanal4/taiga5','/home/user/Filmler/kanal4/taiga1']; from plan import cekim,SON; import re; CAGRI=eval(re.search(r'^CAGRI=(\[.*?\])   #',open('/home/user/Filmler/kanal4/taiga5/film.py').read(),re.M).group(1))
sr=48000; N=int(SON*sr); out=np.zeros(N+4*sr,np.float32); K='/home/user/Filmler/_sfx/sfx-kit/sounds'; Z={z['i']:z for z in json.load(open('/dev/shm/taiga/zaman.json'))['sat']}
class Yok(Exception): pass
def w(i,k,n=0):
    if i not in Z: raise Yok(i)
    h=[a for q,a,b in Z[i]['w'] if q.lower().strip('.,?!"').startswith(k)]
    if len(h)<=n: raise Yok((i,k,n))
    return h[n]
def w_(i,k,n=0):
    h=[a for q,a,b in Z[i]['w'] if q.lower().strip('.,?!"').startswith(k)]; assert len(h)>n,(i,k,n); return h[n]
def kat(x,t,g=1.):
    k=int(max(0,t)*sr); m=min(len(x),len(out)-k); out[k:k+m]+=(x[:m]*g).astype(np.float32)
def ek(ad,t,g=.4,d=None,hiz=1.):
    a,r=sf.read(f'{K}/{ad}.wav',dtype='float32',always_2d=True); a=a.mean(1); a=np.interp(np.arange(0,len(a),r/sr*hiz),np.arange(len(a)),a).astype(np.float32)
    if d: a=a[:int(d*sr)].copy(); m=min(2400,len(a)); a[-m:]*=np.linspace(1,0,m)
    kat(a,t,g)
def gurultu(t0,t1,lo,hi,g,fi=.12,fo=.12,tohum=1,mod=None):
    if t1<=t0+.05: return
    t0=max(0,t0); m=int((t1-t0)*sr); u=-(-m//4800)*4800; x=np.random.default_rng(tohum).standard_normal(u,np.float32); Fq=np.fft.rfft(x); fr=np.fft.rfftfreq(u,1/sr); Fq*=1/(1+(lo/np.maximum(fr,1))**4)/(1+(fr/hi)**4); x=np.fft.irfft(Fq,u)[:m]; x/=np.sqrt((x**2).mean())+1e-9
    e=np.minimum(1,np.arange(m)/(fi*sr))*np.minimum(1,(m-np.arange(m))/(fo*sr))
    if mod is not None: e=e*mod(t0+np.arange(m)/sr)
    k=int(t0*sr); out[k:k+m]+=(x*e*g*.12).astype(np.float32)[:len(out)-k]
def bant(m,lo,hi,tohum):
    u=-(-m//4800)*4800; x=np.random.default_rng(tohum).standard_normal(u); Fq=np.fft.rfft(x); fr=np.fft.rfftfreq(u,1/sr); Fq*=1/(1+(lo/np.maximum(fr,1))**4)/(1+(fr/hi)**4); x=np.fft.irfft(Fq,u)[:m]; return x/(np.sqrt((x**2).mean())+1e-9)
C=cekim(); B={c['ad']:(c['a'],c['b']) for c in C}; q_=np.sin; P=2*np.pi
OFS={c['ad']:c['of'] for c in C}; bs=lambda ad,d=0.:B[ad][0]+d-OFS.get(ad,0.)
dalg=lambda h,d,f=0.: (lambda s:1-d+d*(.5+.5*q_(P*h*s+f+1.3*q_(P*h*.37*s))))
def pervane(a,b,g,uzak=False):                                 # Mi-8: 5 pala, ~16 Hz
    p=lambda s:.25+.75*np.maximum(0,q_(P*16.*s))**3
    gurultu(a,b,55,240 if uzak else 520,.62*g,.25,.25,3,p); gurultu(a,b,60,150,.25*g,.25,.25,4)
    if not uzak: gurultu(a,b,900,3200,.16*g,.2,.2,5,p); gurultu(a,b,1900,2300,.05*g,.2,.2,6)
def adim(t,g=.3,kar=True,tohum=0):                              # kar: gicirtili ezilme ; toprak: kisa bogus
    m=int((.26 if kar else .16)*sr); R=np.random.default_rng(int(t*1000)+tohum); x=bant(m,900 if kar else 160,5200 if kar else 1300,int(t*997)); s=np.arange(m)/sr; e=np.exp(-((s-.055)/.045)**2)+.55*np.exp(-((s-.15)/.05)**2) if kar else np.exp(-s*34)*np.minimum(1,s*300)
    if kar: gr=np.interp(np.arange(m),np.arange(0,m,90),R.uniform(.1,1.,-(-m//90))); e=e*gr
    kat(x*e,t,g*.16); kat(bant(m,50,140,int(t*991))*np.exp(-s*22)*np.minimum(1,s*200),t,g*.16)
def yuru(a,b,ara=.56,g=.3,kar=True): [adim(a+.1+ara*k,g*(1 if k%2 else .84),kar) for k in range(int((b-a-.15)/ara)+1)]
def kus(a,b,g,tohum):                                           # uzak orman kuslari
    R=np.random.default_rng(tohum); t=a+R.uniform(.1,.9)
    while t<b-.5:
        f0=R.uniform(2600,4700); n=R.integers(2,6); u=R.uniform(.07,.13); sl=R.uniform(-.25,.35)
        for k in range(n):
            m=int(u*sr); s=np.arange(m)/m; f=f0*(1+sl*s+.05*np.sin(P*3*s)); x=np.sin(P*np.cumsum(f)/sr)*np.sin(np.pi*s)**2; [kat(x,t+k*u*1.35+d,g*.035*v) for d,v in ((0,1),(.11,.32),(.23,.16))]
        t+=R.uniform(1.1,2.9)
def ates(a,b,g,tohum):
    gurultu(a,b,40,260,.18*g,.3,.3,tohum,dalg(1.7,.5)); R=np.random.default_rng(tohum+7); t=a
    while t<b-.1:
        m=int(R.uniform(.004,.022)*sr); x=bant(max(m,64),900,R.uniform(3000,9000),int(t*1e4)); x=x*np.exp(-np.arange(len(x))/len(x)*5); kat(x,t,g*R.uniform(.008,.05)); t+=R.exponential(.10)
def cirp(a,b,g,tohum):                                          # yaz gecesi cekirgeleri
    m=int((b-a)*sr); s=np.arange(m)/sr; x=np.zeros(m)
    for f,h,fz in ((4150,14,0),(4420,11.5,1.7)): x+=np.sin(P*f*s)*np.maximum(0,np.sin(P*h*s+fz))**2*(np.sin(P*.62*s+fz)>-.2)
    e=np.minimum(1,s/.3)*np.minimum(1,(s[-1]-s)/.3); kat(x*e,a,g*.010)
def tufek(t,g=1.):
    m=int(3.2*sr); s=np.arange(m)/sr; x=bant(m,70,6500,5)*np.exp(-s*34)+.55*bant(m,40,320,6)*np.exp(-s*9)
    for d,v,h in ((.21,.34,2200),(.47,.24,1500),(.83,.17,1000),(1.35,.10,700)): k=int(d*sr); x[k:]+=v*(bant(m-k,60,h,int(d*100))*np.exp(-s[:m-k]*5)*np.minimum(1,s[:m-k]*40))
    kat(x,t,g*.20)
def ort(k,a,b,s):
    a-=.06; b+=.06
    if k in 'Nn': g=1. if k=='N' else .5; gurultu(a,b,120,620,.30*g,tohum=s,mod=dalg(.13,.6)); gurultu(a,b,900,3600,.085*g,tohum=s+1,mod=dalg(.17,.7,1.)); gurultu(a,b,40,120,.18*g,tohum=s+2)
    if k=='S': gurultu(a,b,150,900,.46,tohum=s,mod=dalg(.21,.6)); gurultu(a,b,1400,5200,.13,tohum=s+1,mod=dalg(.29,.7,1.))
    if k=='I': gurultu(a,b,45,190,.17,tohum=s,mod=dalg(.11,.5)); gurultu(a,b,200,700,.05,tohum=s+1,mod=dalg(.15,.7))
    if k=='F': ates(a,b,1.,s)
    if k=='f': ates(a,b,.45,s)
    if k=='D': gurultu(a,b,300,1700,.11,tohum=s,mod=dalg(.16,.6)); gurultu(a,b,2600,8000,.045,tohum=s+1,mod=dalg(.21,.7)); kus(a,b,1.,s)
    if k=='d': gurultu(a,b,300,1700,.07,tohum=s,mod=dalg(.16,.6)); kus(a,b,.5,s)
    if k=='K': gurultu(a,b,200,1200,.07,tohum=s,mod=dalg(.12,.6)); cirp(a,b,1.,s)
    if k=='R': gurultu(a,b,350,2600,.34,tohum=s,mod=dalg(.31,.25)); gurultu(a,b,2600,8000,.10,tohum=s+1,mod=dalg(.7,.3))
    if k=='V': gurultu(a,b,30,95,.42,tohum=s,mod=dalg(.17,.5)); gurultu(a,b,2600,7000,.010,tohum=s+1)
    if k=='H': pervane(a,b,.85)
    if k=='h': pervane(a,b,.40,True)
    if k=='C': gurultu(a,b,220,1500,.30,tohum=s,mod=dalg(.9,.35)); gurultu(a,b,60,220,.22,tohum=s+1); gurultu(a,b,1500,4200,.06,tohum=s+2,mod=dalg(1.7,.5))
    if k=='P': gurultu(a,b,70,420,.42,tohum=s); gurultu(a,b,800,2600,.05,tohum=s+1)
    if k=='T':
        gurultu(a,b,50,360,.36,tohum=s,mod=dalg(.8,.3)); t=a+.15
        while t<b-.3: [ek('impacts/impact-medium-firm',t+d,.13,hiz=.8) for d in (0,.13,.42,.55) if t+d<b-.1]; t+=1.18
ORT='''n0 N|35055 N|n2 N|t1 N|n3 n|n4 If|n5 N|n6 N|n7 N|n8 N|24596 h|26581 n|35822 C|38516 n|24697 H|35078 h|6926 H|t2 H|16129 h|41380 d|g1 dh|g2 D|g3 D|g4 D|g5 D|g6 D|g7 d|g8 d|g9 d|g10 D|g11 I|i1 I|i2 I|i3 F|21856 F|i4 f|7090 F
r1 If|28343 n|r2 D|r3 D|10086 n|11145 R|r4 D|r5 d|r6 Kf|t3 V|r7 K|r8 If|10070 n|l1 I|l2 I|l3 d|l4 I|l5 I|l6 V|45669 K|s1 K|s2 V|46100 K|s4 K|l7 D|l8 S|d1 S|10244 S|d2 I|d3 N|d4 N|d5 n|d6 I|d7 d|d8 D|d9 Kf|d10 I|d11 I|6952 H|d12 D|d13 D
c1 D|c2 I|c3 V|25136 R|c4 n|c5 I|c6 I|c7 V|c8 I|c9 In|19240 n|c10 In|c11 n|c12 I|c13 N|t4 N|c14 N|27029 n|w1 H|w2 P|w3 T|4154 C|17165 n|w5 If|w6 N|w7 N|w8 I|34951 N|w10 N|t5 d|w11 D|w11b nR|w12 If|w13 N
g3x D|r4x D|d8x D|14774 D|43171 f|48789 I|48790 I|23817 N|34631 n|27715 T|3453 I|3298 P|5289 d|31733 n|38827 n|e1 N|48989 D|9773 D|e2 N|e3 N|34873 N|e3b N|e4 F|6965 If|e5 N|e6 N'''
O={x.split()[0]:x.split()[1] for x in ORT.replace('\n','|').split('|')}
for n,c in enumerate(C):
    k=str(c['ad']); assert k in O,('ortam yok',k)
    for h in O[k]: ort(h,c['a'],c['b'],100+7*n)
for p,c in zip(C,C[1:]):
    if c['tur']!=p['tur']: ek('whooshes/whoosh-fast-soft',c['a']-.10,.07)
ATLA=[]
for _k in ["ek('booms-and-bass/bass-rumble-short',.05,.30)", "ek('booms-and-bass/boom-hit-soft',w(0,'person')-.03,.46)", "ek('whooshes/whoosh-slow-soft',w(0,'scarecrow')-.45,.30)", "ek('booms-and-bass/boom-drop-soft',w(0,'scarecrow')-.03,.46)", "[ek('foley/foley-fabric-slide',t,.22,hiz=.7) for t in (1.7,3.5,5.3)]", "ek('impacts/impact-deep-soft',w(0,'birds')-.05,.34)", "ek('booms-and-bass/bass-rumble-short',w(1,'wolf')-.1,.36)", '[adim(6.5+.52*k,.20) for k in range(6)]', "tufek(w(1,'fired')+.12,1.)", "ek('foley/foley-fabric-slide',w(1,'put')-.1,.30,hiz=.8)", "ek('booms-and-bass/boom-drop-strong',w(2,'is')+.02,.50)", "ek('impacts/impact-deep-firm',w(3,'eighty')-.03,.34)", "ek('shimmers/shimmer-long-soft',w(3,'light'),.16)", "ek('whooshes/whoosh-slow-soft',bs('t1',-.2),.26)", "ek('data/data-countup-short',w(3,'hundred')-.1,.20)", "ek('impacts/impact-deep-soft',w(3,'miles'),.34)", "ek('whooshes/whoosh-slow-medium',B[24596][0],.18)", 'ek(\'booms-and-bass/boom-hit-soft\',w(4,"isn\'t"),.34)', "ek('reverse-whooshes/reverse-whoosh-medium-strong',w(4,'then')-1.1,.24)", "ek('booms-and-bass/boom-hit-strong',w(4,'then')+.15,.40)", "ek('impacts/impact-deep-firm',w(4,'then')+.9,.34)", 'ek(\'risers-and-fallers/riser-2s-soft\',w(5,"shouldn\'t")-1.7,.28)', "ek('impacts/impact-deep-firm',w(6,'summer')-.1,.30)", "ek('whooshes/whoosh-slow-medium',bs('t2',.2),.24)", "ek('booms-and-bass/boom-hit-soft',w(7,'straight'),.42)", "ek('impacts/impact-deep-firm',w(7,'who'),.32)", "yuru(bs('g3',.2),B['g3'][1],.62,.24,False)", "yuru(*B['g4'],.60,.26,False)", "ek('mechanical/mechanical-latch-light',w(8,'pistol')-.05,.36)", "yuru(*B['g5'],.66,.16,False)", "ek('foley/foley-wood-touch',w(9,'stick'),.34,hiz=.7)", "ek('booms-and-bass/boom-hit-soft',w(9,'hut'),.36)", "ek('foley/foley-wood-touch',w(9,'pocket')-.1,.2)", "ek('risers-and-fallers/riser-1s-soft',w(9,'door')-1.,.24)", "ek('foley/foley-wood-slide',w(9,'opens')-.35,.65,hiz=.32)", "ek('mechanical/mechanical-latch-heavy',w(9,'opens')-.45,.34,hiz=.6)", "ek('booms-and-bass/bass-sub-drop-medium',w(9,'opens')+.1,.36)", "[adim(bs('g9',.5+.9*k),.10,False) for k in range(2)]", "ek('foley/foley-wood-touch',bs('g11',.5),.26,hiz=.55)", "ek('booms-and-bass/boom-drop-soft',w(11,'dark')-.1,.40)", "ek('reverse-whooshes/reverse-whoosh-medium-soft',w(11,'cry')-1.,.20)", "ek('foley/foley-fabric-slide',w(12,'bread')-.2,.30,hiz=.7)", 'ek(\'booms-and-bass/boom-hit-soft\',w(12,"haven\'t"),.36)', "ek('booms-and-bass/boom-hit-strong',w(13,'running'),.36)", "ek('impacts/impact-deep-firm',w(14,'karp')-.05,.32)", "tufek(w(14,'shot')+.05,.75)", "yuru(*B['r2'],.58,.24,False)", "yuru(*B['r3'],.60,.22,False)", "ek('whooshes/whoosh-slow-soft',w(14,'disappeared')-.2,.28)", "ek('booms-and-bass/boom-hit-strong',w(15,'armed')-.05,.40)", "yuru(*B['r4'],.54,.30,False)", "[adim(bs('r5',.2+.5*k),.30-.03*k,False) for k in range(6)]", "[(ek('impacts/impact-medium-soft',bs('r6',.5+.95*k),.22,hiz=.8),adim(bs('r6',.72+.95*k),.34,False)) for k in range(6)]", "ek('whooshes/whoosh-slow-medium',bs('t3',-.1),.24)", "ek('data/data-progress-short',bs('t3',.4),.14)", "yuru(*B['r7'],.62,.22,False)", "[ek('foley/foley-wood-slide',bs('r8',.3+1.15*k),.12,hiz=.35) for k in range(4)]", "ek('shimmers/shimmer-medium-soft',w(17,'agafia'),.22)", "ek('booms-and-bass/boom-hit-soft',w(18,'cannot') if any(q.lower().startswith('cannot') for q,_,_ in Z[18]['w']) else w(18,'buy'),.32)", "ek('foley/foley-paper-slide',bs('l1',1.),.30,hiz=.6)", "[ek('foley/foley-wood-touch',bs('l2',.3+.62*k),.30,hiz=.75+.06*(k%2)) for k in range(7)]", "ek('impacts/impact-light-firm',w(19,'rust'),.26,hiz=.7)", "ek('cinematic-hits/cinematic-metal-big',w(19,'rust')+.05,.12)", "ek('foley/foley-paper-touch',bs('l4',.6),.3)", "ek('booms-and-bass/boom-hit-strong',w(20,'salt')-.03,.38)", "ek('shimmers/shimmer-medium-sparkle',bs('l6',.2),.16)", "ek('booms-and-bass/boom-hit-soft',w(20,'salt',1),.42)", "ek('shimmers/shimmer-long-soft',w(21,'move')-.4,.26)", "ek('whooshes/whoosh-slow-soft',bs('s2'),.26)", "[ek('tones/tone-ding-high',bs('s2',.35+.62*k),.055,d=.22,hiz=1.) for k in range(9)]", "ek('booms-and-bass/boom-hit-soft',w(22,'satellites'),.36)", "ek('foley/foley-wood-slide',bs('l8',.3),.6,hiz=.34)", "ek('mechanical/mechanical-latch-heavy',bs('l8',.1),.34,hiz=.6)", "ek('booms-and-bass/boom-drop-strong',w(23,'white')-.02,.50)", "ek('foley/foley-wood-slide',bs('d2',.9),.26,hiz=.6)", "ek('impacts/impact-deep-firm',w(25,'sixteenth')-.05,.34)", "ek('booms-and-bass/bass-sub-drop-medium',w(25,'died')-.05,.42)", "ek('digital/digital-power-down',bs('d4',3.),.10)", "ek('impacts/impact-deep-soft',w(25,'remember'),.34)", "ek('foley/foley-paper-slide',bs('d5',.8),.42,hiz=.45)", "ek('foley/foley-fabric-touch',bs('d6',.6),.28)", "ek('booms-and-bass/boom-hit-soft',w(26,'gone'),.38)", "ek('shimmers/shimmer-long-soft',w(27,'something')-.1,.30)", "ek('booms-and-bass/boom-hit-soft',w(27,'single'),.36)", "[ek('foley/foley-wood-touch',bs('d8',.4+.8*k),.26,hiz=.8) for k in range(4)]", "[ek('writing-and-drawing/writing-pencil-tick',w(29,'eighteen')-.2+.085*k,.22,hiz=1.1+.02*(k%5)) for k in range(18)]", "ek('impacts/impact-deep-firm',w(29,'eighteen')+.1,.34)", "ek('foley/foley-wood-slide',bs('d11',.7),.24,hiz=.4)", "ek('impacts/impact-deep-soft',w(29,'four'),.32)", "ek('booms-and-bass/boom-hit-soft',w(30,'hard'),.30)", "ek('booms-and-bass/boom-drop-strong',w(31,'dead')-.03,.56)", "yuru(*B['c1'],.6,.22,False)", "[ek('foley/foley-plastic-slide',bs('c2',.3+.9*k),.34,hiz=.9+.1*k) for k in range(5)]", "[ek('foley/foley-plastic-touch',bs('c3',.3+.55*k),.36,hiz=.8+.07*k) for k in range(6)]", "ek('impacts/impact-deep-firm',w(33,'autumn')-.05,.32)", "ek('booms-and-bass/boom-hit-soft',w(33,'no')-.03,.38)", "for i,k in ((34,'sixth'),(34,'savin'),(34,'natalia')): ek('impacts/impact-deep-hard',w(i,k)-.05,.36); ek('booms-and-bass/boom-hit-soft',w(i,k),.30)", "ek('booms-and-bass/boom-hit-soft',w(35,'us'),.36)", "ek('whooshes/whoosh-slow-soft',bs('c7'),.26)", "[ek('pops/pop-small-bubble',bs('c7',.5+.7*k),.10,hiz=.5+.05*(k%4)) for k in range(9)]", "ek('booms-and-bass/bass-sub-drop-medium',w(35,'alone')-.1,.40)", "ek('reverse-whooshes/reverse-whoosh-long-soft',w(36,'quiet')-1.9,.26)", "ek('booms-and-bass/boom-drop-soft',w(36,'stopped'),.42)", "ek('impacts/impact-deep-firm',w(36,'sixteenth')-.05,.40)", "ek('shimmers/shimmer-medium-soft',w(36,'twenty')-.1,.18)", "ek('foley/foley-wood-touch',bs('c12',1.),.5,hiz=.6)", "[ek('foley/foley-fabric-slide',bs('c13',.2+.72*k),.30,hiz=.55) for k in range(5)]", "[adim(bs('c13',.45+.72*k),.22) for k in range(5)]", "ek('data/data-progress-short',bs('t4',.2),.12)", "ek('impacts/impact-deep-firm',w(37,'fifteen')-.05,.30)", "ek('impacts/impact-deep-firm',w(37,'eight')-.05,.32)", 'ek(\'booms-and-bass/boom-hit-soft\',w(37,"can\'t"),.32)', "ek('booms-and-bass/boom-hit-soft',w(38,'saw'),.30)", "ek('whooshes/whoosh-slow-medium',w(38,'anyway')-.2,.26)", "ek('foley/foley-plastic-slide',bs('w3',.2),.12,hiz=.5)", "[ek('impacts/impact-light-soft',bs(17165,.15+.24*k),.34,hiz=.7+.07*(k%3)) for k in range(6)]", "[ek('writing-and-drawing/writing-pencil-write',bs('w5',.8+1.9*k),.26,hiz=.8) for k in range(3)]", "ek('foley/foley-wood-slide',bs('w6',1.2),.46,hiz=.34)", "ek('mechanical/mechanical-latch-heavy',bs('w6',2.1),.4,hiz=.6)", 'ek(\'booms-and-bass/boom-hit-soft\',w(40,"wouldn\'t"),.42)', "ek('everyday-props/props-splash',bs('w7',.8),.24,hiz=.7)", "ek('everyday-props/props-drip',bs('w7',2.1),.22)", "ek('reverse-whooshes/reverse-whoosh-medium-soft',w(42,'where')-1.1,.24)", 'ek(\'booms-and-bass/boom-hit-soft\',w(42,"isn\'t"),.44)', "ek('whooshes/whoosh-slow-soft',bs('t5'),.24)", "ek('data/data-progress-short',bs('t5',.3),.13)", "ek('shimmers/shimmer-long-soft',w(43,'born')-.2,.32)", "ek('booms-and-bass/boom-hit-strong',w(43,'born'),.36)", "ek('booms-and-bass/boom-hit-soft',w(44,'exactly'),.44)", "ek('shimmers/shimmer-medium-soft',w(44,'exactly')+.1,.22)", "yuru(*B['e1'],.58,.26)", '[adim(bs(9773,.3+.52*k),.20,False) for k in range(8)]', "ek('booms-and-bass/bass-rumble-medium',bs(48989),.36)", "ek('booms-and-bass/boom-hit-strong',w(45,'bear')-.03,.40)", "ek('impacts/impact-deep-firm',w(45,'twenty')-.05,.32)", "ek('impacts/impact-deep-firm',w(46,'december')-.1,.32)", "ek('impacts/impact-medium-hard',bs('e3b',.5),.44,hiz=.8)", "ek('foley/foley-wood-touch',bs('e3b',.55),.5,hiz=.6)"]:
    try: exec(_k)
    except (Yok,KeyError) as _e: ATLA.append(_k[:60])
print('atlanan efekt',len(ATLA),*ATLA,sep='\n  ')
yuru(w(8,'four')+1.9,w(9,'first')-.1,.52,.30,False)
for s,n,_,_,_ in CAGRI: ek('mechanical/mechanical-switch-light',s+1.15,.42,hiz=1.2); ek('tones/tone-ding-high',s+1.17,.07)
ek('booms-and-bass/boom-hit-soft',w(48,'stay')-.03,.40)
fx=out[:N].copy(); fx/=max(1.,np.abs(fx).max()/.92); sf.write('/dev/shm/taiga/fx.wav',fx,sr)
_a=lambda i:Z[i]['a']; _b=lambda i:Z[i]['b']
M=[('Frozen_Star',0.,_a(6)+.8,0.,1.),('Hidden_Past',_a(6)-.4,_a(10)+.6,10.,-3.),('Lightless_Dawn',_a(10)-.6,_a(14)+.8,60.,0.),('Disquiet',_a(14)-.5,_a(17)+1.,0.,-1.),('Winter_Reflections',_a(17)-.3,w(23,'until')+.4,0.,-1.),('Unseen_Horrors',w(23,'until')-.5,_a(25)+.8,0.,-.5),('Heartbreaking',_a(25)-.4,_a(27)+.4,2.,0.),('Echoes_of_Time_v2',_a(27)-.5,_a(30)+1.,10.,-1.5),('Immersed',_a(30)-.4,_a(31)+.3,0.,-1.),('Ossuary_6_-_Air',_a(33)-.5,_a(36)+.8,30.,-1.),('At_Rest',_a(36)-.5,_a(38)+.6,20.,0.),
   ('Dreams_Become_Real',_a(38)-.5,_a(41)+.8,50.,0.),('Night_Vigil',_a(41)-.5,_a(43)+.8,0.,-2.),('Despair_and_Triumph',_a(43)-.6,_a(45)+1.,118.,0.),('Frozen_Star',_a(45)-.4,_a(47)+.6,100.,1.),('Clean_Soul',_a(47)-.4,SON,170.,0.)]
mus=np.zeros(N,np.float32)
def yukle(ad,ss,d,db):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f'/dev/shm/taiga/muz/{ad}.mp3','-ac','1','-ar',str(sr),'-af','acompressor=threshold=-26dB:ratio=2.2:attack=30:release=400','-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); assert len(a)>d*sr*.98,(ad,len(a)/sr,d); return a/(np.sqrt((a**2).mean())+1e-9)*.10*10**(db/20)
for ad,a,b,ss,db in M:
    x=yukle(ad,ss,b-a,db); m=len(x); fo=2.; e=np.minimum(1,np.arange(m)/(1.6*sr if a>0 else .2*sr))*np.minimum(1,(m-np.arange(m))/(fo*sr)); k=int(a*sr); q=min(m,N-k); mus[k:k+q]+=(x*e)[:q]
for t,d in ((w(2,'is')+.1,.7),(w(9,'opens')+.2,.8),(w(12,"haven't")+.5,.5),(w(23,'white')+.2,.6),(w(25,'died')+.2,.8),(w(31,'dead')+.15,.9),(w(35,'alone')+.3,.6),(w(36,'quiet')+.2,.8),(w(40,"wouldn't")+.5,.6),(w(44,'exactly')+.6,.5)):   # sessizlik anlari
    a,b=int(t*sr),int((t+d)*sr); r=int(.22*sr); g=np.ones(N,np.float32); g[a:b]=.18; g[a-r:a]=np.linspace(1,.18,r); g[b:b+r]=np.linspace(.18,1,r); mus*=g
mus[-int(2.5*sr):]*=np.linspace(1,0,int(2.5*sr)); y=mus+fx*.85; y/=max(1.,np.abs(y).max()/.95); sf.write('/dev/shm/taiga/yatak.wav',y,sr)
db=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1); print('yatak',round(len(y)/sr,1),'fx tepe',round(float(np.abs(fx).max()),2),'fx rms',db(fx),'muz rms',db(mus)); print('10 sn fx/muz',' '.join(f'{db(fx[i*10*sr:(i+1)*10*sr]):.0f}/{db(mus[i*10*sr:(i+1)*10*sr]):.0f}' for i in range(int(SON//10))))
