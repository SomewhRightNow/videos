# sahne2.py : vasiyet, insaat, sarsinti, halatlar (sahne.py icinden exec edilir)
def ic_isik(k):
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.data.type=='POINT': o.data.energy*=k
def altin(): return duz('altin',(.95,.62,.20),.24,Metallic=1.)
def mumdisk(ad,r,h,tohum=2):                                     # balmumu muhur: duzensiz kenar, basilmis orta, kabartma
    R_=random.Random(tohum); fz=[R_.uniform(0,6.28) for _ in range(4)]; N_=72; P_=[(0,.42),(.16,.50),(.30,.62),(.42,.46),(.56,.42),(.64,.46),(.70,.92),(.78,1.),(.88,.94),(.96,.66),(1.,.24),(.985,0)]
    def nk(u,z,a):
        k=1+(max(0,u-.55)/.45)*(.075*math.sin(3*a+fz[0])+.05*math.sin(5*a+fz[1])+.022*math.sin(9*a+fz[2])); zz=z+(.16*max(0,math.cos(6*a)) if .1<u<.4 else 0)+(.10*math.sin(4*a+fz[3]) if .66<u<.95 else 0); return (r*u*k*math.cos(a),r*u*k*math.sin(a),h*zz)
    V_=[(0,0,h*.55)]+[nk(u,z,2*math.pi*i/N_) for u,z in P_[1:] for i in range(N_)]; F_=[(0,1+i,1+(i+1)%N_) for i in range(N_)]+[(1+j*N_+i,1+(j+1)*N_+i,1+(j+1)*N_+(i+1)%N_,1+j*N_+(i+1)%N_) for j in range(len(P_)-2) for i in range(N_)]
    return mesh(ad,V_,F_,[duz('mum',(.30,.010,.010),.30,Subsurface_Weight=.15)])
def alev(x,y,z,b=None):
    if b is None: b=.027; z-=.006
    v,f=kure(1,18,16)[:2]; o=mesh('alev',[(p[0]*b*.36*(1-.62*max(0,p[2])),p[1]*b*.36*(1-.62*max(0,p[2])),p[2]*b+max(0,p[2])**2*b*.6) for p in v],f,[parla('alev',(1,.44,.11),15.)]); o.location=(x,y,z); R=random.Random(3)
    l=nokta(x,y,z+.03,9.,(1,.52,.20),.03)
    for f_ in range(0,int(T*RF)+3): o.scale=(1+R.uniform(-.1,.1),1+R.uniform(-.1,.1),1+R.uniform(-.14,.22)); o.keyframe_insert('scale',frame=f_); l.data.energy=9*R.uniform(.82,1.15); l.data.keyframe_insert('energy',frame=f_)
    return o,l
def kagit(x,y,z,rot,w=.21,h=.297,kiv=.012,muhur=True,tohum=1,satir=17):
    n=18; vs=[];uv=[]
    for j in range(n+1):
        for i in range(n+1): u,v=i/n,j/n; vs.append(((u-.5)*w,(v-.5)*h,kiv*(math.sin(u*3.1+tohum)*.4+math.cos(v*4.+tohum*2)*.35)+.010*abs((v*3)%1-.5)*2+.012)); uv.append((u,v))
    m=bpy.data.materials.new('kagit'); m.use_nodes=True; nt=m.node_tree; b=bs(m); im=bpy.data.images.new('kg',420,594); a=np.ones((594,420,4),np.float32); a[...,:3]=(.80,.72,.56); R=np.random.default_rng(tohum); a[...,:3]*=(1-.10*R.random((594,420,1)))
    for s in range(satir):                                       # okunmayan satirlar: gercek belge degil
        y0=500-s*24; k=46
        while k<360: d=int(R.integers(8,34)); a[y0:y0+3,k:min(k+d,372),:3]*=.35; k+=d+int(R.integers(5,10))
    im.pixels.foreach_set(a.ravel()); im.pack(); t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.9
    o=mesh('kagit',vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],[m],uv); o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(rot))
    if muhur: q=mumdisk('muhur',.0205,.0052,tohum); q.parent=o; q.location=(.055,-.105,.020)
    return o
def calisma(isik=1.,hd=.18):                                    # calisma odasi masasi: z=0 masa ustu
    basla('approaching_storm',.05*isik); m=masa('dark_paneled_wood',0.,1.7,(1.5,1.15,.85),3.2) if False else None; w=pbr('mw','herringbone_parquet',2.4,(.62,.45,.33),nor=.6,uv='obj',puruz=.30); mesh('masa',[(-1.6,-1.,0),(1.6,-1.,0),(1.6,1.0,0),(-1.6,1.0,0)],[(0,1,2,3)],[w]); kutu(0,1.9,1.0,6,.05,5,pbr('dv','dark_paneled_wood',.9,(.9,.72,.55),uv='obj')); koy('book_encyclopedia_set_01',-.62,.55,0.,.25,12); koy('GothicCabinet_01',.95,1.55,-.9,2.2,0); yansimasiz(alan((-1.4,.6,1.7),(0,0,0),14,.7,(.55,.72,1.)))
def c1():                                                       # vasiyet masada, mum
    calisma(); kagit(.02,-.06,0,-9); kagit(.27,.10,0,17,tohum=5,muhur=False); koy('brass_goblets',-.42,.22,0.,.13); halka([(.035,0),(.032,.02),(.012,.03),(.012,.13),(.016,.14)],24,0,altin(),'mumluk',smooth=True).location=(-.22,.16,0); halka([(.0105,.13),(.010,.20)],16,0,duz('mum2',(.86,.80,.66),.5,Subsurface_Weight=.4),'mumg',smooth=True).location=(-.22,.16,0); alev(-.22,.16,.228); alan((.7,-.8,.9),(0,0,0),7,.5,(1,.74,.48)); cam([(0,(.42,-.78,.42)),(T,(.16,-.50,.30))],[(0,(-.03,.04,.05)),(T,(-.01,-.02,.03))],mm=42,f=2.4,sars=.5); bitir(1.)
