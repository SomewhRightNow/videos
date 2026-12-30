import os
# kartlar.py : her cekimin gercek deniz katmanlari (gercek_su.py). Kule merkezi (0,0), kaide r~9 m (z -3..9), deniz z~2, dalga +Y'den gelir, kamera -Y'de.
import math,numpy as np
def dalga(k=7194,t0=.3,hiz=.35,y=15.,en=78.,boy=26.,z=1.,kes=(0,.10,1,1),**q): return dict(k=k,t0=t0,hiz=hiz,kes=kes,en=en,boy=boy,yer=(q.pop("x",0),y,z),arka=1,**dict(dict(don=0,yum=(.10,0,.06),sat=.30,ex=.85,gam=1.2),**q))
def kop(k,t0,x,y,z,en,hiz=.6,**q): return dict(k=k,t0=t0,hiz=hiz,yer=(x,y,z),en=en,**dict(dict(sat=.12,ex=1.22,gam=2.1,tav=.95,net=.7,yum=(.18,.08,.24)),**q))
def duvar(t0,x,y,z,en,hiz=.5,kes=(0,.12,1,.62),**q): return kop(20956,t0,x,y,z,en,hiz,kes=kes,temiz=9.6,fark=(.08,.50),eksi=0.,**q)      # deniz duvarina carpan gercek dev puskurme
UF=dict(k=48527,t0=17.,hiz=.6,kes=(0,.10,1,1),ufuk=.18,aci=95,sat=.30,ex=.95,ton=(.76,1.,.99),yum=(0,.14,0))
def kopuk(k,x,y,z,en,boy,t0=0.,hiz=.6,**q): return dict(k=k,t0=t0,hiz=hiz,yer=(x,y,z),en=en,boy=boy,yat=1,**dict(dict(sat=.2,ex=1.2,gam=1.2,an=(.22,.62),yum=(.16,.16,.16)),**q))      # yere yatik gercek kopuk
UB=dict(k=48527,t0=2.5,hiz=.6,kes=(0,.10,1,1),ufuk=.18,aci=95,sat=.30,ex=.95,ton=(.80,1.,.99),yum=(0,.14,0))      # onu beyaz kopuklu deniz
buyu=lambda a,b,T:(lambda t:a+(b-a)*min(max(t/T,0),1)**1.4)
GK=dict(klip=dict(k=22436,t0=0.,hiz=.8,kes=(0,0,.60,.47),aci=108,dik=1.35,sat=.10,ex=.62,gam=2.,ton=(.93,1.,1.06),yum=(0,0,0),br=1.2))
def yer_(x=0.,y=-2.,z=1.9,en=100.,k=14811,t0=4.2,hiz=.45,don=0,**q): return dict(k=k,t0=t0,hiz=hiz,yer=(x,y,z),en=en,yat=1,arka=1,don=don,**dict(dict(sira=2e6,sat=.42,ex=.95,gam=1.35,ton=(.94,1.,1.02),yum=(.20,.22,.22),dal=.3,net=.4),**q))      # kulenin dibindeki kopuklu gercek deniz (tepeden cekim, yere yatik)
def arka(en=84.,b0=20.,b1=26.,T=6.,y=16.,z=0.,x=0.,**q): return dalga(boy=buyu(b0,b1,T),en=en,y=y,z=z,x=x,ust=[(0,.10),(.3,.09),(.6,.06),(1,.0)],ukat=.05,**q)
def tuy(x,y,z,en,t0=1.30,hiz=.17,**q): return duvar(t0,x,y,z,en*.42,hiz=hiz,**dict(dict(arka=1,kes=(.34,.06,.76,.58)),**q))      # kulenin ardindan goge fiskiran dev puskurme
PT={1:((.38,.24,.76,.585),1.40),2:((0,.20,.25,.585),6.30),3:((.50,.33,1.,.585),6.20)}      # 20956'daki uc ayri patlama: 1 dik sutun, 2 sol dik patlama, 3 yayvan patlama
def pat(n,x,y,z,h,hiz=.25,dt=0.,**q): k,t0=PT[n]; q.setdefault('yum',(.26 if n==2 else .18,.12,.16)); H=buyu(*h) if isinstance(h,tuple) else h; h=h[1] if isinstance(h,tuple) else h; w=h*(k[2]-k[0])*1280/((k[3]-k[1])*720); return kop(20956,t0+dt,x,y,z,w,hiz,kes=k,temiz=9.6,eksi=0.,boy=H,**dict(dict(fark=(.06,.42),ex=.95,gam=2.3,net=1.1,tav=.86,yum=(.10,.10,.18),dal=.22,arka=0),**q))      # yer: alt orta, h: metre
def yan(x,y,z,en,t0=6.25,hiz=.26,ters=0,n=2,**q): return pat(n,x*.80,y,z,en*.50,hiz=hiz,dt=t0-6.25,ters=int(x<0),**q)      # yandan saran patlama
def sah(*kart,uf=None,su=1.9,**q): return dict(dict(gok=GK,ufuk=uf or UB,suz=su,kart=list(kart)),**q)
S={}
S['a1']=sah(yer_(),arka(T=4.55,b0=17.,b1=27.,y=15.,z=1.),tuy(2.,9.2,3.,86.),yan(-13.,1.,1.,52.),yan(14.,1.5,1.,52.,t0=6.35))
S['i3']=sah(yer_(x=2.),arka(en=95.,T=4.8,y=14.,don=-50,x=8.),tuy(4.,7.,3.,70.),yan(-9.,-3.,1.,42.))
S['a3']=sah(yer_(),arka(en=80.,T=4.6,y=12.,x=-6.,don=78,**(dict(yum=(.14,.12,.42),dal=.16) if os.environ.get('DIK')=='1' else {})),yan(2.,9.5,3.,42.))
S['h3']=sah(yer_(),arka(en=80.,T=3.4,y=12.,x=6.,don=-78),yan(-1.,10.,3.,42.,ters=1))
S['f11a']=sah(yer_(),arka(en=130.,b0=34.,b1=42.,T=6.6,y=12.,x=6.,don=-35),pat(1,1.,6.,22.,27.,hiz=.17,dt=.12),pat(2,-9.,3.,20.,24.,hiz=.17,ters=1),pat(2,9.5,3.,20.,25.,hiz=.16,dt=.15),pat(3,-3.,-5.,25.,13.,hiz=.26,dt=-.45,bas=2.2,gec=.8),su=None)
S['j6']=sah(yer_(),arka(en=120.,b0=16.,b1=21.,T=7.8,y=18.,don=15,x=-10.),tuy(-2.,8.,2.,60.,hiz=.12),yan(-8.,-7.,.5,32.,hiz=.18))
S['e3b']=sah(yer_(),arka(en=100.,b0=19.,b1=24.,T=3.6,y=12.,x=8.,don=-42),tuy(4.,7.,5.,74.),yan(-8.,-5.,2.,42.))
S['g2b']=sah(yer_(),arka(en=95.,b0=20.,b1=25.,T=5.2,y=12.,x=-8.,don=45),tuy(-4.,7.,3.,74.),yan(9.,-3.,2.,44.,ters=1))
S['g4b']=sah(yer_(y=10.,en=170.),arka(en=130.,b0=15.,b1=20.,T=5.8,y=18.),tuy(0.,8.,2.,64.,hiz=.14),uf=UF)
S['i10']=sah(arka(en=90.,b0=17.,b1=24.,T=6.5,y=15.),tuy(1.,9.,4.,84.,hiz=.13))
S['j3']=sah(yer_(),arka(en=95.,b0=19.,b1=25.,T=7.,y=12.),tuy(-2.,8.,3.,78.,hiz=.12),yan(12.,-1.,1.,44.,hiz=.17,ters=1))
S['a9']=S['e6a']=S['i1']=S['h6']=sah(yer_(en=120.),tuy(0.,9.,1.,40.,hiz=.12),uf=UF)
S['b5']=sah(yer_(y=0.,z=.0,en=90.),pat(1,-1.4,3.4,-.2,7.5,hiz=.30,dt=.1),pat(3,1.6,3.,-.2,5.,hiz=.24),uf=UF,su=.5)
# --- bekcili cekimler
S['h1']=sah(yer_(),arka(T=7.8,b0=20.,b1=28.,y=15.,z=1.,en=260.,x=52.),tuy(3.,9.,3.,92.,hiz=.10),yan(-13.,2.,1.,48.,hiz=.15),yan(15.,2.,1.,48.,t0=6.35,hiz=.15,ters=1))
S['a8']=sah(yer_(),arka(en=165.,b0=26.,b1=32.,T=5.7,y=16.,don=-15,x=14.),tuy(2.,8.,3.,86.,hiz=.14),yan(-12.,0.,1.,46.,hiz=.2))
S['h5b']=sah(arka(T=9.5,b0=24.,b1=31.,y=13.,z=2.,en=170.),tuy(-5.,9.,6.,90.,hiz=.08),pat(2,-10.5,4.,6.,(9.,20.,9.),hiz=.13,fark=(.10,.66),gam=2.9,net=1.6,ters=1),pat(2,10.8,4.,6.,(10.,21.,9.),hiz=.12,fark=(.10,.66),gam=2.9,net=1.6,dt=.15),pat(3,-13.,6.,6.,15.,hiz=.10,ters=1),pat(3,13.,6.,6.,15.,hiz=.10),su=None)
S['h8']=sah(yer_(),arka(T=6.5,b0=24.,b1=31.,y=13.,z=2.,en=170.),tuy(3.,9.,5.,92.,hiz=.11),pat(2,-10.5,2.5,5.,(9.,21.,6.5),hiz=.18,fark=(.10,.66),gam=2.9,net=1.6,ters=1),pat(2,11.,2.5,5.,(9.5,22.,6.5),hiz=.17,fark=(.10,.66),gam=2.9,net=1.6,dt=.15),pat(3,-14.,5.,4.,16.,hiz=.14,ters=1),pat(3,14.,5.,4.,16.,hiz=.14),su=None)
S['h9']=sah(yer_(),arka(T=4.3,b0=27.,b1=32.,y=13.,z=2.,en=170.),tuy(-3.,9.,5.,96.,hiz=.16),pat(2,-8.8,1.5,7.6,(7.5,16.,4.4),hiz=.30,dt=-.25,ters=1,fark=(.10,.66),gam=2.9,net=1.6),pat(2,9.2,1.5,7.6,(8.,17.,4.4),hiz=.28,dt=-.15,fark=(.10,.66),gam=2.9,net=1.6),pat(3,-11.,4.,7.,9.,hiz=.25,ters=1,fark=(.10,.66),gam=2.9),pat(3,11.,4.,7.,9.,hiz=.25,fark=(.10,.66),gam=2.9),
    pat(2,-4.6,-7.5,7.6,9.5,hiz=.50,dt=-1.25,bas=2.45,gec=.6,ex=1.35,yum=(.42,.12,.16),ters=1),pat(2,4.8,-7.3,7.6,10.,hiz=.50,dt=-1.2,bas=2.6,gec=.6,ex=1.35,yum=(.42,.12,.16)),pat(1,-.8,-8.6,7.2,9.,hiz=.55,dt=-1.75,bas=3.0,gec=.5,ex=1.5,fark=(.02,.14)),pat(3,.6,-9.4,7.4,7.5,hiz=.5,dt=-1.5,bas=3.2,gec=.45,ex=1.5,fark=(.02,.14)),su=None)
