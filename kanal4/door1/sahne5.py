# sahne5.py : dikey kisalarin kendi cekimleri (k1 acilis <-> k10 kapanis ayni kadraj: dongu)
_KG=(2.,-30.,16.4),(-1.2,0,14.2)      # kapi kisasi genis kadraj
def k1():                                                       # genis (dalga + fener + kapi) -> hizla kapidaki adama
    firtina(kesik=KES); Y0(); cam([(0,_KG[0]),(.45,(1.9,-28.,15.9)),(T*.72,(1.,-12.4,11.3)),(T,(.9,-11.,11.1))],[(0,_KG[1]),(.45,(-1.1,-.5,13.8)),(T*.72,(-.05,-4.4,10.8)),(T,(-.05,-4.4,10.75))]); bitir(.38)
def k10():                                                      # kapali kapi -> geri cekilir, k1'in ilk karesine baglanir
    firtina(kesik=KES,kapi_ac=0.); cam([(0,(.5,-9.6,10.9)),(T*.30,(.7,-11.5,11.1)),(T*.92,_KG[0]),(T,_KG[0])],[(0,(0,-4.4,10.6)),(T*.30,(0,-4.4,10.8)),(T*.92,_KG[1]),(T,_KG[1])]); bitir(.38)
_OG=(13.,-58.,19.),(0,0,17.)          # oda kisasi genis kadraj
def o1():                                                       # firtina denizinde tek basina kule -> odanin duvarina dogru
    firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=4.2,den=(0.,1.)); cam([(0,_OG[0]),(.4,(12.4,-55.,19.)),(T,(1.5,-13.,18.6))],[(0,_OG[1]),(.4,(0,0,17.2)),(T,(0,0,18.2))],mm=30); bitir(.45)
def o9():
    firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=4.2,den=(0.,1.)); cam([(0,(2.,-17.,18.4)),(T*.92,_OG[0]),(T,_OG[0])],[(0,(0,0,18.)),(T*.92,_OG[1]),(T,_OG[1])],mm=30); bitir(.45)
