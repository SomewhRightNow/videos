# 1.000 gol sahneleri: blender -b --python cek.py -- <p1..p18> <sure|deneme> [sure]   (kit = kanal4/ball1). Olcek: adam 5.9 birim, kale 24.4x8.1, top r=.37 (1 birim ~ .3 m)
exec(open('/home/user/Filmler/kanal4/ball1/sahne.py').read()); DG='/dev/shm/g1000/dk'
LIB='/dev/shm/g1000/insan.blend'
def getir(on):
    with bpy.data.libraries.load(LIB) as (q,h): h.objects=[o for o in q.objects if o==on or o.startswith(on+'_')]
    return h.objects
def canlan(o,hz=1.6,fz=0.,lo=0.,hi=1.):                         # iki poz arasi salinim
    k=o.data.shape_keys.key_blocks['a']; n=int(T*6)+1
    for q in range(n+1): t=q/6; k.value=lo+(hi-lo)*(.5+.5*math.sin(t*hz+fz)); k.keyframe_insert('value',frame=t*RF)
def adam(yer=(0,0,0),don=0.,ad='oyuncu',hz=1.7,cag=1):
    """arkadan/uzaktan futbolcu (futbolcu.py kutuphanesi). yer2/basla'dan SONRA cagir."""
    e=bos('adam',yer); e.rotation_euler=rad(0,0,don)
    for o in getir(ad): bpy.context.scene.collection.objects.link(o); o.parent=e; canlan(o,hz)
    if cag: kf(e,'rotation_euler',[(q/4,(0,math.radians(.9*math.sin(q/4*1.3)),math.radians(don+2.2*math.sin(q/4*.9)))) for q in range(int(T*4)+2)])
    return e
def tribun(y=-46.,x=60.,sira=16,sut=0,z=1.2,adim=(2.1,1.35),renk=None,yon=1,tohum=3,zip_=.5,sik=1.75):
    """kalabalik: MPFB seyirci kopyalari (ornekleme), 12 fazda ziplar. yon=1: -y'ye dogru yukselir ve +y'ye bakar"""
    R=random.Random(tohum); KL=[]; D=[]
    for k in range(10):
        for o in getir(f'sey{k}'): c=bpy.data.collections.new(f'kl{k}'); c.objects.link(o); KL.append(c); D.append(o.data)
    [(lambda kb,n,h,f:[(setattr(kb,'value',.5+.5*math.sin(q/6*h+f)),kb.keyframe_insert('value',frame=q/6*RF)) for q in range(n+1)])(d.shape_keys.key_blocks['a'],int(T*6)+1,R.uniform(4.,7.5),R.uniform(0,6.3)) for d in D]
    K=[bos('trb',(0,0,0)) for _ in range(12)]; n=int(T*8)+1; C=bpy.context.scene.collection.objects; sut=int(2*x/sik)
    for e in K: fz=R.uniform(0,6.3); hz=R.uniform(2.4,3.8); zip_ and kf(e,'location',[(q/8,(.12*math.sin(q/8*hz*2+fz),0,zip_*max(0,math.sin(q/8*hz*2+fz)))) for q in range(n+1)])
    for r in range(sira):
        for c in range(sut):
            if R.random()<.07: continue
            o=bpy.data.objects.new('s',None); o.instance_type='COLLECTION'; o.instance_collection=R.choice(KL); o.parent=R.choice(K); o.location=(-x+2*x*(c+.5+(r%2)*.5)/sut+R.uniform(-.3,.3),y-yon*r*adim[0]+R.uniform(-.25,.25),z+r*adim[1]); q=R.uniform(.92,1.05); o.scale=(q,q,q); o.rotation_euler=(0,0,(math.pi if yon>0 else 0)+R.uniform(-.35,.35)); C.link(o)
    bt=duz('bt',(.10,.095,.09),.9)
    for r in range(sira): q=sorted((y-yon*(r*adim[0]+1.1),y-yon*(r*adim[0]-1.0))); kutu('bas',(-x-2,q[0],z-3+r*adim[1]),(x+2,q[1],z+r*adim[1]),bt,pah=0)
def kale2(R=None,sis=None,y0=0.,d=6.4,zn=0.,ince=.02,renk=(.80,.78,.72)):
    """beyaz ahsap kale 24.4x8.1, cizgi y=y0, file +y yonunde. sis(P)->P ile sekil degisir (top carpmasi: anahtar)"""
    W,H=24.4,8.1; m=pbr('drk','painted_plaster_wall',.4,(1.7,1.66,1.55),uv='obj'); [mesh('d',*boru(p,.20,18),[m]) for p in ([(-W/2,y0,zn),(-W/2,y0,zn+H)],[(W/2,y0,zn),(W/2,y0,zn+H)],[(-W/2-.2,y0,zn+H),(W/2+.2,y0,zn+H)])]
    nx,nz=62,26
    def A(i,j):
        u=j/nz; x=-W/2+W*i/nx
        if u<.24: q=u/.24; return V((x,y0+d*.36*q,zn+H-.05*math.sin(q*3.1)))   # ust
        q=(u-.24)/.76; return V((x,y0+d*.36+d*.64*q**.8+.12*math.sin(i*.7+j*.6),zn+H*(1-q)+.0))
    def geo(f=lambda p:p): L=[boru([f(A(i,j)) for j in range(nz+1)],ince,4,False) for i in range(nx+1)]+[boru([f(A(i,j)) for i in range(nx+1)],ince,4,False) for j in range(nz+1)]; return L
    m2=duz('ag',renk,.7); o=topla('ag',geo(),m2)
    for s in (-1,1): topla('yan',[boru([(s*W/2,y0+d*.36*a+ (d*.64*a)*(1-z/H)**.8,zn+z) for a in [q/8 for q in range(9)]],ince,4,False) for z in [H*k/12 for k in range(13)]],m2)
    return o,geo
