# sahne4.py : BAHCE + YAKIN CEKIMLER (esya, tohum, tuz)
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from set_ import *; from canli import _S
import re as _re
_s2=open('/home/user/Filmler/kanal4/taiga1/sahne2.py').read(); exec(compile(_s2[:_s2.index('PAT=[')],'s2','exec'))
_s3=open('/home/user/Filmler/kanal4/taiga1/sahne3.py').read(); exec(compile(_s3[:_s3.index('# ---- 1978') if '# ---- 1978' in _s3 else _s3.index('# ------------------------------------------------ 1978 ici')],'s3','exec'))
# ------------------------------------------------ BAHCE (yamac, enine karik)
BX,BY=11.,9.; ARA=.72
def zyam(x,y): return .34*y+.35*nz(x,y,.06,5)+.05*nz(x,y,.6,2)
def karik(x,y):
    k=max(0,min(1,(BX-abs(x))/1.0))*max(0,min(1,(BY-abs(y))/.8)); return zyam(x,y)*1.+k*(.085*math.cos(6.2832*y/ARA)-.06+.018*nz(x,y,3.,1))
def bahce(T,tur='yaz',fide=True,ince=(-12.5,12.5,-10.5,10.5),ia=.09,n=170,otn=1500,sec=None,boy=1.,kar=0.,mat=None,kutu=KOR,ek_bos=None,ev_=True,buyu=1.):
    """yamacta patates bahcesi; sec=(x0,x1,y0,y1) yalniz o bolume fide"""
    p=isikk(tur); bos=lambda x,y:abs(x)<BX+1.4 and abs(y)<BY+1.6 or (ek_bos(x,y) if ek_bos else False); m=mat or (kar_mal() if kar else yermal(.8)); t=mm('toprak',topm); 
    if kar: kar_ort(t,.35,.75,5.)
    arazi(lambda x,y:zyam(x,y)-(.35 if abs(x)<BX+.6 and abs(y)<BY+.6 else 0),kutu,.7,m); o=arazi(lambda x,y:karik(x,y)+.03*(abs(x)>BX or abs(y)>BY),ince,ia,t,'bahce'); o.data.materials.append(m); [q.__setattr__('material_index',1) for q in o.data.polygons if (lambda c:min(BX-abs(c.x),BY-abs(c.y))+.75*nz(c.x,c.y,.9,4)+.35*nz(c.x,c.y,3.1,8)<.35)(q.center)]; agaclar(kar); orman(zyam,(kutu[0]+3,kutu[1]-3,kutu[2]+3,kutu[3]-6),n,bos,boy=(11,22),tohum=5)
    if otn and not kar: ot(zyam,(-16,16,-15,15),otn,lambda x,y:abs(x)<BX+.2 and abs(y)<BY+.2,egrelti=.05)
    if fide:
        F=[fide_mesh(i,.34*boy,8) for i in range(5)]; R=R_(9)
        for r in range(int(2*BY/ARA)+1):
            y=round(-BY/ARA)*ARA+r*ARA
            for i in range(int(2*BX/.42)):
                x=-BX+.35+i*.42+R.uniform(-.07,.07)
                if sec and not(sec[0]<x<sec[1] and sec[2]<y<sec[3]) or abs(x)>BX-.5 or abs(y)>BY-.5: continue
                if R.random()<.06: continue
                ornek(R.choice(F),x,y+R.uniform(-.05,.05),karik(x,y)-.02,R.uniform(.75,1.2)*buyu,R.uniform(0,6.28),(math.radians(-14),0))
    if ev_: grup(lambda:eskiev(0.,isik=0),(-15.5,3.5,zyam(-15.5,3.5)-.25),38)
    return p
def eskiev(z0,**k): a=dict(ESKI,karust=False,kar=.10); a.update(k); return ev(z=z0,**a)
def g1(T):
    p=bahce(T,n=900,ia=.14,otn=500,kutu=(-90,90,-70,110)); h=duz('glg',(0,0,0),1.)
    kamera([(0,(14,-38,36)),(T,(4,-27,27))],[(0,(-2,4,1.5)),(T,(-.5,.5,0.))],mm=36,f=None,T=T,sars=1.8); return p-.1
def g2(T):
    p=bahce(T,sec=(-7,7,-7,9),n=140,otn=300); kamera([(0,(-1.8,-7.4,zyam(-1.8,-7.4)+.62)),(T,(-.3,-6.6,zyam(-.3,-6.6)+.58))],[(0,(.6,-3.2,zyam(.6,-3.2)+.10)),(T,(1.4,-2.6,zyam(1.4,-2.6)+.12))],mm=32,f=2.6,odak=[(0,2.6),(T,2.4)],T=T); return p
