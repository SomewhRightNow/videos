import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from orman import *
basla('qwantani_night_puresky',.35,0,arka=1.); 
def zf(x,y): r=math.hypot(x,y); return .35*nz(x,y,.09)+.10*nz(x,y,.45,3)+max(0,y-16)**1.35*.16
arazi(zf,(-45,45,-34,70),.6,kar_mal())
agaclar(.55); 
P=orman(zf,(-42,42,-30,64),190,lambda x,y:math.hypot(x*.8,y+4)<13 or (abs(x)<5 and y<0),boy=(9,20))
wd=odun_mal('tomruk',(.62,.50,.40)); uc=odun_mal('uc',(1.0,.8,.6)); W,D,r=5.2,4.2,.13; z=zf(0,0)-.1; S=17
O=duvar('x',-D/2,-W/2-.3,W/2+.3,r,S,wd,uc,[(.3,1.25,.95,1.75),(-1.75,-.85,.1,1.95)],z,1)+duvar('x',D/2,-W/2-.3,W/2+.3,r,S,wd,uc,(),z,2)+duvar('y',-W/2,-D/2-.3,D/2+.3,r,S,wd,uc,(),z,3,.5)+duvar('y',W/2,-D/2-.3,D/2+.3,r,S,wd,uc,(),z,4,.5)
h=z+S*2*r*.93; t=odun_mal('tahta',(.45,.40,.36),'weathered_brown_planks',.6); c=cati(W,D,h-.02,1.35,.55,t); [o.__setattr__('location',o.location) for o in c]
for s in (-1,1):
    for k in range(9): zz=h+r+k*.93*2*r*.62; y=max(.05,(1-(zz-h)/1.35)*D/2); kutuk((s*W/2,-y,zz),(s*W/2,y,zz),r*.9,wd,uc,90+k)
kutu(-1.3,-D/2-.02,z+1.0,.86,.06,1.8,t,'kapi',pah=.01)
cm=duz('cam',(1,.6,.25),.3,Emission_Strength=7.); bs(cm).inputs['Emission Color'].default_value=(1,.50,.17,1); kutu(.775,-D/2+.05,z+1.35,.95,.02,.8,cm,'cam')
fr=odun_mal('cerceve',(.75,.6,.45),'weathered_brown_planks',1.)
for a in ((.775,1.77,1.05,.08),(.775,.93,1.05,.08)): kutu(a[0],-D/2-.12,z+a[1],a[2],.10,a[3],fr)
for x in (.28,.775,1.27): kutu(x,-D/2-.12,z+1.35,.06 if x!=.775 else .035,.09,.84,fr)
nokta2(.78,-D/2-.75,z+1.25,55,(1,.52,.2),.3); kutuk((1.6,.6,h+.4),(1.6,.6,h+2.1),.09,duz('boru',(.05,.05,.055),.5,Metallic=.7),None,5)
gunes(.55,(.55,.45,-.62),(.55,.70,1.),1.5)
kamera([(0,(-6.5,-17,2.6)),(6,(-5.2,-14.5,2.3))],[(0,(0,2,2.4))],mm=32,f=4.,T=6)
ciz('dene1',6,S=10,poz=float(os.environ.get('POZ','1.2')),tek=[2])