_ust=dict(k=14811,sat=.42,ex=.95,gam=1.35)
def usten(t0=6.3,hiz=.45,en=150.,**q): return yer_(x=0.,y=4.,z=1.9,en=en,t0=t0,hiz=hiz,**q)      # tepeden bakista tum deniz
S['a4']=sah(usten(en=170.),tuy(1.,8.,2.,70.,hiz=.2,egik=20),yan(-12.,1.,2.,40.),yan(13.,1.,2.,40.,ters=1))
S['h5a']=sah(usten(en=150.),tuy(1.,8.5,2.,80.,hiz=.12,egik=25),yan(-13.,1.,2.,42.,hiz=.17),yan(13.5,1.,2.,42.,hiz=.17,t0=6.35,ters=1))
S['a5']=sah(yer_(en=130.),arka(T=4.5,b0=21.,b1=28.,y=14.,en=95.),tuy(1.,9.,3.,92.,hiz=.17),yan(-13.,1.,1.,48.),yan(14.,1.,1.,48.,t0=6.35,ters=1))
S['a5h']=sah(yer_(en=150.),arka(T=2.,b0=24.,b1=26.,y=16.,en=175.,x=34.),tuy(1.,9.,3.,86.,hiz=.17))
S['g5']=sah(yer_(en=140.),tuy(0.,8.,2.,60.,hiz=.10),uf=UF)
S['g7']=sah(arka(T=8.,b0=22.,b1=28.,y=13.,z=2.,en=95.),tuy(2.,9.,5.,90.,hiz=.09),su=None)
S['f1']=sah(arka(T=8.,b0=23.,b1=30.,y=13.,z=2.,en=170.),tuy(2.,9.,5.,96.,hiz=.09),su=None)
S['g6a']=sah(arka(en=110.,b0=30.,b1=36.,T=4.5,y=12.,z=0.,x=4.,don=-20),tuy(3.,6.,14.,70.),su=None)
S['f13']=sah(arka(T=6.5,b0=16.,b1=20.,y=13.,z=0.,en=95.),su=None)
S['h2']=sah(uf=UF,su=None); S['a2']=sah(uf=UF,su=None); S['h5c']=sah(yer_(y=-40.,en=90.,z=1.9),pat(2,-3.6,-11.5,7.2,(1.2,8.5,6.6),hiz=.17,dt=-.9,fark=(.05,.40),gam=2.1),pat(2,3.8,-12.,7.2,(1.,9.,6.6),hiz=.16,dt=-.8,ters=1,fark=(.05,.40),gam=2.1),pat(3,.4,-14.,6.6,(1.,6.5,6.6),hiz=.15,dt=-.9,bas=3.2,gec=1.5),uf=UB,su=None); S['j5']=sah(uf=dict(UF,alcal=0.),su=None); S['d4']=S['e6']=sah(yer_(),uf=UF); S['g4']=sah(uf=dict(UF,sag=.10),su=None)
# --- ic mekana dolan su: gercek selale/azgin su goruntusu, balistik yola bukulmus serit (gercek_su.serit)
def jet(p0,v,zem,yan,en0,en1,k='571',t0=2.,hiz=1.3,kes=(.24,.0,.76,1.),th=3,ac=None,hz=2.2,g=9.8,uz=1.,**q):
    p0,v=np.array(p0,float),np.array(v,float); tc=(v[2]+math.sqrt(max(v[2]**2+2*g*(p0[2]-zem),0)))/g*uz
    def yol(s,t): u=np.asarray(s,float)*tc*(1. if ac is None else float(np.clip((t-ac)*hz/max(tc,.05),0.02,1))); return p0+v*u[:,None]-np.array([0,0,.5*g])*(u*u)[:,None]
    bk=1. if ac is None else (lambda t:float(np.clip((t-ac)*hz/max(tc,.05),.12,1)))
    return dict(dict(k=k,t0=t0,hiz=hiz,kes=kes,yol=yol,boyk=bk,yan=np.array(yan,float)/np.linalg.norm(yan),en=lambda s,us=q.pop('us',.8):en0+(en1-en0)*s**us,sat=.12,ex=1.5,gam=1.5,ton=(.95,1.,1.03),tav=.95,yum=(0,0,0),net=.6,th=th,ak=0.,kenar=.20,kes_=(.12,.45)),**q)
