# set_.py : taiga1 ortak setler (kis meydani, yaz ormani, kulube disi/ici, bahce)
from esya import *; from canli import _S
KOR=(-46,46,-40,72)
def yer(zf,mat,ince=None,adim=.7,kutu=KOR,ia=.07,imat=None):
    if ince:
        a,b,c,d=ince; arazi(lambda x,y:zf(x,y)-(.3 if a+.7<x<b-.7 and c+.7<y<d-.7 else 0),kutu,adim,mat); arazi(zf,ince,ia,imat or mat,'ince')
    else: arazi(zf,kutu,adim,mat)
def grup(f,yer_=(0,0,0),rot=0.,olcek=1.):
    a=set(bpy.data.objects); r=f(); e=bpy.data.objects.new('grup',None); bpy.context.scene.collection.objects.link(e)
    for o in set(bpy.data.objects)-a-{e}:
        if o.parent is None: o.parent=e
    e.location=yer_; e.rotation_euler=(0,0,math.radians(rot)); e.scale=(olcek,)*3; return r,e
def izler(P,adim=.62,ara=.13,derin=.10,R=.13):
    """ayak izi cukurlari: P yol noktalari -> f(x,y) derinlik"""
    P=[V((a,b,0)) for a,b in P]; K=[]; s=0; yon=1; top=0
    for a,b in zip(P,P[1:]):
        d=(b-a); L=d.length; d.normalize(); n=V((-d.y,d.x,0)); u=(adim-top)%adim if top else 0
        while u<L: q=a+d*u+n*ara*yon; K.append((q.x,q.y,d.x,d.y)); yon=-yon; u+=adim
        top=(L-(u-adim))
    def f(x,y):
        z=0
        for a,b,dx,dy in K:
            X,Y=x-a,y-b
            if abs(X)>.4 or abs(Y)>.4: continue
            l,w=X*dx+Y*dy,-X*dy+Y*dx; q=(l/(R*1.25))**2+(w/(R*.62))**2
            if q<4: z-=derin*max(0,1-q) if q<1 else -.018*math.exp(-(q-1)*2.2)
        return z
    return f
def zkis(x,y): r=math.hypot(x,y); return .35*nz(x,y,.09)+.10*nz(x,y,.45,3)+max(0,y-16)**1.35*.16+max(0,abs(x)-24)**1.3*.10
def isikk(tur):
    if tur=='gece': s=basla(None,1.,zemin=(.020,.031,.062)); gunes(.42,(.55,.45,-.62),(.45,.62,1.),1.5); return .9
    if tur=='alaca': s=basla('qwantani_moonrise_puresky',.30,40,arka=.7); gunes(.22,(.55,.45,-.62),(.5,.65,1.),3.); return .7
    if tur=='kis': s=basla(None,1.,zemin=(.30,.37,.48)); gunes(2.6,(-.72,.45,-.40),(1.,.84,.66),1.5); return .1
    if tur=='yaz': s=basla('forest_slope',.75,0,arka=1.); gunes(5.5,(.62,.42,-.62),(1.,.84,.62),1.2); return 1.15
    if tur=='kapali': s=basla('forest_slope',.62,120,arka=1.,doy=.55); gunes(1.2,(.4,.5,-.7),(.86,.92,1.),25.); return 1.35
