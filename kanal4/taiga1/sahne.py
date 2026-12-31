# sahne.py -- <ad> <sure> : taiga1 3D sahneleri (calistir: ./bl.sh sahne.py n2 1.8 ; TEK=1 KUC=1 deneme)
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from set_ import *; from canli import _S
# ------------------------------------------------ KIS / BUGUNKU EV
def n2(T):
    p,z,e=kisset(T,ev_=dict(isik=1.)); odunyigini(3.6,-1.4,z(3.6,-1.4),7,5,rot=90,kar=True); kamera([(0,(-10.5,-22,2.2)),(T,(-9.2,-19.2,2.1))],[(0,(-.6,0,2.3)),(T,(-.2,0,2.2))],mm=34,f=5.,T=T); return p
def pencereli(T,kim='ag_otur',**k):
    p,z,e=kisset(T,ev_=dict(ic=True,isik=0,**k)); z0=z(0,0)-.1; kutu(.78,-.55,z0+.76,.95,.62,.05,TAHTA(),'masa',pah=.01); [kutu(.78+a*.4,-.55+b*.25,z0+.40,.05,.05,.7,TAHTA()) for a in (-1,1) for b in (-1,1)]
    g=adam(kim,1.42,-.55,-90,z0+.06); oynat(g,T,nefes(1.)); l=model('vintage_oil_lamp',(.70,-.50,z0+.785),.42); n=nokta2(.70,-.50,z0+1.02,26,(1,.50,.19),.05); titre(n,T,26,.10,3); nokta2(-.8,.8,z0+1.9,14,(1,.45,.16),.2); return p,z,z0
def n3(T):
    p,z,z0=pencereli(T); kamera([(0,(1.9,-8.6,1.75)),(T,(.55,-4.3,1.55))],[(0,(.8,-2.1,z0+1.42)),(T,(.84,-1.8,z0+1.36))],mm=42,f=2.8,T=T); return p
def n5(T):
    yol=[(-15,-31),(-11.5,-24),(-9.6,-18.5),(-5.4,-11.5),(-3.2,-8.2)]; p,z,e=kisset(T,ev_=dict(isik=1.),n=200,bos=lambda x,y:math.hypot(x*.8,y+3)<9.5 or min(math.hypot(x-a,y-b) for a,b in yol+[(-13,-27.5),(-10.5,-21),(-7.5,-15)])<1.5,ince=(-14,0,-22,-6))
    K=[]; n=len(yol)-1
    for i in range(int(T*8)+2):
        u=min(1,i/8/T); u=u*(1.15-.15*u); s=min(n-1e-6,u*n); k=int(s); q=s-k; a,b=yol[k],yol[k+1]; x,y=a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q; t=i/8; K.append((t,(x+.06*_S(5*t),y,z(x,y)+.62+.05*abs(_S(5*t)))))
    kamera(K,[(0,(-7,-14,1.1)),(T*.45,(-3,-4,1.4)),(T,(0,-2,1.55))],mm=22,f=5.6,T=T,sars=1.4,yumusak=False); return p+.1
def n6(T):
    p,z,e=kisset(T,ev_=dict(ic=True,isik=0,ac=100.,pen=((.3,1.25,.95,1.75),))); z0=z(0,0)-.1; nokta2(-.9,.3,z0+1.6,120,(1,.50,.19),.12); nokta2(.8,0,z0+1.4,30,(1,.50,.19),.12); g=adam('ag_ayak',-1.3,-2.45,14,z0+.10); oynat(g,T,nefes(.3))
    e_=tufek(); e_.location=(-1.24,-2.80,z0+1.30); e_.rotation_euler=(0,math.radians(-60),math.radians(-155)); bpy.context.view_layer.update(); u=e_.matrix_world@V((.66,0,.02))
    fl=parla('flas',(1,.66,.28),60.); O=[]
    for i in range(9): a=i*.7; d=(e_.matrix_world.to_3x3()@V((1,.55*math.cos(a)*(i>0),.55*math.sin(a)*(i>0)))).normalized(); P,F=boru([tuple(u),tuple(u+d*(.10 if i else .2)),tuple(u+d*(.20+.10*(i%3) if i else .55))],lambda q:.055*(1-q)**.7+.004,9); O.append(mesh('fl',P,F,[fl]))
    l=nokta2(*(u+V((0,-.15,.1))),1.,(1,.70,.34),.10); f0=round(.5*RF)
    for f,v in ((0,0),(f0-1,0),(f0,420),(f0+1,0)): l.data.energy=v; l.data.keyframe_insert('energy',frame=f)
    dogrusal(l.data) if hasattr(l.data,'animation_data') and l.data.animation_data else None
    for o in O: gos(o,f0/RF-.01,(f0+1)/RF-.01)
    kamera([(0,(-3.9,-9.8,1.35)),(T,(-3.5,-8.9,1.35))],[(0,(-1.0,-2.3,z0+1.35))],mm=46,f=3.5,T=T,sars=1.6); return p
