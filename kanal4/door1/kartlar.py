# kartlar.py : her cekimin gercek deniz katmanlari (gercek_su.py). Kule merkezi (0,0), kaide r~9 m (z -3..9), deniz z~2, dalga +Y'den gelir, kamera -Y'de.
def dalga(k=7194,t0=.3,hiz=.35,y=15.,en=78.,boy=26.,z=1.,kes=(0,.10,1,1),**q): return dict(k=k,t0=t0,hiz=hiz,kes=kes,en=en,boy=boy,yer=(q.pop("x",0),y,z),arka=1,**dict(dict(don=0,yum=(.10,0,.06),sat=.30,ex=.85,gam=1.2),**q))
def kop(k,t0,x,y,z,en,hiz=.6,**q): return dict(k=k,t0=t0,hiz=hiz,yer=(x,y,z),en=en,**dict(dict(sat=.12,ex=1.22,gam=2.1,tav=.95,net=.7,yum=(.18,.08,.24)),**q))
def duvar(t0,x,y,z,en,hiz=.5,kes=(0,.12,1,.62),**q): return kop(20956,t0,x,y,z,en,hiz,kes=kes,temiz=9.6,fark=(.08,.50),eksi=0.,**q)      # deniz duvarina carpan gercek dev puskurme
UF=dict(k=48527,t0=17.,hiz=.6,kes=(0,.10,1,1),ufuk=.18,aci=95,sat=.30,ex=.95,ton=(.76,1.,.99),yum=(0,.14,0))
def kopuk(k,x,y,z,en,boy,t0=0.,hiz=.6,**q): return dict(k=k,t0=t0,hiz=hiz,yer=(x,y,z),en=en,boy=boy,yat=1,**dict(dict(sat=.2,ex=1.2,gam=1.2,an=(.22,.62),yum=(.16,.16,.16)),**q))      # yere yatik gercek kopuk
UB=dict(k=48527,t0=2.5,hiz=.6,kes=(0,.10,1,1),ufuk=.18,aci=95,sat=.30,ex=.95,ton=(.80,1.,.99),yum=(0,.14,0))      # onu beyaz kopuklu deniz
buyu=lambda a,b,T:(lambda t:a+(b-a)*min(max(t/T,0),1)**1.4)
GK=dict(klip=dict(k=22436,t0=0.,hiz=.8,kes=(0,0,.60,.47),aci=108,dik=1.35,sat=.10,ex=.62,gam=2.,ton=(.93,1.,1.06),yum=(0,0,0),br=1.2))
def yer_(x=0.,y=-2.,z=1.9,en=100.,k=14811,t0=4.2,hiz=.45,don=0,**q): return dict(k=k,t0=t0,hiz=hiz,yer=(x,y,z),en=en,yat=1,arka=1,sira=2e6,don=don,**dict(dict(sat=.42,ex=.95,gam=1.35,ton=(.94,1.,1.02),yum=(.20,.22,.22),dal=.3,net=.4),**q))      # kulenin dibindeki kopuklu gercek deniz (tepeden cekim, yere yatik)
def arka(en=84.,b0=20.,b1=26.,T=6.,y=16.,z=0.,x=0.,**q): return dalga(boy=buyu(b0,b1,T),en=en,y=y,z=z,x=x,ust=[(0,.10),(.3,.09),(.6,.06),(1,.0)],ukat=.05,**q)
def tuy(x,y,z,en,t0=1.30,hiz=.17,**q): return duvar(t0,x,y,z,en*.42,hiz=hiz,**dict(dict(arka=1,kes=(.34,.06,.76,.58)),**q))      # kulenin ardindan goge fiskiran dev puskurme
def yan(x,y,z,en,t0=6.25,hiz=.26,**q): return duvar(t0,x,y,z,en,hiz=hiz,kes=(.38,.12,1,.53),**q)      # yandan saran patlama
def sah(*kart,uf=None,su=1.9,**q): return dict(dict(gok=GK,ufuk=uf or UB,suz=su,kart=list(kart)),**q)
S={}
S['a1']=sah(yer_(),arka(T=4.55,b0=17.,b1=27.,y=15.,z=1.),tuy(2.,9.2,3.,86.),yan(-14.,1.,1.,50.),yan(15.,1.5,1.,50.,t0=6.35,ters=1))
S['i3']=sah(yer_(x=2.),arka(en=95.,T=4.8,y=14.,don=-50,x=8.),tuy(4.,7.,3.,70.),yan(-9.,-3.,1.,42.))
S['a3']=sah(yer_(),arka(en=80.,T=4.6,y=12.,x=-6.,don=78),yan(2.,9.5,3.,42.))
S['h3']=sah(yer_(),arka(en=80.,T=3.4,y=12.,x=6.,don=-78),yan(-1.,10.,3.,42.,ters=1))
S['f11a']=sah(yer_(),arka(en=110.,b0=34.,b1=42.,T=6.6,y=10.,x=6.,don=-35),tuy(3.,5.,16.,70.),yan(-7.,-2.,20.,36.),su=None)
S['j6']=sah(yer_(),arka(en=120.,b0=16.,b1=21.,T=7.8,y=18.,don=15,x=-10.),tuy(-2.,8.,2.,60.,hiz=.12),yan(-8.,-7.,.5,32.,hiz=.18))
S['e3b']=sah(yer_(),arka(en=100.,b0=19.,b1=24.,T=3.6,y=12.,x=8.,don=-42),tuy(4.,7.,5.,74.),yan(-8.,-5.,2.,42.))
S['g2b']=sah(yer_(),arka(en=95.,b0=20.,b1=25.,T=5.2,y=12.,x=-8.,don=45),tuy(-4.,7.,3.,74.),yan(9.,-3.,2.,44.,ters=1))
S['g4b']=sah(yer_(y=10.,en=170.),arka(en=130.,b0=15.,b1=20.,T=5.8,y=18.),tuy(0.,8.,2.,64.,hiz=.14),uf=UF)
S['i10']=sah(arka(en=90.,b0=17.,b1=24.,T=6.5,y=15.),tuy(1.,9.,4.,84.,hiz=.13))
S['j3']=sah(yer_(),arka(en=95.,b0=19.,b1=25.,T=7.,y=12.),tuy(-2.,8.,3.,78.,hiz=.12),yan(12.,-1.,1.,44.,hiz=.17,ters=1))
S['a9']=S['e6a']=S['i1']=S['h6']=sah(yer_(en=120.),tuy(0.,9.,1.,40.,hiz=.12),uf=UF)
S['b5']=sah(yer_(y=0.,z=.0,en=90.),uf=UF,su=.5)
# --- bekcili cekimler
S['h1']=sah(yer_(),arka(T=7.8,b0=20.,b1=28.,y=15.,z=1.,en=100.,x=6.),tuy(3.,9.,3.,92.,hiz=.10),yan(-13.,2.,1.,48.,hiz=.15),yan(15.,2.,1.,48.,t0=6.35,hiz=.15,ters=1))
S['a8']=sah(yer_(),arka(en=105.,b0=20.,b1=25.,T=5.7,y=14.,don=-15,x=4.),tuy(2.,8.,3.,86.,hiz=.14),yan(-12.,0.,1.,46.,hiz=.2))
S['h5b']=sah(arka(T=9.5,b0=24.,b1=31.,y=13.,z=2.,en=95.),tuy(-5.,9.,6.,90.,hiz=.08),yan(-10.,2.,5.,44.,hiz=.12),yan(10.5,2.,5.,44.,t0=6.35,hiz=.12,ters=1),su=None)
S['h8']=sah(yer_(),arka(T=6.5,b0=24.,b1=31.,y=13.,z=2.,en=95.),tuy(3.,9.,5.,92.,hiz=.11),yan(-10.,1.5,4.,46.,hiz=.18),yan(10.5,1.5,4.,46.,t0=6.35,hiz=.18,ters=1),su=None)
S['h9']=sah(yer_(),arka(T=4.3,b0=27.,b1=32.,y=13.,z=2.,en=95.),tuy(-3.,9.,5.,96.,hiz=.16),yan(-9.,1.,4.,48.,hiz=.26),yan(9.5,1.,4.,48.,t0=6.35,hiz=.26,ters=1),su=None)
_ust=dict(k=14811,sat=.42,ex=.95,gam=1.35)
def usten(t0=4.2,hiz=.45,en=150.,**q): return yer_(x=0.,y=4.,z=1.9,en=en,t0=t0,hiz=hiz,**q)      # tepeden bakista tum deniz
S['a4']=sah(usten(en=170.),tuy(1.,8.,2.,70.,hiz=.2,egik=20),yan(-12.,1.,2.,40.),yan(13.,1.,2.,40.,ters=1))
S['h5a']=sah(usten(en=150.),tuy(1.,8.5,2.,80.,hiz=.12,egik=25),yan(-13.,1.,2.,42.,hiz=.17),yan(13.5,1.,2.,42.,hiz=.17,t0=6.35,ters=1))
S['a5']=sah(yer_(en=130.),arka(T=4.5,b0=21.,b1=28.,y=14.,en=95.),tuy(1.,9.,3.,92.,hiz=.17),yan(-13.,1.,1.,48.),yan(14.,1.,1.,48.,t0=6.35,ters=1))
S['a5h']=sah(yer_(en=130.),arka(T=2.,b0=20.,b1=22.,y=14.,en=110.),tuy(1.,9.,3.,86.,hiz=.17))
S['g5']=sah(yer_(en=140.),tuy(0.,8.,2.,60.,hiz=.10),uf=UF)
S['g7']=sah(arka(T=8.,b0=22.,b1=28.,y=13.,z=2.,en=95.),tuy(2.,9.,5.,90.,hiz=.09),su=None)
S['f1']=S['g3']=sah(arka(T=8.,b0=23.,b1=30.,y=13.,z=2.,en=95.),tuy(2.,9.,5.,96.,hiz=.09),su=None)
S['g6a']=sah(arka(en=110.,b0=30.,b1=36.,T=4.5,y=12.,z=0.,x=4.,don=-20),tuy(3.,6.,14.,70.),su=None)
S['f13']=sah(arka(T=6.5,b0=16.,b1=20.,y=13.,z=0.,en=95.),su=None)
S['h2']=sah(uf=UF,su=None); S['a2']=sah(uf=UF,su=None); S['h5c']=sah(yan(-7.,-9.2,8.2,20.,hiz=.18),yan(7.5,-9.4,8.2,20.,hiz=.18,t0=6.35,ters=1),uf=UF,su=None); S['j5']=sah(uf=dict(UF,alcal=0.),su=None); S['d4']=S['e6']=sah(yer_(),uf=UF); S['g4']=sah(uf=dict(UF,sag=.10),su=None)