def ev(W=5.2,D=4.2,S=11,r=.13,ton=(.62,.50,.40),uct=(1.0,.8,.6),pen=((.3,1.25,.95,1.75),),kapi=(-1.75,-.85,.1,1.95),yuk=1.35,kar=.28,isik=1.,z=0.,ac=0.,ic=False,lamba=70.,sacak=.55,ek=.3,boru_=True,cattex='weathered_brown_planks',catton=(.45,.40,.36),karust=True,T=6,arka_pen=(),pencam=True,yatak=0.):
    """tomruk kulube; on yuz -Y. pen: [(x0,x1,z0,z1)]. ic=True: icerisi bos ve aydinlik (gercek pencere)"""
    wd=odun_mal('tomruk',ton); uc=odun_mal('uc',uct); t=odun_mal('tahta_',catton,cattex,.6); B=[p for p in pen]+([kapi] if kapi else [])
    duvar('x',-D/2,-W/2-ek,W/2+ek,r,S,wd,uc,B,z,1); duvar('x',D/2,-W/2-ek,W/2+ek,r,S,wd,uc,arka_pen,z,2); duvar('y',-W/2,-D/2-ek,D/2+ek,r,S,wd,uc,(),z,3,.5); duvar('y',W/2,-D/2-ek,D/2+ek,r,S,wd,uc,(),z,4,.5); h=z+S*2*r*.93
    cati(W,D,h-.02,yuk,sacak,t,kar,ust=None if karust else mm('yosun',lambda:pbr('yosun','forest_ground_04',.5,(.55,.6,.42),uv='obj')))
    for s in (-1,1):
        for k in range(int(yuk/(r*1.15))): zz=h+r+k*.93*2*r*.62; y=max(.05,(1-(zz-h)/yuk)*D/2); kutuk((s*W/2,-y,zz),(s*W/2,y,zz),r*.9,wd,uc,90+k)
    fr=odun_mal('cerceve',(.75,.6,.45),'weathered_brown_planks',1.); K=None
    if kapi:
        a,b,c,d=kapi; K=bpy.data.objects.new('mentese',None); bpy.context.scene.collection.objects.link(K); K.location=(a,-D/2-.02,z); w=b-a; n=max(3,int(w/.2))
        for i in range(n): q=kutu(w*(i+.5)/n,0,(c+d)/2,w/n*.97,.045,d-c-.03,fr if ic==2 else t,'kp',pah=.006); q.parent=K
        for zz in (.25,.75): q=kutu(w/2,-.035,c+(d-c)*zz,w*.94,.03,.10,t,'kb',pah=.006); q.parent=K
        P,F=boru([(w*.88,-.05,c+(d-c)*.52),(w*.88,-.11,c+(d-c)*.50),(w*.88,-.05,c+(d-c)*.44)],.012,8); q=mesh('kulp',P,F,[mm('demir',lambda:duz('demir',(.04,.04,.045),.5,Metallic=.8))]); q.parent=K; K.rotation_euler=(0,0,-math.radians(ac))
        for x in (a-.05,b+.05): kutu(x,-D/2-.10,z+(c+d)/2,.08,.16,d-c+.1,fr)
        kutu((a+b)/2,-D/2-.10,z+d+.03,w+.2,.172,.08,fr)
    for i,(a,b,c,d) in enumerate(pen):
        cw=b-a; kal=min(.08,cw*.2)
        for zz in (c-.02,d+.02): kutu((a+b)/2,-D/2-.12,z+zz,cw+.12,.10,kal,fr)
        for x in (a-.02,b+.02): kutu(x,-D/2-.12,z+(c+d)/2,kal*.8,.09,d-c+.1,fr)
        if cw>.5: kutu((a+b)/2,-D/2-.12,z+(c+d)/2,.032,.06,d-c,fr); kutu((a+b)/2,-D/2-.12,z+c+(d-c)*.62,cw,.068,.028,fr)
        if not ic and isik: cm=duz('cam',(1,.6,.25),.3,Emission_Strength=5.5*isik); bs(cm).inputs['Emission Color'].default_value=(1,.47,.15,1); kutu((a+b)/2,-D/2+.05,z+(c+d)/2,cw,.02,d-c,cm,'cam'); nokta2((a+b)/2,-D/2-.7,z+(c+d)/2-.1,48*isik*cw,(1,.50,.18),.3)
        if ic and pencam: cm=mm('camm',camm); kutu((a+b)/2,-D/2-.05,z+(c+d)/2,cw,.004,d-c,cm,'cam')
    for a,b,c,d in B:                                            # kapi/pencere ustu-alti: kesilen tomruktan kalan bosluga tahta (kara delik gorunmesin)
        K_=[q for q in (z+r+i*2*r*.93 for i in range(S)) if c<q<d]
        if not K_: continue
        for u0,u1 in ((z+d+.05,max(K_)+r*.98),(min(K_)-r*.98,z+c-.05)):
            if u1-u0>.02: kutuk((a-.03,-D/2-.045,(u0+u1)/2),(b+.03,-D/2-.045,(u0+u1)/2),(u1-u0)/2+.018,wd,uc,77)   # lnt
    if ic:
        kutu(0,0,z+.05,W-.1,D-.1,.06,t); kutu(0,0,h+.02,W+.1,D+.1,.05,t)
    if boru_: kutuk((W*.3,D*.14,h+.4),(W*.3,D*.14,h+yuk+.75),.09,mm('sboru',lambda:duz('sboru',(.05,.05,.055),.5,Metallic=.7)),None,5); kutuk((W*.3,D*.14,h+yuk+.75),(W*.3,D*.14,h+yuk+.80),.13,mm('sboru',None),None,5)
    return dict(h=h,kapi=K)
def camm():
    m=duz('camm',(.8,.85,.9),.08); b=bs(m); b.inputs['Alpha'].default_value=.10; b.inputs['Specular IOR Level'].default_value=.6; return m
def tufek(ad='bolt_action_rifle_7_62',at=('bullet','scope','wrap')):
    """tufek: namlu +X, dipcik -X, agirlik merkezi ~0 ; tek bos nesneye bagli"""
    on=set(bpy.data.objects); e=model(ad); bpy.context.view_layer.update(); L=[o for o in bpy.data.objects if o.type=='MESH' and o not in on]; k=[]
    for o in L:
        if any(q in o.name for q in at): o.hide_render=True
        else: k+=[o.matrix_world@V(c) for c in o.bound_box]
    x0,x1=min(p.x for p in k),max(p.x for p in k); u=bpy.data.objects.new('tufek',None); bpy.context.scene.collection.objects.link(u); e.parent=u; e.location=(-(x0+x1)/2,0,-sum(p.z for p in k)/len(k)); u['L']=x1-x0; return u
