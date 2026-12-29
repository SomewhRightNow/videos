# ball1 sahneleri: blender -b --python sahne.py -- <ad> <sure|deneme> [t1,t2..]   (deneme -> 640x360 kare)
import sys; sys.path[:0]=['/home/user/Filmler/kanal4/ball1','/home/user/Filmler/_engine/tools']; from kit import *
A=sys.argv[sys.argv.index('--')+1:]; AD=A[0]; DEN=A[1]=='deneme'; T=float(A[2] if DEN else A[1]); TEK=[float(x) for x in A[3].split(',')] if DEN and len(A)>3 else [T*.5]
def rad(*a): return [math.radians(x) for x in a]
def bos(ad='top',yer=(0,0,0)): o=bpy.data.objects.new(ad,None); bpy.context.scene.collection.objects.link(o); o.location=yer; return o
def deriler(): return (pbr('beyaz','leather_white',2.2,(1.12,1.07,.95),kir=.38,gri=True,nor=1.6),pbr('siyah','leather_white',2.2,(.05,.05,.055),kir=.3,gri=True,puruz=.42,nor=1.6),pbr('ic','scuba_suede',2.,(1.15,.90,.62),gri=True,nor=1.5),pbr('ip','fabric_leather_02',3.,(2.2,2.0,1.6),gri=True,puruz=.7))
def siyahbeyaz(par,atla=(),**k):
    B,S,I,IP=deriler(); return {i:panel(i,B if len(f)==6 else S,I,par=par,**k) for i,f in enumerate(YUZ) if i not in atla},(B,S,I,IP)
def masa_isik(hdri='carpentry_shop_02',rot=140,guc=1.1,arka=.8,ana=900,kenar=220,tex='wood_table_worn',toz_=True,z=-1.):
    s=basla(hdri,guc,rot,arka=arka); masa(tex,z=z); spot((-3,-3,4),(0,0,0),ana,42,(1,.80,.58)); alan((3.5,2,2),(0,0,0),kenar,1.5,(.5,.7,1))
    if toz_: toz(70,kutu=((-2.2,2.2),(-4.2,-2.2),(-.8,1.6)),r=.0017,T=T); toz(60,kutu=((-3,3),(1,4),(-.8,2.2)),r=.005,T=T,tohum=3)
    return s
# ---- eski bagcikli top (18 parca, kahverengi)
def serit_top(par,mat,ic,bagcik=True,n=3,K=26,ip=None,ayrik=0.):
    O=[]; ek=[(V((1,0,0)),V((0,1,0))),(V((0,1,0)),V((0,0,1))),(V((0,0,1)),V((1,0,0)))]; yz=0
    for a in range(3):
        for sg in (1,-1):
            nx=ek[a][0]*sg; uu=ek[a][1]; vv=nx.cross(uu)
            for q in range(n):
                v0=-1+2*q/n; v1=v0+2/n; vs=[];uv=[];fs=[]; Nu=K*2; Nv=K
                for i in range(Nu+1):
                    for j in range(Nv+1):
                        u=-1+2*i/Nu; v=v0+(v1-v0)*j/Nv; p=(nx+uu*math.tan(u*math.pi/4)+vv*math.tan(v*math.pi/4)).normalized(); d=min((1-abs(u)),(v-v0),(v1-v))*.78; e=max(0,1-d/.13); r=1-.05*e**2.4
                        if bagcik and yz==0 and q==n//2 and abs(u)<.5: w=abs(v)/.035; r-=.035*math.exp(-w*w)*min(1,(.5-abs(u))*14)
                        vs.append(p*r); uv.append((u*.9+yz*.31+q*.17,v*.9+yz*.57))
                for i in range(Nu):
                    for j in range(Nv): b=i*(Nv+1)+j; fs.append((b,b+Nv+1,b+Nv+2,b+1))
                o=mesh(f's{yz}{q}',vs,fs,[mat,ic],uv,par=par); so=o.modifiers.new('k','SOLIDIFY'); so.thickness=.03; so.offset=-1; O.append(o)
            yz+=1
    nx,uu=ek[0]; vv=nx.cross(uu); H=[]
    if bagcik:                                                  # 6 delik cifti + capraz deri bagcik (yassi serit)
        P=lambda u,v,h=1.:(nx+uu*math.tan(u*math.pi/4)+vv*math.tan(v*math.pi/4)).normalized()*h; L=[]; us=[-.42+.168*k for k in range(6)]
        for k,u in enumerate(us):
            for sg in (-1,1): L.append(boru([P(u,sg*.085,.985),P(u,sg*.085,1.004)],.017,12)); H.append(P(u,sg*.085))
        bag=topla('delik',L,duz('pirinc',(.30,.20,.08),.35,Metallic=1.),par)
        def kopru(u0,v0,u1,v1,h=1.034): return boru(egri([P(u0,v0,.975),P(u0,v0*.93,1.012),P((u0+u1)/2,(v0+v1)/2,h),P(u1,v1*.93,1.012),P(u1,v1,.975)],7),lambda t:.0165,8)
        Q=[]
        for k in range(5): Q+= [kopru(us[k],-.085,us[k+1],.085,1.032),kopru(us[k],.085,us[k+1],-.085,1.047)]
        Q.append(kopru(us[0],-.085,us[0],.085)); Q.append(kopru(us[5],-.085,us[5],.085))
        for sg in (-1,1): Q.append(boru(egri([P(us[5],sg*.03,1.04),P(.52,sg*.10,1.06),P(.58,sg*.20,1.03),P(.52,sg*.30,1.012),P(.44,sg*.36,1.006)],8),lambda t:.0155*(1-.35*t),8))
        O.append(topla('bagcik',Q,ip or mat,par))
    return O