def zem_su(x,y,z,en,k='7305',t0=1.,hiz=1.,**q): return dict(dict(k=k,t0=t0,hiz=hiz,kes=(.30,.02,1.,.60),yer=(x,y,z),en=en,yat=1,sat=.15,ex=.95,gam=1.5,ton=(1.0,1.,.97),yum=(.28,.30,.30),dal=.35,net=.5,yumz=.12,sira=60),**q)
_IC=dict(sis=(.0,18.),ufukpus=None,sar=.2)
S['g2']=dict(_IC,gok=GK,ufuk=UB,suz=None,kart=[
    jet((-1.55,1.95,11.45),(1.7,-3.2,.5),9.75,(.88,.47,0),.55,1.15,t0=2.),jet((-1.50,1.80,11.65),(1.3,-2.5,.6),9.75,(.88,.47,0),.45,1.35,t0=9.,ters=1,th=8,ops=.7),
    jet((1.80,1.75,11.5),(-1.6,-2.7,.5),9.75,(-.85,.5,0),.50,1.05,t0=14.,th=5),jet((1.75,1.65,11.7),(-1.2,-2.1,.6),9.75,(-.85,.5,0),.42,1.25,t0=6.,ters=1,th=11,ops=.7),
    dict(zem_su(0.,.1,9.80,7.6,yum=(.05,.05,.05),gam=1.95,ton=(.93,1.,1.)),yer=lambda t:(0.,.1,9.57+.5*(lambda u:u*u*(3-2*u))(min(t/8.17,1))))])      # kopuk su seviyesiyle birlikte yukselir