def odunyigini(x,y,z,n=8,sira=5,L=.42,rot=0.,kar=False,tohum=0):
    R=R_(tohum); a=odun_mal('odk',(.55,.42,.32),'pine_bark',1.4); b=odun_mal('oduc',(1.1,.86,.6)); 
    if kar: kar_ort(a,.55,.8,5.)
    def f():
        for j in range(sira):
            for i in range(n-(j%2)):
                r=R.uniform(.045,.07); X=(i+.5*(j%2))*.135-n*.0675; kutuk((X,-L/2+R.uniform(-.03,.03),.07+j*.115),(X+R.uniform(-.01,.01),L/2+R.uniform(-.03,.03),.07+j*.115),r,a,b,i+j*20+tohum*99,10)
    return grup(f,(x,y,z),rot)
def kisset(T,tur='gece',ince=None,iz=None,n=165,bos=None,agac=True,kar=.55,zf=None,ev_=None,tohum=1,**k):
    poz=isikk(tur); zf0=zf or zkis; z=(lambda x,y:zf0(x,y)+iz(x,y)) if iz else zf0; yer(z,kar_mal(),ince); agaclar(kar)
    if agac: orman(zf0,(-43,43,-37,66),n,bos or (lambda x,y:math.hypot(x*.8,y+4)<12.5 or (abs(x)<5.5 and -26<y<0)),boy=(9,20),tohum=tohum)
    e=ev(z=zf0(0,0)-.1,T=T,**(ev_ or {})) if ev_ is not None else None; return poz,z,e
ESKI=dict(W=4.6,D=3.8,S=12,r=.14,ton=(.20,.165,.14),uct=(.42,.34,.27),pen=((.75,.97,1.0,1.22),),kapi=(-1.25,-.45,.12,1.62),yuk=1.05,sacak=.5,boru_=False,catton=(.26,.23,.20),karust=True)

def tufekle(g,tur='sirt'):
    """askeri tufek: 'sirt' omuzda asili (namlu yukari) | 'el' iki elde, govde onunde capraz"""
    t=tufek(); r=g.rotation_euler.z; em=eval(g['em'])
    if tur=='sirt': t.location=yerel(g,(-.10,.17,1.16)); t.rotation_euler=(0,math.radians(-68),r+math.radians(8))
    else: a,b=V(em['wrist.R']),V(em['wrist.L']); c=(a+b)/2; t.location=yerel(g,(c.x-.02,c.y-.05,c.z+.02)); t.rotation_euler=(0,math.radians(-28),r)
    P,F=boru(egri([(-.42,0,-.03),(-.25,.05,-.16),(.10,.05,-.17),(.36,0,-.02)],8),.011,8); k=mesh('kayis',P,F,[mm('deri',lambda:pbr('deri','brown_leather',3.,(.5,.4,.32),uv='obj'))]); k.parent=t; return bagla(t,g)
def yukle(g,r=.23,h=.50,y=.26,z=.92,mat=None):
    """sirtta cuval + ip kayis"""
    q=cuval_(0,0,0,r,h); q.location=yerel(g,(0,y,z)); q.rotation_euler=(math.radians(9),0,g.rotation_euler.z)
    if mat: q.data.materials[0]=mat
    return bagla(q,g)
def cuval_(x,y,z,r=.22,h=.42,ad='tuz',yaz=None):
    vs=[];fs=[];n=44;m=26
    for j in range(m+1):
        v=j/m; q=r*(.55+.45*min(1,v/.10)**.5) if v<.1 else r*(1+.06*math.sin(v*5)) if v<.78 else r*(1-(v-.78)/.16*.72) if v<.94 else r*(.28+(v-.94)*4.)
        for i in range(n): a=6.2832*i/n; w=1+.05*NZ.noise(V((math.cos(a)*2,math.sin(a)*2,v*4+x)))+(.10*math.sin(a*9+v*3)*max(0,(v-.66)/.34)); vs.append((q*w*math.cos(a)*1.08,q*w*math.sin(a)*.86,h*v))
    fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m) for i in range(n)]+[tuple(range(m*n,m*n+n))]; o=mesh('cuval',vs,fs,[BEZ()]); o.location=(x,y,z); P,F=boru([(x+r*.33*math.cos(a)*1.1,y+r*.33*math.sin(a)*.9,z+h*.925) for a in np.linspace(0,6.5,24)],.008,8); mesh('ipc',P,F,[IP()]); return o
def topm(): return pbr('toprak','farm_soil',.55,(.40,.42,.42),uv='obj',nor=1.6)