def kahve(): return pbr('kahve','fabric_leather_02',1.3,(.92,.74,.56),kir=.5,nor=1.4),pbr('kic','scuba_suede',2.,(.8,.6,.42),gri=True),pbr('bagcik','brown_leather',3.,(1.5,1.35,1.1),nor=1.)
# ---- acik top: son parca mentese, gevsek merdiven dikisi, iki igne
def acik_top(R,ip_gevsek=True,aci=56,balon=True,igne=True,yon=(0,-1,.42)):
    op=yon_yuz(yon); P=YUZ[op]; C=merkez(P); O,(B,S,I,IP)=siyahbeyaz(R,atla=[op]); o=panel(op,B,I,par=R); ed=[(P[i],P[(i+1)%6]) for i in range(6)]; up=max(range(6),key=lambda i:((ed[i][0]+ed[i][1])/2).z); a,b=ed[up]; ax=(b-a).normalized()
    rot=lambda x:(M.Translation(a*.985)@M.Rotation(x,4,ax)@M.Translation(-a*.985)); sg=max((1,-1),key=lambda q:(rot(q*.5)@C).length); o.matrix_basis=rot(sg*math.radians(aci)); K=o.matrix_basis.copy()
    f,t=dikisler(IP,I,R,-1,atla=[op])
    if balon:
        vs,fs=kure(.80,64,32); bl=mesh('balon',vs,fs,[duz('kaucuk',(.10,.028,.018),.42,Subsurface_Weight=.05)],par=R)
    L=[]; h=lambda i,u,fl:(K@(ed[i][0].lerp(ed[i][1],u).normalized()*.968-((ed[i][0]+ed[i][1])/2-C).normalized()*.05)) if fl else ed[i][0].lerp(ed[i][1],u).normalized()*.965+((ed[i][0]+ed[i][1])/2-C).normalized()*.045*0
    se=[(up+1)%6,(up+5)%6]
    if ip_gevsek:
        for q,i in enumerate(se):
            for j in range(9):
                w=(j+.6)/11; u=w if q==0 else 1-w; x,y=h(i,u,0),h(i,u,1); g=(x-y).length; m=(x+y)/2+C*(.03+.10*g)+V((0,0,-.16*g)); L.append(boru(egri([x*.96,x+C*.012,m,y+C*.006,y*.985],7),.0052,7))
    ig=None
    if igne:
        for q,(i,son) in enumerate(((se[0],V((.72,-1.50,-.42))),(se[1],V((-.80,-1.42,-.55))))):
            u=.86 if q==0 else .14; x=h(i,u,0); L.append(boru(egri([x*.96,x+C*.05,x.lerp(son,.5)+V((0,-.16,-.25)),son+V((.02*(1-2*q),-.03,-.06)),son],9),.0052,7)); d=V((.55*(1-2*q),-.10,.42)).normalized(); mesh(f'igne{q}',*boru([son-d*.03+d*.62*k/16 for k in range(17)],lambda t:.0105*(1-t**4*.97)*(1 if t>.06 else .8),10),[duz('celik',(.8,.8,.83),.16,Metallic=1.)],par=R)
    topla('ipl',L,IP,R); return op,C,o,rot,sg
# ================= SAHNELER =================
def a1():                                                       # kapali top: "Pick up an old football"
    masa_isik(); R=bos(); siyahbeyaz(R); kf(R,'rotation_euler',[(0,rad(12,8,20)),(T,rad(22,2,62))],'LINEAR'); kamera([(0,(2.0,-5.2,1.3)),(T,(.7,-3.5,.55))],[(0,(-.15,0,-.05)),(T,(.05,0,.05))],50,1.8,T=T,odak=[(0,4.6),(T,2.62)])
def a2(b=0):                                                     # kamera dikisi parmak gibi izler: kenardan kenara
    masa_isik(ana=260 if b else 1100); R=bos(); siyahbeyaz(R,K=40); G_={}; b and alan((-2.6,-1.9,.5),(0,-.6,.1),330,.5,(1,.80,.55)); ky=lambda v:tuple(round(c,3) for c in v)
    for x,y,_ in KEN: G_.setdefault(ky(x),[]).append(V(y)); G_.setdefault(ky(y),[]).append(V(x))
    v=min((V(k) for k in G_),key=lambda k:(k-V((.62,-.60,.50) if b else (-.72,-.66,.22)).normalized()).length); yol=[v]; gor={ky(v)}
    while len(yol)<5: n=max((q for q in G_[ky(yol[-1])] if ky(q) not in gor),key=lambda q:(q-yol[-1]).normalized().dot(V((-.55,-.1,-.8) if b else (1,.0,.12 if len(yol)%2 else -.05)))); yol.append(n); gor.add(ky(n))
    Y=[a.lerp(b,k/8).normalized() for a,b in zip(yol,yol[1:]) for k in range(8)]+[yol[-1]]; Y=[sum(Y[max(0,k-3):k+4],V())/len(Y[max(0,k-3):k+4]) for k in range(len(Y))]; m=len(Y)-1; at=lambda u:(lambda z,k:Y[k].lerp(Y[min(m,k+1)],z-k))(min(m-1e-4,max(0,u)*m),int(min(m-1e-4,max(0,u)*m)))
    N=20; kamera([(T*k/N,tuple(at(k/N*(.60 if b else .94)-.02)*(1.72 if b else 1.98)+V((-.10,0,.24)))) for k in range(N+1)],[(T*k/N,tuple(at(k/N*(.60 if b else .94)+.05)*.97)) for k in range(N+1)],42,3.,T=T,yumusak=False)
def a2b(): a2(1)                                                # yandan isik: dugum yok, sarkan ip yok
def a3b():                                                      # ICERIDEN: dikis hattini deligin kenarina kadar izle
    s=basla('carpentry_shop_02',1.3,60,arka=1.); R=bos(); op=yon_yuz((.2,1,.25)); siyahbeyaz(R,atla=[op]); B,S,I,IP=deriler(); dikisler(IP,I,R,-1,atla=[op]); C=merkez(YUZ[op]); ky=lambda v:tuple(round(c,3) for c in v); O_={ky(p) for p in YUZ[op]}
    x,y=min(((V(x),V(y)) if ky(x) in O_ else (V(y),V(x)) for x,y,_ in KEN if (ky(x) in O_)!=(ky(y) in O_)),key=lambda e:e[1].z*1.2-e[1].x); y2=y+(y-x)*.9; p=lambda u:y2.lerp(x,u).normalized()
    spot(C*3.2+V((.5,0,.9)),-C*.6,2600,34,(1,.86,.66),.25); alan((-.05,-.72,.30),(0,.6,-.1),13,.35,(1,.66,.40)); alan((.45,.1,-.55),(-.3,.5,.4),4.,.3,(.55,.72,1)); toz(110,kutu=((-.6,.6),(-.5,.8),(-.5,.6)),r=.0016,sur=.06,T=T,guc=1.2)
    kamera([(0,tuple(p(0)*.42+V((0,-.10,.16)))),(T,tuple(p(1)*.46+V((0,-.12,.14))))],[(0,tuple(p(.35)*.96)),(T,tuple(p(1.)*.96+C*.05))],24,4.,T=T,odak=[(0,.62),(T,.58)])