def _kat(p0,v,zem,**q): return jet(p0,v,zem,(1,0,0),1.05,1.35,k='8014',kes=(.46,.10,.70,.92),hiz=1.6,ex=1.35,gam=1.35,ton=(1.05,1.,.90),kes_=(.10,.36),por=.06,**q)
S['f11c']=dict(gok=GK,ufuk=UF,suz=None,kart=[tuy(3.,9.,8.,80.,hiz=.1),
    _kat((.9,-.35,15.55),(-.35,-.8,-.6),12.70,t0=2.,th=4),_kat((-.8,-.25,19.15),(.35,-.8,-.6),16.30,t0=12.,th=8),_kat((.6,-.25,22.65),(-.1,-.8,-.6),19.90,t0=22.,th=7),
    zem_su(.55,-1.0,12.71,1.9,t0=1.),zem_su(-.45,-1.0,16.31,1.9,t0=5.),zem_su(.5,-1.0,19.91,1.9,t0=9.)])
def _akis(s,t):                                                  # kapidan kaideye yayilan sel (oda icinden baslar)
    r=float(np.clip((t-1.0)*8.5,.6,9.5)); s=np.asarray(s,float); y=-1.6-r*s; d=np.maximum(-y-3.6,0); return np.stack([.30*s*np.sin(s*3),y,9.70-.60*np.minimum(d/2.6,1)**.8],-1)
