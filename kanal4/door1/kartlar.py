# kartlar.py : her cekimin gercek deniz katmanlari (gercek_su.py). Kule merkezi (0,0), kaide r~9 m (z -3..9), deniz z~2, dalga +Y'den gelir, kamera -Y'de.
def dalga(k=7194,t0=.3,hiz=.35,y=15.,en=78.,boy=26.,z=1.,kes=(0,.10,1,1),**q): return dict(k=k,t0=t0,hiz=hiz,kes=kes,en=en,boy=boy,yer=(q.pop('x',0),y,z),don=0,arka=1,**dict(dict(yum=(.10,0,.06),sat=.30,ex=.85,gam=1.2),**q))
def kop(k,t0,x,y,z,en,hiz=.6,**q): return dict(k=k,t0=t0,hiz=hiz,yer=(x,y,z),en=en,**dict(dict(sat=.10,ex=1.7,gam=1.5,tav=.97,net=.6,yum=(.18,.08,.16)),**q))
def duvar(t0,x,y,z,en,hiz=.5,kes=(0,.12,1,.62),**q): return kop(20956,t0,x,y,z,en,hiz,kes=kes,temiz=9.6,fark=(.10,.42),eksi=0.,**q)      # deniz duvarina carpan gercek dev puskurme
UF=dict(k=48527,t0=17.,hiz=.6,kes=(0,.10,1,1),ufuk=.18,aci=95,sat=.4,ex=.9,yum=(0,.14,0))
S={}
S['a1']=dict(ufuk=UF,kart=[dalga(ust=[(0,.10),(.3,.09),(.6,.06),(1,.0)],ukat=.05),
  duvar(1.25,1.,9.5,4.,62.,hiz=.16,arka=1),
  duvar(6.25,-10.,1.5,5.,40.,hiz=.25,kes=(.36,.12,1,.62)),duvar(6.35,11.,2.,5.,40.,hiz=.25,kes=(.36,.12,1,.62),ters=1)])
