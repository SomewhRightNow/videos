"""Tek çekim git gel: her sallanışta yükselir. Tepeler (derece, - geri / + ileri), süreler (sn). aci/bukum/bakis hepsi t'den."""
import math
L=291.;PIV=300.; TP=[-35,48,-60,72,-84,95.9,-108]; SR=[4.3,4.7,5.1,5.5,5.9,6.3]; BAS=.35; SON=sum(SR)+.75-BAS; FPS=24
T0=[sum(SR[:i]) for i in range(7)]
def _yer(t):
    t=min(t+BAS,T0[6]-1e-6); i=max(k for k in range(6) if T0[k]<=t); return i,(t-T0[i])/SR[i]
def _a(t):
    i,u=_yer(t); u=u-.035*math.sin(2*math.pi*u); return TP[i]+(TP[i+1]-TP[i])*(1-math.cos(math.pi*u))/2
def aci(t): return math.radians(_a(t)),math.radians(_a(t+.01)-_a(t-.01))/.02
def yuk(t): return PIV-L*math.cos(math.radians(_a(t)))
S=lambda x:(lambda u:u*u*(3-2*u))(max(0,min(1,x)))
def bukum(t):       # ileri giderken uzanır (0), geri gelirken toplanır (1)
    t+=BAS; b=1.
    for k in range(6): h=0. if k%2==0 else 1.; b+=(h-b)*S((t-T0[k]+.30)/1.15)
    return b+(0-b)*S((t-T0[6]+.30)/1.15)
GERI=[(-9,17),0,(-19,17),0,(-36,16),0,(-44,16)]; ONDE=[0,(-13,0),0,(-9,-24),0,(2,-32)]   # tepede bakış: eğim, sağa dönüş
def bakis(t):
    i,u=_yer(t)
    if i%2==0: K=[(0,*GERI[i]),(.30,GERI[i][0]*.62,21),(.47,-5,25),(.60,0,6),(.80,7,0),(1,*ONDE[i+1])]
    else: K=[(0,*ONDE[i]),(.24,ONDE[i][0]*.25+2,0),(.42,-3,4),(.56,-8,24),(.78,GERI[i+1][0]*.75,21),(1,*GERI[i+1])]
    for a,b in zip(K,K[1:]):
        if u<=b[0]: s=S((u-a[0])/(b[0]-a[0])); return [a[j]+(b[j]-a[j])*s for j in(1,2)]
    return list(K[-1][1:])
if __name__=='__main__': print('süre',SON,'tepeler m',[round(PIV-L*math.cos(math.radians(a))) for a in TP],[(round(t,1),round(_a(t)),round(bukum(t),1)) for t in [x*1.5 for x in range(23)]])