def cizgi(y=0.,x0=-40,x1=40,g=.20,z=.012): return mesh('cz',[(x0,y-g,z),(x1,y-g,z),(x1,y+g,z),(x0,y+g,z)],[(0,1,2,3)],[duz('kirec',(.80,.80,.76),.95)])
def yer2(hdri='suburban_football_field',rot=0,guc=.5,arka=.8,doy=.35,ot=(.10,.17,.035),n=60000,x=(-16,16),y=(-22,14),boy=.34,yama=None,zt=(.30,.36,.20)): basla(hdri,guc,rot,arka=arka,doy=doy); zemin(z=0,ton=zt,boy=160,olcek=.08); cim(n=n,x=x,y=y,z=0.,boy=boy,renk=ot,bosluk=yama)
def top(yer,r=.37,eski=True,donus=None):
    R=bos(yer=yer); R.scale=(r,)*3
    if eski: k,i,l=kahve(); serit_top(R,pbr('kv','leather_white',1.6,(.95,.62,.34),gri=True,nor=1.4,kir=.4),i,bagcik=False)
    else: siyahbeyaz(R)
    return R
def p1():                                                       # filenin arkasindan: kaledeki 10 numara
    yer2(guc=.40,arka=.7,rot=200); a=adam((.3,-.5,0),don=0); kale2(); cizgi(); tribun(y=-52,x=66,sira=17,sut=130,z=1.); spot((-16,-26,20),(0,0,3),42000,40,(1,.80,.55),1.); spot((14,-22,16),(0,0,3),20000,44,(.80,.88,1),1.); alan((0,9,7),(0,0,3),240,5,(.55,.68,1)); kamera([(0,(-2.4,12.6,2.2)),(T,(.6,9.2,3.1))],[(0,(.2,0,3.6)),(T,(.3,0,3.7))],40,1.6,T=T)
def saha_cizgi(): [mesh('cz%d'%k,[(a,b,.012),(c,b,.012),(c,d,.012),(a,d,.012)],[(0,1,2,3)],[duz('kir%d'%k,(.80,.80,.76),.95)]) for k,(a,b,c,d) in enumerate(((-30.6,-18.5,30.6,-18.15),(-30.6,-18.3,-30.25,0),(30.25,-18.3,30.6,0),(-67,-55,67,-54.65),(-67,-55,-66.65,0),(66.65,-55,67,0)))]
def p2():                                                       # kalenin ustunden yukselen vinc: dev kale, kucuk adam
    yer2(guc=.50,arka=.8,rot=200,x=(-17,17),y=(-34,7),n=115000,boy=.30,zt=(.17,.30,.09)); cim(n=100000,x=(-32,32),y=(-76,-33),z=0.,boy=.42,renk=(.10,.17,.035),tohum=7); adam((0,-.7,0)); kale2(ince=.03); cizgi(); saha_cizgi(); top((0,-36.6,.37)); tribun(y=-82,x=80,sira=17,z=2.); spot((-22,-14,20),(0,-3,1),52000,44,(1,.80,.56),.6); alan((10,8,16),(0,-3,0),1200,8,(.6,.72,1)); kamera([(0,(-.5,5.6,8.6)),(T,(1.0,15.0,19.5))],[(0,(0,-1.2,1.6)),(T,(0,-9,0))],34,2.8,T=T)
def p3():                                                       # tunel: cikista sirti donuk 10 numara
    basla('stadium_01',.9,200,arka=1.2,doy=.30); a=adam((0,0,-.088),don=0); zemin(z=0,ton=(.34,.44,.22),boy=160,olcek=.08); du=pbr('tnl','painted_plaster_wall',.35,(.34,.33,.31),uv='obj'); [kutu('t',p,q,du,pah=0) for p,q in (((-4.6,-2.5,0),(-3.6,40,8.6)),((3.6,-2.5,0),(4.6,40,8.6)),((-4.6,-2.5,7.6),(4.6,40,8.6)),((-4.6,-2.0,-.4),(4.6,40,.02)))]; tribun(y=-70,x=80,sira=16,sut=140,z=2.,zip_=.3); spot((5,-22,17),(0,2,3),30000,40,(1,.86,.66),1.); alan((0,18,7.2),(0,8,0),26,2,(1,.62,.32)); kamera([(0,(-1.1,24.5,2.2)),(T,(.7,13.0,2.9))],[(0,(0,0,3.5)),(T,(0,0,3.7))],44,2.,T=T)