def a4d():                                                      # kamera acik delikten karanliga dalar: "cevap hala topun icinde"
    masa_isik(ana=1000); R=bos(); acik_top(R); kf(R,'rotation_euler',[(0,rad(0,0,4)),(T,rad(0,0,-3))],'LINEAR'); kamera([(0,(.55,-2.9,.55)),(T,(-.16,-1.50,.26))],[(0,(-.05,-.6,.25)),(T,(-.30,-.55,.10))],38,2.6,T=T)
def a3():                                                       # topun ICI: dikisler icerde, acik delikten isik
    s=basla('carpentry_shop_02',1.3,60,arka=1.); R=bos(); op=yon_yuz((.2,1,.25)); siyahbeyaz(R,atla=[op]); B,S,I,IP=deriler(); dikisler(IP,I,R,-1,atla=[op]); C=merkez(YUZ[op]); q=C.to_track_quat('X','Z')
    spot(C*3.2+V((.5,0,.9)),-C*.6,2600,34,(1,.86,.66),.25); alan((-.05,-.72,.30),(0,.6,-.1),15,.35,(1,.66,.40)); alan((.45,.1,-.55),(-.3,.5,.4),2.6,.3,(.55,.72,1)); toz(110,kutu=((-.6,.6),(-.5,.8),(-.5,.6)),r=.0016,sur=.06,T=T,guc=1.2)
    kamera([(0,(-.40,-.66,-.28)),(T,(.05,-.10,.02))],[(0,(-.1,.5,-.12)),(T,(C.x*.95,C.y*.95,C.z*.95))],20,5.6,T=T,odak=[(0,.9),(T,.85)])
def a4():                                                       # son delik acik, igneler asili
    masa_isik(ana=1000); R=bos(); acik_top(R); kf(R,'rotation_euler',[(0,rad(0,0,-18)),(T,rad(0,0,6))],'LINEAR'); kamera([(0,(.9,-4.9,1.1)),(T,(.15,-3.0,.75))],[(0,(.0,0,.0)),(T,(0,-.4,.22))],52,1.8,T=T,odak=[(0,4.1),(T,2.15)])
def b2():                                                       # bagcikli eski top
    masa_isik('old_room',200,1.0,.7,ana=900,tex='wood_table'); R=bos(); k,i,l=kahve(); serit_top(R,k,i,ip=l); kf(R,'rotation_euler',[(0,rad(4,-14,-118)),(T,rad(4,-20,-78))],'LINEAR'); kamera([(0,(-1.4,-4.6,1.35)),(T,(-.2,-3.1,.75))],[(0,(0,0,0)),(T,(0,-.3,.12))],52,1.8,T=T,odak=[(0,4.1),(T,2.25)])
def e1():                                                       # tersi disarida top: cirkin hal
    masa_isik(ana=1000); R=bos(yer=(0,0,.05)); B,S,I,IP=deriler(); [panel(i,I,B,par=R,derin=.02) for i in range(32)]; dikisler(IP,I,R,1); kf(R,'rotation_euler',[(0,rad(10,0,0)),(T,rad(26,8,46))],'LINEAR'); kamera([(0,(1.5,-4.8,1.2)),(T,(-.5,-2.7,.6))],[(0,(0,0,0)),(T,(0,-.4,.1))],52,1.8,T=T,odak=[(0,4.2),(T,1.85)])
def g1():                                                       # ters yuz: top kendi deliginden disari cekilir
    masa_isik(ana=1100); R=bos(); B,S,I,IP=deriler(); op=yon_yuz((0,0,1)); a=merkez(YUZ[op]); Q=a.rotation_difference(V((0,0,1))); th=.40; zh=math.cos(th); rh=math.sin(th)
    def prof(s,u):
        s0=u*(math.pi-th); h0=-math.cos(s0); 
        if s>=s0: return math.sin(s),-math.cos(s)
        r0=math.sin(s0); l1=math.hypot(zh-h0,(r0-rh)*.5); d=s0-s
        kr=.10*min(1,l1*2)
        if d<l1 or s0-l1<=rh*.6:
            q=min(1,d/max(l1,1e-6)); z=h0+(zh-h0)*q; r=(r0+(rh*.92-r0)*(1-(1-q)**2.2)); 
            if d>=l1: r=rh*.92*max(0,s)/max(1e-6,s0-l1); z=zh+.0
            if s0-l1<=rh*.6: r*=min(1,s/max(1e-6,s0*.5)) if s<s0*.5 else 1
            return r,z
        L=s0-l1; lo,hi=1e-3,math.pi-th*.98
        for _ in range(30): m=(lo+hi)/2; lo,hi=(m,hi) if rh/math.sin(m)*m<L else (lo,m)
        al=(lo+hi)/2; Rb=rh/math.sin(al); be=al*s/L; return Rb*math.sin(be),zh-Rb*math.cos(al)+Rb*math.cos(be)
    def alma(P0):
        X=[Q@p for p in P0]; D=[]
        for x in X: l=x.length; n=x/l; D.append((math.acos(max(-1,min(1,-n.z))),math.atan2(n.y,n.x),l-1))
        def F(u):
            u=u*u*(3-2*u); s0=u*(math.pi-th); dz=math.cos(s0); o=[]; tb={}
            for s,f,h in D:
                k=round(s,3)
                if k not in tb: r,z=prof(s,u); r1,z1=prof(min(math.pi,s+.02),u); r2,z2=prof(max(0,s-.02),u); t=V((r1-r2,0,z1-z2)); t=t.normalized() if t.length>1e-6 else V((1,0,0)); tb[k]=(r,z,t.z,-t.x)
                r,z,nr,nz=tb[k]; r+=nr*h; z+=nz*h+dz-1; o.append((r*math.cos(f),r*math.sin(f),z))
            return o
        return F
    N=30; L=[panel(i,I,B if len(f)==6 else S,par=R,K=16,derin=.03) for i,f in enumerate(YUZ) if i!=op]; L+=list(dikisler(IP,I,R,1,atla=[op])); T1=T*.12; T2=T*.80
    for o in L: P0=[v.co.copy() for v in o.data.vertices]; anahtar(o,alma(P0),N,T2-T1,T1)
    kf(R,'rotation_euler',[(0,rad(0,0,-10)),(T,rad(0,0,34))],'LINEAR'); kamera([(0,(.9,-5.2,1.9)),(T,(-.5,-5.0,1.35))],[(0,(0,0,-.05)),(T*.5,(0,0,.15)),(T,(0,0,0))],46,2.2,T=T,odak=[(0,4.5),(T,4.1)])
