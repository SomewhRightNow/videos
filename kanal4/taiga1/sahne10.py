# sahne10.py : yeni acilis (31.12 kisaltma): karda duran "insan" -> kamera donunce kirmizi gomlekli korkuluk ve isikli kulube
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from set_ import *; from canli import _S
_s1=open('/home/user/Filmler/kanal4/taiga1/sahne.py').read(); _a=_s1.index('def korkuluk('); _b=_s1.index('def adam_sapka('); exec(compile(_s1[_a:_b].replace('(x+.03,y,z+1.95)','(x+.03,y,z+1.80)'),'s1','exec'))   # direk ucu sapkanin ustunden cikmasin
def n0(T):
    p,z,e=kisset(T,ev_=dict(isik=1.35),ince=(-6,5,-14,-4),bos=lambda x,y:math.hypot(x*.8,y+4)<11 and not (x>7)); x,y=-.5,-8.8; h=z(x,y); korkuluk(x,y,h,T,1.35)
    alan((x-3.0,y-3.6,h+3.2),(x,y,h+1.3),34,1.8,(.62,.77,1.)); alan((x+1.5,y+2.0,h+1.5),(x,y,h+1.3),34,.8,(1,.60,.28)); K=[];H=[]                        # soguk ay + pencereden sicak kenar
    for t,az,r,b,yan,yuk in ((0,232,1.16,1.72,.24,1.735),(1.25,236,1.10,1.72,.20,1.735),(2.0,241,1.42,1.62,.12,1.60),(2.8,252,2.25,1.42,.08,1.40),(3.7,262,2.95,1.28,.06,1.28),(T,267,2.66,1.34,.06,1.30)):
        a=math.radians(az); K.append((t,(x+r*math.cos(a),y+r*math.sin(a),h+b))); H.append((t,(x-yan*math.sin(a),y+yan*math.cos(a),h+yuk)))
    kamera(K,H,mm=35,f=.8,odak=[(0,9.),(1.2,9.),(1.85,1.30),(2.8,2.25),(3.7,2.95),(T,2.66)],T=T); return p+.1