def harita_(): J=json.load(open(DG+'/harita.json')); W=9.; H=W/J['oran']; return J,W,H
import json
def hrt(ip,yol):
    J,W,H=harita_(); basla('old_room',.55,200,arka=.5); m=resim('kagit',DG+'/harita.png',.85); N=60; z=lambda x,y:.05*math.sin(x*1.3+.4)*math.sin(y*1.1)+.06*max(0,abs(x)-3.6)**2+.018*math.sin(x*4+y*3); vs=[(x,y,z(x,y)) for a in range(N+1) for b in range(N+1) for x,y in ((-W/2+W*a/N,-H/2+H*b/N),)]; mesh('harita',vs,[(a*(N+1)+b,(a+1)*(N+1)+b,(a+1)*(N+1)+b+1,a*(N+1)+b+1) for a in range(N) for b in range(N)],[m],[(a/N,b/N) for a in range(N+1) for b in range(N+1)]); masa('wood_table',z=-.12,ton=(.7,.6,.5)); Q=lambda c:V((-W/2+W*c[0],-H/2+H*c[1],0)); A,B=Q(J['João Pessoa']),Q(J['Rio de Janeiro']); ky=duz('kirmizi',(.62,.03,.02),.28,Coat_Weight=.5); cl=duz('ig',(.8,.8,.82),.2,Metallic=1.)
    def igne(p,t0,yk=11. if ip else 4.): 
        e=bos('ig',p); mesh('g',*boru([(0,0,-.1),(.05,0,.62)],.013,8),[cl],par=e); g=mesh('b',*kure(.105,24,16),[ky],par=e); g.location=(.055,0,.68)
        if t0>0: kf(e,'location',[(0,p+V((0,0,yk))),(max(.01,t0-.35),p+V((0,0,yk))),(t0,p)],'LINEAR')
    igne(A,yol[0]); ip and igne(B,yol[1])
    if ip:
        Y=egri([A+V((.03,0,.30)),A.lerp(B,.33)+V((.25,-.12,.20)),A.lerp(B,.68)+V((.12,-.05,.16)),B+V((.03,0,.30))],20); m_=len(Y); L=[0]; [L.append(L[-1]+(b-a).length) for a,b in zip(Y,Y[1:])]
        def at(s):
            s*=L[-1]
            for k in range(m_-1):
                if L[k+1]>=s: return Y[k].lerp(Y[k+1],(s-L[k])/max(1e-9,L[k+1]-L[k]))
            return Y[-1]
        Fz=lambda u:boru([at(max(.002,u)*k/59) for k in range(60)],.028,8)[0]; o=mesh('ipk',Fz(0),boru([(0,0,k) for k in range(60)],.02,8)[1],[ky]); anahtar(o,Fz,24,yol[1]-yol[2]-.05,yol[2])
    spot((-4,3.5,5),(0,0,0),1300,60,(1,.80,.56),.3); alan((4,-3,4),(0,0,0),160,2,(.55,.7,1)); return A,B
def p4(): A,B=hrt(0,(T*.44,)); kamera([(0,(A.x-2.2,A.y-6.2,5.2)),(T,(A.x-1.2,A.y-4.7,3.6))],[(0,(A.x-1.0,A.y-.1,0)),(T,(A.x-.95,A.y+.0,.1))],40,3.2,T=T)
def p10(): A,B=hrt(1,(0,4.1,.6)); m_=A.lerp(B,.52); kamera([(0,(m_.x-1.9,m_.y-6.2,10.6)),(T,(m_.x-.9,m_.y-3.8,10.2))],[(0,(m_.x-.95,m_.y+.1,0)),(T,(m_.x-.95,m_.y-.05,0))],40,3.6,T=T)
def p5():                                                       # top fileyi sisirir (kamera filenin arkasinda)
    yer2(guc=.45,arka=.75,rot=200,x=(-9,9),y=(-20,9),n=50000); o,geo=kale2(ince=.022); cizgi(); tribun(y=-52,x=60,sira=15,sut=110,z=1.); tc=.62; hd=V((1.6,3.9,4.1)); bs0=V((-1.5,-33,.5)); R=top(bs0)
    def yer_(t):
        if t<tc: u=t/tc; p=bs0.lerp(hd,u); p.z+=1.5*math.sin(math.pi*u)*(1-u*.4); return p
        s=t-tc; q=1.9*(1-math.exp(-s*9)); dn=max(0,s-.35); return hd+V((.10*q,q-1.2*(1-math.exp(-dn*2.2)),-min(hd.z-.37,.5*9.*dn*dn*3)))
    n=int(T*24); kf(R,'location',[(k/24,yer_(k/24)) for k in range(n+1)],'LINEAR'); kf(R,'rotation_euler',[(k/24,(-(k/24)*(14 if k/24<tc else 4)-(0 if k/24<tc else tc*10),.3,.2)) for k in range(n+1)],'LINEAR')
    def sis(t):
        s=max(0,t-tc); g=1.9*(1-math.exp(-s*9))*(1-.72*(1-math.exp(-max(0,s-.35)*2.4)))+.16*math.sin(s*17)*math.exp(-s*2.4)*(s>0); c=hd
        def f(p): d2=(p.x-c.x)**2+(p.z-c.z)**2; return p+V((0,g*math.exp(-d2/5.2)+(.10*math.sin(s*15-d2*.18)*math.exp(-s*2.)*math.exp(-d2/60) if s>0 else 0),0))
        return f
    nn=int(T*12); anahtar(o,lambda u:np.asarray([tuple(v) for L in geo(sis(u*T)) for v in L[0]]),nn,T)
    spot((-14,-24,18),(0,0,3),42000,42,(1,.80,.55),1.); alan((2,10,7),(1,2,3),300,5,(.6,.72,1)); kamera([(0,(3.0,11.6,2.9)),(T,(2.1,10.6,2.7))],[(0,(.2,0,3.4)),(tc,(.9,2,3.6)),(T,(1.4,3,2.9))],30,2.,T=T,sars=1.2)
