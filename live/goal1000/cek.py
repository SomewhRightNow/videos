# 1.000 gol sahneleri: blender -b --python cek.py -- <p1..p18> <sure|deneme> [sure]   (kit = kanal4/ball1). Olcek: adam 5.9 birim, kale 24.4x8.1, top r=.37 (1 birim ~ .3 m)
exec(open('/home/user/Filmler/kanal4/ball1/sahne.py').read()); DG='/dev/shm/g1000/dk'
def loft(P,mat,par,m=64,kat=.03,tohum=0,ust=False):
    """P=[(z,en,derin)] -> govde kabugu, UV u=aci (u=.25 sirt), v=boy"""
    vs=[];uv=[];n=len(P)
    for k,(z,w,d) in enumerate(P):
        for q in range(m+1): t=2*math.pi*q/m; f=1+kat*math.sin(5*t+z*1.7+tohum)*(1-k/n*.6)+kat*.5*math.sin(11*t-z*2.3+tohum); vs.append((w*math.cos(t)*f,d*math.sin(t)*f,z)); uv.append((q/m,k/(n-1)))
    fs=[(a*(m+1)+q,a*(m+1)+q+1,(a+1)*(m+1)+q+1,(a+1)*(m+1)+q) for a in range(n-1) for q in range(m)]; o=mesh('loft',vs,fs,[mat],uv,par=par); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1; k=o.modifiers.new('k','SOLIDIFY'); k.thickness=.03; return o
def adam(yer=(0,0,0),don=0.,no=True,forma=(.85,.84,.80),sort=(.80,.79,.75),ten=(.10,.048,.026),kol=40,on=0,bacak=6,boy=5.9,poz=None):
    """arkadan/uzaktan futbolcu: MPFB govde + forma, sort, corap, krampon. Yuz gosterilmez."""
    from insan import insan
    h,ar=insan(1.,.52,.66,.46,(0,0,0),ten); bpy.context.view_layer.update(); D='LR'
    def don_(ad,aci,ek):
        pb=ar.pose.bones[ad]; q=V(pb.head); pb.matrix=M.Translation(q)@M.Rotation(math.radians(aci),4,ek)@M.Translation(-q)@pb.matrix; bpy.context.view_layer.update()
    for s in D:
        g=1 if s=='L' else -1; don_('upperarm01.'+s,g*kol,'Y'); don_('lowerarm01.'+s,-g*6,'Y'); on and don_('lowerarm01.'+s,-on,'X'); don_('upperleg01.'+s,-g*bacak,'Y')
    poz and poz(don_)
    me=h.data; Z=[v.co.z for v in me.vertices]; ze=max((h.matrix_world@V(c)).z for c in h.bound_box); zy=min((h.matrix_world@V(c)).z for c in h.bound_box); top_=max(Z); s_=boy/(ze-zy); e=bos('adam',yer); e.rotation_euler=rad(0,0,don); ar.parent=e; ar.scale=(s_,)*3; ar.location=(0,0,-zy*s_); H=boy; bpy.context.view_layer.update()
    kr=duz('krampon',(.012,.012,.014),.32,Coat_Weight=.5); cr=duz('corap',sort,.9); sc=duz('sac',(.008,.007,.007),.95); [me.materials.append(m) for m in (kr,cr,sc)]; lo=min(Z); F=lambda z:(z-lo)/(top_-lo)
    for p in me.polygons:
        z=F(p.center.z); y=p.center.y; p.material_index=1 if z<.050 else 2 if z<.262 else 3 if z>.962 or (z>.885 and y>.0) else 0
    fm=resim('fm',DG+'/forma.png',.85) if no else duz('fm',forma,.85); W=lambda v:e.matrix_world.inverted()@(ar.matrix_world@v); B=ar.pose.bones
    if not poz:
        loft([(H*z,H*w,H*d) for z,w,d in ((.475,.118,.088),(.50,.120,.090),(.56,.114,.086),(.62,.110,.084),(.68,.116,.086),(.74,.126,.088),(.785,.130,.082),(.812,.112,.070),(.832,.074,.056),(.848,.044,.046))],fm,e,kat=.035); loft([(H*z,H*w,H*d) for z,w,d in ((.44,.106,.084),(.50,.108,.084),(.54,.104,.080))],cr,e,kat=.02)
    for s in D:
        a0,a1=W(B['upperarm01.'+s].head),W(B['lowerarm01.'+s].head); mesh('kol',*boru(egri([a0+(a0-a1)*.18,a0,a0.lerp(a1,.35),a0.lerp(a1,.62)],6),lambda t:H*(.040+.006*t),20,False),[duz('fk',forma,.85)],par=e)
        b0,b1=W(B['upperleg01.'+s].head),W(B['lowerleg01.'+s].head); mesh('pac',*boru(egri([b0+(b0-b1)*.10,b0.lerp(b1,.15),b0.lerp(b1,.42),b0.lerp(b1,.66)],6),lambda t:H*(.062-.002*t),24,False),[cr],par=e)
    return e
