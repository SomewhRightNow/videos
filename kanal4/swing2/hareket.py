"""Tek çekim git gel: her sallanışta yükselir. Tepeler (derece, - geri / + ileri), süreler (sn). aci/bukum/bakis hepsi t'den."""
import math
L=791.;PIV=800.; TP=[-17,32,-46,61,-76,92,-133,133]; SR=[4.2,4.8,5.2,5.6,5.9,7.2,7.4]; BAS=.12; FPS=24   # 44 m'den başlar; 6. tepe = 828 m (Burj Khalifa), son tepe 1.339 m
NS=len(SR); SON=sum(SR[:-1])+.64*SR[-1]-BAS; ENUST=round(PIV-L*math.cos(math.radians(TP[NS-1])))
T0=[sum(SR[:i]) for i in range(NS+1)]
def _yer(t):
    t=min(t+BAS,T0[NS]-1e-6); i=max(k for k in range(NS) if T0[k]<=t); return i,(t-T0[i])/SR[i]
def _a(t):
    i,u=_yer(t); u=u-.035*math.sin(2*math.pi*u); return TP[i]+(TP[i+1]-TP[i])*(1-math.cos(math.pi*u))/2
def aci(t): return math.radians(_a(t)),math.radians(_a(t+.01)-_a(t-.01))/.02
def yuk(t): return PIV-L*math.cos(math.radians(_a(t)))
S=lambda x:(lambda u:u*u*(3-2*u))(max(0,min(1,x)))
def bukum(t):       # ileri giderken uzanır (0), geri gelirken toplanır (1)
    t+=BAS; b=0.   # ilk karede bacaklar uzanmış, kadrajda
    for k in range(NS): h=0. if k%2==0 else 1.; b+=(h-b)*S((t-T0[k]+.30)/1.15)
    return b+(0-b)*S((t-T0[NS]+.30)/1.15)
GERI=[(-41,10),0,(-20,17),0,(-33,16),0,(-70,13)]; ONDE=[0,(-14,0),0,(-22,44),0,(-25,150),0,(14,0)]   # tepede bakış: eğim, sağa dönüş
def bakis(t):
    i,u=_yer(t)
    if i%2==0: K=[(0,*GERI[i]),(.30,GERI[i][0]*.62,21),(.47,-5,25),(.60,0,6),(.80,7,0),(1,*ONDE[i+1])]
    else: K=[(0,*ONDE[i]),(.24,ONDE[i][0]*.25+2,0),(.42,-3,4),(.56,-8,24),(.78,GERI[i+1][0]*.75,21),(1,*GERI[i+1])]
    if i==4: K=[(0,*GERI[4]),(.28,GERI[4][0]*.62,21),(.45,-5,25),(.58,0,8),(.66,3,10),(.97,-24,148),(1,-25,150)]   # 828 m: arkaya döner, Burj'un ucuyla aynı hizada
    if i==5: K=[(0,-25,150),(.20,-34,146),(.44,-10,40),(.56,-8,24),(.78,GERI[6][0]*.75,21),(1,*GERI[6])]
    for a,b in zip(K,K[1:]):
        if u<=b[0]: s=S((u-a[0])/(b[0]-a[0])); return [a[j]+(b[j]-a[j])*s for j in(1,2)]
    return list(K[-1][1:])
if __name__=='__main__': print('süre',SON,'tepeler m',[round(PIV-L*math.cos(math.radians(a))) for a in TP],[(round(t,1),round(_a(t)),round(bukum(t),1)) for t in [x*1.5 for x in range(23)]])