def p6():                                                       # cimde yatan kaleci
    yer2(guc=.42,arka=.7,rot=200,x=(-10,10),y=(-9,14),n=90000,boy=.42); a=adam((2.2,.6,.58),ad='yatan',hz=2.6,cag=0); n=int(T*4); kf(a,'rotation_euler',[(k/4,(math.radians(-90),math.radians(112+6*math.sin(k/4*2.6)),math.radians(62+2.5*math.sin(k/4*2.1+1)))) for k in range(n+1)]); kale2(y0=10.); cizgi(y=10.); tribun(y=30,x=44,sira=14,z=2.,yon=-1,zip_=.1); spot((-12,-12,14),(0,2,0),30000,40,(1,.80,.56),.8); spot((9,14,9),(0,2,1),16000,44,(.72,.84,1),.8); kamera([(0,(-3.4,-9.6,1.7)),(T,(.4,-7.4,2.5))],[(0,(-.85,.8,1.35)),(T,(-.75,.8,1.15))],36,1.8,T=T,sars=1.)
def p7():                                                       # bos yedek kulubesi: uzun tahta bank, tek havlu
    yer2(guc=.42,arka=.6,rot=120,x=(-12,12),y=(-9,9),n=90000,boy=.36); pl=pbr('ot','old_planks_02',.5,(.74,.60,.44),uv='obj'); dv=pbr('dvr','painted_plaster_wall',.3,(.70,.66,.58),uv='obj',kir=.4); hv=duz('hv',(.80,.77,.70),.95)
    [kutu('ot',(-7,y,1.34),(7,y+.5,1.48),pl,pah=.02) for y in (1.62,2.16)]; [kutu('sr',(-7,2.92,z),(7,3.04,z+.44),pl,pah=.02) for z in (2.25,2.85)]
    for x in (-6.2,-2.1,2.1,6.2): kutu('ay',(x-.11,1.72,0),(x+.11,1.92,1.34),pl); kutu('ay',(x-.11,2.70,0),(x+.11,2.92,3.35),pl)
    kutu('dv',(-12,4.6,0),(12,5.0,7.4),dv); kutu('ct',(-12,1.0,7.0),(12,5.0,7.25),pl); [kutu('dr',(x-.13,1.2,0),(x+.13,1.46,7.0),pl) for x in (-9.2,9.2)]; vs=[]; N=28
    for a in range(N+1):
        for c in range(N+1): u=a/N; q=2.3*c/N; k=.03*math.sin(a*.8+c*.25)+.025*math.sin(c*.9); vs.append((-1.6+1.15*u+.05*math.sin(c*.4),(2.62-q if q<1.02 else 1.585-.04-.05*abs(math.sin(a*.55))),(1.50+abs(k)*.7 if q<1.02 else 1.50-(q-1.02)+.04*math.sin(a*.5))))
    mesh('havlu',vs,[(a*(N+1)+c,(a+1)*(N+1)+c,(a+1)*(N+1)+c+1,a*(N+1)+c+1) for a in range(N) for c in range(N)],[hv])
    spot((-10,-9,9),(-1,2.2,1.2),21000,40,(1,.80,.55),.7); alan((5,-7,5),(0,2.4,1.5),700,5,(.62,.75,1)); kamera([(0,(-8.6,-3.4,3.7)),(T,(-6.3,-3.3,3.2))],[(0,(-1.9,2.3,1.75)),(T,(-.6,2.3,1.6))],34,2.4,T=T,odak=[(0,8.2),(T,7.2)],sars=1.)
def p8():                                                       # kramponlarin arkasindan yuhalayan tribun
    yer2(guc=.38,arka=.6,rot=200,x=(-7,7),y=(-16,3),n=90000,boy=.36); a=adam((0,0,0),don=0); cizgi(y=-.35,g=.24); tribun(y=-34,x=52,sira=20,sut=96,z=.6,zip_=.75,tohum=9); spot((-13,-20,15),(0,0,2),30000,42,(1,.76,.48),.8); spot((12,-18,12),(0,0,2),15000,44,(.75,.86,1),.8); alan((0,7,3),(0,0,1.5),90,3,(.6,.72,1)); kamera([(0,(1.7,7.4,5.5)),(T,(-1.0,5.9,5.9))],[(0,(.25,-3,6.0)),(T,(-.1,-3,6.0))],42,1.4,T=T,odak=[(0,7.4),(T*.45,6.6),(T*.75,40),(T,40)],sars=1.1)