def tribun(y=-46.,x=60.,sira=16,sut=120,z=1.2,adim=(1.55,1.25),renk=((.55,.50,.42),(.30,.24,.20),(.62,.60,.56),(.12,.12,.15),(.42,.14,.08)),yon=1,tohum=3,zip_=.5,yer=None):
    """kalabalik: dusuk cokgenli seyirciler, 6 fazda ziplar. yon=1: y yonunde yukselir (geriye)"""
    R=random.Random(tohum); g=[[[],[],0] for _ in range(6*len(renk))]; bv,bf=kure(1,8,6); hv,hf=kure(1,8,5); K=bos('trb',yer or (0,0,0))
    for r in range(sira):
        for c in range(sut):
            if R.random()<.06: continue
            k=R.randrange(len(g)); G_=g[k]; px=-x+2*x*(c+.5)/sut+R.uniform(-.25,.25); py=y-yon*r*adim[0]+R.uniform(-.2,.2); pz=z+r*adim[1]; w=R.uniform(.42,.52)
            for (V_,F_),(ox,oz),(sx,sy,sz) in (((bv,bf),(0,1.2),(w,.32,1.15)),((hv,hf),(R.uniform(-.06,.06),2.62),(.26,.28,.34))): b=len(G_[0]); G_[0]+=[(px+ox+sx*a,py+sy*q,pz+oz+sz*t) for a,q,t in V_]; G_[1]+=[tuple(i+b for i in f) for f in F_]
            if R.random()<.45: b=len(G_[0]); G_[0]+=[(px+q*.42+u*.09,py,pz+1.9+v*1.5) for q in (-1,1) for u,v in ((-1,0),(1,0),(1,1),(-1,1))]; G_[1]+=[(b,b+1,b+2,b+3),(b+4,b+5,b+6,b+7)]
    for k,(v,f,_) in enumerate(g):
        o=mesh('sey',v,f,[duz('sm%d'%k,renk[k%len(renk)],.9)],par=K); fz=R.uniform(0,6.3); hz=R.uniform(2.2,3.4); n=int(T*8)+1; zip_ and kf(o,'location',[(q/8,(.10*math.sin(q/8*hz*2+fz),0,zip_*max(0,math.sin(q/8*hz*2+fz)))) for q in range(n+1)])
    [kutu('bas',(-x-2,min(y-yon*(r*adim[0]+.8),y-yon*(r*adim[0]-.8)),z-3+r*adim[1]),(x+2,max(y-yon*(r*adim[0]+.8),y-yon*(r*adim[0]-.8)),z+r*adim[1]),duz('bt',(.10,.095,.09),.9),pah=0) for r in range(sira)]; return K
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
def yer2(hdri='suburban_football_field',rot=0,guc=.5,arka=.8,doy=.35,ot=(.10,.17,.035),n=60000,x=(-16,16),y=(-22,14),boy=.34,yama=None): basla(hdri,guc,rot,arka=arka,doy=doy); zemin(z=0,ton=(.30,.36,.20),boy=160,olcek=.08); cim(n=n,x=x,y=y,z=0.,boy=boy,renk=ot,bosluk=yama)
def top(yer,r=.37,eski=True,donus=None):
    R=bos(yer=yer); R.scale=(r,)*3
    if eski: k,i,l=kahve(); serit_top(R,pbr('kv','leather_white',1.6,(.95,.62,.34),gri=True,nor=1.4,kir=.4),i,bagcik=False)
    else: siyahbeyaz(R)
    return R