# ---- parcalarin ag gibi acilip topa donusmesi
def ag(R,w_t,L,dis=False):
    """w_t: [(t,w)] w=0 duz ag, 1 top. panel merkezleri alt panele gore kutupsal acilir"""
    al=yon_yuz((0,0,-1)); a=merkez(YUZ[al]); Q=a.rotation_difference(V((0,0,-1))); n=int(T*RF)+2
    from bisect import bisect
    def W(t):
        for (x,u),(y,v) in zip(w_t,w_t[1:]):
            if t<=y: k=max(0,(t-x)/(y-x)); k=k*k*(3-2*k); return u+(v-u)*k
        return w_t[-1][1]
    D={}
    for i,o in L.items():
        c=Q@merkez(YUZ[i]); th=math.acos(max(-1,min(1,-c.z))); f=math.atan2(c.y,c.x) if th>1e-3 else 0; D[i]=(th,f); o.rotation_mode='QUATERNION'
    for fr in range(n):
        w=W(fr/RF); kap=max(w,1e-4); ro=1/kap
        for i,o in L.items():
            th,f=D[i]; t2=th/ro; e=V((math.cos(f),math.sin(f),0)); ax=V((math.sin(f),-math.cos(f),0)); ps=V((e.x*ro*math.sin(t2)*1.0,e.y*ro*math.sin(t2),ro*(1-math.cos(t2))-1)); rt=M.Rotation(t2-th,4,ax); base=M.Translation(ps)@rt@M.Translation(-V((e.x*math.sin(th),e.y*math.sin(th),-math.cos(th)))); m=base@Q.to_matrix().to_4x4(); m=(M.Translation(ps)@M.Rotation(math.pi,4,e)@M.Translation(-ps)@m if dis else m); o.location=m.translation; o.rotation_quaternion=m.to_quaternion(); o.keyframe_insert('location',frame=fr); o.keyframe_insert('rotation_quaternion',frame=fr)
def kaydir(x):                                                  # nesneyi yazinin yanina kaydir (x<0: nesne saga); dikeyde kapali
    if not os.environ.get('DIK'): bpy.context.scene.camera.data.shift_x=x
def d1():                                                       # 32 parca masaya dizilir
    masa_isik(ana=1500,arka=.9); R=bos(yer=(0,0,.03)); L,_=siyahbeyaz(R,K=18,duzluk=.75); ag(R,[(0,0),(T,.0)],L,dis=True)
    for k,(i,o) in enumerate(sorted(L.items(),key=lambda q:(len(YUZ[q[0]])==5,q[0]))):
        d=o.parent; e=bos(f'e{i}'); e.parent=R; o.parent=e; t0=.5+5.3*k/20 if k<20 else 6.5+1.9*(k-20)/12; R_=random.Random(i); kf(e,'location',[(0,(R_.uniform(-1,1),R_.uniform(-1,1),5.5)),(t0,(R_.uniform(-.6,.6),R_.uniform(-.6,.6),5.5)),(t0+.42,(0,0,0))],'QUAD' if 0 else 'BEZIER')
    kamera([(0,(1.2,-5.6,4.2)),(T,(-.7,-4.8,6.1))],[(0,(0,-.1,-1)),(T,(0,-.15,-1))],31,4,T=T); kaydir(-.12)
def d3():                                                       # ag kapanip top olur
    masa_isik(ana=1200); R=bos(yer=(0,0,.03)); L,_=siyahbeyaz(R,K=20,duzluk=0); ag(R,[(0,.0),(T*.12,.0),(T*.82,1),(T,1)],L); kamera([(0,(2.6,-6.6,3.6)),(T*.8,(-.6,-4.9,1.3)),(T,(-.8,-4.5,1.1))],[(0,(0,0,-.8)),(T,(0,0,0))],42,2.8,T=T); kf(R,'rotation_euler',[(0,rad(0,0,0)),(T,rad(0,0,30))],'LINEAR')