def p9():                                                       # itiraf: bos sandalye, eski kamera, tek isik
    basla('old_room',.05,200,arka=.02); masa('dark_wooden_planks',z=0,ton=(.55,.45,.38),boy=16,olcek=.06); duvar('painted_plaster_wall',9,z=0,ton=(.20,.20,.21),yuk=16)
    def koy_(ad,yer,boy,rot,ek='z'):
        e=model(ad,(0,0,0),1.,(0,0,0)); bpy.context.view_layer.update(); O_=[o for o in e.children_recursive if o.type=='MESH']; P=[o.matrix_world@V(c) for o in O_ for c in o.bound_box]; u=max(getattr(p,ek) for p in P)-min(getattr(p,ek) for p in P); s=boy/u; e.scale=(s,)*3; e.rotation_euler=rad(0,0,rot); e.location=(yer[0],yer[1],yer[2]-min(p.z for p in P)*s); return e
    koy_('painted_wooden_chair_01',(0,2.4,0),3.1,-28); c=koy_('vintage_video_camera',(-1.0,-2.6,2.45),1.05,158); g=duz('ayk',(.05,.05,.055),.4,Metallic=.9); [mesh('ay',*boru([(-1.0,-2.6,2.45),(-1.0+1.1*math.cos(q),-2.6+1.1*math.sin(q),0)],.045,10),[g]) for q in (.5,2.6,4.7)]; mesh('kr',*kure(.045,12,8),[isikli('kz',(1,.03,.02),14.)]).location=(-.78,-3.05,3.25); spot((1.2,1.0,11),(0,2.4,.8),6200,34,(1,.86,.66),.35); alan((-6,5,5),(0,2,1),420,2,(.45,.62,1)); kamera([(0,(-.4,-8.4,3.1)),(T,(.7,-6.2,2.9))],[(0,(-.2,2.4,2.0)),(T,(.0,2.4,1.9))],44,2.,T=T,odak=[(0,5.8),(T*.35,10.6),(T,8.6)]); alan((-3,-6,5),(-1,-2.6,2.8),60,1,(1,.8,.6))
def p11():                                                      # gece, dev stat: top noktada
    yer2('stadium_01',guc=.05,arka=.10,rot=20,doy=.1,x=(-9,9),y=(-8,26),n=90000,boy=.30,ot=(.07,.16,.03)); top((0,0,.37)); k=mesh('nk',*kure(.42,24,8),[duz('kr',(.85,.85,.8),.95)]); k.scale=(1,1,.05); k.location=(0,0,.02); kale2(y0=24.); cizgi(y=24.); tribun(y=52,x=88,sira=26,sut=170,z=2.5,yon=-1,zip_=.35)
    ld=isikli('ld',(1,.93,.80),60.); [[mesh('lm',*kure(.62,12,8),[ld]).__setattr__('location',(x+q*1.7,64,33+r*1.7)) for q in range(-2,3) for r in range(2)] for x in (-13,13)]; [spot((x*2,58,50),(0,6,0),520000,46,(1,.92,.80),1.4) for x in (-26,26)]; spot((-10,-16,16),(0,30,4),90000,60,(1,.9,.75),1.); spot((-10,-16,12),(0,0,.3),14000,30,(.8,.88,1),.8); kamera([(0,(-1.5,-5.2,.42)),(T,(.7,-4.0,.85))],[(0,(.1,6,1.7)),(T,(.0,6,1.6))],30,2.2,T=T,odak=[(0,5.2),(T,4.0)])
def p12():                                                      # filedeki top, patlayan flaslar
    yer2('stadium_01',guc=.04,arka=.08,rot=20,doy=.1,x=(-7,7),y=(-5,8),n=80000,boy=.30,ot=(.07,.16,.03)); kale2(y0=0.,ince=.024); cizgi(); top((.4,4.6,.37)); tribun(y=-40,x=60,sira=20,sut=110,z=1.5,zip_=.6); spot((-14,-26,24),(0,3,0),130000,40,(1,.90,.76),1.); spot((10,14,16),(0,-30,8),120000,60,(1,.88,.7),1.); R=random.Random(4)
    for q in range(9):
        t0=.08+q*T/9.5+R.uniform(-.06,.06); p=(R.uniform(-9,9),-R.uniform(3,14),R.uniform(1.8,4.6)); l=spot(p,(.4,4.6,.6),1,70,(.86,.93,1),.2); b=mesh('fl',*kure(.10,10,8),[isikli('f%d'%q,(.9,.95,1),0.)]); b.location=p; m=bs(b.data.materials[0]).inputs['Emission Strength']
        for o,ad,v in ((l.data,'energy',150000),(m,'default_value',900.)):
            for t,x in ((max(0,t0-1/24),0),(t0,v),(t0+3/24,v*.3),(t0+7/24,0)): setattr(o,ad,x); o.keyframe_insert(ad,frame=round(t*RF))
    kamera([(0,(-2.2,10.2,1.1)),(T,(1.6,9.0,1.5))],[(0,(.3,3,1.4)),(T,(.4,3,1.3))],34,1.8,T=T,odak=[(0,6.4),(T,4.6)],sars=1.)