def c2():                                                       # gemi kazasindan kurtulus: su altinda batan silindir sapka
    basla(None); gok((.001,.010,.016),(.010,.07,.09),.6); d=deniz(0.,z=0.,olcek=.9,boy=24,tekrar=3); akit(d.modifiers['o'],'time',0.,1.); d.location=(-36,-36,0); b=bs(d.data.materials[0]); b.inputs['Transmission Weight'].default_value=0.
    for l in b.inputs['Base Color'].links: d.data.materials[0].node_tree.links.remove(l)
    b.inputs['Base Color'].default_value=(.02,.12,.14,1); b.inputs['Emission Color'].default_value=(.06,.42,.48,1); b.inputs['Emission Strength'].default_value=.10
    k=duz('sapkam',(.018,.018,.022),.42); e=bpy.data.objects.new('sapka',None); bpy.context.scene.collection.objects.link(e); o=halka([(.62,.0),(.63,.03),(.36,.05),(.34,.1),(.335,.45),(.37,.80),(.36,.83)],48,0,k,'spk',smooth=True); o.parent=e; o=halka([(.345,.09),(.342,.20)],48,0,duz('kur',(.10,.02,.02),.6),'kur',kapak=False); o.parent=e
    for t,z,rx,ry in ((0,-1.,28,10),(T*.5,-2.1,62,-22),(T,-3.4,105,14)): e.location=(.2*math.sin(t),0,z); e.rotation_euler=(math.radians(rx),math.radians(ry),t*.25); e.keyframe_insert('location',frame=t*RF); e.keyframe_insert('rotation_euler',frame=t*RF)
    R=random.Random(5); bm=duz('kab',(.5,.8,.85),.05,Transmission_Weight=.6,IOR=1.1); B=mesh('kab',*kure(.03,10,8)[:2],[bm]); B.location=(0,0,9)
    for i in range(110):
        q=B.copy(); bpy.context.scene.collection.objects.link(q); q.scale=(R.uniform(.3,1.5),)*3; x,y,z=R.gauss(0,1.1),R.gauss(.3,1.),R.uniform(-5.5,-.5); q.location=(x,y,z); q.keyframe_insert('location',frame=0); q.location=(x+R.uniform(-.3,.3),y,min(-.1,z+R.uniform(1.2,2.8))); q.keyframe_insert('location',frame=T*RF); dogrusal(q)
    alan((3,6,3),(0,0,-3),2600,4,(.55,.95,1.)); alan((-4,-4,-1),(0,0,-2.5),220,3,(.5,.85,.95)); cam([(0,(1.2,-5.6,-3.6)),(T,(.4,-4.8,-5.0))],[(0,(0,0,-1.2)),(T,(0,0,-2.6))],mm=30); bitir(.9)
def sikke(m,x,y,z,s): v,f=halka([(.0105,0),(.0110,.0004),(.0110,.0016),(.0105,.002)],28,0,m,'sikke',smooth=False),0; return v
def c3(kac=False):                                              # 400.000 frank: altin istifleri buyur (kac: masadan kayip gider)
    calisma(); m=altin(); S=sikke(m,0,0,0,0); S.location=(0,0,-1); s=bpy.context.scene.collection.objects; R=random.Random(2); t0=.2; dt=(T*.62)/8; ust=[]
    for a in range(9):
        for b in range(4):
            n=int(14+11*math.exp(-((a-4)**2+(b-1.5)**2*2.)/9)*2.2); e=bpy.data.objects.new('ist',None); s.link(e); e.location=((a-4)*.030+R.uniform(-.002,.002),(b-1.)*.031+R.uniform(-.002,.002),0); tt=t0+(a*.8+b*.5)*dt*.62
            for k in range(n):
                q=S.copy(); s.link(q); q.parent=e; q.location=(R.uniform(-.0009,.0009),R.uniform(-.0009,.0009),k*.0021); q.rotation_euler=(0,0,R.random()*6)
            if not kac:
                for t,z in ((0,.55),(tt,.55),(tt+.32,0),(tt+.40,.004),(tt+.48,0)): e.location.z=z; e.keyframe_insert('location',frame=t*RF)
            else:
                t1=T*.42+a*.05
                for t,x in ((0,0),(t1,0),(t1+1.1,1.5)): e.location.x=(a-4)*.030+x; e.keyframe_insert('location',frame=t*RF)
    kagit(-.30,.10,0,14); kagit(-.33,-.13,0,-6,tohum=9,muhur=False); alev(.33,.22,.215); halka([(.035,0),(.032,.02),(.012,.03),(.012,.13),(.016,.14),(.0105,.14),(.010,.19)],24,0,m,'mumluk',smooth=True).location=(.33,.22,0); alan((-.6,-.7,.7),(0,0,0),7.,.4,(1,.78,.52)); alan((.8,-.3,.5),(0,0,0),3.,.3,(1,.65,.35))
    if kac: cam([(0,(-.05,-.46,.20)),(T,(.02,-.52,.24))],[(0,(0,0,.03)),(T,(.03,0,.03))],mm=36,f=3.2)
    else: cam([(0,(.30,-.42,.13)),(T,(-.12,-.44,.20))],[(0,(.02,0,.03)),(T,(0,0,.03))],mm=38,f=3.)
    bitir(1.05)
def c4(): c3(True)
def c5():                                                       # avukatin mektuplari ust uste duser
    calisma(); z=duz('zarf',(.74,.66,.50),.85); mm=duz('mumz',(.34,.012,.012),.28); R=random.Random(8); n=7
    for i in range(n):
        e=kutu(0,0,0,.24,.13,.006,z,'zarf',pah=.002); v=[(-.12,.065,.0035),(.12,.065,.0035),(0,-.012,.0055)]; k=mesh('kpk',v,[(0,2,1)],[duz('zrf2',(.68,.60,.45),.85)]); k.parent=e; q=mesh('mz',[(p[0]*.013,p[1]*.013,p[2]*.004+.007) for p in kure(1,20,8)[0]],kure(1,20,8)[1],[mm]); q.parent=e; t=.25+i*(T*.72)/n; x,y,r=R.uniform(-.07,.09),R.uniform(-.07,.05),R.uniform(-28,28)
        for tt,zz,rr in ((0,.75,r+50),(t,.75,r+50),(t+.34,.006+i*.0075,r),(t+.42,.012+i*.0075,r),(t+.5,.006+i*.0075,r)): e.location=(x+(zz>.3)*.25,y,zz); e.rotation_euler=(math.radians(18) if zz>.3 else 0,0,math.radians(rr)); e.keyframe_insert('location',frame=tt*RF); e.keyframe_insert('rotation_euler',frame=tt*RF)
    alev(-.27,.18,.228); halka([(.035,0),(.032,.02),(.012,.03),(.012,.13),(.016,.14),(.0105,.14),(.010,.20)],24,0,altin(),'mumluk',smooth=True).location=(-.27,.18,0); alan((.6,-.7,.8),(0,0,0),8,.4,(1,.76,.5)); cam([(0,(.34,-.62,.40)),(T,(.14,-.50,.34))],[(0,(0,.02,.03)),(T,(0,0,.03))],mm=36,f=2.8); bitir(1.05)