def d2():                                                       # altigen karo sonsuz zemin
    s=basla('old_room',.9,30,arka=.8); H=.5; vs=[];fs=[]; m=pbr('karo','leather_white',.4,(1.2,1.2,1.2),gri=True,nor=.25,puruz=.10); bs(m).inputs['Coat Weight'].default_value=.8
    kose=[V((math.cos(math.radians(60*k+30)),math.sin(math.radians(60*k+30)),0)) for k in range(6)]
    for i in range(-34,35):
        for j in range(-14,60):
            c=V((i*math.sqrt(3)*H+(j%2)*math.sqrt(3)*H/2,j*1.5*H,0)); b=len(vs)
            for r,z in ((.955,-.05),(.955,-.012),(.915,0)): vs+= [c+k*H*r+V((0,0,z)) for k in kose]
            for q in range(2): fs+= [(b+q*6+k,b+q*6+(k+1)%6,b+q*6+6+(k+1)%6,b+q*6+6+k) for k in range(6)]
            fs.append(tuple(b+12+k for k in range(6)))
    mesh('karolar',vs,fs,[m],[(v.x,v.y) for v in vs],smooth=False); mesh('harc',[(-60,-20,-.03),(60,-20,-.03),(60,44.4,-.03),(-60,44.4,-.03)],[(0,1,2,3)],[duz('harc',(.10,.09,.08),.9)]); alan((-4,6,4),(0,3,0),700,2.5,(1,.86,.66)); alan((5,1,3),(0,3,0),300,2,(.6,.78,1)); toz(60,kutu=((-2,2),(-1,3),(.1,1.4)),r=.002,T=T)
    if os.environ.get('DIK'): kamera([(0,(-.9,-2.6,.62)),(T,(.7,.2,1.35))],[(0,(-.35,-1.35,.0)),(T,(.45,3.0,.0))],30,4.,T=T,odak=[(0,1.5),(T,3.0)])   # dikeyde ufuk yukarida
    else: kamera([(0,(-.9,-2.6,.55)),(T,(.7,.2,1.35))],[(0,(0,2.2,.0)),(T,(.2,4.2,.0))],30,2.8,T=T,odak=[(0,2.9),(T,3.0)])
def d5():                                                       # patlamis top: 90 kenar, 60 kose
    s=basla('carpentry_shop_02',.5,140,arka=.35); spot((-3,-3,4),(0,0,0),700,50,(1,.80,.58)); alan((3.5,2,2),(0,0,0),260,1.5,(.5,.7,1)); R=bos(); L,_=siyahbeyaz(R,K=16)
    for i,o in L.items(): c=merkez(YUZ[i]); kf(o,'location',[(0,(0,0,0)),(T*.10,(0,0,0)),(T*.34,c*.42),(T,c*.46)])
    kn=duz('kenar',(1,.45,.10),.4,Emission_Strength=9.); bs(kn).inputs['Emission Color'].default_value=(1,.42,.10,1); ks=duz('kose',(.4,.8,1),.4,Emission_Strength=14.); bs(ks).inputs['Emission Color'].default_value=(.35,.75,1,1); K_=set()
    for k,(p,q,_) in enumerate(sorted(KEN,key=lambda e:-(e[0]+e[1]).z)):
        o=mesh('k',*boru([p.lerp(q,j/8).normalized()*1.02 for j in range(9)],.010,8),[kn],par=R); t0=T*.34+T*.22*k/90; kf(o,'scale',[(0,(0,0,0)),(t0,(0,0,0)),(t0+.2,(1,1,1))])
        for x in (p,q): K_.add(tuple(round(c,4) for c in x))
    for k,x in enumerate(sorted(K_,key=lambda v:-v[2])):
        o=mesh('n',*kure(.030,16,10),[ks],par=R); o.location=V(x)*1.02; t0=T*.66+T*.16*k/60; kf(o,'scale',[(0,(0,0,0)),(t0,(0,0,0)),(t0+.15,(1.5,1.5,1.5)),(t0+.4,(1,1,1))])
    kf(R,'rotation_euler',[(0,rad(8,0,0)),(T,rad(14,0,100))],'LINEAR'); toz(120,T=T,r=.004); kamera([(0,(0,-5.6,.9)),(T,(0,-6.6,1.2))],[(0,(0,0,0)),(T,(0,0,0))],46,2.8,T=T,odak=[(0,4.7),(T,5.4)]); kaydir(-.13)
def d6():                                                       # dikisler tek tek gelir
    masa_isik(ana=1100); R=bos(); B,S,I,IP=deriler(); [panel(i,I,B,par=R,derin=.02) for i in range(32)]; hd=V((0,-1,.15)).normalized(); se=sorted(range(90),key=lambda k:-((KEN[k][0]+KEN[k][1])/2).normalized().dot(hd))[:9]; _,_,AY=dikisler(IP,I,R,1,ayri=set(se)); AY.sort(key=lambda a:(se.index(a[0]),a[1])); n=len(AY)
    for k,(ke,j,L) in enumerate(AY):
        o=topla('d',L,IP,R); c=sum((v.co for v in o.data.vertices),V())/len(o.data.vertices); o.data.transform(M.Translation(-c)); t0=T*.02+T*.66*(k/n)**.75; kf(o,'location',[(0,c*1.05),(t0,c*1.05),(t0+.25,c)]); kf(o,'scale',[(0,(0,0,0)),(max(0,t0-.01),(0,0,0)),(t0+.12,(1,1,1))],'LINEAR')
    kf(R,'rotation_euler',[(0,rad(0,0,-10)),(T,rad(6,0,14))],'LINEAR'); kamera([(0,(.35,-1.75,.50)),(T,(-.5,-2.9,.75))],[(0,(0,-.95,.14)),(T,(0,-.8,.08))],46,2.8,T=T,odak=[(0,.92),(T,2.0)])