def p1():                                                       # filenin arkasindan: kaledeki 10 numara
    a=adam((.3,-.5,0),don=0); yer2(guc=.40,arka=.7,rot=200); kale2(); cizgi(); tribun(y=-52,x=66,sira=17,sut=130,z=1.); spot((-16,-26,20),(0,0,3),42000,40,(1,.80,.55),1.); spot((14,-22,16),(0,0,3),20000,44,(.80,.88,1),1.); alan((0,9,7),(0,0,3),240,5,(.55,.68,1)); kamera([(0,(-2.4,12.6,2.2)),(T,(.6,9.2,3.1))],[(0,(.2,0,3.6)),(T,(.3,0,3.7))],40,1.6,T=T)
def p2():                                                       # penalti noktasindan: dev kale, kucuk adam
    a=adam((0,-.3,0),don=0,kol=44); yer2(guc=.50,arka=.8,rot=20,x=(-15,15),y=(-30,8),n=70000); kale2(); cizgi(); top((2.2,-22.5,.37)); mesh('nk',*kure(.34,20,8),[duz('kr',(.8,.8,.76),.95)]).scale=(1,1,.04); bpy.data.objects['nk'].location=(2.2,-22.5,.02); tribun(y=22,x=70,sira=15,sut=130,z=2.,yon=-1); spot((-18,-24,18),(0,0,3),46000,38,(1,.80,.56),1.); alan((0,-30,12),(0,0,2),900,10,(.6,.72,1)); kamera([(0,(3.6,-27.2,.95)),(T,(1.0,-14.5,1.9))],[(0,(0,0,3.6)),(T,(0,0,3.4))],46,2.4,T=T,odak=[(0,27),(T,14.4)])
def p3():                                                       # tunel: cikista sirti donuk 10 numara
    a=adam((0,0,0),don=0,kol=42); basla('stadium_01',.9,200,arka=1.2,doy=.30); zemin(z=0,ton=(.34,.44,.22),boy=160,olcek=.08); du=pbr('tnl','painted_plaster_wall',.35,(.34,.33,.31),uv='obj'); [kutu('t',p,q,du,pah=0) for p,q in (((-4.6,-2.5,0),(-3.6,40,8.6)),((3.6,-2.5,0),(4.6,40,8.6)),((-4.6,-2.5,7.6),(4.6,40,8.6)),((-4.6,-2.0,-.4),(4.6,40,.02)))]; tribun(y=-70,x=80,sira=16,sut=140,z=2.,zip_=.3); spot((5,-22,17),(0,2,3),30000,40,(1,.86,.66),1.); alan((0,18,7.2),(0,8,0),26,2,(1,.62,.32)); kamera([(0,(-1.1,24.5,2.2)),(T,(.7,13.0,2.9))],[(0,(0,0,3.5)),(T,(0,0,3.7))],44,2.,T=T)