def p19():                                                      # mac durdu: kalabalik sahaya akar, kale onunde halka
    yer2('stadium_01',guc=.05,arka=.1,rot=20,doy=.1,x=(-18,18),y=(-26,10),n=110000,boy=.28,ot=(.07,.16,.03)); kale2(ince=.03); cizgi(); saha_cizgi(); KL=[]; R=random.Random(8)
    for k in range(10):
        for o in getir(f'sey{k}'): c=bpy.data.collections.new(f'kl{k}'); c.objects.link(o); KL.append(c); canlan(o,R.uniform(5,8),R.uniform(0,6))
    N_=[]
    while len(N_)<230:
        a=R.uniform(0,2*math.pi); r=2.4+15.*R.random()**.75; p=(1+r*math.cos(a),-9+r*math.sin(a)*.8)
        if p[1]>-1.2 or any((p[0]-q[0])**2+(p[1]-q[1])**2<1.05 for q in N_): continue
        N_.append(p); o=bpy.data.objects.new('s',None); o.instance_type='COLLECTION'; o.instance_collection=R.choice(KL); bpy.context.scene.collection.objects.link(o); q=R.uniform(.93,1.05); o.scale=(q,q,q); d=V((p[0]-1,p[1]+9,0)); d.normalize(); o.rotation_euler=(0,0,math.atan2(d.y,d.x)-math.pi/2+R.uniform(-.3,.3)); L_=R.uniform(6,13); n=int(T*8)+1; fz=R.uniform(0,6); kf(o,'location',[(k/8,(p[0]+d.x*L_*(1-k/n)**1.4,p[1]+d.y*L_*(1-k/n)**1.4,.16*abs(math.sin(k/8*11+fz)))) for k in range(n+1)])
    adam((1,-9,0),don=205); spot((-34,-40,46),(0,-8,0),165000,46,(1,.90,.76),1.4); spot((34,-30,46),(0,-8,0),110000,46,(.88,.94,1),1.4)
    for q in range(7):
        t0=.1+q*T/7.2; p=(1+R.uniform(-9,9),-9+R.uniform(-7,5),5.2); l=spot(p,(1,-9,3),1,80,(.86,.93,1),.2); m=[(l.data,'energy',60000)]
        for t,x in ((max(0,t0-1/RF),0),(t0,1),(t0+2/RF,.25),(t0+4/RF,0)): l.data.energy=5500*x; l.data.keyframe_insert('energy',frame=round(t*RF))
    kamera([(0,(-3.0,-30.0,15.0)),(T,(-.5,-27.0,20.5))],[(0,(.4,-9.5,1.5)),(T,(.8,-7.5,1.))],34,3.,T=T,sars=1.)
def liste_(aralik=0.):
    basla('old_room',.25,200,arka=.2); masa('wood_table_worn',z=-.02,ton=(.55,.42,.34)); W,H=6.,6.*2400/1700; z=lambda x,y:.02*math.sin(x*1.1+1)*math.sin(y*.9)+.035*max(0,abs(x)-2.3)**2; N=40; m=resim('ls',DG+'/liste.png',.8); mesh('ls',[(-W/2+W*a/N,-H/2+H*b/N,z(-W/2+W*a/N,-H/2+H*b/N)) for a in range(N+1) for b in range(N+1)],[(a*(N+1)+b,(a+1)*(N+1)+b,(a+1)*(N+1)+b+1,a*(N+1)+b+1) for a in range(N) for b in range(N)],[m],[(a/N,b/N) for a in range(N+1) for b in range(N+1)]); return W,H,(lambda i:H/2-H*(300+i*178+70)/2400)
def buyutme(W,H,yol,r,k=1.5):
    m=resim('bym',DG+'/liste.png',.75); nt=m.node_tree; i=next(n for n in nt.nodes if n.type=='TEX_IMAGE'); N=lambda t,**q:(lambda n:[setattr(n,a,b) for a,b in q.items()] and n or n)(nt.nodes.new(t)); g=N('ShaderNodeNewGeometry'); o=N('ShaderNodeObjectInfo'); L=nt.links.new
    def vm(op,a,b): n=N('ShaderNodeVectorMath',operation=op); [L(x,n.inputs[q]) if hasattr(x,'links') else setattr(n.inputs[q],'default_value',x) for q,x in enumerate((a,b))]; return n.outputs[0]
    p=vm('ADD',o.outputs['Location'],vm('DIVIDE',vm('SUBTRACT',g.outputs['Position'],o.outputs['Location']),(k,k,k))); L(vm('ADD',vm('DIVIDE',p,(W,H,1.)),(.5,.5,0.)),i.inputs['Vector']); n=64; d=mesh('bym',[(0,0,.05)]+[(r*q/6*math.cos(a*2*math.pi/n),r*q/6*math.sin(a*2*math.pi/n),.05*(1-(q/6)**2)) for q in range(1,7) for a in range(n)],[(0,1+a,1+(a+1)%n) for a in range(n)]+[(1+(q-1)*n+a,1+q*n+a,1+q*n+(a+1)%n,1+(q-1)*n+(a+1)%n) for q in range(1,6) for a in range(n)],[m]); d.visible_shadow=False; bs(m).inputs['Coat Weight'].default_value=.35; kf(d,'location',yol)
    for x in bpy.data.materials:
        if 'lense' in x.name: x.use_nodes=True; q=x.node_tree; t=q.nodes.new('ShaderNodeBsdfTransparent'); q.links.new(t.outputs[0],next(n for n in q.nodes if n.type=='OUTPUT_MATERIAL').inputs[0])