def korkuluk(x,y,z,T,ruz=1.):
    d=mm('kdal',lambda:kar_ort(odun_mal('kdal',(.40,.32,.26),'pine_bark',1.3),.8,1.,5.)); kutuk((x,y,z-.3),(x+.03,y,z+1.95),.045,d,None,3,10); kutuk((x-.72,y,z+1.42),(x+.75,y,z+1.50),.035,d,None,4,10)
    k=mm('kirmizi',lambda:pbr('kirmizi','rough_linen',4.,(.95,.075,.045),kir=.35,uv='obj',puruz=.9)); bayrak(x,y-.02,z+1.50,k,.60,.78,T,ruz)
    for s in (-1,1): P,F=boru([(x+s*.24,y-.02,z+1.44),(x+s*.48,y-.03,z+1.36),(x+s*.66,y-.02,z+1.30)],lambda q:.085-.015*q,12); mesh('kol',P,F,[k])
    v,f=kure(.135,20,14); q=mesh('bas',[(a,b,c*1.15) for a,b,c in v],f,[BEZ()]); q.location=(x+.02,y-.02,z+1.72); q=mesh('karbas',[(a*1.02,b*1.02,abs(c)*.8) for a,b,c in v],f,[kar_mal('kb',sc=3.)]); q.location=(x+.02,y-.02,z+1.80)
    for i in range(26): a=i*.55; P,F=boru([(x+.02+.05*math.cos(a),y-.02+.05*math.sin(a),z+1.60),(x+.02+.13*math.cos(a),y-.02+.13*math.sin(a),z+1.52-.03*(i%3))],.004,5); mesh('saman',P,F,[mm('samanm',lambda:duz('samanm',(.42,.31,.14),.8))])
def adam_sapka(x,y,z):
    m=mm('sapka',lambda:kar_ort(pbr('sapka','rough_linen',4.,(.10,.09,.085),uv='obj'),.6,.85,6.)); o=halka([(.26,-.01),(.25,.0),(.15,.02),(.14,.10),(.10,.15),(.0,.155)],36,0,m,'sapka') ; o.location=(x,y,z); o.rotation_euler=(.08,.12,0); return o
def n7(T):
    p,z,e=kisset(T,ev_=dict(isik=1.),ince=(-7,3,-13,-5)); x,y=-3.0,-9.0; korkuluk(x,y,z(x,y),T); alan((x-3.5,y-3.2,3.2),(x,y,1.3),40,2.,(.60,.75,1.)); kamera([(0,(-5.0,-12.8,1.25)),(T,(-3.9,-12.4,1.40))],[(0,(-2.5,-8.4,1.30)),(T,(-2.3,-8.4,1.34))],mm=38,f=2.4,odak=[(0,3.9)],T=T); return p
def n8(T):
    p,z,e=kisset(T,ev_=dict(isik=1.),n=230,bos=lambda x,y:math.hypot(x*.8,y+4)<11 or (abs(x)<2.6 and -20<y<0)); korkuluk(-3.,-9.,z(-3,-9),T); kamera([(0,(-1.2,-17,4.2)),(T,(-1.8,-30,14.5))],[(0,(-.6,0,1.6)),(T,(-.3,2,1.2))],mm=32,f=8,T=T); return p
def icizemin(z0):
    """kulube icine giren kari indir, pencere ustu/alti bosluga tahta koy (yakin plan)"""
    for o in bpy.data.objects:
        if o.type=='MESH' and len(o.data.vertices)>2000 and max(o.dimensions.x,o.dimensions.y)>25 and not o.name.startswith(('cati','agac')):
            for v in o.data.vertices:
                if abs(v.co.x)<2.45 and abs(v.co.y)<1.95: v.co.z-=.7
    t=TAHTA(); kutu(.775,-2.12,z0+1.75+.18,1.14,.12,.24,t,'lento',pah=.01); kutu(.775,-2.12,z0+.95-.12,1.14,.12,.14,t,'lento',pah=.01)
def w13(T):
    p,z,z0=pencereli(T); icizemin(z0); kamera([(0,(1.02,-3.0,z0+1.42)),(T*.4,(.9,-7.,2.3)),(T,(-2.4,-25,11.5))],[(0,(.95,-1.2,z0+1.32)),(T*.4,(.7,-1.6,1.5)),(T,(0,1,1.4))],mm=30,f=5.,T=T); nokta2(.78,-2.6,z0+1.25,16,(1,.50,.18),.3); nokta2(.8,.2,z0+1.6,60,(1,.50,.18),.3); return p
def e3(T):
    p,z,e=kisset(T,ev_=dict(isik=.8),tohum=5,n=175,bos=lambda x,y:math.hypot(x*.8,y+4)<11.5 or (0<x+.35*y+11<5 and y<0)); odunyigini(3.5,-1.4,z(3.5,-1.4),5,2,rot=90,kar=True); kamera([(0,(8.8,-15.5,2.0)),(T,(6.0,-17.0,2.2))],[(0,(-.4,0,1.5)),(T,(.2,0,1.5))],mm=35,f=4.,T=T); return p
