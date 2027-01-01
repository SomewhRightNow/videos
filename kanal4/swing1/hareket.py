"""Tek çekim git gel: her sallanışta yükselir. Tepeler (derece, - geri / + ileri), süreler (sn). aci/bukum/bakis hepsi t'den."""
import math
L=291.;PIV=300.; TP=[-25,45,-63,78,-89,97,-135,135]; SR=[3.9,4.4,4.8,5.2,5.5,6.5,6.6]; BAS=.12; FPS=24   # alçak tepede durur hâlde başlar; 506 m'den düşüp dipten geçerken biter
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
GERI=[(-41,10),0,(-20,17),0,(-33,16),0,(-70,13)]; ONDE=[0,(-12,0),0,(-9,-24),0,(14,-20),0,(14,0)]   # tepede bakış: eğim, sağa dönüş
def bakis(t):
    i,u=_yer(t)
    if i%2==0: K=[(0,*GERI[i]),(.30,GERI[i][0]*.62,21),(.47,-5,25),(.60,0,6),(.80,7,0),(1,*ONDE[i+1])]
    else: K=[(0,*ONDE[i]),(.24,ONDE[i][0]*.25+2,0),(.42,-3,4),(.56,-8,24),(.78,GERI[i+1][0]*.75,21),(1,*GERI[i+1])]
    for a,b in zip(K,K[1:]):
        if u<=b[0]: s=S((u-a[0])/(b[0]-a[0])); return [a[j]+(b[j]-a[j])*s for j in(1,2)]
    return list(K[-1][1:])
if __name__=='__main__': print('süre',SON,'tepeler m',[round(PIV-L*math.cos(math.radians(a))) for a in TP],[(round(t,1),round(_a(t)),round(bukum(t),1)) for t in [x*1.5 for x in range(23)]])
