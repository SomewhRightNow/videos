# sahne5.py : dikey kisalarin kendi cekimleri (k1 acilis <-> k10 kapanis ayni kadraj: dongu)
_KG=(2.,-30.,16.4),(-1.2,0,14.2)      # kapi kisasi genis kadraj
def k1():                                                       # genis (dalga + fener + kapi) -> hizla kapidaki adama
    firtina(kesik=KES); Y0(); cam([(0,_KG[0]),(.45,(1.9,-28.,15.9)),(T*.72,(1.,-12.4,11.3)),(T,(.9,-11.,11.1))],[(0,_KG[1]),(.45,(-1.1,-.5,13.8)),(T*.72,(-.05,-4.4,10.8)),(T,(-.05,-4.4,10.75))]); bitir(.38)
def k10():                                                      # kapali kapi -> geri cekilir, k1'in ilk karesine baglanir
    firtina(kesik=KES,kapi_ac=0.); cam([(0,(.5,-9.6,10.9)),(T*.30,(.7,-11.5,11.1)),(T*.92,_KG[0]),(T,_KG[0])],[(0,(0,-4.4,10.6)),(T*.30,(0,-4.4,10.8)),(T*.92,_KG[1]),(T,_KG[1])]); bitir(.38)
_OG=(13.,-58.,19.),(0,0,17.)          # oda kisasi genis kadraj
def o1():                                                       # firtina denizinde tek basina kule -> odanin duvarina dogru
    firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=4.2,den=(0.,1.)); cam([(0,_OG[0]),(1.,(8.,-31.,14.6)),(T,(.8,-11.6,11.1))],[(0,_OG[1]),(1.,(0,-1.6,14.2)),(T,(0,-4.4,10.7))],mm=30); bitir(.45)
def o9():
    firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=4.2,den=(0.,1.)); cam([(0,(1.,-13.,11.6)),(T*.92,_OG[0]),(T,_OG[0])],[(0,(0,-4.4,11.)),(T*.92,_OG[1]),(T,_OG[1])],mm=30); bitir(.45)
def n9():                                                       # halat kisasi kapanisi: ayaktan geri cekilir, i3'un ilk karesine baglanir (dongu)
    firtina(kesik=None,H=19.,dy=8.,kapi_ac=0.); cam([(0,(-13.,-15.,9.8)),(T*.90,(-34,-11.,10.)),(T,(-34,-11.,10.))],[(0,(0,-1,14.)),(T*.90,(0,4,20.5)),(T,(0,4,20.5))],mm=29); bitir(.45)
def k5(): firtina(kesik=None,H=20.,dy=9.,kapi_ac=0.); cam([(0,(33.,-7.,8.)),(T,(27.,-13.,10.))],[(0,(-1.,4,16.)),(T,(0,2,17.))],mm=30); bitir(.45)
def post():                                                    # duvardaki poster: butun kule + onu saran dalga + kapidaki bekci (dikey tek kare; kendi 3D canlandirmamiz)
    firtina(kesik=None,H=25.,dy=8.5); Y0(); cam([(0,(5.5,-88.,26.)),(T,(5.4,-87.6,26.))],[(0,(0,0,25.5)),(T,(0,0,25.5))],mm=62); bitir(.55)

# --- kapaklar (tek kare; SUSUZ plaka + gercek_su): GEN=2560 ile cizilir
def _kap(k,b,mm): firtina(kesik=KES); Y0(); cam([(0,k),(T,k)],[(0,b),(T,b)],mm=mm,sars=0); bitir(.35)
def kapA(): _kap((.5,-24.,15.2),(-3.4,0,14.),34)
def kapB(): _kap((-1.5,-17.5,12.6),(-2.9,0,12.6),33)