def harita_(): J=json.load(open(DG+'/harita.json')); W=9.; H=W/J['oran']; return J,W,H
import json
def hrt(ip,yol):
    J,W,H=harita_(); basla('old_room',.55,200,arka=.5); m=resim('kagit',DG+'/harita.png',.85); N=60; z=lambda x,y:.05*math.sin(x*1.3+.4)*math.sin(y*1.1)+.06*max(0,abs(x)-3.6)**2+.018*math.sin(x*4+y*3); vs=[(x,y,z(x,y)) for a in range(N+1) for b in range(N+1) for x,y in ((-W/2+W*a/N,-H/2+H*b/N),)]; mesh('harita',vs,[(a*(N+1)+b,(a+1)*(N+1)+b,(a+1)*(N+1)+b+1,a*(N+1)+b+1) for a in range(N) for b in range(N)],[m],[(a/N,b/N) for a in range(N+1) for b in range(N+1)]); masa('wood_table',z=-.12,ton=(.7,.6,.5)); Q=lambda c:V((-W/2+W*c[0],-H/2+H*c[1],0)); A,B=Q(J['João Pessoa']),Q(J['Rio de Janeiro']); ky=duz('kirmizi',(.62,.03,.02),.28,Coat_Weight=.5); cl=duz('ig',(.8,.8,.82),.2,Metallic=1.)
    def igne(p,t0): 
        e=bos('ig',p); mesh('g',*boru([(0,0,-.1),(.05,0,.62)],.013,8),[cl],par=e); g=mesh('b',*kure(.105,24,16),[ky],par=e); g.location=(.055,0,.68)
        if t0>0: kf(e,'location',[(0,p+V((0,0,4))),(max(.01,t0-.35),p+V((0,0,4))),(t0,p)],'LINEAR')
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
def p4(): A,B=hrt(0,(T*.44,)); kamera([(0,(A.x-2.2,A.y-4.6,3.4)),(T,(A.x-.7,A.y-2.6,1.7))],[(0,(A.x-1.2,A.y-.2,0)),(T,(A.x-.7,A.y+.05,.05))],40,2.8,T=T)
def p10(): A,B=hrt(1,(0,3.1,.4)); kamera([(0,(A.x-.6,A.y-3.2,2.6)),(T,(B.x-.3,B.y-3.0,2.2))],[(0,(A.x-.7,A.y-.1,0)),(T*.75,(B.x-.6,B.y+.15,0)),(T,(B.x-.7,B.y+.05,0))],40,2.8,T=T)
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
    def yat(d): d('upperleg01.L',-62,'X'); d('lowerleg01.L',78,'X'); d('upperleg01.R',-26,'X'); d('lowerleg01.R',40,'X'); d('upperarm01.L',-46,'X'); d('upperarm01.R',-52,'X'); d('lowerarm01.R',-38,'X')
    a=adam((0,0,0),no=False,forma=(.05,.06,.05),sort=(.03,.03,.035),kol=52,poz=yat); H=5.9; g=duz('kz',(.045,.055,.045),.92); loft([(H*z,H*w,H*d) for z,w,d in ((.47,.112,.092),(.56,.116,.094),(.66,.120,.094),(.75,.130,.094),(.80,.118,.080),(.835,.066,.056))],g,a,kat=.05)
    yer2(guc=.42,arka=.7,rot=200,x=(-10,10),y=(-9,14),n=90000,boy=.42); a.location=(3.0,2.6,.62); n=int(T*4); kf(a,'rotation_euler',[(k/4,(math.radians(-90),math.radians(74+7*math.sin(k/4*2.6)),math.radians(82+2.5*math.sin(k/4*2.1+1)))) for k in range(n+1)]); kale2(y0=9.); tribun(y=30,x=60,sira=14,sut=110,z=2.,yon=-1,zip_=.1); spot((-12,-12,14),(0,2,0),30000,40,(1,.80,.56),.8); spot((9,14,9),(0,2,1),16000,44,(.72,.84,1),.8); kamera([(0,(-1.6,-7.6,.75)),(T,(1.2,-6.0,1.05))],[(0,(0,2.6,.7)),(T,(.1,2.6,.75))],50,1.5,T=T,sars=1.)
def p7():                                                       # bos yedek banki
    yer2(guc=.42,arka=.6,rot=120,x=(-10,10),y=(-9,9),n=80000,boy=.40); b=model('painted_wooden_bench',(0,2.2,0),1.); bpy.context.view_layer.update(); O_=[o for o in b.children_recursive if o.type=='MESH']; P=[o.matrix_world@V(c) for o in O_ for c in o.bound_box]; g=max(p.x for p in P)-min(p.x for p in P); b.scale=(6.6/g,)*3; dv=pbr('dvr','painted_plaster_wall',.3,(.62,.58,.50),uv='obj',kir=.5); kutu('dv',(-11,5.0,0),(11,5.5,7.4),dv); kutu('ct',(-11,1.2,7.2),(11,5.6,7.5),pbr('ctt','old_planks_02',.4,(.5,.45,.4),uv='obj')); hv=duz('hv',(.78,.75,.68),.95)
    vs=[];N=24
    for a in range(N+1):
        for c in range(N+1): x=-.62+1.24*a/N; s=-1.0+2.3*c/N; k=math.sin(a*.9)*.03+math.sin(c*.8+a*.3)*.025; vs.append((1.5+x*(1+.05*math.sin(c*.5)),2.2-.55+min(s,.0)*0+(max(0,s)*.62 if s>0 else -.03+k),1.62+k*.6+(s*.95 if s<0 else 0)))
    mesh('havlu',vs,[(a*(N+1)+c,(a+1)*(N+1)+c,(a+1)*(N+1)+c+1,a*(N+1)+c+1) for a in range(N) for c in range(N)],[hv]); spot((-9,-9,12),(0,3,1),14000,40,(1,.78,.52),.7); alan((8,-6,7),(0,3,1),420,4,(.6,.74,1)); kamera([(0,(-3.8,-9.2,1.5)),(T,(2.2,-7.6,2.1))],[(0,(-.6,2.6,1.7)),(T,(.7,2.6,1.6))],40,2.2,T=T)
