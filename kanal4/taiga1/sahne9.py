# sahne9.py : yalniz KISALAR icin dikey sahneler (DIK=1): korkuluk yakin, kurt izleri, gozler, televizyon
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from set_ import *; from canli import _S
_s1=open('/home/user/Filmler/kanal4/taiga1/sahne.py').read(); _a=_s1.index('def korkuluk('); _b=_s1.index('def adam_sapka('); exec(compile(_s1[_a:_b],'s1','exec'))
_s3=open('/home/user/Filmler/kanal4/taiga1/sahne3.py').read(); exec(compile(_s3[:_s3.index('# ------------------------------------------------ 1978 ici')],'s3','exec'))
_s6=open('/home/user/Filmler/kanal4/taiga1/sahne6.py').read(); exec(compile(_s6[_s6.index('def posetm('):_s6.index('def torbali(')],'s6','exec'))
def kk1(T):
    """ilk kare: kirmizi gomlekli korkuluk, arkada isikli pencere"""
    p,z,e=kisset(T,ev_=dict(isik=1.3),ince=(-4,4,-13,-5)); x,y=-.15,-8.6; h=z(x,y); korkuluk(x,y,h,T,1.5); alan((x-2.6,y-3.4,h+2.9),(x,y,h+1.3),85,1.6,(.66,.80,1.)); alan((x+2.2,y+1.6,h+1.6),(x,y,h+1.2),30,.8,(1,.62,.30)); kamera([(0,(x+.50,y-2.35,h+1.12)),(T,(x+.12,y-3.05,h+1.22))],[(0,(x+.10,y,h+1.40)),(T,(x+.05,y,h+1.24))],mm=33,f=2.4,odak=[(0,2.4),(T,3.05)],T=T); return p+.1
def pati(P,z,adim=.40):
    """pati izleri: yuzeye oturan koyu yastik + 4 parmak"""
    m=mm('patim',lambda:duz('patim',(.050,.070,.120),.9)); vs=[];fs=[]; top=0.; yon=1
    for a,b in zip(P,P[1:]):
        a,b=V((*a,0)),V((*b,0)); d=b-a; L=d.length; d.normalize(); n=V((-d.y,d.x,0)); u=top
        while u<L:
            q=a+d*u+n*.085*yon; yon=-yon
            for f_,w_,rx,ry in ((0,0,.036,.030),(.050,-.032,.015,.021),(.068,-.011,.015,.022),(.068,.013,.015,.022),(.050,.033,.015,.021)):
                c=q+d*f_*1.15+n*w_*1.15; k=len(vs); N_=14
                for j in range(N_): t=6.2832*j/N_; p=c+n*rx*1.2*math.cos(t)+d*ry*1.2*math.sin(t); vs.append((p.x,p.y,z(p.x,p.y)+.006))
                fs.append(tuple(range(k,k+N_)))
            u+=adim
        top=u-L
    mesh('pati',vs,fs,[m])
def kk2(T):
    """kurdun gozunden: kapiya giden pati izleri, yerden suzulen kamera"""
    p,z,e=kisset(T,ev_=dict(isik=1.5),ince=(-2,2.6,-17,-3)); pati([(.55,-16.5),(.15,-13),(-.35,-9),(-.95,-3.4)],z); alan((-3,-9,2.6),(0,-11,0),34,1.6,(.6,.75,1.)); kamera([(0,(.42,-15.9,z(.3,-15.6)+.62)),(T,(.05,-12.6,z(-.1,-12)+.72))],[(0,(.05,-12.6,z(0,-12.6)+.02)),(T,(-.50,-8.2,.15))],mm=26,f=3.6,odak=[(0,2.4),(T,2.8)],T=T,sars=1.6); return p+.1
def kk3(T,goz=True):
    """korkulugun arkasindan ormana: calilarin icinde gozler"""
    p,z,e=kisset(T,ev_=dict(isik=.8),n=260,ince=(-3,3,-13,-6),bos=lambda x,y:math.hypot(x*.8,y+4)<8.6); x,y=.40,-7.7; h=z(x,y); korkuluk(x,y,h,T,-.7); alan((x+1.6,y+3.0,h+2.2),(x,y,h+1.3),7,1.2,(1,.70,.42))
    R=R_(8); [dik((gx,gy,z(gx,gy)-.1),bo,i) for i,(gx,gy,bo) in enumerate([(-3.4+i*.62+R.uniform(-.2,.2),-14.6-R.random()*2.2,R.uniform(1.6,3.4)) for i in range(13)]+[(-4.5+i*.9+R.uniform(-.3,.3),-18.5-R.random()*2.,R.uniform(4.,8.)) for i in range(11)])]
    if goz:
        m=parla('goz',(1,.78,.32),16.); v,f=kure(1,16,10)
        for gx,gy,gh,s,ac in ((-.50,-12.5,.64,1.05,.16),(-1.50,-13.0,.60,1.,.34),(-.98,-13.7,.72,1.,.50)):
            zz=z(gx,gy)+gh
            for k in (-1,1): o=mesh('goz',[(a_*.019*s,b_*.012,c_*.014*s) for a_,b_,c_ in v],f,[m]); o.location=(gx+k*.050*s,gy,zz); o.rotation_euler=(0,k*.22,0); [(setattr(o,'scale',(1,1,q)),o.keyframe_insert('scale',frame=round(t*RF))) for t,q in ((0,.01),(max(.02,T*ac-.12),.01),(T*ac,1),(T*ac+.55,1),(T*ac+.65,.08),(T*ac+.8,1))]
    kamera([(0,(.02,-5.0,h+1.42)),(T,(.00,-6.3,h+1.22))],[(0,(-.10,-12.,h+.95)),(T,(-.30,-13.6,h+.66))],mm=34,f=3.2,odak=[(0,6.5),(T,7.4)],T=T); return p+.45
