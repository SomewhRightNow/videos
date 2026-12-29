# ses.py : efekt + muzik yatagi -> /dev/shm/ball/yatak.wav (konusma ayri; vo_mix.py ikisini karistirir). Efektler CC0 sfx-kit + kendi sentez (yagmur, ip, hava, deri)
import json,os,sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/user/Filmler/kanal4/ball1'); from plan import cekim
sr=48000; SON=517.; N=int(SON*sr); out=np.zeros(N+4*sr,np.float32); K='/home/user/Filmler/_sfx/sfx-kit/sounds'; Z={z['i']:z for z in json.load(open('/dev/shm/ball/zaman2.json'))['sat']}
def w(i,k,n=0):
    h=[a for q,a,b in Z[i]['w'] if k in q]; return h[n]
def ek(ad,t,g=.4,d=None,hiz=1.):
    a,r=sf.read(f'{K}/{ad}.wav',dtype='float32',always_2d=True); a=a.mean(1); a=np.interp(np.arange(0,len(a),r/sr*hiz),np.arange(len(a)),a).astype(np.float32)
    if d: a=a[:int(d*sr)].copy(); m=min(2400,len(a)); a[-m:]*=np.linspace(1,0,m)
    k=int(max(0,t)*sr); m=min(len(a),len(out)-k); out[k:k+m]+=a[:m]*g
def gurultu(t0,t1,lo,hi,g,fi=.3,fo=.4,tohum=1,mod=None):
    m=int((t1-t0)*sr); x=np.random.default_rng(tohum).standard_normal(m); Fq=np.fft.rfft(x); fr=np.fft.rfftfreq(m,1/sr); Fq*=1/(1+(lo/np.maximum(fr,1))**4)/(1+(fr/hi)**4); x=np.fft.irfft(Fq,m); x/=np.sqrt((x**2).mean())+1e-9
    e=np.minimum(1,np.arange(m)/(fi*sr))*np.minimum(1,(m-np.arange(m))/(fo*sr))
    if mod is not None: e=e*mod(np.arange(m)/sr)
    k=int(t0*sr); out[k:k+m]+=(x*e*g*.12).astype(np.float32)[:len(out)-k]
def ip(t,d=.5,g=.5,tohum=1): gurultu(t,t+d,1400,6200,g,.05,.18,tohum,lambda s:.55+.45*np.sin(2*np.pi*(38*s+22*s*s)))        # iplik deriden cekilir
def deri(t,d=.7,g=.5,tohum=2): gurultu(t,t+d,160,1100,g,.12,.3,tohum,lambda s:(.3+.7*np.abs(np.sin(2*np.pi*(9*s+5*s*s)))**3))          # deri gicirtisi
def igne(t,g=.45): ek('pops/pop-small-in',t,g*.6,hiz=.75); ek('writing-and-drawing/writing-pencil-tick',t,g*.7,hiz=.7); ip(t+.08,.42,g*.6,int(t*10))
def yagmur(a,b,g=.55): gurultu(a,b,500,9000,g,.5,.6,7); gurultu(a,b,120,700,g*.5,.5,.6,8)
C=cekim()
for p,c in zip(C,C[1:]):                                          # kesme gecisleri: cok hafif, her kesmede degil
    if c['tur']!=p['tur']: ek('whooshes/whoosh-fast-soft',c['a']-.10,.10)