def l7(T):
    p=bahce(T,n=170,otn=900); g=adam('ag_ayak',-2.6,1.2,-150,karik(-2.6,1.2)); oynat(g,T,nefes(1)); g=adam('ogul2',2.2,.1,110,karik(2.2,.1)); oynat(g,T,nefes(2)+[('spine03','X',lambda t:5*_S(2.2*t)),('upperarm01.R','X',lambda t:9*_S(2.2*t))]); g=adam('kiz2',4.1,2.4,60,karik(4.1,2.4)); oynat(g,T,nefes(3)+[('spine03','X',lambda t:4*_S(1.9*t))])
    kamera([(0,(3.2,-9.6,zyam(3,-9.6)+1.9)),(T,(.6,-9.0,zyam(.6,-9)+1.6))],[(0,(-.2,.4,zyam(0,.4)+.5)),(T,(0,.6,zyam(0,.6)+.55))],mm=32,f=5.,T=T); return p+.1
def s4(T):
    p=bahce(T,'gece',n=500,ia=.14,otn=300,kutu=(-70,70,-50,80)); g=adam('ogul',.6,.4,20,karik(.6,.4)); oynat(g,T,nefes(1)); nokta2(.35,.05,karik(.4,0)+.55,16,(1,.52,.2),.06); kamera([(0,(1.2,-9,13)),(T,(2.5,-14,21))],[(0,(.4,1,.2)),(T,(.2,2,.6))],mm=30,f=None,T=T); return p+.5
def s1(T):
    p=bahce(T,'gece',sec=(-5,5,-5,6),n=170,otn=200); x,y=.2,-1.2; g=adam('ag_bak',x,y,165,karik(x,y)); oynat(g,T,nefes(1,.8)); alan((x+3,y+1.5,karik(x,y)+3),(x,y,karik(x,y)+1.),36,1.2,(.55,.70,1.)); kamera([(0,(x-1.15,y-3.0,karik(x,y)+.55)),(T,(x-.85,y-2.7,karik(x,y)+.50))],[(0,(x+.05,y,karik(x,y)+1.35)),(T,(x+.12,y,karik(x,y)+1.62))],mm=30,f=2.8,T=T); return p+.9
def d1(T):
    p=bahce(T,'kis',sec=(-2.5,2.5,-2.5,3.5),kar=.45,n=90,otn=0,ev_=False); mk=yaprak_mal('buz',(.060,.085,.030),kar=.42,yari=.15); mk2=mm('fidem',None); 
    for me in bpy.data.meshes:
        if me.name.startswith('fide'): me.materials[0]=mk
    F=fide_mesh(31,.40,10,mk,1.25); z=karik(0,-.0); o=ornek(F,0,0,z-.02,1.,.5); salla(o,T,1.6,.5); kamera([(0,(-.62,-.98,z+.40)),(T,(-.34,-.72,z+.30))],[(0,(.0,0,z+.20)),(T,(.03,0,z+.22))],mm=50,f=2.,T=T); return p
def cavdarli(T,tur='yaz',yesil=.55,cit_=True,boy=1.2,n=120,sec=(-4,4,-4,5),fide=.7,**k):
    p=bahce(T,tur,sec=sec,n=n,buyu=fide,**k); z=karik(0,0); e=cavdar(boy,.11,yesil,.10,1); e.location=(0,0,z-.02); salla(e,T,1.8,.32); 
    if cit_: cit(0,0,z-.03,.40,.50)
    return p,z,e
def d7(T):
    """bezelyelerin arasinda tek cavdar filizi buyur"""
    p=bahce(T,sec=(-2.4,2.4,-2.4,3.),n=110,otn=0,buyu=.8,ev_=False); z=karik(0,0); e=cavdar(.62,.085,.75,.09,1); e.location=(0,0,z-.02); kf(e,'scale',[(0,(.30,.30,.22)),(T*.62,(.95,.95,.95)),(T,(1,1,1))]); salla(e,T,2.,.35)
    kamera([(0,(-.42,-.60,z+.13)),(T*.6,(-.50,-.72,z+.36)),(T,(-.42,-.70,z+.46))],[(0,(0,0,z+.10)),(T*.6,(.02,0,z+.47)),(T,(.03,0,z+.58))],mm=40,f=1.8,T=T); return p
def d8(T):
    p,z,e=cavdarli(T,otn=500); g=adam('ogul2',.95,.55,-58,karik(.95,.55)); oynat(g,T,nefes(1)+[('upperarm01.R','X',lambda t:7*_S(2.4*t))]); g=adam('kiz2',-1.0,.75,52,karik(-1.,.75)); oynat(g,T,nefes(2)+[('upperarm01.L','X',lambda t:6*_S(2.*t))]); g=adam('ag_ayak',.1,1.9,4,karik(.1,1.9)); oynat(g,T,nefes(3))
    kamera([(0,(-1.7,-3.3,z+1.15)),(T,(.9,-3.3,z+.92))],[(0,(0,.1,z+.66)),(T,(.02,.05,z+.70))],mm=36,f=2.6,T=T); return p