def p13():                                                      # buyutec listede asagi kayar
    YL=((0,.3,1),(T*.25,.2,1.6),(T*.85,.3,8.6),(T,.3,9.)); W,H,y=liste_(); e=model('magnifying_glass_01',(0,0,0),1.); bpy.context.view_layer.update(); O_=[o for o in e.children_recursive if o.type=='MESH']; P=[o.matrix_world@V(c) for o in O_ for c in o.bound_box]; u=max(max(p[k] for p in P)-min(p[k] for p in P) for k in range(3)); e.scale=(4.4/u,)*3; e.rotation_euler=rad(-90,0,38); sc_=4.4/u; kx,ky_=sc_*.2*math.sin(math.radians(38)),-sc_*.2*math.cos(math.radians(38)); kf(e,'location',[*[(t_,(x_+kx,y(r_)+ky_,.34)) for t_,x_,r_ in YL]]); buyutme(W,H,[(t_,(x_,y(r_),.36)) for t_,x_,r_ in YL],sc_*.0575); spot((-3.4,4.2,4.6),(0,0,0),820,56,(1,.76,.46),.25); alan((4,-3,4),(0,0,0),60,2,(.5,.66,1)); kamera([(0,(-1.0,y(1)-4.8,7.0)),(T,(-.7,y(8.6)-4.8,6.9))],[(0,(-.55,y(1.9),0)),(T,(-.72,y(8.2),0))],36,3.2,T=T)
def p14():                                                      # araya serit duser: 1959 ARMY TEAM
    W,H,y=liste_(); w=6.;h=w*190/1700; N=30; m=resim('sr',DG+'/serit.png',.8); vs=[(-w/2+w*a/N,-h/2+h*b/4,.05+.04*math.sin(a*.35)+.05*(abs(a/N-.5)*2)**3) for a in range(N+1) for b in range(5)]; o=mesh('sr',vs,[(a*5+b,(a+1)*5+b,(a+1)*5+b+1,a*5+b+1) for a in range(N) for b in range(4)],[m],[(a/N,b/4) for a in range(N+1) for b in range(5)]); k=o.modifiers.new('k','SOLIDIFY'); k.thickness=.012; t0=T*.34; kf(o,'location',[(0,(1.6,y(4.5)-1.6,4.2)),(t0-.55,(1.6,y(4.5)-1.6,4.2)),(t0,(0,y(4.5),.0))]); kf(o,'rotation_euler',[(0,rad(-38,16,20)),(t0-.55,rad(-38,16,20)),(t0,rad(0,0,-1.2))]); spot((-3.4,4.2,4.6),(0,0,0),820,56,(1,.76,.46),.25); alan((4,-3,4),(0,0,0),60,2,(.5,.66,1)); kamera([(0,(.3,y(4.5)-6.0,6.2)),(T,(-1.3,y(4.5)-4.7,5.0))],[(0,(-.7,y(4.4),.1)),(T,(-1.05,y(4.6),0))],40,3.4,T=T)
def yaprak(par,r,x,mats,t0,ne):
    """bir hane: ust sabit yeni, alt sabit eski, donen yaprak"""
    a,b=r; w,h=1.62,1.16; mt=lambda n:mats[n]
    def q(ad,ust,n,z,on=1):
        u0,u1=(.5,1.) if ust else (0.,.5); s=(0,h) if ust else (-h,0); return mesh(ad,[(-w/2,0,s[0]+(.012 if ust else 0)),(w/2,0,s[0]+(.012 if ust else 0)),(w/2,0,s[1]-(0 if ust else .012)),(-w/2,0,s[1]-(0 if ust else .012))],[(0,1,2,3)],[mt(n)],[(0,u0),(1,u0),(1,u1),(0,u1)],par=par,smooth=False)
    e=lambda o,y: setattr(o,'location',(x,y,0)); u=q('u',1,b,0); e(u,0); l=q('l',0,a,0); e(l,0)
    if a==b: return
    f=bos('f',(x,-.012,0)); f.parent=par; on=q('fo',1,a,0); on.parent=f; ar_=mesh('fa',[(-w/2,.006,.012),(w/2,.006,.012),(w/2,.006,h),(-w/2,.006,h)],[(3,2,1,0)],[mt(b)],[(0,.5),(1,.5),(1,0),(0,0)],par=f,smooth=False); kf(f,'rotation_euler',[(0,rad(0,0,0)),(t0,rad(0,0,0)),(t0+.10,rad(38,0,0)),(t0+.22,rad(180,0,0)),(t0+.27,rad(168,0,0)),(t0+.33,rad(180,0,0))],'LINEAR')
