# sahne11.py : yalniz CAVDAR kisasi icin dikey, INSANSIZ sahneler (DIK=1). v0 = son+ilk cekim tek kamera yolu (dongu): kisa sonda 0..1.9, basta 1.9.. kullanir
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from set_ import *; from canli import _S
def _al(f,ad,kam,degis=()):                                     # eski sahnenin govdesini al: adam satirlari + kamera atilir, yerine dikey kamera
    s=open(f'/home/user/Filmler/kanal4/taiga1/{f}.py').read(); a=s.index(f'\ndef {ad}('); b=s.find('\ndef ',a+5); q=s[a:b if b>0 else len(s)]
    for x,y in degis: assert x in q,(ad,x); q=q.replace(x,y)
    i=q.index('kamera('); j=q.index('; return',i); q=q[:i]+kam+q[j:]; g={'__name__':'x'}; exec(compile(s[:s.index('\ndef ')] if f!='sahne4' else s[:s.index('\ndef d7(')],f,'exec'),g)
    if f=='sahne5': exec(compile(s[s.index('\ndef pencereonu('):s.index('\ndef l1(')],f,'exec'),g)
    if f=='sahne5': b0=s.index('\ndef kutucuk('); exec(compile(s[b0:s.index('\ndef d6(')],f,'exec'),g)
    g['adam']=lambda *a,**k:None; g['oynat']=lambda *a,**k:None; exec(compile(q,ad,'exec'),g); return g[ad]
def v0(T): return _al('sahne4','d8',"kamera([(0,(-1.15,-2.9,z+1.75)),(1.9,(-.42,-2.15,z+1.12)),(T,(.30,-1.60,z+.80))],[(0,(0,.05,z+.52)),(1.9,(0,0,z+.62)),(T,(.02,0,z+.70))],mm=34,f=2.2,T=T,yumusak=False)")(T)
def v1(T): return _al('sahne4','d9',"kamera([(0,(1.25,-2.3,z+1.25)),(T,(.55,-1.9,z+.95))],[(0,(0,.15,z+.55)),(T,(0,.15,z+.62))],mm=34,f=2.4,T=T)",[("(.05,.62,karik(0,.62))","(.62,.10,karik(.62,.10))"),("nokta2(.0,.55,","nokta2(.62,.06,")])(T)
def v2(T): return _al('sahne5','l8',"kamera([(0,(-.10,-2.5,1.45)),(T,(-.06,-1.55,1.36))],[(0,(.05,2,1.05)),(T,(.04,3,.80))],mm=27,f=3.5,odak=[(0,3.),(1.6,6.),(T,7.)],T=T)",[("(1.1,(0,0,math.radians(3))),(3.3,","(.35,(0,0,math.radians(3))),(1.9,")])(T)
def v3(T): return _al('sahne4','d1',"kamera([(0,(-.55,-.95,z+.55)),(T,(-.25,-.66,z+.34))],[(0,(0,0,z+.17)),(T,(.02,0,z+.19))],mm=46,f=2.,T=T)")(T)
def v4(T): return _al('sahne5','d5',"kamera([(0,(-.40,-.92,.46)),(T,(-.22,-.74,.28))],[(0,(0,-.1,.30)),(T,(0,-.1,.20))],mm=40,f=2.4,T=T)")(T)
def v5(T): return _al('sahne4','d7',"kamera([(0,(-.34,-.52,z+.16)),(T*.6,(-.46,-.78,z+.40)),(T,(-.34,-.74,z+.50))],[(0,(0,0,z+.12)),(T*.6,(.02,0,z+.36)),(T,(.03,0,z+.47))],mm=38,f=1.8,T=T)")(T)
def v6(T): return _al('sahne4','d7',"kamera([(0,(.52,-.50,z+.62)),(T,(.30,-.34,z+.60))],[(0,(.04,0,z+.55)),(T,(.05,0,z+.56))],mm=60,f=1.8,T=T)",[("(0,(.30,.30,.22)),(T*.62,(.95,.95,.95)),(T,(1,1,1))","(0,(1,1,1)),(T,(1,1,1))")])(T)
def v7(T): return _al('sahne5','d10',"kamera([(0,(.62,.84,z+.25)),(T,(.672,.885,z+.20))],[(0,(.70,1.02,z+.012)),(T,(.70,1.02,z+.012))],mm=52,f=3.2,T=T,sars=.7)",[('i*.085','i*.06'),('R.uniform(-.060,.060),R.uniform(-.034,.034)','R.uniform(-.027,.027),R.uniform(-.050,.050)'),('t0=.1+','t0=.02+')])(T)
def v8(T): return _al('sahne5','d11',"kamera([(0,(.85,-.62,1.00)),(T,(.45,-.30,1.16))],[(0,(.34,.75,1.34)),(T,(.34,.75,1.32))],mm=36,f=2.2,T=T)")(T)
def v9(T): return _al('sahne4','d8',"kamera([(0,(.95,-.55,z+1.95)),(T,(.55,-.42,z+1.72))],[(0,(.03,0,z+.55)),(T,(.03,0,z+.62))],mm=30,f=2.2,T=T)")(T)
def v10(T): return _al('sahne5','d6',"kamera([(0,(.42,.66,z+.46)),(T,(.58,.84,z+.36))],[(0,(.70,1.05,z+.03)),(T,(.70,1.05,z+.015))],mm=36,f=2.4,T=T)")(T)