B={c['ad']:(c['a'],c['b']) for c in C}
# acilis: topun ici (bogul, deri gicirtisi) -> disari -> iceri -> kapali top -> iz arama -> hile -> karanliga dalis
gurultu(0,4.6,40,260,.55,.5,.12,3); gurultu(0,30,30,140,.26,1.,1.5,4); deri(.3,1.6,.5,5); deri(2.4,1.2,.4,6); ek('booms-and-bass/boom-hit-soft',w(0,'hole'),.38); ek('reverse-whooshes/reverse-whoosh-short-strong',B['a4'][0]-.45,.24); ek('impacts/impact-deep-soft',B['a4'][0],.34); ek('booms-and-bass/boom-hit-soft',w(0,'shut'),.40)
ek('whooshes/whoosh-fast-soft',B['a3b'][0]-.1,.20); gurultu(*B['a3b'],40,260,.50,.08,.1,7); ip(B['a3b'][0]+.3,1.5,.42,8); ek('cinematic-hits/cinematic-drum-big',w(1,'inside'),.28); ek('whooshes/whoosh-fast-soft',B['a4#'][0]-.1,.20); ek('booms-and-bass/boom-drop-soft',w(1,'wrong'),.42)
ek('mechanical/mechanical-latch-light',w(2,'closed'),.30,hiz=.7); ek('risers-and-fallers/riser-2s-soft',w(2,'never')-1.9,.22); ek('booms-and-bass/bass-sub-drop-short',w(2,'place'),.44); ek('foley/foley-plastic-slide',B['t0'][0]+.1,.24,hiz=.6); ek('mechanical/mechanical-switch-light',B['t0'][0]+.02,.34)
ek('booms-and-bass/boom-hit-soft',w(3,'knot'),.28); ek('booms-and-bass/boom-hit-soft',w(3,'thread'),.28); ek('booms-and-bass/bass-sub-drop-short',w(3,'end'),.44); ek('impacts/impact-deep-soft',B['b1'][0]+.05,.30); ek('impacts/impact-medium-firm',w(4,'cheat'),.34); ek('risers-and-fallers/riser-2s-soft',w(4,'hiding')-1.6,.24); gurultu(B['a4d'][0],B['a4d'][1],30,180,.60,1.6,.5,9); ek('booms-and-bass/boom-drop-soft',w(4,'inside')+.35,.40)
# yapim
for k in range(20): ek('foley/foley-card-touch',B['d1'][0]+.5+5.3*k/20+.42,.24,hiz=.8+.02*(k%5))
for k in range(12): ek('foley/foley-card-touch',B['d1'][0]+6.5+1.9*k/12+.40,.28,hiz=.7)
a=B['d2d'][0]; deri(a+.95,.6,.6,80); deri(a+2.15,1.2,.85,81); ip(a+2.3,1.0,.5,82); a=B['d2c'][0]; deri(a+.1,2.2,1.0,83); ip(a+.3,2.0,.85,84); [ek('pops/pop-small-out',a+1.0+.26*k,.14,hiz=.7+.05*k) for k in range(6)]; a=B['d2b'][0]+1.57; ek('whooshes/whoosh-fast-soft',a-.45,.30); ek('impacts/impact-medium-soft',a-.02,.52); ek('foley/foley-card-touch',a+.42,.26,hiz=.7); ek('whooshes/whoosh-slow-soft',B['d2'][0],.24); gurultu(*B['d2'],200,1400,.12,.3,.5,9); ek('impacts/impact-medium-soft',w(8,'impossible'),.34); ek('whooshes/whoosh-slow-medium',B['d3'][0]+.2,.26); ek('impacts/impact-deep-firm',w(9,'exactly')+.45,.42)
for q in ('eleven','thirteen'): ek('impacts/impact-light-hard',w(9,q)+.30,.30)
gurultu(70,79,150,900,.20,.8,.8,11); gurultu(B['d4b'][0],B['d4b'][1],150,900,.18,.6,.8,12); ek('data/data-countup-medium',w(11,'two')-.2,.26); ek('impacts/impact-medium-firm',w(11,'no'),.32)
ek('whooshes/whoosh-slow-soft',B['d5'][0]+.4,.26); ek('shimmers/shimmer-long-soft',w(12,'ninety')-.2,.22); [igne(B['d6'][0]+.5+.62*k,.42) for k in range(9)]; ek('data/data-countup-medium',w(13,'hundred')-.1,.3); ek('booms-and-bass/boom-hit-soft',w(13,'hand'),.4)
deri(*(B['e1'][0]+.3,1.4),.4,13)
for a,b in ((110.7,115.6),(115.9,121.)): gurultu(a,b,300,3000,.16,.2,.3,14,lambda s:(.25+.75*(np.sin(2*np.pi*11*s)>.3)))
ek('impacts/impact-heavy-soft',123.0,.36); ek('impacts/impact-medium-soft',126.6,.3); ek('impacts/impact-medium-soft',128.2,.24); deri(B['e2'][0]+1.,1.6,.4,15)
g0,g1=B['g1']; deri(g0+.6,2.2,.55,16); deri(g0+3.,2.6,.8,17); gurultu(g0+3.4,g0+6.2,120,900,.5,.8,.5,18); ek('risers-and-fallers/riser-2s-soft',w(19,'suddenly')-2.,.26); ek('impacts/impact-deep-firm',w(19,'football')-.05,.44); ek('booms-and-bass/bass-sub-drop-short',w(19,'almost'),.34)
gurultu(B['f1'][0]+.6,B['f1'][0]+4.6,700,5200,.30,.6,1.,19); deri(B['f1'][0]+2.,1.5,.4,20); ek('impacts/impact-deep-soft',w(21,'left'),.36); ek('reverse-whooshes/reverse-whoosh-short-strong',w(22,'how')-.5,.2); [ek('mechanical/mechanical-switch-light',t,.30,hiz=1.5) for t in (165.3,166.1,166.9)]
# bagcik
gurultu(B['b1c'][0],B['b1c'][1],60,420,.26,.6,1.,21); ek('foley/foley-wood-slide',B['b1c'][0]+1.6,.5,hiz=.45); ek('mechanical/mechanical-latch-light',B['b1c'][0]+1.4,.3,hiz=.6); ek('shimmers/shimmer-long-soft',B['b1c'][0]+4.2,.16)
for k in range(3): gurultu(B['f2'][0]+.2+1.25*k,B['f2'][0]+1.15+1.25*k,350,2600,.42,.3,.4,22+k)                 # nefes
gurultu(189.3,194.6,200,2200,.16,.2,.3,25,lambda s:(.3+.7*(np.sin(2*np.pi*5.5*s)>.2))); gurultu(B['c3'][0]+.5,B['c3'][1],50,300,.24,1.,1.,26); gurultu(B['c3'][0]+9.0,B['c3'][0]+9.6,400,3000,.26,.05,.4,27); ek('booms-and-bass/boom-drop-soft',w(27,'died'),.32)
for k in range(4): gurultu(B['f3'][0]+.35+.95*k,B['f3'][0]+.85+.95*k,500,4200,.42,.06,.25,30+k); ek('mechanical/mechanical-slider-heavy',B['f3'][0]+.3+.95*k,.16)
ip(B['b4'][0]+.8,1.1,.5,31); ip(B['b4'][0]+2.7,1.2,.55,32); deri(B['b4'][0]+4.4,1.4,.6,33); ek('impacts/impact-heavy-soft',228.2,.3); ek('impacts/impact-medium-soft',229.6,.26); ek('booms-and-bass/boom-hit-soft',w(31,'head'),.40)
yagmur(234.4,246.8,.60); gurultu(B['b5'][0]+3.,B['b5'][1],80,500,.45,2.6,.3,34); [ek('swishes-and-zips/swish-soft',B['b6'][0]+.2+.62*k,.18) for k in range(8)]; ek('booms-and-bass/bass-sub-drop-short',w(32,'lace')-.02,.42)
gurultu(*B['b7'],250,1500,.42,1.2,1.6,35,lambda s:.8+.2*np.sin(2*np.pi*.35*s)); ek('impacts/impact-deep-soft',w(33,'final'),.3)
# uc arkadas
ek('impacts/impact-light-firm',B['h1'][0]+1.05,.42); ip(B['h1'][0]+2.5,2.4,.34,36); ek('impacts/impact-light-firm',B['h1'][0]+5.6,.42); t=B['h2'][0]; ek('mechanical/mechanical-switch-heavy',t+5.15,.42); ek('digital/digital-static',t+5.2,.16,.6); gurultu(t+5.9,B['h2'][1],90,240,.28,.2,.3,37)
yagmur(B['b8'][0],B['b8'][1]-.1,.62); gurultu(B['b8'][0]+1.4,B['b8'][1],90,600,.7,1.4,.08,38); ek('impacts/impact-heavy-hard',B['b8'][1]-.10,.62); ek('booms-and-bass/bass-sub-drop-medium',B['b8'][1]-.05,.4)
ek('foley/foley-wood-touch',B['c4'][0]+2.,.3); gurultu(*B['h3'],60,300,.18,.8,.8,39); ek('whooshes/whoosh-medium-soft',B['h4'][0]+.2,.24); ek('booms-and-bass/boom-hit-soft',w(39,'door'),.36)
f=B['f4'][0]; ek('swishes-and-zips/swish-soft',f+4.3,.3); ek('pops/pop-medium-in',f+5.0,.3); gurultu(f+5.3,f+7.3,900,7000,.55,.15,.4,40); ek('swishes-and-zips/swish-medium',f+7.3,.3); ek('pops/pop-medium-out',f+7.9,.36); deri(B['a5'][0]+3.4,1.8,.6,41); ek('impacts/impact-deep-soft',w(41,'good'),.36); ek('booms-and-bass/boom-drop-soft',w(42,'how'),.3)
# numara: ip ve igne (muzik kisik, sesler yakin)
ip(B['t1'][0]+1.,1.3,.30,42); a=B['t2'][0]; ek('swishes-and-zips/swish-soft',a+5.1,.16); igne(a+5.6,.62); ip(a+6.6,2.2,.62,43); ek('pops/pop-small-in',a+7.0,.3)
for k in range(3): z=B['t2b'][0]+8.*(.04+.30*k); igne(z+.55,.6); ip(z+1.1,1.4,.55,44+k)
gurultu(*B['t3'],40,180,.30,.8,.6,48); ek('risers-and-fallers/riser-2s-strong',w(48,'pull')-1.9,.34); a=B['t4'][0]; ip(a+1.2,4.2,1.0,49); deri(a+1.4,4.,.9,50); [ek('pops/pop-small-out',a+1.5+.2*k,.13,hiz=.8+.02*k) for k in range(19)]; ek('booms-and-bass/boom-drop-strong',a+.05,.40)
deri(B['a6'][0]+.8,3.4,.6,51); ek('impacts/impact-deep-hard',B['a6'][0]+6.9*.72,.50); ek('booms-and-bass/bass-sub-drop-medium',B['a6'][0]+6.9*.72,.4); ek('booms-and-bass/boom-hit-soft',w(50,'knot'),.34); ip(B['t5'][0]+.5,1.6,.7,52); ip(B['t5'][0]+2.2,.8,.8,53); ek('everyday-props/props-scissors',w(51,'cut')+.1,.42)
a=B['t6'][0]; ek('mechanical/mechanical-slider-light',w(52,'pointy')-.2,.24); deri(w(52,'push'),1.3,.8,54); ek('pops/pop-large-in',w(52,'gone')-.35,.40); ek('booms-and-bass/bass-sub-drop-short',w(52,'gone'),.36); ek('everyday-props/props-drip',w(52,'ball'),.24); gurultu(*B['t7'],35,160,.34,.6,.8,55); gurultu(*B['t7'],35,160,.01)
# sonrasi
ek('shimmers/shimmer-long-soft',B['h5'][0]+2.4,.18); deri(B['h5b'][0]+.5,1.6,.34,56); ek('risers-and-fallers/riser-2s-soft',w(54,'match')-1.9,.22); gurultu(*B['h6'],200,1300,.34,.4,.3,56,lambda s:.8+.2*np.sin(2*np.pi*.4*s)); ek('booms-and-bass/boom-hit-soft',w(54,'match'),.34); gurultu(B['h6b'][0],B['h7'][0]+1.2,200,1400,.40,.5,.3,57); ek('impacts/impact-heavy-hard',B['h7'][0]+2.45,.42); ek('impacts/impact-heavy-hard',B['h7'][0]+2.80,.46); gurultu(B['h8b'][0]-.2,B['h8b'][1],250,1500,.42,.5,1.,58); ek('impacts/impact-heavy-soft',B['h8b'][0]+(B['h8b'][1]-B['h8b'][0]+.1)*.52,.5)
def makine(a,b,hz=13,g=.34,s=60): gurultu(a,b,250,4200,g,.1,.15,s,lambda q:(.15+.85*(np.sin(2*np.pi*hz*q)>.45))); gurultu(a,b,60,260,g*.8,.1,.15,s+1)
makine(*B[51012],14,.32); makine(*B[32428],11,.30,62); makine(B['e5'][0],B['e5'][0]+2.2,9,.30,64); makine(B[12522][0],438.2,12,.28,66); igne(B['t8'][0]+.9,.6); ip(B['t8'][0]+1.6,1.8,.6,68)
a,b=B['h9']; gurultu(a,b,60,420,.30,.4,.5,70); ek('mechanical/mechanical-ratchet-heavy',a+.3,.16); ek('whooshes/whoosh-slow-soft',B['h10'][0],.26); [ek('impacts/impact-light-soft',w(62,'two',k),.34) for k in (0,1)]; deri(461.8,1.4,.3,71)
a=B['k1'][0]; gurultu(a,B['k1b'][1],300,5200,.22,.4,1.2,72); ek('mechanical/mechanical-latch-heavy',a+.4,.34); [ek('booms-and-bass/boom-hit-soft',w(64,'no',k),.24) for k in range(3)]; ek('impacts/impact-medium-soft',482.6,.28); ek('impacts/impact-medium-soft',484.2,.24)
gurultu(*B['k2'],60,360,.16,1.,1.,73); deri(B['k2'][0]+4.2,1.,.24,74); ek('risers-and-fallers/riser-2s-soft',w(67,'knot')-1.9,.2); ek('booms-and-bass/boom-hit-soft',w(68,'today'),.36)
fx=out[:N].copy(); fx/=max(1.,np.abs(fx).max()/.9); sf.write('/dev/shm/ball/fx.wav',fx,sr)                                      # eski saat: dikey kisalar bunu kullanir
from kurgu import KG,yeni,SON as YS                              # filmde atilan yerler (kurgu.py): efekt 0.16 sn capraz gecisle birlesir, muzik kesilmeden yeni saatte akar
h=int(.08*sr); ram=np.linspace(0,1,2*h); parca=[]; bas=0
for a,b in KG:
    i,j=int(a*sr),int(b*sr); x=fx[bas:i+h].copy(); y=fx[j-h:j+h].copy(); x[-2*h:]=x[-2*h:]*(1-ram)+y*ram; parca.append(x); bas=j+h