def e3b(T):
    p,z,e=kisset(T,ev_=dict(isik=.9),ince=(-2,8,-10,-3),tohum=5); x,y=2.4,-6.4; h=z(x,y)-.05; odunyigini(x,y,h,4,2,.44,rot=22,kar=True,tohum=4); g=grup(lambda:model('wooden_axe_03'),(x+.34,y-.36,h+.52),0)[1]; g.rotation_mode='QUATERNION'; g.rotation_quaternion=V((0,0,1)).rotation_difference(V((.62-.34,-.28+.36,-.25)).normalized()); kutuk((x+.62,y-.28,h-.1),(x+.62,y-.28,h+.30),.19,kar_ort(odun_mal('kt',(.5,.42,.35),'pine_bark',1.2),.9,1.05,5.) or bpy.data.materials['kt'],odun_mal('ktu',(1.1,.9,.66)),9,18)
    alan((x-2,y-2.4,2.4),(x,y,.2),26,1.5,(.6,.75,1.)); kamera([(0,(x-1.35,y-2.5,h+.85)),(T,(x-1.0,y-2.3,h+.78))],[(0,(x+.25,y,h+.22))],mm=40,f=2.6,T=T); return p
def e5(T):
    p,z,e=kisset(T,ev_=dict(isik=1.),tohum=7,n=210,bos=lambda x,y:math.hypot(x*.8,y+3)<10.5); kamera([(0,(11,-19,9.5)),(T,(5.5,-22.5,8.6))],[(0,(-2.2,1,1.2)),(T,(-2.6,1,1.4))],mm=33,f=8.,T=T); return p
def e6(T):
    z=lambda x,y:zkis(x,y)*.7+max(0,y-20)*.10+4*nz(x,y,.02,7); p=isikk('gece'); arazi(z,(-110,110,-95,150),2.4,kar_mal()); agaclar(.5); orman(z,(-105,105,-90,145),1500,lambda x,y:math.hypot(x*.85,y+3)<8.5,boy=(10,21),tohum=3,ara=2.6); ev(z=z(0,0)-.1,isik=1.3)
    kamera([(0,(-5,-27,14)),(T,(-14,-88,46))],[(0,(-.5,2,1.)),(T,(4,30,2))],mm=34,f=None,T=T); return p-.1
def e1(T):
    iz=izler([(6.,-16),(4.0,-11.5),(1.5,-7.5),(-1.0,-3.4)]); p,z,e=kisset(T,'kis',iz=iz,ince=(-5,8,-15,-2.3),ev_=dict(isik=.05,ton=(.80,.66,.50))); z0=z(0,0)-.1; odunyigini(3.6,-1.4,z(3.6,-1.4),7,5,rot=90,kar=True); g=adam('ag_ayak',-1.15,-3.25,10,z(-1.15,-3.25)); oynat(g,T,nefes(.2,1.3))
    d=mm('cnk',lambda:duz('cnk',(.72,.74,.76),.4)); v=[];f=[]
    for j in range(8):
        for i in range(28): a=6.283*i/28; q=.36*j/7; v.append((q*math.cos(a),-q*q*.7,q*math.sin(a)))
    f=[(j*28+i,j*28+(i+1)%28,(j+1)*28+(i+1)%28,(j+1)*28+i) for j in range(7) for i in range(28)]; o=mesh('canak',v,f,[d]); o.modifiers.new('k','SOLIDIFY').thickness=.008; o.location=(1.9,-2.35,z0+3.25); o.rotation_euler=(math.radians(-28),0,math.radians(18)); kutuk((1.9,-2.1,z0+2.6),(1.9,-2.32,z0+3.22),.018,mm('demir',lambda:duz('demir',(.04,.04,.045),.5,Metallic=.8)),None,2,8)
    kamera([(0,(4.6,-11.0,1.55)),(T,(2.6,-8.9,1.6))],[(0,(-.2,-2.4,1.55)),(T,(-.5,-2.6,1.45))],mm=36,f=4.,T=T); return p
def e2(T):
    iz=izler([(-1.2,-3.),(.2,-8),(-.6,-14),(1.2,-20),(3.2,-27)],.66,.15,.13,.16); p,z,e=kisset(T,'kis',iz=iz,ince=(-3.6,4.6,-16,-4),n=210,bos=lambda x,y:abs(x-.5)<2.8 and y<0 or math.hypot(x,y+4)<9); kamera([(0,(.55,-5.2,.62)),(T,(.15,-7.0,.66))],[(0,(-.1,-10.5,.15)),(T,(.0,-13.5,.3))],mm=28,f=2.8,odak=[(0,2.6),(T,4.)],T=T); return p