_ga=lambda t:float(np.clip((t-1.0)*8.5,.6,9.5))
S['f13']=dict(gok=GK,ufuk=UB,suz=None,kart=[arka(T=6.5,b0=16.,b1=20.,y=13.,z=0.,en=95.),
    dict(k='9594',t0=2.,hiz=1.5,kes=(.33,.28,.80,1.),yol=_akis,yan=(1.,0,0),boyk=lambda t:max(.15,_ga(t)/9.5),en=lambda s:.0+np.interp(s*9.5,[0,2.4,5,9.5],[.95,1.05,2.7,4.8]),sat=.12,ex=1.05,gam=1.4,tav=.95,yum=(0,0,0),net=.5,th=5,kub=.12,por=.05,kenar=.16,kes_=(.02,.20),bas=.98,**{'or':(1500,760)},son=9.,gec=.05,sira=20),
    jet((0,-2.2,10.0),(0,-4.9,2.2),9.06,(1,0,0),.92,2.2,t0=4.,hiz=1.8,ac=.98,bas=.98,son=9.,gec=.05,sira=18,us=1.7,kenar=.26),jet((.05,-2.2,10.2),(.2,-4.2,2.5),9.06,(1,0,0),.80,2.4,t0=11.,hiz=1.8,th=9,ters=1,ops=.55,ac=1.02,bas=1.02,son=9.,gec=.05,sira=16,us=1.6,kenar=.30)])

# --- son kalanlar
S['h4']=sah(usten(en=190.),usten(t0=8.,en=120.,k=1942,hiz=.8,ops=1.,sat=.35,ex=1.5,gam=1.1,don=35,sira=1.9e6,yum=(.30,.30,.30)),tuy(0.,9.,2.,60.,hiz=.12,egik=70),uf=UF)
S['g4']=sah(yer_(y=60.,z=0.,en=420.,t0=2.),yer_(x=30.,y=40.,z=.02,en=260.,k=14811,t0=9.,ters=1,sira=1.9e6),uf=dict(UF,sag=.035),su=None)
S['d4']=S['e6']=sah(yer_(),uf=UF,gok=dict(klip=dict(GK['klip'],hiz=7.,ex=.95)))
S['h10']=dict(_IC,gok=GK,ufuk=UB,suz=None,kart=[
    yan(1.2,-9.,8.2,13.,t0=6.25,hiz=.5,sira=300),yan(-1.6,-8.,8.2,11.,t0=6.6,hiz=.45,sira=290,ters=1),
    dict(zem_su(.1,-3.6,9.075,2.3,t0=5.,sira=70,yum=(.20,.20,.30)),boy=3.4,an=(.30,.72),op=.9),zem_su(.05,-2.0,9.055,3.4,t0=2.,sira=60,yum=(.34,.34,.34))])      # kapi kapali: su yalniz esikten iceri yayilir