def p8():                                                       # kramponlarin arkasindan yuhalayan tribun
    a=adam((0,0,0),don=0,kol=36); yer2(guc=.38,arka=.6,rot=200,x=(-7,7),y=(-16,3),n=90000,boy=.36); cizgi(y=-.35,g=.24); tribun(y=-34,x=52,sira=20,sut=96,z=.6,zip_=.75,tohum=9); spot((-13,-20,15),(0,0,2),30000,42,(1,.76,.48),.8); spot((12,-18,12),(0,0,2),15000,44,(.75,.86,1),.8); alan((0,7,3),(0,0,1.5),90,3,(.6,.72,1)); kamera([(0,(-1.5,5.6,.62)),(T,(1.1,4.6,.95))],[(0,(.0,-6,1.5)),(T,(.05,-6,2.1))],32,1.6,T=T,odak=[(0,5.4),(T,4.6)],sars=1.)
def p9():                                                       # itiraf: bos sandalye, eski kamera, tek isik
    basla('old_room',.05,200,arka=.02); masa('dark_wooden_planks',z=0,ton=(.55,.45,.38),boy=16,olcek=.06); duvar('painted_plaster_wall',9,z=0,ton=(.20,.20,.21),yuk=16)
    def koy_(ad,yer,boy,rot,ek='z'):
        e=model(ad,(0,0,0),1.,(0,0,0)); bpy.context.view_layer.update(); O_=[o for o in e.children_recursive if o.type=='MESH']; P=[o.matrix_world@V(c) for o in O_ for c in o.bound_box]; u=max(getattr(p,ek) for p in P)-min(getattr(p,ek) for p in P); s=boy/u; e.scale=(s,)*3; e.rotation_euler=rad(0,0,rot); e.location=(yer[0],yer[1],yer[2]-min(p.z for p in P)*s); return e
    koy_('WoodenChair_01',(0,2.4,0),3.2,24); c=koy_('vintage_video_camera',(-1.55,-3.0,2.55),.95,158); g=duz('ayk',(.05,.05,.055),.4,Metallic=.9); [mesh('ay',*boru([(-1.55,-3.0,2.55),(-1.55+1.1*math.cos(q),-3.0+1.1*math.sin(q),0)],.045,10),[g]) for q in (.5,2.6,4.7)]; mesh('kr',*kure(.045,12,8),[isikli('kz',(1,.03,.02),14.)]).location=(-1.30,-3.45,3.30); spot((1.2,1.0,11),(0,2.4,.8),2600,34,(1,.86,.66),.35); alan((-6,5,5),(0,2,1),110,2,(.45,.62,1)); kamera([(0,(-.4,-8.4,3.1)),(T,(.7,-6.2,2.9))],[(0,(-.2,2.4,2.0)),(T,(.0,2.4,1.9))],44,2.,T=T,odak=[(0,6.),(T*.35,10.6),(T,8.6)])
def p11():                                                      # gece, dev stat: top noktada
    yer2('stadium_01',guc=.05,arka=.10,rot=20,doy=.1,x=(-9,9),y=(-8,26),n=90000,boy=.30,ot=(.07,.16,.03)); top((0,0,.37)); k=mesh('nk',*kure(.42,24,8),[duz('kr',(.85,.85,.8),.95)]); k.scale=(1,1,.05); k.location=(0,0,.02); kale2(y0=24.); cizgi(y=24.); tribun(y=52,x=88,sira=26,sut=170,z=2.5,yon=-1,adim=(1.55,1.45),renk=((.30,.28,.25),(.16,.14,.13),(.42,.40,.38),(.06,.06,.08),(.24,.08,.06)),zip_=.35)
    ld=isikli('ld',(1,.93,.80),60.); [[mesh('lm',*kure(.62,12,8),[ld]).__setattr__('location',(x+q*1.7,62,52+r*1.7)) for q in range(-2,3) for r in range(2)] for x in (-26,26)]; [spot((x,58,50),(0,6,0),190000,46,(1,.92,.80),1.4) for x in (-26,26)]; spot((-10,-16,12),(0,0,.3),9000,30,(.8,.88,1),.8); kamera([(0,(-1.5,-5.2,.42)),(T,(.7,-4.0,.85))],[(0,(.1,6,1.7)),(T,(.0,6,1.6))],30,2.2,T=T,odak=[(0,5.2),(T,4.0)])