fx=np.concatenate(parca+[fx[bas:]]); N=int(YS*sr); fx=np.pad(fx,(0,max(0,N-len(fx))))[:N].astype(np.float32)
# muzik (Kevin MacLeod, CC BY 4.0): merak -> eski zaman -> Arjantin tangosu -> numara (sakin) -> tango -> el emegi -> son
M=[('Comfortable_Mystery',0.,167.6,0.,0.),('Mesmerize',165.8,257.2,10.,0.),('Tango_de_Manzana',256.2,314.6,0.,-1.5),('Perspectives',312.6,394.0,20.,-1.5),('Tango_de_Manzana',392.8,423.4,64.,-1.5),('Immersed',422.0,470.0,90.,0.),('Touching_Moments_One_-_Pulse',468.0,517.,0.,.5)]
M=[(ad,yeni(a),yeni(b),ss,db) for ad,a,b,ss,db in M]; mus=np.zeros(N,np.float32)
def yukle(ad,ss,d,db):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',f'/dev/shm/ball/muz/{ad}.mp3','-ac','1','-ar',str(sr),'-af','acompressor=threshold=-26dB:ratio=2.2:attack=30:release=400','-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); return a/(np.sqrt((a**2).mean())+1e-9)*.10*10**(db/20)
for ad,a,b,ss,db in M:
    x=yukle(ad,ss,b-a,db); m=len(x); e=np.minimum(1,np.arange(m)/(1.6*sr))*np.minimum(1,(m-np.arange(m))/(2.0*sr)); k=int(a*sr); q=min(m,N-k); mus[k:k+q]+=(x*e)[:q]
for t,d in ((w(48,'then')+.3,1.3),(w(54,'match')+.1,.8),(w(31,'head')-.1,1.1),(163.0,4.2)):                            # sessizlik anlari: muzik bir an cekilir
    t=yeni(t); a,b=int(t*sr),int((t+d)*sr); r=int(.25*sr); g=np.ones(N,np.float32); g[a:b]=.18; g[a-r:a]=np.linspace(1,.18,r); g[b:b+r]=np.linspace(.18,1,r); mus*=g
mus[-int(2.5*sr):]*=np.linspace(1,0,int(2.5*sr)); y=mus+fx*.85; y/=max(1.,np.abs(y).max()/.95); sf.write('/dev/shm/ball/yatak_k.wav',y,sr); print('yatak',round(len(y)/sr,1),'fx tepe',round(float(np.abs(fx).max()),2))