# ================= DIKIS MAKROSU =================
class Makro:
    """x boyunca dikis. ga(x,u) aralik, si(x,u) ip gerginligi(0 gevsek 1 gergin); u 0..1 -> t0..t0+sure"""
    def __init__(s,ga,si,n=24,t0=0.,sure=None,uz=3.,rung=None,seyrek=.34,hdri='carpentry_shop_02',rot=140,ana=260,arka=.55,kav=None):
        kav=uz>2 if kav is None else kav; s.sahne=basla(hdri,.9,rot,arka=arka); B,S,I,IP=deriler(); gren(B,guc=.75,uzak=.008,leke=.0,yum=.34); gren(S,guc=.6,leke=.06); s.IP=IP; s.I=I; s.ga,s.si=ga,si; r=.24; X=int(uz*2/.045); sure=sure or T; PR=[(8.,0.),(4.5,0.)]+[(r+2.4*(1-(k/9)**.7),0.) for k in range(0,10)]+[(r*(1-math.sin(a)),-r*(1-math.cos(a))) for a in [math.pi/2*k/9 for k in range(1,10)]]+[(0,-r-.09*k) for k in range(1,7)]+[(.03,-r-.62),(.10,-r-.70)]; s.uz=uz; PR=[(y,z-.10*max(0,y-1)**2) for y,z in [(q,0.) for q in (8.,6.5,5.4,4.5,3.8,3.2)]+PR[2:]] if kav else PR
        for sg,mt in ((-1,B),(1,S)):
            def F(u,sg=sg): return [(x,sg*(ga(x,u)/2+y),z-.05*math.exp(-(y/.5)**2)*(1-min(1,ga(x,u)/.3))+.012*math.sin(x*5+sg)*math.sin(y*4)) for x in [-uz+2*uz*i/X for i in range(X+1)] for y,z in PR]
            m=len(PR); fs=[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) if sg<0 else (i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(X) for j in range(m-1)]; vs=F(0); o=mesh('deri',vs,fs,[mt,I],[(v[0]*1.5,v[1]*1.5-v[2]*1.5) for v in vs]); q=o.modifiers.new('k','SOLIDIFY'); q.thickness=.085; q.offset=-1; q.material_offset=1; q.material_offset_rim=1
            if n: anahtar(o,F,n,sure,t0)
        s.xk=[x for x in (rung if rung is not None else [-uz+.3+seyrek*k for k in range(int((2*uz-.5)/seyrek)+1)])]
        s.IPM=ip_mal(); s.B,s.S=B,S; H=[]; YL=[]
        def yol(k,x,u):
            g=ga(x,u)+.06; q=si(x,u); h=(.62+.10*math.sin(k*2.4))*(1-q); dx=.05*math.sin(k*1.9)*(1-q); return [(x,-ga(x,u)/2-.055,-.46),(x,-ga(x,u)/2-.003,-.45),(x+dx,-g*.28,-.46+h*.75),(x+dx*1.4,0,-.46+h),(x+dx,g*.28,-.46+h*.75),(x,ga(x,u)/2+.003,-.45),(x,ga(x,u)/2+.055,-.46)]
        for k,x in enumerate(s.xk): H.append(Halat(lambda u,k=k,x=x:yol(k,x,u),tohum=k+3,ornek=4))
        FR=lambda u:np.concatenate([h(u) for h in H]); fs=[]; uv=[]; b=0
        for h in H: fs+=[tuple(i+b for i in t) for t in h.fs]; uv+=h.uv; b+=len(h.uv)
        if H:
            o=mesh('basamak',FR(0),fs,[s.IPM],uv); s.rung=o
            if n: anahtar(o,FR,n,sure,t0)
        s.delik([(x,-.45) for x in s.xk],n,sure,t0)
        spot((-3.2,-2.4,4.2),(0,0,0),ana*3.2,50,(1,.82,.62),.3); alan((2.8,3.0,2.0),(0,0,0),ana*.8,1.2,(.55,.74,1)); alan((0,0,-3.),(0,0,0),ana*.25,2,(1,.5,.25)); toz(60,kutu=((-2,2),(-2,1),(.15,1.8)),r=.0025,T=T); mesh('alt',[(-60,-60,-5),(60,-60,-5),(60,60,-5),(-60,60,-5)] if not kav else [(-uz-6,-1.5,-1.7),(uz+6,-1.5,-1.7),(uz+6,1.5,-1.7),(-uz-6,1.5,-1.7)],[(0,1,2,3)],[duz('kara',(.010,.005,.003),1.,Specular_IOR_Level=0.)])
    def delik(s,D,n=0,sure=1.,t0=0.,yan=(-1,1),gor=0):
        """igne deligi: ic yuzde deri kabartisi (halka); D: (x,z)"""
        for sg in yan:
            m=s.B if sg<0 else s.S; A,K=26,8; w=[(math.cos(2*math.pi*a/A),math.sin(2*math.pi*a/A)) for a in range(A)]
            def F(u,sg=sg): return [(x+c*(.036+.017*math.cos(2*math.pi*k/K)),sg*(s.ga(x,u)/2+.004-.013*math.sin(2*math.pi*k/K)),z+q*(.034+.017*math.cos(2*math.pi*k/K))) for x,z in D for c,q in w for k in range(K)]
            fs=[(d*A*K+a*K+k,d*A*K+a*K+(k+1)%K,d*A*K+(a+1)%A*K+(k+1)%K,d*A*K+(a+1)%A*K+k) for d in range(len(D)) for a in range(A) for k in range(K)]; v=F(0)
            if v: o=mesh('delik',v,fs,[m],[(p[0]*1.5,p[2]*1.5) for p in v]); s.dl=o; n and anahtar(o,F,n,sure,t0); gor and kf(o,'scale',[(0,(0,0,0)),(gor-.02,(0,0,0)),(gor,(1,1,1))],'LINEAR')
    def arka(s):
        """kenarin ic yuzunde delikten delige yuruyen ip (merdiven dikisinin arkasi)"""
        for sg in (-1,1):
            for k in range(0 if sg<0 else 1,len(s.xk)-1,2):
                a,b=s.xk[k],s.xk[k+1]; y=lambda q:sg*(s.ga(a,0)/2+q); h=Halat(lambda u:[(a,y(.03),-.45),(a+.012,y(.088),-.452),(a+.06,y(.108),-.458),((a+b)/2,y(.106),-.462+.01*math.sin(k*2.1)),(b-.06,y(.108),-.458),(b-.012,y(.088),-.452),(b,y(.03),-.45)],tohum=90+k,ornek=1); mesh('arka',h(0),h.fs,[s.IPM],h.uv)
    def igne(s,F,n,t0,sure,boy=1.35,r=.034):
        """F(u)->(uc noktasi, yon)"""
        def G(u): p,d=F(u); p,d=V(p),V(d).normalized(); return boru([p-d*boy+d*boy*k/18 for k in range(19)],lambda t:r*(1-max(0,(t-.55)/.45)**2*.97)*(1 if t>.05 else .8),12)[0]
        o=mesh('igne',*boru([V((k*.1,0,0)) for k in range(19)],r,12),[duz('celik',(.82,.82,.85),.14,Metallic=1.)]); [setattr(v,'co',c) for v,c in zip(o.data.vertices,G(0))]; anahtar(o,G,n,sure,t0); return o
    def iplik(s,F,n,t0,sure,r=.021,m=7,ad=6,capa='orta'):
        """F(u)->kontrol noktalari"""
        h=Halat(F,r,capa,tohum=len(bpy.data.objects),ornek=16); o=mesh('iplik',h(0),h.fs,[s.IPM],h.uv); anahtar(o,h,n,sure,t0); return o