def p15(on=False):                                               # yaprakli sayac 0999 -> 1000
    basla('garage',.10,150,arka=.08); duvar('painted_plaster_wall',3.2,z=-9,ton=(.26,.25,.24),yuk=26); g=pbr('gv','rough_wood',.4,(.30,.26,.22),uv='obj'); ka=duz('ka',(.010,.010,.012),.5); kutu('gv',(-4.2,.16,-1.75),(4.2,1.4,1.75),g,pah=.10); kutu('ic',(-3.75,.05,-1.35),(3.75,.17,1.35),ka); mt=[resim('r%d'%k,DG+f'/r{k}.png',.42) for k in range(10)]; R=bos(yer=(0,0,0)); t0=4.1
    for k,(a,b) in enumerate(((0,1),(9,0),(9,0),(9,0))): yaprak(R,(a,b),-2.70+k*1.80,mt,t0+(3-k)*.16,0)
    cl=duz('mil',(.6,.58,.52),.3,Metallic=1.); [mesh('ml',*boru([(-2.70+k*1.80+s*.86,-.03,0),(-2.70+k*1.80+s*.94,-.03,0)],.07,14),[cl]) for k in range(4) for s in (-1,1)]; spot((-4.5,-7,5),(0,0,0),5200,46,(1,.80,.55),.35); alan((5,-5,1),(0,0,0),320,2,(.5,.68,1)); alan((0,-2.6,-4.2),(0,0,0),90,1.5,(1,.55,.25)); kamera([(0,(-3.4,-14.2,-1.6)),(t0+.2,(-.8,-13.4,-.3)),(T,(.4,-15.0,.5))],[(0,(-.1,0,0)),(t0+.2,(0,0,0)),(T,(0,0,0))],40,3.,T=T,sars=.8)
def p16():                                                      # sirttan filedeki topa inis
    yer2(guc=.36,arka=.6,rot=200,x=(-8,8),y=(-12,8),n=90000,boy=.32); a=adam((-.9,-.6,0),don=0); kale2(ince=.022); cizgi(); top((.55,4.5,.37)); tribun(y=-52,x=60,sira=17,sut=120,z=1.); spot((-14,-24,18),(0,0,3),40000,42,(1,.78,.52),1.); alan((3,8,6),(.5,4.5,.4),150,3,(.7,.8,1)); spot((4,9.5,5.5),(.55,4.5,.3),1500,22,(1,.90,.72),.3); kamera([(0,(-1.6,10.8,3.9)),(T*.42,(-.7,10.2,3.0)),(T,(.9,7.9,1.05))],[(0,(-.8,0,4.2)),(T*.38,(-.7,0,3.6)),(T*.80,(.55,4.5,.42)),(T,(.55,4.5,.38))],40,1.8,T=T,odak=[(0,11.2),(T*.38,10.4),(T*.8,3.9),(T,3.45)])
def p17():                                                      # modern stat, LED tabela
    yer2('orlando_stadium',guc=.06,arka=.12,rot=90,doy=.3,x=(-4,4),y=(-4,4),n=2000); tribun(y=30,x=84,sira=24,sut=150,z=2.,yon=-1,zip_=.5); W,H=26.,16.25; kutu('kas',(-W/2-.7,57.8,33.3-.7),(W/2+.7,59.5,33.3+H+.7),duz('ks',(.02,.02,.024),.4)); D_=[0,T*.12,T*.24,T*.36,99]
    for k,ad in enumerate(('led989','led990','led991','led992')):
        m=bpy.data.materials.new(ad); m.use_nodes=True; nt=m.node_tree; b=bs(m); b.inputs['Base Color'].default_value=(0,0,0,1); i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'{DG}/{ad}.png'); nt.links.new(i.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=5.5; o=mesh(ad,[(-W/2,57.7,33.3),(W/2,57.7,33.3),(W/2,57.7,33.3+H),(-W/2,57.7,33.3+H)],[(0,1,2,3)],[m],[(0,0),(1,0),(1,1),(0,1)]); f0,f1=round(D_[k]*RF),round(D_[k+1]*RF)
        for f,v in ((-2,k!=0),(f0,False),(f1,True)): o.hide_render=v; o.keyframe_insert('hide_render',frame=f)
    [spot((x,20,58),(0,36,8),160000,60,(.86,.93,1),1.4) for x in (-40,40)]; alan((0,46,38),(0,30,6),9000,14,(1,.95,.85)); kamera([(0,(-7,-9,3.2)),(T,(3,2,6.5))],[(0,(0,56,34)),(T,(0,57,39))],50,4.,T=T,sars=.6)
def p18():                                                      # bos modern stat: top noktada
    yer2('orlando_stadium',guc=.42,arka=1.0,rot=90,doy=.55,x=(-9,9),y=(-9,26),n=100000,boy=.26,ot=(.06,.17,.03)); R=top((0,0,.37),eski=False); R.rotation_euler=rad(10,20,12); k=mesh('nk',*kure(.42,24,8),[duz('kr',(.88,.88,.85),.95)]); k.scale=(1,1,.05); k.location=(0,0,.02); kale2(y0=24.,renk=(.9,.9,.9)); cizgi(y=24.); cizgi(y=-9.,g=.2); spot((-12,-12,18),(0,0,.4),20000,30,(1,.93,.82),.7); spot((12,14,18),(0,0,.4),16000,34,(.75,.86,1),.8); kamera([(0,(-.5,-3.2,5.2)),(T,(1.0,-4.6,.75))],[(0,(0,.2,.3)),(T,(0,3.5,1.1))],34,2.2,T=T,odak=[(0,5.9),(T,4.6)])
SAH2={k:v for k,v in list(globals().items()) if callable(v) and re.fullmatch('p[0-9]+[bc]?',k)}
if AD in SAH2:
    SAH2[AD]()
    if DEN: ciz('pr_'+AD,T,384,216,S=4,sic=2,tek=[T*.05,T*.35,T*.65,T*.95],bak='AgX - Medium High Contrast')
    else: ciz(AD,T,1280,720,S=4,sic=3,th=int(os.environ.get('TH','0')))
