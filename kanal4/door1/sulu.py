# hangi cekimde hangi su: uret=[(sinif, arg, kwarg, baslangic zamani, zaman hizi)], ek=su.ciz parametreleri
TP=('Tepe',('/dev/shm/door/tepe.npy',),{},0.,.10)
def C(b,h,**k): return ('Carpma',(),k,b,h)
KP=((0,-6.4,11.2),26.)
SU={'a1':dict(uret=[C(.70,.012,guc=.8),TP],ek=dict(kapi=KP)),}