def p12():                                                      # filedeki top, patlayan flaslar
    yer2('stadium_01',guc=.04,arka=.08,rot=20,doy=.1,x=(-7,7),y=(-5,8),n=80000,boy=.30,ot=(.07,.16,.03)); kale2(y0=0.,ince=.024); cizgi(); top((.4,4.6,.37)); tribun(y=-40,x=60,sira=20,sut=110,z=1.5,adim=(1.55,1.4),renk=((.30,.28,.25),(.16,.14,.13),(.42,.40,.38),(.06,.06,.08),(.24,.08,.06)),zip_=.6); spot((-14,-26,24),(0,3,0),52000,40,(1,.90,.76),1.); R=random.Random(4)
    for q in range(9):
        t0=.08+q*T/9.5+R.uniform(-.06,.06); p=(R.uniform(-9,9),-R.uniform(3,14),R.uniform(1.8,4.6)); l=spot(p,(.4,4.6,.6),1,70,(.86,.93,1),.2); b=mesh('fl',*kure(.16,10,8),[isikli('f%d'%q,(.9,.95,1),0.)]); b.location=p; m=bs(b.data.materials[0]).inputs['Emission Strength']
        for o,ad,v in ((l.data,'energy',26000),(m,'default_value',260.)):
            for t,x in ((max(0,t0-1/24),0),(t0,v),(t0+3/24,v*.3),(t0+7/24,0)): setattr(o,ad,x); o.keyframe_insert(ad,frame=round(t*RF))
    kamera([(0,(-2.2,10.2,1.1)),(T,(1.6,9.0,1.5))],[(0,(.3,3,1.4)),(T,(.4,3,1.3))],34,1.8,T=T,odak=[(0,6.4),(T,4.6)],sars=1.)
def liste_(aralik=0.):
    basla('old_room',.25,200,arka=.2); masa('wood_table_worn',z=-.02,ton=(.55,.42,.34)); W,H=6.,6.*2400/1700; z=lambda x,y:.02*math.sin(x*1.1+1)*math.sin(y*.9)+.035*max(0,abs(x)-2.3)**2; N=40; m=resim('ls',DG+'/liste.png',.8); mesh('ls',[(-W/2+W*a/N,-H/2+H*b/N,z(-W/2+W*a/N,-H/2+H*b/N)) for a in range(N+1) for b in range(N+1)],[(a*(N+1)+b,(a+1)*(N+1)+b,(a+1)*(N+1)+b+1,a*(N+1)+b+1) for a in range(N) for b in range(N)],[m],[(a/N,b/N) for a in range(N+1) for b in range(N+1)]); return W,H,(lambda i:H/2-H*(300+i*178+70)/2400)
def p13():                                                      # buyutec listede asagi kayar
    W,H,y=liste_(); e=model('magnifying_glass_01',(0,0,0),1.); bpy.context.view_layer.update(); O_=[o for o in e.children_recursive if o.type=='MESH']; P=[o.matrix_world@V(c) for o in O_ for c in o.bound_box]; u=max(max(p[k] for p in P)-min(p[k] for p in P) for k in range(3)); e.scale=(4.4/u,)*3; e.rotation_euler=rad(0,0,-28); kf(e,'location',[(0,(1.1,y(1),.32)),(T*.25,(1.0,y(1.6),.32)),(T*.85,(1.1,y(8.6),.32)),(T,(1.1,y(9),.32))]); spot((-3.4,4.2,4.6),(0,0,0),820,56,(1,.76,.46),.25); alan((4,-3,4),(0,0,0),60,2,(.5,.66,1)); kamera([(0,(-1.2,y(1)-3.4,3.6)),(T,(.5,y(8.6)-3.2,3.3))],[(0,(-.2,y(1.6),0)),(T,(-.1,y(8.2),0))],40,2.8,T=T)