def d1():                                                       # 1904 takvimi: 366 tas, 17'si yanar
    basla(None); gok((.004,.008,.012),(.03,.05,.07),.5); K=pbr('tk','rough_block_wall',.8,(.75,.78,.82),nor=1.,uv='obj',puruz=.55); Y=parla('yn',(1,.50,.16),7.,(.8,.4,.1)); AY=[31,29,31,30,31,30,31,31,30,31,30,31]; R=random.Random(1904); G=[(a,g) for a in range(12) for g in range(AY[a])]; sez=[x for x in G if 4<=x[0]<=9]; S=sorted(R.sample(sez,17)); t0=float(os.environ.get('T17','3.9')); dt=float(os.environ.get('D17','.17')); r2=random.Random(3)
    for a,g in G:
        x,z=(g-15)*.62,(5.5-a)*.66; o=kutu(x,r2.uniform(-.05,.05),z,.56,.34,.60,K,'g',pah=.03)
        if (a,g) in S:
            i=S.index((a,g)); y=kutu(x,-.02,z,.565,.40,.605,Y,'y',pah=.03); gos(y,t0+i*dt); l=nokta(x,-.7,z,0,(1,.5,.2),.1); 
            for t,v in ((0,0),(t0+i*dt-.01,0),(t0+i*dt+.12,26),(t0+i*dt+.5,14)): l.data.energy=v; l.data.keyframe_insert('energy',frame=t*RF)
            for t,yy in ((0,-.02),(t0+i*dt,-.02),(t0+i*dt+.18,-.34),(t0+i*dt+.5,-.24)): y.location.y=yy; y.keyframe_insert('location',frame=t*RF)
    alan((-9,-9,8),(0,0,0),1500,4,(.60,.76,1.)); alan((10,-5,-4),(2,0,0),260,3,(1,.7,.45)); cam([(0,(-7.6,-7.2,2.9)),(T*.8,(1.6,-17.5,.8)),(T,(2.0,-18.,.7))],[(0,(-3.6,0,1.)),(T*.8,(.1,0,-.1)),(T,(.1,0,-.1))],mm=32); bitir(.85)
def adamlar(L,ad_='ayakta',ol=1.):
    for x,y,z,r in L: kisi(ad_,(x,y,z),r,ol)
def kayik(x,y,z,rot,b=5.5):
    n,m=20,10; vs=[]
    for i in range(n+1):
        u=i/n*2-1; w=.9*max(.02,1-abs(u)**2.6)**.6; h=.62+.35*u*u
        for j in range(m+1): a=math.pi*j/m; vs.append((u*b/2,w*math.cos(a),h-(h+.05)*math.sin(a)**.65))
    o=mesh('kayik',vs,[(i*(m+1)+j,i*(m+1)+j+1,(i+1)*(m+1)+j+1,(i+1)*(m+1)+j) for i in range(n) for j in range(m)],[pbr('kyk','weathered_planks',.55,(.75,.85,.95),uv='obj',puruz=.5)]); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.07; w=duz('otk',(.22,.14,.08),.7)
    for u in (-1.2,0,1.2): p=kutu(u,0,.38,.28,1.55,.05,w); p.parent=o
    o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(rot))
    for f in range(0,int(T*RF)+3): t=f/RF; o.location.z=z+.38*math.sin(t*1.5)+.15*math.sin(t*2.7+1); o.rotation_euler=(.13*math.sin(t*1.5+.8),.10*math.sin(t*1.9),math.radians(rot)+.05*math.sin(t)); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    return o
def d2():                                                       # kayaya cikis: kayik + uc isci
    acik_deniz(-.2,1.9,1.,(15000.,18000.),1.); kaya(0,8,4.4); adamlar([(-1.2,-1.6,1.55,25),(1.1,-2.2,1.35,-30)]); kayik(5.2,-6.8,-.55,35); kutu(2.4,-1.2,1.75,.9,.6,.5,pbr('blk','rough_block_wall',.8,(1.2,1.15,1.05),uv='obj'),pah=.03,rot=20); cam([(0,(9.,-15,3.)),(T,(4.5,-14,3.8))],[(0,(1.8,-3,1.4)),(T,(1.2,-2.4,1.7))],mm=32); bitir(.5)
def yukselen(L,ust=True):
    """kule govdesi L=[(t,z)] boyunca tas tas yukselir (golgelendiricide seffaf kesim)"""
    m=bpy.data.materials['tas']; nt=m.node_tree; N=nt.nodes.new; K=nt.links.new; ou=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); b=bs(m); g=N('ShaderNodeNewGeometry'); s=N('ShaderNodeSeparateXYZ'); K(g.outputs['Position'],s.inputs[0]); br=next(n for n in nt.nodes if n.type=='TEX_BRICK'); wn=N('ShaderNodeTexWhiteNoise'); uv=N('ShaderNodeUVMap'); uv.uv_map='uv'; mp=N('ShaderNodeVectorMath'); mp.operation='MULTIPLY'; mp.inputs[1].default_value=(1/.95,1/.42,1); K(uv.outputs[0],mp.inputs[0]); fl=N('ShaderNodeVectorMath'); fl.operation='FLOOR'; K(mp.outputs[0],fl.inputs[0]); K(fl.outputs[0],wn.inputs['Vector']); a=N('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.9; K(wn.outputs['Value'],a.inputs[0]); K(s.outputs['Z'],a.inputs[2]); c=N('ShaderNodeMath'); c.operation='GREATER_THAN'; K(a.outputs[0],c.inputs[0]); tr=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); K(c.outputs[0],mx.inputs[0]); K(b.outputs[0],mx.inputs[1]); K(tr.outputs[0],mx.inputs[2]); K(mx.outputs[0],ou.inputs['Surface'])
    for t,z in L: c.inputs[1].default_value=z; c.inputs[1].keyframe_insert('default_value',frame=t*RF)
    UST=[o for o in bpy.data.objects if o.type=='MESH' and o.location.z>=0 and max((o.matrix_world@V(v)).z for v in o.bound_box)>ZT-.1 and o.name.split('.')[0] in ('k','kor','sac','fo1','fo2','fo3','lamba')]
    for o in UST:
        if ust: gos(o,L[-1][0]-.1)
        else: o.hide_render=True
def hayalet(z0,z1,n=8,renk=(1,.55,.20),g=5.,ek=0.):            # planin isikli cizgisi
    m=parla('hay',renk,g); 
    for z in np.linspace(z0,z1,n): v,f=boru([((Rd(z)+ek)*math.sin(a),-(Rd(z)+ek)*math.cos(a),z) for a in np.linspace(math.pi/8,2*math.pi+math.pi/8,9)],.035,5,False); mesh('hy',v,f,[m])
    for k in range(8): a=math.pi/8+k*math.pi/4; v,f=boru([((Rd(z)+ek)*math.sin(a),-(Rd(z)+ek)*math.cos(a),z) for z in np.linspace(z0,z1,24)],.035,5); mesh('hy',v,f,[m])
def ayak(o_=.62,L=None):
    B=bpy.data.objects['sahanlik']
    U=bpy.data.objects.get('ustz')                                # tas kaplama da ayakla birlikte daralir
    if L is None:
        B.scale=(o_,o_*.92,1)
        if U: U.scale=(o_,o_,1)
    else:
        for t,k in L:
            B.scale=(k,k*.92,1); B.keyframe_insert('scale',frame=t*RF)
            if U: U.scale=(k,k,1); U.keyframe_insert('scale',frame=t*RF)
    return B
def insaat(kapi=False,**k): firtina(kesik=None,kapi=kapi,ic=False,dalga=False,**k); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('kucuk')]; kaya(4.4,11.,7.,5)
def d3():                                                       # ikinci yil: govdenin yuzde alti + hayalet kule
    insaat(dolcek=2.); ayak(.62); yukselen([(0,8.9),(T*.25,9.1),(T*.9,11.4)],ust=False); hayalet(11.6,30.4,9); cam([(0,(-15,-20,10.5)),(T,(-18,-29,15.))],[(0,(0,0,11.)),(T,(0,0,17.5))],mm=30); bitir(.5)