sm=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def t1():                                                       # ip ve iki igne
    m=Makro(lambda x,u:.62,lambda x,u:.15,n=0,rung=[-2.6,-2.26,-1.92,-1.58,-1.24]); 
    for sg in (-1,1):
        m.iplik(lambda u,sg=sg:[(-1.24,sg*.42,-.47),(-1.24,sg*.313,-.45),(-1.06,sg*.32,.05),(-.75+.04*u,sg*.5,.45),(-.3,sg*.62,.12+.05*math.sin(u*6)),(.15,sg*.60,.16),(.42,sg*.55,.17+.03*u),(.55+.05*u,sg*.52,.16)],16,0,T); m.igne(lambda u,sg=sg:((1.85+.05*u,sg*(.40+.02*u),.13),(1,-sg*.09,-.03)),16,0,T)
    kamera([(0,(2.1,-3.0,1.7)),(T,(.9,-2.5,1.35))],[(0,(.3,0,0)),(T,(-.2,0,0))],50,3.2,T=T)
def t2():                                                       # igne kenardan kenara gecer
    xs=[-1.9,-1.56,-1.22,-.88,-.54,-.2]; a,b=.14,.48; m=Makro(lambda x,u:.72,lambda x,u:.12,n=0,rung=xs,uz=1.15 if 0 else 2.2)
    t1_=4.4; d=4.9
    m.igne(lambda u:((a,-.55+2.9*sm(u),-.44),(0,1,.02)),30,t1_,d); m.iplik(lambda u:(lambda yt:(lambda y2:(lambda h:[(-.2,-.46,-.5),(-.08,-.60,-.55),(.06,-.62,-.52),(a,-.363,-.45),(a,-.36+(y2+.36)*.3,-.45+h),(a+.02,-.36+(y2+.36)*.7,-.45+h),(a,y2,-.45),(a,max(y2+.001,yt),-.44)])(.03*(y2+.36)+.40*sm((yt-.15)/.85)))(max(-.36,min(.363,yt))))(-1.9+2.9*sm(u)),44,t1_,d,capa='son'); m.delik([(a,-.45)],yan=(-1,)); m.delik([(a,-.45)],yan=(1,),gor=t1_+d*.36)
    kamera([(0,(2.9,-.75,.95)),(T,(2.2,.55,.62))],[(0,(.1,0,-.35)),(T,(.2,0,-.35))],46,4.,T=T,odak=[(0,2.9),(T,2.1)])
def t3():                                                       # ip merdiveni: basamaklarin altindan/ustunden gecis
    m=Makro(lambda x,u:.86,lambda x,u:.05*math.sin(u*9+x),n=12,uz=3.4,rot=300); kamera([(0,(-3.0,-.55,.75)),(T*.5,(-.8,.25,.42)),(T,(1.2,.5,.95))],[(0,(-.9,0,-.30)),(T,(3.0,0,-.35))],28,4.,T=T,odak=[(0,1.8),(T,1.6)])
def dalga(u,x,uz=3.3): return sm((-uz-1.0+u*(2*uz+2.4)-x)/1.1)
def t4():                                                       # CEKIS: dalga halinde kapanir, ipler kaybolur
    m=Makro(lambda x,u:.86-.852*dalga(u,x),lambda x,u:dalga(u*1.0,x-.95),n=40,t0=1.2,sure=T*.70,uz=3.3)
    m.iplik(lambda u:[(2.94,.43*(1-dalga(u,2.94)),-.46),(3.1,.2,-.1+.1*u),(3.3,0,.35+.2*u),(3.6,-.1,.8+.3*u),(4.0,-.1,1.2+.5*u),(4.5,0,1.7+.7*u),(5.2,0,2.4+1.0*u)],24,1.2,T*.70,capa='bas')
    kamera([(0,(-2.4,-2.6,1.9)),(T*.8,(1.7,-2.5,1.45)),(T,(1.2,-2.2,1.2))],[(0,(-1.2,0,-.1)),(T*.8,(1.0,0,-.05)),(T,(.7,0,0))],40,4.,T=T)
def dugum(o_,b,uc,r=.021):                                       # basit dugum (yonca) + iki uc; b=ilmek boyu, uc=uc uzunlugu
    P=[]
    for k in range(25): t=2*math.pi*k/24*.96+.12; P.append(V(o_)+V(((math.sin(t)+2*math.sin(2*t))*b*.33,(math.cos(t)-2*math.cos(2*t))*b*.33,-math.sin(3*t)*max(r*1.05,b*.30)+b*.25)))
    a,z=P[0],P[-1]; return [a+V((uc*.9,.35*uc,.75*uc)),a+V((uc*.45,.12*uc,.35*uc))]+P+[z+V((-uc*.45,-.12*uc,.35*uc)),z+V((-uc*.9,-.35*uc,.75*uc))]