def p14():                                                      # araya serit duser: 1959 ARMY TEAM
    W,H,y=liste_(); w=6.;h=w*190/1700; N=30; m=resim('sr',DG+'/serit.png',.8); vs=[(-w/2+w*a/N,-h/2+h*b/4,.05+.04*math.sin(a*.35)+.05*(abs(a/N-.5)*2)**3) for a in range(N+1) for b in range(5)]; o=mesh('sr',vs,[(a*5+b,(a+1)*5+b,(a+1)*5+b+1,a*5+b+1) for a in range(N) for b in range(4)],[m],[(a/N,b/4) for a in range(N+1) for b in range(5)]); k=o.modifiers.new('k','SOLIDIFY'); k.thickness=.012; t0=T*.34; kf(o,'location',[(0,(1.6,y(4.5)-1.6,4.2)),(t0-.55,(1.6,y(4.5)-1.6,4.2)),(t0,(0,y(4.5),.0))]); kf(o,'rotation_euler',[(0,rad(-38,16,20)),(t0-.55,rad(-38,16,20)),(t0,rad(0,0,-1.2))]); spot((-3.4,4.2,4.6),(0,0,0),820,56,(1,.76,.46),.25); alan((4,-3,4),(0,0,0),60,2,(.5,.66,1)); kamera([(0,(.9,y(4.5)-4.4,3.9)),(T,(-.5,y(4.5)-2.7,2.5))],[(0,(0,y(4.2),.1)),(T,(-.45,y(4.5),0))],42,3.,T=T)
def yaprak(par,r,x,mats,t0,ne):
    """bir hane: ust sabit yeni, alt sabit eski, donen yaprak"""
    a,b=r; w,h=1.62,1.16; mt=lambda n:mats[n]
    def q(ad,ust,n,z,on=1):
        u0,u1=(.5,1.) if ust else (0.,.5); s=(0,h) if ust else (-h,0); return mesh(ad,[(-w/2,0,s[0]+(.012 if ust else 0)),(w/2,0,s[0]+(.012 if ust else 0)),(w/2,0,s[1]-(0 if ust else .012)),(-w/2,0,s[1]-(0 if ust else .012))],[(0,1,2,3)],[mt(n)],[(0,u0),(1,u0),(1,u1),(0,u1)],par=par,smooth=False)
    e=lambda o,y: setattr(o,'location',(x,y,0)); u=q('u',1,b,0); e(u,0); l=q('l',0,a,0); e(l,0)
    if a==b: return
    f=bos('f',(x,-.012,0)); f.parent=par; on=q('fo',1,a,0); on.parent=f; ar_=mesh('fa',[(-w/2,.006,.012),(w/2,.006,.012),(w/2,.006,h),(-w/2,.006,h)],[(3,2,1,0)],[mt(b)],[(0,.5),(1,.5),(1,0),(0,0)],par=f,smooth=False); kf(f,'rotation_euler',[(0,rad(0,0,0)),(t0,rad(0,0,0)),(t0+.10,rad(38,0,0)),(t0+.22,rad(180,0,0)),(t0+.27,rad(168,0,0)),(t0+.33,rad(180,0,0))],'LINEAR')
def p15(on=False):                                               # yaprakli sayac 0999 -> 1000
    basla('garage',.10,150,arka=.08); duvar('painted_plaster_wall',3.2,z=-6,ton=(.20,.20,.20),yuk=20); g=pbr('gv','rough_wood',.4,(.30,.26,.22),uv='obj'); ka=duz('ka',(.010,.010,.012),.5); kutu('gv',(-4.2,.16,-1.75),(4.2,1.4,1.75),g,pah=.10); kutu('ic',(-3.75,.05,-1.35),(3.75,.17,1.35),ka); mt=[resim('r%d'%k,DG+f'/r{k}.png',.42) for k in range(10)]; R=bos(yer=(0,0,0)); t0=2.35
    for k,(a,b) in enumerate(((0,1),(9,0),(9,0),(9,0))): yaprak(R,(a,b),-2.70+k*1.80,mt,t0+(3-k)*.16,0)
    cl=duz('mil',(.6,.58,.52),.3,Metallic=1.); [mesh('ml',*boru([(-2.70+k*1.80+s*.86,-.03,0),(-2.70+k*1.80+s*.94,-.03,0)],.07,14),[cl]) for k in range(4) for s in (-1,1)]; spot((-4.5,-6,5),(0,0,0),1700,40,(1,.80,.55),.35); alan((5,-4,1),(0,0,0),70,2,(.5,.68,1)); alan((0,-2.4,-3.6),(0,0,0),22,1.5,(1,.55,.25)); kamera([(0,(-3.6,-7.2,-.9)),(t0+.2,(-.8,-7.9,-.2)),(T,(.3,-9.6,.35))],[(0,(-1.0,0,0)),(t0+.2,(-.1,0,0)),(T,(0,0,0))],46,2.6,T=T,sars=.8)