def d4():                                                       # 7 yil: kule yukselir
    insaat(dolcek=2.6,den=(0.,1.6)); ayak(.62); yukselen([(0,10.6),(T*.80,37.)]); w=bpy.context.scene.world.node_tree; mp=next(n for n in w.nodes if n.type=='MAPPING'); mp.inputs['Location'].default_value=(0,0,0); mp.inputs['Location'].keyframe_insert('default_value',frame=0); mp.inputs['Location'].default_value=(1.6,.9,0); mp.inputs['Location'].keyframe_insert('default_value',frame=T*RF)
    cam([(0,(12,-21,10.)),(T*.5,(2,-29,16.)),(T,(-13,-45,21.))],[(0,(0,0,12.)),(T*.5,(0,0,17.)),(T,(0,0,22.5))],mm=30); bitir(.45)
def d6():                                                       # zamandan calmak: ayak daralir
    insaat(dolcek=2.,su_=False); B=ayak(L=[(0,1.),(T*.42,1.),(T*.62,.62),(T,.62)]); [setattr(o,'hide_render',False) for o in ()]; yukselen([(0,40.),(T,40.)],ust=False); [o.__setattr__('hide_render',False) for o in bpy.data.objects if o.name.split('.')[0] in ('kor','sac','fo1','fo2','fo3','lamba')]
    m=parla('hay2',(1,.42,.12),7.)
    for z,r in ((8.95,8.65),(7.7,8.8),(4.,8.95)): v,f=boru([(r*math.sin(a),-r*.92*math.cos(a),z) for a in np.linspace(0,2*math.pi,73)],.045,5,False); mesh('hy2',v,f,[m])
    d=deniz(0.,z=2.2,olcek=1.6); cam([(0,(-12,-17,13.5)),(T,(-7.5,-18.5,12.))],[(0,(0,-1,8.6)),(T,(0,-1,8.6))],mm=30); bitir(.5)