# --- eskiden cizim denizi/gogu olan diger cekimler
for _a in ('d6','i1b','i9'): S[_a]=sah(yer_(en=130.),uf=UF)
for _a in ('d7','i2','j1'): S[_a]=sah(yer_(),uf=UF)
S['i2']=sah(yer_(),arka(en=130.,b0=18.,b1=23.,T=7.,y=16.),uf=UB)
_AK=dict(ton=(1.02,.95,.88)); _gk=dict(klip=dict(GK['klip'],ex=.80,sat=.16,gam=1.9,ton=(1.10,.95,.92)))                      # aksam isigi
S['e1']=sah(yer_(ton=(1.18,.95,.82)),uf=dict(UF,**_AK),gok=_gk,pus=(.44,.37,.35)); S['e2']=sah(yer_(ton=(1.18,.95,.82)),uf=dict(UF,**_AK),gok=_gk,pus=(.44,.37,.35))
S['f12']=dict(_IC,gok=GK,ufuk=UB,suz=None,kart=[arka(T=7.6,b0=0.,b1=0.1)][:0])
S['g6l']=sah(uf=UF,su=None); S['g6r']=sah(uf=UF,su=None); S['j4']=sah(yer_(),uf=UF,su=None); S['a7']=dict(_IC,gok=GK,ufuk=UF,suz=None,kart=[])
S['h4p']=S['h4']; S['h10b']=sah(usten(en=130.),pat(2,-11.,1.,4.,18.,hiz=.16,ters=1),su=None)

S['g3']=sah(arka(T=8.,b0=23.,b1=30.,y=13.,z=2.,en=170.),tuy(2.,9.,5.,96.,hiz=.09),pat(2,-11.,2.,5.,(12.,20.,6.),hiz=.12,ters=1),pat(2,11.5,2.,5.,(12.,21.,6.),hiz=.12,dt=.15),
    dict(k=48527,t0=17.,hiz=.8,kes=(.1,.42,.55,.80),yer=(0.,-3.5,8.98),en=4.36,boy=1.36,sat=.45,ex=1.5,gam=1.1,ton=(.80,1.,.97),yum=(.02,0,0),dal=.02,yumz=.05),su=None)      # basmis zemin kat: kesitte gercek su
# --- dikey kisalarin kendi cekimleri + kapanis (o1,o9)
S['k1']=S['k10']=sah(yer_(),arka(T=3.,b0=20.,b1=26.,y=15.,z=1.,en=110.),tuy(2.,9.2,3.,86.),pat(2,-10.5,2.,4.,(11.,20.,2.6),hiz=.30,ters=1),pat(2,11.,2.,4.,(12.,21.,2.6),hiz=.28,dt=.15))
S['k5']=sah(yer_(),arka(en=110.,T=2.2,b0=22.,b1=27.,y=12.,x=-4.,don=72),pat(3,-2.,9.5,4.,22.,hiz=.25))
S['n9']=sah(yer_(x=2.),arka(en=120.,T=2.4,b0=22.,b1=27.,y=14.,don=-50,x=8.),tuy(4.,7.,3.,70.),yan(-9.,-3.,1.,42.))
S['f4c']=sah(usten(en=130.),su=None)
S['o1']=S['o9']=sah(yer_(en=130.),pat(3,-10.,2.,1.5,8.,hiz=.22),pat(3,-5.2,-9.2,1.,4.6,hiz=.22,dt=.35,ex=.8),pat(3,4.4,-9.6,.9,4.0,hiz=.24,dt=.1,ters=1,ex=.8),uf=UF); S['f4a']=sah(yer_(en=130.),uf=UF)
S['f5']=S['f6b']=dict(_IC,gok=GK,ufuk=UF,suz=None,kart=[])
for _a in ('e7','i5','i8'): S[_a]=sah(yer_(y=36.,en=128.,z=2.),uf=UF,su=None,kesit=2.)      # kaya kesiti: deniz yalniz kesit duzleminin arkasinda
S['kapA']=S['kapB']=sah(yer_(),arka(T=1.,b0=27.,b1=27.,y=14.,z=1.,en=120.),tuy(2.,9.2,3.,86.),pat(2,-10.5,2.,4.,21.,ters=1),pat(2,11.,2.,4.,22.,dt=.15))
# --- cesitlilik: her cekim bulutun/ufkun baska yerinden ve baska aninda baslar (ayni gok iki kez gorunmesin)
import zlib
for _a,_s in S.items():
    _h=zlib.crc32(_a.encode()); _r=lambda i:((_h>>(i*8))&255)/255.
    if _s.get('gok',{}).get('klip'): _k=_s['gok']['klip']; _s['gok']=dict(_s['gok'],klip=dict(_k,t0=_r(0)*5.,kaz=(_r(1)-.5)*34,ters=int(_r(2)>.5)))
    if isinstance(_s.get('ufuk'),dict): _u=_s['ufuk']; _s['ufuk']=dict(_u,t0=_u['t0']+_r(3)*(4.5 if _u['t0']>10 else 5.),kaz=(_r(1)-.5)*16,ters=int(_r(0)>.5))