def p16():                                                      # sirttan filedeki topa inis
    a=adam((-.9,-.6,0),don=0,kol=42); yer2(guc=.36,arka=.6,rot=200,x=(-8,8),y=(-12,8),n=90000,boy=.32); kale2(ince=.022); cizgi(); top((.55,4.5,.37)); tribun(y=-52,x=60,sira=17,sut=120,z=1.); spot((-14,-24,18),(0,0,3),40000,42,(1,.78,.52),1.); alan((3,8,6),(.5,4.5,.4),150,3,(.7,.8,1)); spot((4,9.5,5.5),(.55,4.5,.3),1500,22,(1,.90,.72),.3); kamera([(0,(-1.6,10.8,3.9)),(T*.42,(-.7,10.2,3.0)),(T,(.9,7.9,1.05))],[(0,(-.8,0,4.2)),(T*.38,(-.7,0,3.6)),(T*.80,(.55,4.5,.42)),(T,(.55,4.5,.38))],40,1.8,T=T,odak=[(0,11.2),(T*.38,10.4),(T*.8,3.9),(T,3.45)])
def p17():                                                      # modern stat, LED tabela
    yer2('orlando_stadium',guc=.06,arka=.12,rot=90,doy=.3,x=(-4,4),y=(-4,4),n=2000); tribun(y=30,x=84,sira=24,sut=150,z=2.,yon=-1,adim=(1.5,1.35),renk=((.24,.24,.27),(.10,.10,.13),(.36,.36,.40),(.30,.24,.05),(.05,.06,.14)),zip_=.5); W,H=26.,16.25; kutu('kas',(-W/2-.7,57.8,33.3-.7),(W/2+.7,59.5,33.3+H+.7),duz('ks',(.02,.02,.024),.4)); D_=[0,T*.16,T*.32,T*.50,99]
    for k,ad in enumerate(('led989','led990','led991','led992')):
        m=bpy.data.materials.new(ad); m.use_nodes=True; nt=m.node_tree; b=bs(m); b.inputs['Base Color'].default_value=(0,0,0,1); i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'{DG}/{ad}.png'); nt.links.new(i.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=5.5; o=mesh(ad,[(-W/2,57.7,33.3),(W/2,57.7,33.3),(W/2,57.7,33.3+H),(-W/2,57.7,33.3+H)],[(0,1,2,3)],[m],[(0,0),(1,0),(1,1),(0,1)]); f0,f1=round(D_[k]*RF),round(D_[k+1]*RF)
        for f,v in ((-2,k!=0),(f0,False),(f1,True)): o.hide_render=v; o.keyframe_insert('hide_render',frame=f)
    [spot((x,20,58),(0,36,8),160000,60,(.86,.93,1),1.4) for x in (-40,40)]; alan((0,46,38),(0,30,6),9000,14,(1,.95,.85)); kamera([(0,(-7,-9,3.2)),(T,(3,2,6.5))],[(0,(0,56,34)),(T,(0,57,39))],50,4.,T=T,sars=.6)
def p18():                                                      # bos modern stat: top noktada
    yer2('orlando_stadium',guc=.22,arka=.45,rot=90,doy=.45,x=(-9,9),y=(-9,26),n=100000,boy=.26,ot=(.06,.17,.03)); R=top((0,0,.37),eski=False); R.rotation_euler=rad(10,20,12); k=mesh('nk',*kure(.42,24,8),[duz('kr',(.88,.88,.85),.95)]); k.scale=(1,1,.05); k.location=(0,0,.02); kale2(y0=24.,renk=(.9,.9,.9)); cizgi(y=24.); cizgi(y=-9.,g=.2); spot((-12,-12,18),(0,0,.4),20000,30,(1,.93,.82),.7); spot((12,14,18),(0,0,.4),16000,34,(.75,.86,1),.8); kamera([(0,(-.5,-3.2,5.2)),(T,(1.0,-4.6,.75))],[(0,(0,.2,.3)),(T,(0,3.5,1.1))],34,2.2,T=T,odak=[(0,5.9),(T,4.6)])
SAH2={k:v for k,v in list(globals().items()) if callable(v) and re.fullmatch('p[0-9]+[bc]?',k)}
if AD in SAH2:
    SAH2[AD]()
    if DEN: ciz('pr_'+AD,T,384,216,S=4,sic=2,tek=[T*.05,T*.35,T*.65,T*.95],bak='AgX - Medium High Contrast')
    else: ciz(AD,T,1280,720,S=4,sic=3,th=int(os.environ.get('TH','0')))