def isin(z=ZT+3.1,n=3,uz=95.,ac=2.6,renk=(1,.42,.24),g=.55,devir=.10):
    e=bpy.data.objects.new('isin',None); bpy.context.scene.collection.objects.link(e); e.location=(0,0,z); m=bpy.data.materials.new('isn'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; K=nt.links.new; ou=N('ShaderNodeOutputMaterial'); em=N('ShaderNodeEmission'); em.inputs[0].default_value=(*renk,1); tr=N('ShaderNodeBsdfTransparent'); ad_=N('ShaderNodeAddShader'); K(em.outputs[0],ad_.inputs[0]); K(tr.outputs[0],ad_.inputs[1]); K(ad_.outputs[0],ou.inputs[0]); uv=N('ShaderNodeUVMap'); uv.uv_map='uv'; s=N('ShaderNodeSeparateXYZ'); K(uv.outputs[0],s.inputs[0]); p=N('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=1.7; iv=N('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1.; K(s.outputs[0],iv.inputs[1]); K(iv.outputs[0],p.inputs[0]); lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; f2=N('ShaderNodeMath'); f2.operation='SUBTRACT'; f2.inputs[0].default_value=1.; K(lw.outputs['Facing'],f2.inputs[1]); f3=N('ShaderNodeMath'); f3.operation='POWER'; f3.inputs[1].default_value=2.2; K(f2.outputs[0],f3.inputs[0]); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; K(p.outputs[0],mu.inputs[0]); K(f3.outputs[0],mu.inputs[1]); m2=N('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=g; K(mu.outputs[0],m2.inputs[0]); K(m2.outputs[0],em.inputs[1])
    for i in range(n):
        A_=2*math.pi*i/n; vs=[];uv_=[];k=24
        for u in (0.,.12,.3,.6,1.):
            r=.35+u*uz*math.tan(math.radians(ac)); 
            for j in range(k+1): q=2*math.pi*j/k; p0=(1.8+u*uz,r*math.cos(q),r*math.sin(q)); vs.append((p0[0]*math.cos(A_)-p0[1]*math.sin(A_),p0[0]*math.sin(A_)+p0[1]*math.cos(A_),p0[2])); uv_.append((u,j/k))
        o=mesh('isn',vs,[(a*(k+1)+j,a*(k+1)+j+1,(a+1)*(k+1)+j+1,(a+1)*(k+1)+j) for a in range(4) for j in range(k)],[m],uv_); o.parent=e; o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False
    e.rotation_euler=(0,0,.4); e.keyframe_insert('rotation_euler',frame=0); e.rotation_euler=(0,0,.4+T*2*math.pi*devir); e.keyframe_insert('rotation_euler',frame=T*RF); dogrusal(e); return e
def e1():                                                       # 15 Ekim 1911: lamba yanar
    firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=.9,den=(0.,1.),on=5000.,arka=5000.,gokg=.0); gok((.010,.018,.036),(.17,.095,.085),.6); ayak(.62); kaya(4.4,11.,7.,5); e=isin(g=.8); t0=T*.22; L=bpy.data.materials['isik'].node_tree.nodes; b=next(n for n in L if n.type=='BSDF_PRINCIPLED')
    for t,v in ((0,0.),(t0,0.),(t0+.12,60.),(t0+.3,20.),(t0+.5,90.)): b.inputs['Emission Strength'].default_value=v; b.inputs['Emission Strength'].keyframe_insert('default_value',frame=t*RF)
    m=bpy.data.materials['isn'].node_tree; mu=[n for n in m.nodes if n.type=='MATH' and n.operation=='MULTIPLY'][-1]
    for t,v in ((0,0.),(t0+.2,0.),(t0+1.1,.8)): mu.inputs[1].default_value=v; mu.inputs[1].keyframe_insert('default_value',frame=t*RF)
    l=nokta(0,0,ZT+3.1,0,(1,.45,.25),.3); 
    for t,v in ((0,0),(t0,0),(t0+.5,9000)): l.data.energy=v; l.data.keyframe_insert('energy',frame=t*RF)
    cam([(0,(-24,-34,8.)),(T,(-13,-47,13.))],[(0,(0,0,24.)),(T,(0,0,23.))],mm=32); bitir(.9)
def mercek(y=0.):                                               # Fresnel mercek (cam halkalar) z=0 taban
    c=duz('cm',(.86,.97,.93),.02,Transmission_Weight=1.,IOR=1.5); L=[]; pr=[(1.0,.0,.10)]
    for i in range(-9,10):
        if i==0: continue
        z=1.15+i*.115; k=abs(i)/9; r=.62*(1-.30*k**2); d=.10+.03*k; s=1 if i>0 else -1; L.append(halka([(r,z-.050),(r+d,z-.050+ (.05 if s<0 else 0)),(r+d*.55,z+.050),(r,z+.050),(r,z-.050)],56,0,c,'hal',kapak=False,smooth=False))
    v=[];f=[]; n=56
    L.append(halka([(.60,1.08),(.70,1.08),(.76,1.15),(.70,1.22),(.60,1.22),(.60,1.08)],n,0,c,'orta',kapak=False)); br=duz('pir',(.80,.55,.20),.22,Metallic=1.)
    for a in np.linspace(0,2*math.pi,9)[:-1]: p,f=boru([((.79-.24*((z-1.15)/1.08)**2)*math.cos(a),(.79-.24*((z-1.15)/1.08)**2)*math.sin(a),z) for z in np.linspace(.07,2.23,14)],.016,6); L.append(mesh('cer',p,f,[br]))
    L.append(halka([(.57,-.30),(.57,.0),(.80,.04),(.80,.07),(.5,.07)],48,0,br,'tab')); L.append(halka([(.42,2.20),(.44,2.27),(.2,2.36),(.05,2.4)],40,0,br,'tac',smooth=True)); q=mesh('fitil',*kure(.10,16,12)[:2],[parla('ftl',(1,.62,.28),70.)]); q.location=(0,0,1.15); L.append(q); return L
def e3(yakin=False):                                                       # civa banyosu, sarsinti
    basla('approaching_storm',.10,arka=0.); halka([(3.4,-1.),(3.4,3.2)],40,0,pbr('ov','rough_block_wall',.42,(1.25,1.15,1.0),nor=1.1,uv='obj',puruz=.7),'duvar',smooth=True); g=duz('dok',(.05,.055,.06),.45,Metallic=.8); halka([(1.10,-.55),(1.10,-.18),(1.06,-.16),(1.04,-.18),(1.04,-.36),(.60,-.36),(.60,-.18),(.56,-.16),(.52,-.18),(.52,-.55)],72,0,g,'tekne',smooth=True); L=mercek(); e=bpy.data.objects.new('mrc',None); bpy.context.scene.collection.objects.link(e)
    for o in L: o.parent=e
    n,k=180,14; h=duz('civa',(.80,.80,.82),.035,Metallic=1.); 
    def F(t):
        am=.062 if yakin else .008+.012*min(1,max(0,(t-T*.6)/(T*.3))); P=np.empty(((n+1)*(k+1),3)); a=np.linspace(0,2*np.pi,n+1)[:,None]; r=np.linspace(.605,1.035,k+1)[None]; z=-.235+am*(np.sin(a-t*5.2)*(r-.55)*1.5+.35*np.sin(3*a+t*7)*np.cos(r*9)+.25*np.sin(7*a-t*9+r*12)); P[:,0]=(r*np.cos(a)).ravel(); P[:,1]=(r*np.sin(a)).ravel(); P[:,2]=np.broadcast_to(z,(n+1,k+1)).ravel(); return P
    o=mesh('civa',[tuple(x) for x in F(0)],[(i*(k+1)+j,(i+1)*(k+1)+j,(i+1)*(k+1)+j+1,i*(k+1)+j+1) for i in range(n) for j in range(k)],[h]); N_=int(T*RF)+2; anahtar(o,lambda u:F(u*N_/RF),N_,N_/RF); R=random.Random(6); D=mesh('dam',*kure(1,16,12)[:2],[h]); D.location=(0,0,-9)
    for i in range(0):                                          # damlalar civa.py'de (24 fps) cizilir
        q=D.copy(); bpy.context.scene.collection.objects.link(q); s=R.uniform(.006,.026); q.scale=(s,s,s*.8); a=R.uniform(-2.4,-.7); t0=(T*.05+R.random()*T*.8) if yakin else (T*.80+R.random()*T*.3); vx=R.uniform(.35,1.0); vz=R.uniform(.5,1.5)
        for f in range(0,int(T*RF)+3):
            t=f/RF-t0; r=1.05+vx*max(0,t)*.8; z=-.17+vz*max(0,t)-4.9*max(0,t)**2; z=max(z,-.975); q.location=(r*math.cos(a),r*math.sin(a),z if t>0 else -9); q.keyframe_insert('location',frame=f)
        dogrusal(q)
    z=pbr('zm','medieval_blocks_05',.55,(1.25,1.15,1.05),nor=1.3,uv='obj',puruz=.28); mesh('zem',[(-5,-5,-.99),(5,-5,-.99),(5,5,-.99),(-5,5,-.99)],[(0,1,2,3)],[z]); halka([(.42,-1.),(.42,-.5),(1.0,-.5)],24,0,g,'ayk')
    pen=parla('pen',(.42,.62,.80),1.5); cer=duz('cer',(.10,.055,.03),.5)      # firtinaya bakan pencereler: arka plan bos kalmasin
    for a_ in (-62,-20,22,64,150,-140):
        v=math.radians(a_); X_=3.30*math.sin(v); Y_=3.30*math.cos(v); w_=bpy.data.objects.new('pnc',None); bpy.context.scene.collection.objects.link(w_); w_.location=(X_,Y_,1.45); w_.rotation_euler=(0,0,-v)
        for o_ in [kutu(0,0,0,.92,.03,1.5,pen)]+[kutu(x_,-.05,z_,b_,.07,h_,cer,pah=.008) for x_,z_,b_,h_ in ((0,0,.05,1.5),(0,.2,.92,.05),(-.48,0,.09,1.62),(.48,0,.09,1.62),(0,.78,1.05,.09),(0,-.78,1.12,.12))]: o_.parent=w_
    nokta(-2.1,1.6,.9,34,(1,.58,.26),.08); nokta(2.0,1.2,.3,26,(1,.58,.26),.08); koy('Lantern_01',-2.1,1.6,-1.,.42)
    e.rotation_euler=(0,0,0)
    for f in range(0,int(T*RF)+3): t=f/RF; k_=1. if yakin else .0; e.rotation_euler=(.018*k_*math.sin(t*23),.018*k_*math.sin(t*19+1),t*(.9 if yakin else .32)); e.keyframe_insert('rotation_euler',frame=f)
    nokta(0,0,1.15,120,(1,.66,.34),.10); alan((-1.9,-1.7,2.3),(0,0,0),150,1.1,(.55,.72,1.)); alan((1.8,1.5,1.9),(0,0,0),110,1.,(.6,.78,1.)); cam([(0,(-1.05,-2.25,.62)),(T,(-.25,-2.45,.50))],[(0,(-.05,-.95,-.36)),(T,(.12,-1.05,-.46))],mm=26,f=4.,sars=5.) if yakin else cam([(0,(1.35,-2.72,1.42)),(T*.4,(.8,-2.3,.75)),(T,(.35,-1.85,.42))],[(0,(0,0,.9)),(T*.4,(.1,-.4,.1)),(T,(.08,-.75,-.22))],mm=32,f=4.,sars=3.2); bitir(.8)
def e4():                                                       # fener odasinin cami patlar (agir cekim)
    basla(None); gok((.012,.02,.035),(.10,.15,.20),.8); L=mercek(); [setattr(o.location,'z',o.location.z+.2) for o in L]; g=duz('dik',(.16,.03,.02),.4,Metallic=.4); c=duz('cm2',(.80,.93,.97),.06,Transmission_Weight=.45,IOR=1.45); r=2.1; n=12; R=random.Random(4); t0=T*.18
    for i in range(n):
        a=2*math.pi*(i+.5)/n
        if i not in (7,8,9): kutu(r*math.cos(a+math.pi/n),r*math.sin(a+math.pi/n),1.4,.09,.09,3.2,g)
        if i in (1,2,3,4): continue
    halka([(2.2,-.3),(2.2,.05)],48,0,g,'alt'); halka([(2.25,2.95),(1.9,3.3),(.6,4.)],48,0,g,'cati',kapak=False); z=pbr('zm','concrete_floor_worn_001',.8,(.5,.5,.52),uv='obj',puruz=.3); mesh('zem',[(-3,-3,-.2),(3,-3,-.2),(3,3,-.2),(-3,3,-.2)],[(0,1,2,3)],[z])
    for w in (1,2,3,4):                                         # kirilan camlar (+Y tarafi, dalga yonu)
        a=2*math.pi*(w+.5)/n; ex=np.array([-math.sin(a),math.cos(a),0]); ez=np.array([0,0,1.]); O_=np.array([r*math.cos(a)*.99,r*math.sin(a)*.99,1.45]); ic=-np.array([math.cos(a),math.sin(a),0]); P=[(R.uniform(-.5,.5),R.uniform(-1.45,1.45)) for _ in range(46)]+[(-.52,-1.5),(.52,-1.5),(-.52,1.5),(.52,1.5),(0,1.5),(0,-1.5),(-.52,0),(.52,0)]
        from mathutils.geometry import delaunay_2d_cdt; vv,_,ff=delaunay_2d_cdt([V(p) for p in P],[],[],0,1e-5)[:3]
        for f in ff:
            pt=np.array([vv[k] for k in f]); m0=pt.mean(0); q=[tuple(ex*(p[0]-m0[0])+ez*(p[1]-m0[1])) for p in pt]; k=len(q); q2=[tuple(np.array(x)+ic*.012) for x in q]; o=mesh('cam',q+q2,[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(j,(j+1)%k,(j+1)%k+k,j+k) for j in range(k)],[c],smooth=False); p0=O_+ex*m0[0]+ez*m0[1]; d=math.hypot(*m0); v0=ic*R.uniform(1.2,3.4)*(1.3-.5*d)+ex*(m0[0]*1.2+R.gauss(0,.3))+ez*(m0[1]*.6+R.uniform(.0,.9)); w0=[R.gauss(0,2.2) for _ in range(3)]
            for fr in range(0,int(T*RF)+3): t=max(0,fr/RF-t0-d*.10)*.15; o.location=tuple(p0+v0*t+np.array([0,0,-4.9*t*t*.7])); o.rotation_euler=tuple(x*t for x in w0); o.keyframe_insert('location',frame=fr); o.keyframe_insert('rotation_euler',frame=fr)
            dogrusal(o)
    nokta(0,0,1.35,160,(1,.62,.30),.12); alan((0,6,3),(0,0,1.4),1300,4,(.55,.75,1.)).visible_camera=False; alan((-3,-4,3.5),(0,0,1),60,1.5,(.6,.78,1.)); cam([(0,(-1.7,-3.4,1.5)),(T,(-.9,-3.0,1.2))],[(0,(0,.6,1.45)),(T,(0,.5,1.35))],mm=24,sars=2.2); bitir(.5)
def e5():                                                       # dipte catlak: tasin icine giren ince, koseli yarik (serit: kirik kenar + siyah ic)
    firtina(kesik=None,dalga=False,ic=False,kapi=False,su_=False,on=0.,arka=0.); R=random.Random(21); ic_=duz('ctl',(.0015,.0015,.002),1.); ke=pbr('ctk','seaside_rock',.12,(.95,.92,.88),nor=1.2,uv='obj',puruz=.95); zz=-Rd(10)*math.cos(math.pi/8); t0=T*.10
    ck=math.cos(math.pi/8); yuz=lambda px,pz,o:(px,-(Rd(9)+(Rd(12)-Rd(9))*(pz-9)/3)*ck-o,pz)      # duvarin gercek yuzu (9-12 m arasi duz)
    def dal(x,z,a,n,gen,t1,sur):
        P=[(x,z)]; a0=a
        for i in range(n):
            a=.45*a+.55*a0+R.choice((-1,1))*R.uniform(.25,.95); a=max(-1.35,min(1.35,a)); l=R.uniform(.035,.115); x+=math.sin(a)*l; z+=math.cos(a)*l; P.append((x,z))
        m=len(P); W_=[gen*(1-i/(m-1))**.7*R.uniform(.55,1.35) for i in range(m)]; J=[[R.uniform(.5,1.6) for _ in range(m)] for _ in range(4)]
        def serit(ad,mat,ek,o_,ja,jb):
            def F(u):
                t=u*N_/RF; L=[]
                for i,(px,pz) in enumerate(P):
                    p0,p1=P[max(i-1,0)],P[min(i+1,m-1)]; dx,dz=p1[0]-p0[0],p1[1]-p0[1]; h=math.hypot(dx,dz) or 1; nx,nz=dz/h,-dx/h; k=min(1,max(0,(t-t1-sur*i/m)/.28)); k=k*k*(3-2*k); w=W_[i]*k; e_=ek*k*(1-i/m*.7)
                    a_=w*.5+e_*J[ja][i]; b_=w*.5+e_*J[jb][i]; L+=[yuz(px-nx*a_,pz-nz*a_,o_),yuz(px+nx*b_,pz+nz*b_,o_)]
                return np.array(L)
            o=mesh(ad,[tuple(v) for v in F(1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(m-1)],[mat]); anahtar(o,F,N_,N_/RF)
        serit('kenar',ke,.013 if gen>.03 else .0045,.004,0,1); serit('yarik',ic_,0.,.008,2,3); return P
    N_=int(T*RF)+2; A_=dal(-.30,9.0,.16,32,.044,t0,T*.6)
    for k,sg in ((6,1),(13,-1),(21,1)): dal(*A_[k],sg*1.05,R.randint(7,12),.014,t0+T*.6*k/32,T*.22)
    alan((-5,-8.4,12.5),(0,-4,10),620,.8,(.72,.85,1.)); alan((4.5,-6,9.4),(0,-4,10),110,.5,(1,.62,.35)); cam([(0,(1.3,-6.6,9.5)),(T,(-.7,-7.3,10.0))],[(0,(-.1,-4.2,9.6)),(T,(.05,-4.2,10.0))],mm=36,sars=1.6); bitir(.9)
def e6():                                                       # ayak genisler + beton halka
    insaat(su_=False); yukselen([(0,40.),(T,40.)],ust=False); [o.__setattr__('hide_render',False) for o in bpy.data.objects if o.name.split('.')[0] in ('kor','sac','fo1','fo2','fo3','lamba')]; ayak(L=[(0,.62),(T*.12,.62),(T*.50,1.),(T,1.)]); b=pbr('btn','concrete_floor_worn_001',.35,(.95,.93,.86),nor=.9,uv='obj',puruz=.8,kir=.4); h=halka([(5.4,8.9),(5.4,13.2),(5.0,13.5),(4.2,13.5)],8,math.pi/8,b,'bhalka'); t1=T*.60; k=[(0,.02),(t1,.02),(t1+T*.22,1.),(T,1.)]
    for t,s in k: h.scale=(1,1,s); h.location.z=8.9*(1-s); h.keyframe_insert('scale',frame=t*RF); h.keyframe_insert('location',frame=t*RF)
    deniz(0.,z=2.2,olcek=1.7); cam([(0,(-8,-18.5,11.)),(T,(9,-19,14.))],[(0,(0,-1,9.)),(T,(0,0,11.))],mm=29); bitir(.5)
def su_kesiti(d,y0=-.13):                                                # denizi kesit duzleminde temiz keser: onde su yok, iki yanda suyun kesiti gorunur
    import bmesh
    if os.environ.get('SUSUZ')=='1': K=[(x,2.0+.22*math.sin(.35*x)+.10*math.sin(1.1*x+1)) for x in np.linspace(-74,74,240)]; me=None
    else:
        g=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(d.evaluated_get(g),preserve_all_data_layers=True,depsgraph=g); M=d.matrix_world.copy(); bm=bmesh.new(); bm.from_mesh(me); I=M.inverted()
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if (M@v.co).y<y0-1.5],context='VERTS'); r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=I@V((0,y0,0)),plane_no=(I.to_3x3()@V((0,1,0))).normalized(),clear_inner=True); K=sorted({(round((M@v.co).x,3),(M@v.co).z) for v in r['geom_cut'] if isinstance(v,bmesh.types.BMVert)}); bm.to_mesh(me); bm.free()
    for m in (list(d.modifiers) if me else []): d.modifiers.remove(m)
    if me: d.data=me
    X=np.linspace(-74,74,900); Z=np.interp(X,[k[0] for k in K],[k[1] for k in K]); u=np.clip((np.abs(X)-9.6)/30,0,1); alt=np.minimum(Z-.02,1.42-17.*u**1.25-.35*np.sin(X*.9)*np.minimum(u*6,1)-.2*np.sin(X*2.3+1)*np.minimum(u*6,1)); ic=np.abs(X)<8.8; alt=np.where(ic,Z-.01,alt)
    P=[(x,y0-.01,z) for x,z in zip(X,Z)]+[(x,y0-.01,z) for x,z in zip(X,alt)]; n=len(X); q=duz('su_ks',(.003,.040,.052),.18); b=bs(q); nt=q.node_tree; N=nt.nodes.new; LK=nt.links.new; tc=N('ShaderNodeTexCoord'); sx=N('ShaderNodeSeparateXYZ'); LK(tc.outputs['Object'],sx.inputs[0]); mr=N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-14.; mr.inputs['From Max'].default_value=2.8; LK(sx.outputs[2],mr.inputs[0]); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.10,1,.42); LK(tc.outputs['Object'],mp.inputs[0]); tn=N('ShaderNodeTexNoise'); tn.inputs['Scale'].default_value=1.1; tn.inputs['Detail'].default_value=7; tn.inputs['Distortion'].default_value=1.4; LK(mp.outputs[0],tn.inputs['Vector']); mm=N('ShaderNodeMath'); mm.operation='MULTIPLY'; LK(mr.outputs[0],mm.inputs[0]); LK(tn.outputs[0],mm.inputs[1]); cr=N('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.05; e[0].color=(.001,.010,.016,1); e[1].position=.72; e[1].color=(.020,.170,.190,1); LK(mm.outputs[0],cr.inputs[0]); LK(cr.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.42; mesh('su_ks',P,[(i,i+1,n+i+1,n+i) for i in range(n-1)],[q])
    
    for sg in (-1,1): v,fc=boru([(x,y0-.03,z) for x,z in zip(X,Z) if x*sg>9.0],.04,5,False); mesh('su_cz',v,fc,[parla('su_cz',(.45,.85,.95),.7)])
def kesit_dunya(halat=True,L=None,z1=-16.,yakin=False):                     # kayanin icine dogru kesit + uc halat
    firtina(kesik=(9.4,29.5),kapi=False,dalga=False,su_=False); k=pbr('kk','seaside_rock',.16,(.75,.70,.62),nor=1.3,uv='obj',puruz=.8); o=kutu(0,6.2,-13.5,150,12.6,30.,k,'yer'); B=bpy.data.objects['sahanlik']; K=[]; kt=kutu(0,-6.5,3.,40,12.7,14.5,k,'kes'); oy(B,kt); s=bpy.context.scene.collection.objects
    hm=parla('hlt',(1,.34,.07),2.2,(.5,.3,.1),.3)
    for i,x in enumerate((-1.75,0.,1.75)):
        kutu(x,-.13,(z1+9)/2-.5,.42,.10,9.-z1+1,duz('del',(.008,.008,.009),.9)); kutu(x,-.05,20.,.75,.55,.5,duz('bas_',(.10,.11,.12),.35,Metallic=.9)); 
        if halat:
            c=halka([(.085,z1),(.085,20.)],12,0,hm,'halat',smooth=True); c.location=(x,-.22,0)
            for t,v in (L or [(0,1.)]): c.scale=(1,1,v); c.location.z=20*(1-v); c.keyframe_insert('scale',frame=t*RF); c.keyframe_insert('location',frame=t*RF)
        if yakin:                                                   # yakin plan: 1+6+12 telli gercek celik halat, sicak isik oluklarda
            if i==0: ck=duz('hcl',(.52,.50,.47),.26,Metallic=1.)
            for hl,n in ((0,1),(1,6),(2,12)):
                for k_ in range(n):
                    zz=np.linspace(z1,-4.,150); P=[(x+hl*.036*math.cos(6.283*k_/n+z*(3.2 if hl%2 else -2.6)),-.24+hl*.036*math.sin(6.283*k_/n+z*(3.2 if hl%2 else -2.6)),z) for z in zz]; v,f=boru(P,.0185,7); mesh('tel',v,f,[ck])
            [nokta(x+.16,-.55,z,26.,(1,.52,.20),.05) for z in (-14.2,-12.0,-9.8,-7.6)]
        a=halka([(.40,z1-.4),(.41,z1-.3),(.36,z1+.3),(.30,z1+1.0),(.20,z1+1.55),(.13,z1+1.8),(.125,z1+1.86)],40,0,duz('tut',(.20,.19,.18),.42,Metallic=.85),'tut',smooth=True); a.location=(x,-.22,0)
    d=deniz(0.,z=2.2,olcek=1.2); su_kesiti(d); alan((-10,-22,0),(0,0,-7),5200,8,(.7,.84,1.)); alan((12,-16,-10),(0,0,-9),1800,6,(1,.72,.46)); return hm
def e7(): kesit_dunya(L=[(0,.0001),(T*.16,.0001),(T*.62,1.),(T,1.)]); cam([(0,(-6,-34,17.)),(T*.60,(-3,-31,-1.)),(T,(1,-44,3.))],[(0,(0,0,15.)),(T*.60,(0,0,-6.)),(T,(0,0,3.))],mm=32); bitir(.5)
def halat_yakin(pas=False,kop=0):
    """cok telli celik halat: 1+6+12+18 tel, sarmal"""
    basla('approaching_storm',.12 if not pas else .06,arka=0.); mesh('ard',[(-6,2.4,-4),(6,2.4,-4),(6,2.4,4),(-6,2.4,4)],[(0,1,2,3)],[pbr('ardm','rough_block_wall',.35,(.55,.56,.58) if not pas else (.5,.38,.28),nor=1.2,uv='obj',puruz=.6)]); L=[]; m=pbr('cel','seaside_rock',1.6,(1.6,.62,.25),nor=1.4,uv='obj',puruz=.8) if pas else duz('cel',(.46,.48,.50),.28,Metallic=1.); R=random.Random(9); m2=pbr('cel2','seaside_rock',2.4,(.9,.34,.14),nor=1.4,uv='obj',puruz=.85) if pas else m
    for hl,n in ((0,1),(1,6),(2,12),(3,18)):
        for k in range(n):
            kp=pas and hl==3 and k in kop; a0=2*math.pi*k/n; P=[]; zz=np.linspace(-1.6,1.6,90); kz=R.uniform(-.25,.35) if kp else 9
            for z in zz:
                r=hl*.0925; a=a0+z*(1.6 if hl%2 else -1.4)
                if z>kz: d=z-kz; r+=d*d*1.1+d*.05; a+=d*.6
                if kp and z>kz+.55: break
                P.append((r*math.cos(a),r*math.sin(a),z))
            v,f=boru(P,.045 if not pas else .045*R.uniform(.72,1.),10); L.append(mesh('tel',v,f,[m if R.random()<.7 else m2]))
    return L
def e8():
    L=halat_yakin(); e=bpy.data.objects.new('h',None); bpy.context.scene.collection.objects.link(e); [setattr(o,'parent',e) for o in L]; b=duz('blk',(.09,.10,.11),.35,Metallic=.9); halka([(.46,.62),(.62,.62),(.66,.66),(.66,1.15),(.60,1.2),(.33,1.2)],6,0,b,'somun',kapak=False).modifiers.new('p','BEVEL').width=.015
    for f in range(0,int(T*RF)+3): t=f/RF; e.location=(.004*math.sin(t*41)*math.exp(-t*.3),.003*math.sin(t*37),0); e.rotation_euler=(0,0,.05*t); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',frame=f)
    alan((-1.6,-1.8,1.6),(0,0,.2),60,.5,(.72,.85,1.)); alan((1.8,-.6,.4),(0,0,.2),38,.4,(1,.60,.30)); cam([(0,(.9,-2.2,-.5)),(T,(.2,-1.75,.55))],[(0,(0,0,-.1)),(T,(0,0,.62))],mm=42,f=2.4); bitir(.8)