def d9(T):
    p,z,e=cavdarli(T,'gece',otn=200); l=nokta2(.0,.55,z+.62,48,(1,.50,.18),.06); titre(l,T,48,.18,3); 
    q=grup(lambda:model('vintage_oil_lamp',(0,0,0),.42),(.05,.62,karik(0,.62)))[1]
    for ad,x,y,r in (('karp',-1.25,.55,58),('ogul',1.35,.45,-62),('kiz2',.75,1.55,-26),('ag_ayak',-.55,1.75,18),('ogul2',-1.05,-.75,120)): g=adam(ad,x,y,r,karik(x,y)); oynat(g,T,nefes(x*3+y,1.1))
    kamera([(0,(1.4,-3.5,z+1.35)),(T,(.7,-3.1,z+1.1))],[(0,(-.05,.4,z+.70)),(T,(-.05,.4,z+.68))],mm=30,f=3.2,T=T); return p+.4
def r6(T):
    """1945: fenerle patates sokumu"""
    p=bahce(T,'gece',sec=(-7,7,.9,8),n=150,otn=200); x,y=.35,-.4; z=karik(x,y); q=grup(lambda:model('vintage_oil_lamp',(0,0,0),.45),(-.55,-.75,karik(-.55,-.75)))[1]; l=nokta2(-.55,-.80,karik(-.55,-.75)+.36,42,(1,.50,.18),.05); titre(l,T,42,.14,2); g=adam('karp_yuru',x+.35,y+.45,-28,karik(x+.35,y+.45)); oynat(g,T,nefes(1)+[('spine04','X',lambda t:16+9*_S(3.0*t)),('spine03','X',lambda t:10+6*_S(3.0*t)),('upperarm01.L','X',lambda t:18*_S(3.0*t)),('upperarm01.R','X',lambda t:18*_S(3.0*t))])
    s=grup(lambda:model('rusted_spade_01'),(0,0,0))[1]
    for fr in range(int(T*RF)+3): t=fr/RF; u=_S(3.*t); s.location=(x+.10,y-.02,z+.50-.10*max(0,u)); s.rotation_euler=(math.radians(-22-9*u),math.radians(4),.2); s.keyframe_insert('location',frame=fr); s.keyframe_insert('rotation_euler',frame=fr)
    dogrusal(s); [patates(*(lambda a,b:(a,b,karik(a,b)+.02))(-.35+.55*R_(i).random(),-.45+.5*R_(i+50).random()),.040,i) for i in range(26)]; cuval_(-1.05,-.05,karik(-1.05,0)-.05,.21,.44); g=adam('kiz2',-.75,.75,-20,karik(-.75,.75)); oynat(g,T,nefes(2)+[('spine03','X',lambda t:4*_S(2.6*t))])
    kamera([(0,(-1.9,-3.6,z+1.05)),(T,(-1.3,-3.3,z+.90))],[(0,(-.05,.15,z+.66)),(T,(0,.15,z+.66))],mm=32,f=2.6,T=T); return p+.45
def w11(T):
    p=bahce(T,sec=(-3,3,-3,3),n=170,otn=1200,ev_=False,fide=False); mo=mm('yosunk',lambda:kar_ort(odun_mal('yosunk',(.34,.28,.23),'medieval_wood'),.35,.9,6.,(.10,.15,.03))); [kutuk(a,b,.13,mo,None,i) for i,(a,b) in enumerate((((-2.2,1.4,zyam(-2.2,1.4)+.14),(2.2,1.4,zyam(2.2,1.4)+.12)),((-2.2,1.4,zyam(-2.2,1.4)+.36),(1.0,1.4,zyam(1.0,1.4)+.38)),((-2.2,-1.8,zyam(-2.2,-1.8)+.10),(1.6,-1.8,zyam(1.6,-1.8)+.10)),((-2.2,-2.,zyam(-2.2,-2)+.22),(-2.2,1.6,zyam(-2.2,1.6)+.30)),((2.2,-1.,zyam(2.2,-1)+.12),(2.2,1.6,zyam(2.2,1.6)+.25))))]
    ot(karik,(-9,9,-8,8),2600,lambda x,y:False,egrelti=.10); [dik((x,y,zyam(x,y)-.05),h,i) for i,(x,y,h) in enumerate(((-.4,.2,2.6),(1.3,-.5,1.9),(-3.6,-1.,3.4),(3.8,.4,4.2),(.5,3.4,5.2),(-5.,3.,6.)))]
    kamera([(0,(3.4,-6.2,zyam(3.4,-6.2)+1.5)),(T,(2.2,-5.4,zyam(2.2,-5.4)+1.35))],[(0,(0,0,zyam(0,0)+.55)),(T,(0,0,zyam(0,0)+.55))],mm=32,f=3.5,T=T); return p