def t5():                                                       # dugum sikisir, ip kisa kesilir
    m=Makro(lambda x,u:.010,lambda x,u:1.,n=0,rung=[]); n=len(dugum((0,0,0),1,1)); t1_,t2_=T*.10,T*.55
    zk=lambda u:.03-.13*sm(u/.62); F=lambda u:dugum((0,0,zk(u)),.50-.415*sm(u/.62),1.7 if u<.80 else 1.7-1.52*sm((u-.80)/.05)); m.iplik(F,80,t1_,T*.80)
    for q,(px,py) in enumerate(((.737,-.044),(-.407,-.616))):
        sx=.03-.06*q; m.iplik(lambda u,px=px,py=py,sx=sx:(lambda b:[(sx,0,-.46),(sx,0,-.32),(sx*.8+px*b*.15,py*b*.15,-.24+.02*b),(px*b*.8,py*b*.8,zk(u)-.10*b-.02),(px*b,py*b,zk(u)-.05*b)])(.50-.415*sm(u/.62)),40,t1_,T*.62)
    bic=mesh('bicak',[(-.9,-.008,0),(.9,-.008,0),(.9,-.008,.8),(-.9,-.008,.8),(-.9,.008,0),(.9,.008,0),(.9,.008,.8),(-.9,.008,.8),(-.9,0,-.05),(.9,0,-.05)],[(0,3,2,1),(4,5,6,7),(0,1,9,8),(5,4,8,9),(3,7,6,2)],[duz('celik2',(.8,.8,.83),.18,Metallic=1.)],smooth=False); k=t1_+T*.80*.80; kf(bic,'location',[(0,(3.4,.6,1.9)),(k-.55,(3.0,.5,1.5)),(k,(.10,.02,.30)),(k+.12,(-.35,-.08,.26)),(k+.8,(-3.6,-.8,1.7))]); bic.rotation_euler=rad(62,8,24)
    kamera([(0,(1.3,-2.6,1.5)),(T,(.45,-1.45,.85))],[(0,(0,0,.18)),(T,(0,0,.08))],50,4.,T=T)
def t6():                                                       # biz dugumu iceri iter, yer kaybolur
    H=lambda u:sm(u/.30)*(1-sm((u-.62)/.26)); m=Makro(lambda x,u:.010+.26*H(u)*math.exp(-(x/.24)**2),lambda x,u:1.,n=40,t0=T*.22,sure=T*.72,rung=[]); n=len(dugum((0,0,0),1,1)); zd=lambda u:-.10-1.54*sm((u-.16)/.40); m.iplik(lambda u:dugum((0,0,zd(u)),.085,.17),36,T*.22,T*.72,m=n,ad=3)
    uc=lambda u:1.5-1.53*sm(u/.16) if u<.16 else (-.03-1.45*sm((u-.16)/.40) if u<.56 else -1.48+3.8*sm((u-.56)/.34)); st=duz('celik3',(.80,.80,.84),.15,Metallic=1.); ah=pbr('sap','wood_table',.6,(1.25,.8,.5),uv='obj'); e=bos('biz'); g=mesh('biz',*boru([V((0,0,1.9*k/20)) for k in range(21)],lambda t:.012+.050*t**.8,16),[st],par=e); mesh('sap',*boru([V((0,0,1.86+.95*k/20)) for k in range(21)],lambda t:.10+.085*math.sin(min(1,t*1.1)*math.pi)**.7,20),[ah],par=e); mesh('yuzuk',*boru([(0,0,1.80),(0,0,1.93)],.085,20),[duz('prc',(.7,.45,.15),.25,Metallic=1.)],par=e)
    kf(e,'location',[(T*.22+T*.72*k/40,(0.,.0,uc(k/40))) for k in range(41)],'LINEAR'); e.rotation_euler=rad(3,9,0)
    kamera([(0,(1.5,-2.3,1.25)),(T*.6,(.9,-1.7,.95)),(T,(-.5,-1.75,.80))],[(0,(0,0,.25)),(T*.6,(0,0,.0)),(T,(0,0,0))],46,4.,T=T)
def ic_kubbe(guc=1.):
    R=bos(yer=(0,0,-10.2)); R.scale=(10.,)*3; at=[i for i,f in enumerate(YUZ) if merkez(f).normalized().z>.80]; _,(B,S,I,IP)=siyahbeyaz(R,atla=at); dikisler(IP,I,R,-1,atla=at)
    alan((0,-1.5,-3.2),(0,3.5,-14),900*guc,2.5,(1,.70,.44)); alan((5,3,-5),(-3,2,-13),260*guc,2.,(.5,.70,1))
def t7():                                                       # iceriden: dikisin arkasi ve sarkan dugum
    m=Makro(lambda x,u:.012,lambda x,u:1.,n=0,ana=120,arka=.06,kav=False,uz=4.7); m.arka(); n=len(dugum((0,0,0),1,1)); m.iplik(lambda u:[(p[0]+.5*(p[2]+1.15)*.12*math.sin(u*7),p[1],p[2]) for p in dugum((0,-.02,-1.18),.10,.24)],20,0,T,m=n,ad=3); m.iplik(lambda u:[(0,0,-.30),(.01,0,-.5),(.0,-.01,-.75),(.01*math.sin(u*7),-.02,-.95),(.02*math.sin(u*7),-.02,-1.12)],20,0,T,m=5,r=.018); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name=='alt']; ic_kubbe(.8)
    spot((-1.8,-2.4,-3.2),(0,0,-.9),420,40,(1,.80,.56),.2); alan((2,1.6,-2.6),(0,0,-.8),40,.8,(.5,.72,1)); toz(90,kutu=((-1.6,1.6),(-2.2,.6),(-2.2,-.7)),r=.003,T=T,tohum=5); kamera([(0,(1.7,-2.4,-2.1)),(T,(-.3,-1.5,-1.55))],[(0,(0,0,-.75)),(T,(0,0,-.98))],42,4.,T=T)
exec(open('/home/user/Filmler/kanal4/ball1/sahne2.py').read())
import re
SAH={k:v for k,v in list(globals().items()) if callable(v) and re.fullmatch('[a-ht][0-9]+[bcd]?|k[1-4]b?|kap[AB]',k)}
if AD in SAH:
    SAH[AD]()
    if DEN and os.environ.get('PROVA'): ciz('pr_'+AD,T,384,216,S=3,sic=2,tek=[T*.06,T*.36,T*.66,T*.95])
    elif DEN and AD[:3]=='kap': ciz(AD,T,*[int(x) for x in os.environ.get('BOY','960,540,12').split(',')][:2],S=int(os.environ.get('BOY','960,540,12').split(',')[2]),sic=4,tek=TEK,th=int(os.environ.get('TH','0')))
    elif DEN: ciz(AD,T,640,360,S=8,sic=3,tek=TEK)
    else: K_=AD in('a3','a3b','a6','e3','e4','f1','k3','t7','t3','h3','b1c'); ciz(AD,T,1280,720,S=8 if AD=='h3' else 4 if K_ else 3,sic=3 if K_ else 2,th=int(os.environ.get('TH','0')))