def kk4(T): return kk3(T,False)
def kt2(T):
    """televizyon: karanlik odada parlayan ekran, onunde ayakta Karp (arkadan)"""
    oda(T,'yeni',pen=((-2.1,-1.5,1.0,1.5),),dis=(.06,.10,.22),disg=.8,yag=10.,dolgu=7.); masa(.0,1.45,1.0,.62); tv=model('Television_01',(0,1.42,.765),1.,(0,0,0)); bpy.context.view_layer.update(); P=[o.matrix_world@V(c) for o in tv.children_recursive if o.type=='MESH' for c in o.bound_box]; lo=[min(q[i] for q in P) for i in range(3)]; hi=[max(q[i] for q in P) for i in range(3)]; print('TV',[round(a,2) for a in lo+hi],flush=True)
    m=parla('ekran',(.62,.80,1.),7.); E=bs(m).inputs['Emission Strength']; R=R_(4); [(setattr(E,'default_value',5+4.5*R.random()),E.keyframe_insert('default_value',frame=k)) for k in range(0,int(T*RF)+2,max(1,RF//4))]
    cx,cz=(lo[0]+hi[0])/2-(hi[0]-lo[0])*.10,(lo[2]+hi[2])/2; o=kutu(cx,lo[1]+.004,cz,(hi[0]-lo[0])*.58,.006,(hi[2]-lo[2])*.66,m,pah=.002); alan((cx,lo[1]-.05,cz),(0,-1.,1.1),34,.45,(.62,.80,1.)); g=adam('karp',-.20,.10,180,0); oynat(g,T,nefes(1)+[('head','X',lambda t:5*ease(t,.3,1.2)),('head','Z',lambda t:4*_S(1.4*t))])
    kamera([(0,(.62,-1.75,1.50)),(T,(.42,-1.45,1.46))],[(0,(.0,1.3,1.08)),(T,(.0,1.3,1.10))],mm=30,f=2.8,odak=[(0,3.1),(T,2.8)],T=T); return .6
def kt1(T):
    """ilk kare: bilinmeyen saydam seyin ICINDEN, one egilen adam (kapali naylon dip onda)"""
    from sahne6 import koyugiysi
    basla('forest_slope',.55,200,arka=1.); o=poset(T,.40,1.75,t0=.0); o.rotation_euler=(math.radians(-90),0,0); o.scale=(.95,2.1,1.); o.location=(.02,-.30,-.09); gunes(2.2,(.45,.75,-.6),(1,.86,.66),3.); alan((-.5,-.05,.5),(.05,-.7,.1),5.,.5,(1,.90,.78)); g=adam('karp',.02,-.86,176,-1.42); koyugiysi(g); oynat(g,T,nefes(1)+[('spine03','X',lambda t:10*ease(t,.0,T)),('head','X',lambda t:6),('head','Z',lambda t:10*_S(1.7*t))]); agaclar(0); [dik((x,y,-1.5),h,i+3) for i,(x,y,h) in enumerate(((-2.0,-4,8),(1.3,-5,10),(3.0,-4.4,9),(-3.6,-6,12),(.4,-7.5,12)))]
    kamera([(0,(.02,.17,-.02)),(T,(.0,.09,-.02))],[(0,(.0,-1,.0)),(T,(.02,-1,.03))],mm=24,f=9.,odak=[(0,.62)],T=T,sars=1.4); return .75
def kt3(T):
    """televizyon isiginda YANDAN yuz ve sakal (kenar isigi, gozler golgede): basini iki yana sallar (hosuna gitti ama bu degil)"""
    oda(T,'yeni',pen=((.9,1.5,1.0,1.5),),dis=(.06,.10,.22),disg=.8,yag=10.,dolgu=4.); g=adam('karp',.10,.35,-82,0); oynat(g,T,nefes(1)+[('head','Y',lambda t:-3*ease(t,.2,.8)),('head','Z',lambda t:17*_S(2.6*max(0,t-.35))*ease(t,.35,.7)),('head','X',lambda t:6*ease(t,.2,.9))])
    alan((-1.35,.62,1.32),(.05,.35,1.50),46,.42,(.60,.79,1.)); L=bpy.context.scene.collection.objects[-1]; q=L.data; R=R_(6); e0=q.energy; [(setattr(q,'energy',e0*(.6+.8*R.random())),q.keyframe_insert('energy',frame=k)) for k in range(0,int(T*RF)+2,max(1,RF//4))]
    alan((1.5,1.0,2.0),(.10,.35,1.5),9,.4,(1,.62,.32)); kamera([(0,(-.16,-1.40,1.46)),(T,(-.10,-1.12,1.49))],[(0,(-.04,.35,1.47)),(T,(-.03,.35,1.50))],mm=44,f=2.2,odak=[(0,1.75),(T,1.47)],T=T); return .5
def kt4(T):
    """cok yakin: burusan naylon yuzeyi, ne oldugu belli degil"""
    basla(None,1.,zemin=(.020,.024,.034)); o=poset(T,1.,1.,t0=.0); o.rotation_euler=(.25,.3,.2); alan((.30,-.10,.42),(0,0,.15),5.,.10,(1,.80,.50)); alan((-.32,-.16,.30),(0,0,.15),5.,.10,(.45,.68,1.)); alan((.0,.42,.34),(0,0,.15),8.,.22,(1,.95,.88))
    kamera([(0,(-.045,-.235,.20)),(T,(.055,-.205,.125))],[(0,(-.015,0,.175)),(T,(.020,0,.120))],mm=62,f=5.6,odak=[(0,.165),(T,.135)],T=T,sars=.6); return .5
