# sahne3.py : kulenin ici, firtina gecesi, 'o saniye', olcum, kapanis (sahne.py icinden exec)
exec(open('/home/user/Filmler/kanal4/door1/sahne2.py').read())
def sallan(o,ax=1,g=6.,hz=.45,t0=0.):
    for f in range(0,int(T*RF)+3): t=f/RF; r=list(o.rotation_euler); r[ax]=math.radians(g)*math.sin(2*math.pi*hz*t+t0)+math.radians(g*.3)*math.sin(2*math.pi*hz*2.3*t); o.rotation_euler=r; o.keyframe_insert('rotation_euler',frame=f)
def asili(x,y,z,l=.75,boy=.42):                                 # tavandan asili fener, sallanir
    e=bpy.data.objects.new('as',None); bpy.context.scene.collection.objects.link(e); e.location=(x,y,z); m=koy('Lantern_01',0,0,-l-boy,boy); m.parent=e; v,f=boru([(0,0,0),(0,0,-l)],.008,6); mesh('ip',v,f,[duz('ipm',(.05,.05,.05),.5)]).parent=e; n=nokta(0,0,-l-boy*.5,75,(1,.58,.26),.08); n.parent=e; return e
def ic_dekor(isik=1.,**k): firtina(kesik=k.pop('kesik',(12.75,30.)),dalga=False,su_=k.pop('su_',False),**k); isik!=1. and ic_isik(isik)
def adam_ust(x=.95,y=.2,r=20): return kisi('ayakta',(x,y,KAT[3]+.03),r)
def f1(): firtina(kesik=KES); kisi('oturan',(-.60,.10,KAT[1]-.38),35); cam([(0,(.6,-12.6,11.)),(T,(-.5,-12.2,21.8))],[(0,(0,0,10.9)),(T,(0,0,20.8))],mm=30); bitir(.5)
def madalyon():                                                 # hayirseverin bronz portresi (genel kabartma, gercek yuz degil)
    b=duz('brz',(.48,.27,.11),.30,Metallic=1.); e=bpy.data.objects.new('md',None); bpy.context.scene.collection.objects.link(e); L=[mesh('md0',[(p[0]*.30,p[1]*.045,p[2]*.38) for p in kure(1,40,20)[0]],kure(1,40,20)[1],[b]),halka([(.31,-.02),(.36,-.02),(.37,.02),(.33,.05),(.31,.02)],48,0,b,'crc',kapak=False,smooth=True)]; L[1].rotation_euler=(math.pi/2,0,0); L[1].scale=(1,1.24,1)
    with bpy.data.libraries.load('/dev/shm/door/kisi.blend') as (s,d): d.objects=['ayakta']
    q=d.objects[0]; me=q.data; P=[tuple(v.co) for v in me.vertices]; kl=lambda p: p[2]>1.42-.9*max(0,abs(p[0])-.13)**1.0*0 and abs(p[0])<.21 and (p[2]>1.36+.35*abs(p[0]))   # bas + omuz (kol yok)
    no={};V_=[];F_=[]
    for f in me.polygons:
        if all(kl(P[i]) for i in f.vertices):
            for i in f.vertices:
                if i not in no: no[i]=len(V_); x,y,z=P[i]; V_.append((y*1.16+.015,-.02-max(0,x+.10)*.62,(z-1.60)*1.16))    # yandan gorunus, basik kabartma
            F_.append(tuple(no[i] for i in f.vertices))
    L.append(mesh('kb',V_,F_,[b],smooth=True))
    for o in L: o.parent=e
    e.location=(0,OR[2]-.20,KAT[2]+1.95); return e
def f2a():
    ic_dekor(); madalyon()
    if os.environ.get('DIK')=='1': cam([(0,(1.4,-3.3,17.6)),(T,(-.4,-2.3,17.4))],[(0,(0,.6,16.75)),(T,(.1,1.,17.0))],mm=24)   # dikeyde kesik tavan ust kenarda gorunmesin
    else: cam([(0,(1.5,-3.9,18.0)),(T,(-.5,-2.5,17.7))],[(0,(0,.6,17.4)),(T,(.1,1.,17.5))],mm=24)
    bitir(.45)
def f2b(): ic_dekor(); madalyon(); alan((-1.2,-.4,18.9),(0,2.2,18.2),26,.4,(1,.78,.5)); cam([(0,(-1.0,-1.6,16.42)),(T*.55,(-.7,-1.1,17.0)),(T,(-.35,-.6,17.6))],[(0,(-.1,.9,16.3)),(T*.55,(-.05,1.6,17.3)),(T,(-.02,2.3,17.95))],mm=30,f=3.6); bitir(.75)
def f2c():                                                      # sarsinti: fener sallanir, kadehler kayar
    ic_dekor(.55); asili(-.1,-.2,KAT[2]+2.85); [sallan(o,1,9.,.42) for o in bpy.data.objects if o.name=='as']; madalyon()
    e=koy('brass_goblets',.25,-.2,KAT[2]+.75,.16)
    for f in range(0,int(T*RF)+3): t=f/RF; e.location.x=.42+.10*math.sin(2*math.pi*.42*t-.4); e.keyframe_insert('location',frame=f)
    cam([(0,(-.7,-2.6,17.4)),(T,(-.3,-2.3,17.6))],[(0,(.1,.3,17.35)),(T,(.2,.4,17.4))],mm=24,sars=5.); bitir(.6)
def ip_(P,r=.03,m=None): v,f=boru(P,r,8); return mesh('ip',v,f,[m or duz('hlt_',(.18,.15,.11),.8)])
def vinc_deniz(H=30.): firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=2.2,den=(0.,1.)); b=duz('vm',(.10,.11,.12),.5,Metallic=.7); q=kutu(5.2,-4.2,23.4,8.5,.22,.28,b,rot=-39); kutu(2.6,-2.4,22.2,.3,.3,2.6,b); return b
def f4a():                                                      # halatla tekneye inis
    vinc_deniz(); kb=kayik(9.6,-9.2,2.5,20,7.5); m=kisi('ayakta',(8.55,-6.95,13.),30); e=bpy.data.objects.new('sar',None); bpy.context.scene.collection.objects.link(e); e.location=(8.55,-6.95,23.4); 
    for o in m: o.parent=e; o.location=(0,0,-10.9)
    p=ip_([(0,0,0),(0,0,-9.1)],.03); p.parent=e; sallan(e,1,5.,.22); ip_([(8.55,-6.95,23.4),(1.6,-1.9,23.2)],.03); cam([(0,(3.,-24.,9.)),(T,(5.2,-19.,9.6))],[(0,(6.,-5.5,12.6)),(T,(7.6,-6.5,12.2))],mm=32); bitir(.5)
def f4b():                                                      # halat kopar (yakin)
    basla(None); gok((.03,.045,.06),(.20,.28,.34),.9); m=pbr('kn','dark_paneled_wood',5.,(2.6,2.1,1.5),nor=1.,uv='obj',puruz=.9); R=random.Random(3); t0=T*float(os.environ.get('KOP','.45'))
    for h,n in ((0,1),(1,6),(2,11)):
        for k in range(n):
            a0=2*math.pi*k/n
            for yon in (1,-1):
                P=[]
                for u in np.linspace(0,1,60): z=yon*(2.2-u*2.2); r=h*.05; a=a0+z*3.; P.append((r*math.cos(a),r*math.sin(a),z))
                o=mesh('tel',*boru(P,.027,8),[m]); N_=int(T*RF)+2; co=np.array([v.co for v in o.data.vertices]); tk=t0*(.25+.75*(1-h/2.6))+R.uniform(0,t0*.25); w=np.array([math.cos(a0),math.sin(a0),0.]); fr=R.uniform(.5,1.4)
                def F_(u,co=co,tk=tk,w=w,yon=yon,fr=fr):
                    t=u*N_/RF; s=max(0,t-tk); d=np.clip(1-np.abs(co[:,2:3])/1.5,0,1)**2; q=co+w[None]*d*min(s*1.2,.42)*fr*(1+.15*math.sin(t*20)); q[:,2]+=yon*(d[:,0]*min(s*.5,.25)+min(max(0,t-t0)*5.5,3.4)); return q
                anahtar(o,F_,N_,N_/RF)
    alan((-1.6,-2,1.4),(0,0,0),90,.6,(.72,.86,1.)); alan((1.8,-1.2,-.4),(0,0,0),40,.5,(1,.70,.42)); cam([(0,(.3,-2.5,.2)),(T,(.0,-2.2,.0))],[(0,(0,0,0)),(T,(0,0,0))],mm=44,f=2.6,sars=2.); bitir(.7)
def f4c():                                                      # 17 metre dusus, yukaridan
    vinc_deniz(); kayik(12.2,-11.2,2.5,20,7.5); m=kisi('ayakta',(0,0,0),0); e=bpy.data.objects.new('d',None); bpy.context.scene.collection.objects.link(e); s=T/2.05
    for o in m: o.parent=e; o.location=(0,0,-1.)
    for f in range(0,int(T*RF)+3): t=f/RF/s; e.location=(9.5,-9.,max(-2.,20.-4.9*t*t)); e.rotation_euler=(.9*t,.35*t,.5*t); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_euler',frame=f)
    cam([(0,(8.6,-8.2,25.)),(T,(8.4,-8.0,23.5))],[(0,(9.5,-9.,14.)),(T*.5,(9.6,-9.2,8.)),(T,(9.7,-9.3,2.))],mm=24,sars=1.5); bitir(.5)
def f4d():                                                      # teknenin altindan
    basla(None); gok((.001,.012,.018),(.012,.09,.11),.7); d=deniz(0.,z=0.,olcek=1.1,boy=30,tekrar=3); akit(d.modifiers['o'],'time',0.,1.); d.location=(-45,-45,0); b=bs(d.data.materials[0])
    for l in list(b.inputs['Base Color'].links): d.data.materials[0].node_tree.links.remove(l)
    b.inputs['Base Color'].default_value=(.02,.12,.14,1); b.inputs['Emission Color'].default_value=(.10,.52,.56,1); b.inputs['Emission Strength'].default_value=.26; kayik(0,0,-.35,8,7.5); m=kisi('ayakta',(0,0,0),0); e=bpy.data.objects.new('d',None); bpy.context.scene.collection.objects.link(e)
    for o in m: o.parent=e; o.location=(0,0,-.9)
    for t,x,z,ry in ((0,-2.7 if os.environ.get('DIK') else -3.6,-1.0,-50),(T*.35,-1.6,-2.5,-78),(T*.7,1.2,-2.4,-95),(T,3.2,-1.0,-40)):
        if os.environ.get('DIK')=='1': x,z=x*.62,-.2+z*.72
        e.location=(x,-.2,z); e.rotation_euler=(.2,math.radians(-ry),.2); e.keyframe_insert('location',frame=t*RF); e.keyframe_insert('rotation_euler',frame=t*RF)
    R=random.Random(5); B=mesh('kab',*kure(.03,10,8)[:2],[duz('kab',(.6,.9,.95),.05,Transmission_Weight=.6,IOR=1.1)]); B.location=(0,0,9)
    for i in range(170):
        q=B.copy(); bpy.context.scene.collection.objects.link(q); q.scale=(R.uniform(.3,1.7),)*3; x=R.uniform(-4,3); q.location=(x,R.gauss(-.2,.4),-3.2+.25*abs(x)); q.keyframe_insert('location',frame=0); q.location=(x+R.uniform(-.3,.3),R.gauss(-.2,.5),-.2); q.keyframe_insert('location',frame=T*RF*R.uniform(.5,1.2)); dogrusal(q)
    alan((2,3,6),(0,0,-2),3200,5,(.55,.95,1.)); alan((-4,-5,-1),(0,0,-2),160,3,(.5,.85,.95)); 
    if os.environ.get('DIK')=='1': cam([(0,(-1.3,-6.0,-3.3)),(T,(1.2,-5.4,-2.9))],[(0,(-.9,0,-.55)),(T,(.9,0,-.45))],mm=28)     # dikeyde kadrajin alti bos karanlik kalmasin
    else: cam([(0,(-1.5,-7.8,-3.4)),(T,(1.6,-7.4,-3.0))],[(0,(-.8,0,-1.4)),(T,(.9,0,-1.3))],mm=28)
    bitir(1.)
def f5(): ic_dekor(.9); kisi('oturan',(-.60,.10,KAT[1]-.38),35); cam([(0,(1.3,-2.7,14.4)),(T,(.7,-2.2,14.1))],[(0,(-.4,.3,13.6)),(T,(-.45,.3,13.6))],mm=28,f=4.); bitir(.55)
def f6a():                                                      # sisedeki gemi
    basla('approaching_storm',.12,arka=0.); w=pbr('mw','dark_paneled_wood',1.6,(1.5,1.1,.75),nor=.5,uv='obj',puruz=.34); mesh('masa',[(-3,-1.2,0),(3,-1.2,0),(3,1.6,0),(-3,1.6,0)],[(0,1,2,3)],[w]); mesh('ard',[(-4,1.6,-1),(4,1.6,-1),(4,1.6,4),(-4,1.6,4)],[(0,1,2,3)],[pbr('ar','concrete_floor_worn_001',.6,(1.1,.8,.5),uv='obj',puruz=.9)]); c=duz('sise',(.96,1.,.98),.0,Transmission_Weight=1.,IOR=1.04)
    o=halka([(.02,-.62),(.17,-.62),(.195,-.59),(.20,-.5),(.20,.22),(.17,.36),(.075,.46),(.062,.62),(.072,.63),(.072,.68),(.058,.68)],64,0,c,'sise',kapak=False,smooth=True); o.rotation_euler=(0,math.pi/2,0); o.location=(0,0,.235); g=koy('dutch_ship_medium',-.10,0,.07,.30,65); mt=duz('mantar',(.42,.26,.13),.8); q=halka([(.055,.60),(.06,.72)],24,0,mt,'mnt'); q.rotation_euler=(0,math.pi/2,0); q.location=(0,0,.235); mesh('su_',[(p[0]*.46-.08,p[1]*.13,p[2]*.02+.075) for p in kure(1,30,12)[0]],kure(1,30,12)[1],[duz('mv',(.02,.10,.16),.3)])
    for x in (-.35,.35): kutu(x,0,.03,.06,.32,.06,mt,pah=.01)
    koy('brass_goblets',.95,.45,0,.32); alev(-.95,.35,.42,.055); halka([(.07,0),(.064,.04),(.024,.06),(.024,.26),(.032,.28),(.021,.28),(.02,.38)],24,0,altin(),'mumluk',smooth=True).location=(-.95,.35,0); alan((-.8,-1.2,1.2),(0,0,.2),30,.5,(1,.80,.55)); alan((1.4,.8,1.2),(0,0,.2),26,.5,(.6,.8,1.)); cam([(0,(.95,-1.35,.45)),(T,(-.35,-1.15,.32))],[(0,(-.05,0,.22)),(T,(-.08,0,.22))],mm=44,f=2.8); bitir(1.0,gec=8)
def f6b():                                                      # ayaklarin altinda 2.200 litre gaz yagi: mutfaktan depoya
    ic_dekor(.9,kesik=(9.15,21. if os.environ.get('DIK')=='1' else 16.)); c=duz('tnk',(.16,.20,.17),.42,Metallic=.6); y=duz('yag',(.85,.45,.08),.06,Transmission_Weight=.35,IOR=1.45,Emission_Strength=.25); bs(y).inputs['Emission Color'].default_value=(1,.45,.08,1); o=halka([(1.15,9.05),(1.15,11.4)],40,0,c,'tank',smooth=True); o.location=(0,.55,0); kt=kutu(0,-.55,10.35,1.9,1.4,1.95,c); oy(o,kt); q=halka([(1.10,9.1),(1.10,10.95)],40,0,y,'yag',smooth=True); q.location=(0,.55,0); q.scale=(1,.55,1)
    for z in (9.1,11.35): v,f=boru([(1.17*math.sin(a),.55-1.17*math.cos(a),z) for a in np.linspace(0,2*math.pi,41)],.035,6,False); mesh('cmb',v,f,[c])
    kisi('oturan',(-.60,.10,KAT[1]-.38),35); nokta(.4,-1.6,10.6,26,(1,.62,.3),.15); cam([(0,(.6,-6.8,14.6)),(T*.35,(.5,-6.6,13.8)),(T,(.2,-5.8,10.9))],[(0,(-.1,0,13.9)),(T*.35,(-.1,0,13.3)),(T,(0,0,10.6))],mm=30); bitir(.6)
def f7():                                                       # mutfak sallaniyor
    ic_dekor(.45); asili(.2,-.4,KAT[1]+2.85,.7); [sallan(o,1,11.,.40) for o in bpy.data.objects if o.name=='as']; kisi('oturan',(-.60,.10,KAT[1]-.38),35); o=cam([(0,(.6,-3.1,14.3)),(T,(.3,-2.8,14.2))],[(0,(-.1,.2,13.75)),(T,(-.1,.2,13.8))],mm=24,sars=4.)
    for f in range(-1,int(T*RF)+2): bpy.context.scene.frame_set(max(0,f)); q=o.rotation_quaternion.copy(); from mathutils import Quaternion; o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(3.2)*math.sin(2*math.pi*.20*f/RF)); o.keyframe_insert('rotation_quaternion',frame=f)
    bitir(.6)
def f8a():                                                      # tahta kapatilmis pencereler, alevi bekleyen adam
    basla(None); gok((.05,.07,.09),(.28,.38,.45),1.2); L=mercek(); [setattr(o.location,'z',o.location.z+.2) for o in L]; g=duz('dik',(.13,.025,.02),.45,Metallic=.4); w=pbr('tht','dark_paneled_wood',.9,(1.7,1.4,1.0),nor=.8,uv='obj',puruz=.8); r=2.3; n=12; R=random.Random(4)
    for i in range(n):
        a=2*math.pi*(i+.5)/n; kutu(r*math.cos(a+math.pi/n),r*math.sin(a+math.pi/n),1.4,.09,.09,3.2,g)
        for k in range(8): kutu(r*math.cos(a)*1.02,r*math.sin(a)*1.02,-.0+k*.405+R.uniform(-.01,.01),1.26,.05,.385,w,rot=math.degrees(a)+90+R.uniform(-.6,.6),pah=.008)
    halka([(2.4,-.3),(2.4,.0)],48,0,g,'alt'); halka([(2.45,2.95),(1.9,3.3),(.6,4.)],48,0,g,'cati',kapak=False); z=pbr('zm','concrete_floor_worn_001',.8,(.5,.5,.52),uv='obj',puruz=.35); mesh('zem',[(-3,-3,.0),(3,-3,.0),(3,3,.0),(-3,3,.0)],[(0,1,2,3)],[z]); kisi('ayakta',(-1.25,-.55,0.),62); l=nokta(.0,-.75,1.45,60,(1,.58,.26),.12); l2=nokta(-.4,1.3,1.6,40,(1,.6,.3),.2); alan((1.6,-1.7,2.6),(-.6,.3,1.2),9,.6,(1,.70,.42)); R2=random.Random(2)
    for f in range(0,int(T*RF)+3): l.data.energy=60*R2.uniform(.55,1.2); l.data.keyframe_insert('energy',frame=f)
    cam([(0,(.95,-1.95,1.75)),(T,(.45,-2.0,1.65))],[(0,(-.55,.0,1.35)),(T,(-.55,.0,1.38))],mm=20,sars=2.); bitir(1.1)
def f8b(): firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=5.2,den=(0.,1.6),on=9000.,arka=14000.,gokg=.7); isin(g=.25,devir=.12); cam([(0,(-30,-52,14.)),(T,(-20,-58,17.))],[(0,(0,0,18.)),(T,(0,0,19.))],mm=38); bitir(.45)
def f9(): ic_dekor(.6); kisi('oturan',(-.60,.10,KAT[1]-.38),35); kisi('oturan',(1.35,.35,KAT[1]-.38),-60); cam([(0,(.35,-4.2,14.3)),(T,(.35,-2.9,14.1))],[(0,(.3,.2,13.75)),(T,(.3,.2,13.75))],mm=27,sars=1.5); bitir(.45)
def f10():                                                      # karadaki ev: acik pencere, perde, ay
    basla(None); gok((.004,.008,.018),(.03,.05,.085),.8); dv=pbr('dv','concrete_floor_worn_001',.5,(1.35,1.45,1.6),nor=.4,uv='obj',puruz=.9); z=pbr('zm','dark_paneled_wood',.8,(1.,.8,.6),uv='obj'); mesh('zem',[(-4,-4,0),(4,-4,0),(4,2,0),(-4,2,0)],[(0,1,2,3)],[z])
    for x,zc,w,h in ((-2.35,1.4,3.3,2.8),(2.35,1.4,3.3,2.8),(0,.45,1.4,.9),(0,2.55,1.4,.5)): kutu(x,2.,zc,w,.2,h,dv)
    b=duz('cr',(.72,.70,.64),.6)
    for x in (-.68,.68): kutu(x,1.95,1.6,.07,.26,1.42,b)
    for zc in (.92,2.28): kutu(0,1.95,zc,1.43,.26,.07,b)
    k=kutu(-.98,1.62,1.6,.62,.045,1.30,b,rot=62); d=deniz(0.,z=-6.,olcek=.35,boy=50); akit(d.modifiers['o'],'time',0.,1.); d.location.y=4
    q=duz('per',(.78,.77,.72),.9,Transmission_Weight=.25)
    for sg in (-1,1):
        nn,mm_=26,26; N_=int(T*RF)+2
        def F_(u,sg=sg): t=u*N_/RF; return [(sg*(.40+.42*i/nn)+.05*math.sin(j/mm_*3+t*1.3)*(1-j/mm_)*sg,1.72+.045*math.sin(i*1.5)-(.26+.14*math.sin(t*1.5+sg))*(1-j/mm_)**1.4*(1-.6*i/nn),.25+2.2*j/mm_) for j in range(mm_+1) for i in range(nn+1)]
        o=mesh('perde',F_(0),[(j*(nn+1)+i,j*(nn+1)+i+1,(j+1)*(nn+1)+i+1,(j+1)*(nn+1)+i) for j in range(mm_) for i in range(nn)],[q]); anahtar(o,F_,N_,N_/RF)
    kutu(0,-1.,2.86,8,6.4,.12,dv); koy('old_bed_frame',1.55,-.1,0,1.05,0); kutu(1.55,-.1,.52,.86,1.86,.17,duz('ytk',(.62,.60,.55),.95),pah=.06); kutu(1.55,-.35,.63,.94,1.3,.09,duz('bt',(.10,.16,.28),.97),pah=.04); ay=mesh('ay',*kure(2.2,24,16)[:2],[parla('aym',(.9,.95,1.),7.)]); ay.location=(-9,70,17); l=bpy.data.lights.new('g','SUN'); l.energy=1.6; l.color=(.62,.78,1.); l.angle=.01; s=bpy.data.objects.new('g',l); s.rotation_euler=(math.radians(-62),0,math.radians(-14)); bpy.context.scene.collection.objects.link(s); alan((-2,-3,2.6),(0,1,1),46,1.5,(1,.72,.48)); cam([(0,(-.9,-2.3,1.5)),(T,(-.45,-1.6,1.5))],[(0,(.1,2,1.5)),(T,(.05,2,1.52))],mm=26); bitir(1.7)
def f11a(): firtina(kesik=None,dalga=True,H=33.,dy=5.,ic=False,kapi_ac=0.,on=7000.); cam([(0,(-15,-19,33.)),(T,(-11,-20,35.5))],[(0,(0,0,38.)),(T,(0,0,38.))],mm=30,sars=1.5); bitir(.4)
def f11b(): firtina(kesik=None,dalga=False,su_=False,kapi_ac=0.,merd=True); ic_isik(.55); asili(.0,-.1,12.4,.6); cam([(0,(-.2,-1.9,10.6)),(T,(-.5,-1.7,10.3))],[(0,(.5,1.4,11.1)),(T,(.2,1.6,11.0))],mm=19,sars=2.); bitir(.7)
def f11c(): ic_dekor(.8); cam([(0,(.4,-12.,21.6)),(T,(-.4,-11.5,14.2))],[(0,(0,0,20.8)),(T,(0,0,13.6))],mm=31); bitir(.5)
def ic_su(z0,z1=None):                                          # zemin katta su seviyesi
    o=halka([(OR[0]-.02,z0),(OR[0]-.02,z0+.01)],64,0,duz('isu',(.015,.05,.055),.06,Metallic=.0),'isu',smooth=True); b=bs(bpy.data.materials['isu']); nt=bpy.data.materials['isu'].node_tree; n=nt.nodes.new('ShaderNodeTexNoise'); n.noise_dimensions='4D'; n.inputs['Scale'].default_value=2.6; n.inputs['Detail'].default_value=4; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector']); bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Distance'].default_value=.16; bu.inputs['Strength'].default_value=.7; nt.links.new(n.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal']); w=n.inputs['W']; w.default_value=0; w.keyframe_insert('default_value',frame=0); w.default_value=T*.9; w.keyframe_insert('default_value',frame=T*RF)
    if z1 is not None: o.keyframe_insert('location',frame=0); o.location.z=z1-z0; o.keyframe_insert('location',frame=T*RF)
    return o
def f12():                                                      # su basmis zemin kat, kapiya yuruyen adam, kapi acilir
    firtina(kesik=None,dalga=False,kapi_ac=0.,merd=True); ic_isik(.35); ic_su(9.85,9.55); m=kisi('ayakta',(-.1,-1.3,9.03),0); [o.keyframe_insert('location',frame=0) for o in m]; [(setattr(o,'location',(-.05,-2.5,9.03)),o.keyframe_insert('location',frame=T*.6*RF)) for o in m]; mentese([(0,0),(T*.55,0),(T,72)]); alan((0,-14,13),(0,-3,10),2600,4,(.75,.88,1.)); cam([(0,(.75,1.3,11.1)),(T,(.45,.4,10.9))],[(0,(-.1,-3,10.3)),(T,(0,-4,10.3))],mm=22); bitir(.7)
def f13(): firtina(kesik=None,dalga=False,oda=False,kapi_ac=0.,dolcek=4.2,den=(0.,.6)); mentese([(0,0),(.9,0),(1.35,112),(1.7,100),(2.2,106),(T,104)]); nokta(0,-1.5,10.6,320,(1,.62,.32),.2); cam([(0,(3.6,-14.5,10.6)),(T,(1.4,-12.5,10.9))],[(0,(0,-4,10.4)),(T,(0,-4.3,10.3))],mm=30,sars=1.4); bitir(.5)
# --- FIRTINA GECESI
def g1():                                                       # dev deniz, uzakta fener
    basla(None); gok((.02,.03,.045),(.16,.23,.29),.9); d=deniz(3.,z=0.,olcek=8.5,boy=90,tekrar=4); akit(d.modifiers['o'],'time',3.,.9); d.location=(-180,-90,0); o,T_=dalga_duvar(24.,y0=30.,en=120.,orta=-20.,kapan=.9); o.location=(-8,0,0); T_=T_.copy(); T_[...,0]-=8; np.save('/dev/shm/door/tepe_g1.npy',T_); yansimasiz(alan((-50,-30,60),(0,30,0),90000,30,(.70,.84,1.))); alan((40,90,60),(0,30,5),120000,30,(.55,.74,1.)); cam([(0,(16,-22,15.)),(T,(-4,-12,13.))],[(0,(-6,30,9.)),(T,(-12,30,11.))],mm=26,sars=2.); bitir(.3)
def g2():                                                       # zemin kat: pencere patlamis, su dolar, esya yuzer
    firtina(kesik=None,dalga=False,su_=False,kapi_ac=0.,merd=False); ic_isik(.40); ic_su(9.45,9.95); L=[(koy('WoodenChair_01',.9,-.5,9.4,.95,40),.5),(koy('Barrel_01',-1.0,.2,9.3,.8,10),1.9),(koy('WoodenTable_02',.1,1.0,9.35,.7,0),3.1),(koy('Barrel_01',1.5,.7,9.3,.7,80),4.0)]
    for f in range(0,int(T*RF)+3):
        t=f/RF
        for i,(o,p) in enumerate(L):
            if f==0: o['z0']=o.location.z; o['r0']=o.rotation_euler[2]; o['x0']=o.location.x
            o.location.z=o['z0']+.5*t/T+.07*math.sin(t*1.9+p); o.location.x=o['x0']+.18*math.sin(t*.7+p); o.rotation_euler=(.55*math.sin(t*1.3+p)+(.9 if i==0 else 0),.35*math.sin(t*1.1+p*2),o['r0']+t*.22); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    for x,y in ((-1.55,2.0),(1.8,1.8)): q=kutu(x,y,11.4,.62,.25,.8,parla('pnc',(.55,.75,.95),3.),rot=math.degrees(math.atan2(y,x))-90)
    asili(0,-.2,12.4,.55,.36); [sallan(o,1,13.,.5) for o in bpy.data.objects if o.name=='as']; cam([(0,(.3,-2.2,11.4)),(T,(-.3,-1.9,11.5))],[(0,(0,.8,10.3)),(T,(0,.9,10.5))],mm=19,sars=3.); bitir(.8)
def g2b(): firtina(kesik=None,kapi_ac=0.,H=19.,dy=9.5); cam([(0,(17,-15,10.5)),(T,(14,-19,12.5))],[(0,(1,2,13.)),(T,(0,2,15.))],mm=28,sars=1.8); bitir(.45)
def ust_adam(): L=mercek(); e=bpy.data.objects.new('mrc',None); bpy.context.scene.collection.objects.link(e); [setattr(o,'parent',e) for o in L]; e.location=(0,0,ZT+1.75); e.scale=(.95,)*3; return e
def g3():                                                       # basmis zeminden lambaya
    firtina(kesik=(9.3,30.4),H=19.,dy=10.); ic_su(10.3); kisi('ayakta',(.9,-.5,KAT[5]+.03),0); cam([(0,(.5,-14.5,10.8)),(T*.15,(.5,-14.5,11.2)),(T*.85,(-.4,-15.,28.2)),(T,(-.4,-14.4,28.8))],[(0,(0,0,10.7)),(T*.15,(0,0,11.1)),(T*.85,(0,0,27.8)),(T,(.2,0,28.4))],mm=31); nokta(.2,-.9,KAT[5]+1.9,90,(1,.6,.3),.15); nokta(.2,-.9,KAT[4]+1.9,60,(1,.6,.3),.15); bitir(.5)
def g5():                                                       # helikopter kulenin cevresinde doner
    firtina(kesik=None,H=18.,dy=10.,kapi_ac=0.,dolcek=4.6,den=(0.,.7)); h=helikopter((0,0,0),0,T); a0=-2.05
    for f in range(0,int(T*RF)+3): t=f/RF/T; a=a0+t*.75; r=27.; h.location=(r*math.cos(a),r*math.sin(a),27.+1.2*math.sin(t*5)); h.rotation_euler=(math.radians(9),math.radians(-8),a+math.pi); h.keyframe_insert('location',frame=f); h.keyframe_insert('rotation_euler',frame=f)
    P=[]; Q=[]
    for k in range(9): t=k/8; a=a0-.23+t*.75; P.append((t*T,(40*math.cos(a),40*math.sin(a),30.5))); Q.append((t*T,(6*math.cos(a+.25),6*math.sin(a+.25),20.)))
    cam(P,Q,mm=28,yumusak=False,sars=1.2); bitir(.4)
def pencere_ic(H=False):                                        # bekci yuksekte, camdan bakar; disarida helikopter
    basla(None); gok((.05,.07,.09),(.26,.35,.42),1.); dv=pbr('dv','concrete_floor_worn_001',.5,(1.5,1.2,.85),nor=.5,uv='obj',puruz=.85)
    for x,zc,w,h in ((-1.9,1.5,2.7,3.),(1.9,1.5,2.7,3.),(0,.5,1.1,1.),(0,2.75,1.1,.5)): kutu(x,1.6,zc,w,.9,h,dv)
    b=duz('cr',(.16,.03,.02),.5); [kutu(x,1.75,1.75,.05,.08,1.5,b) for x in (-.53,0,.53)]; [kutu(0,1.75,z,1.1,.08,.05,b) for z in (1.02,1.75,2.48)]
def g6l():                                                      # surum 1: kurtarma mi? (omuz ustu)
    pencere_ic(); kisi('ayakta',(-.32,.55,.0),180); h=helikopter((14,60,9.),150,T); h.keyframe_insert('location',frame=0); h.location=(3,42,6.5); h.keyframe_insert('location',frame=T*RF); d=deniz(0.,z=-24.,olcek=4.,boy=70); d.location.y=5; alan((-1.5,-1.2,2.4),(0,1,1.4),22,.6,(1,.62,.32)); alan((0,9,6),(0,1,1.6),900,4,(.75,.88,1.)); cam([(0,(.45,-1.5,1.78)),(T,(.35,-1.0,1.78))],[(0,(-.02,1.6,1.68)),(T,(.02,1.6,1.70))],mm=30); bitir(.9)
def g6r():                                                      # surum 2: sadece bakmak istedi (disaridan)
    basla(None); gok((.03,.045,.06),(.20,.27,.33),.9); T_=tas(); s=halka([(2.8,-2),(2.7,4.)],8,math.pi/8,T_,'kule'); kt=kutu(0,-2.3,1.6,1.05,2.2,1.35,duz('ick',(.30,.19,.09),.9)); oy(s,kt); b=duz('cr',(.16,.03,.02),.5); ya=-2.42; [kutu(x,ya,1.6,.05,.07,1.35,b) for x in (-.5,.5)]; [kutu(0,ya,z,1.05,.07,.05,b) for z in (.95,2.25)]; m=kisi('ayakta',(.05,-1.75,.03),0); nokta(.3,-1.55,2.1,14,(1,.58,.28),.1); alan((-5,-9,5),(0,-2,1.6),420,2,(.72,.86,1.)); cam([(0,(-1.7,-6.8,2.0)),(T,(-1.0,-5.9,1.9))],[(0,(0,-2.2,1.58)),(T,(0,-2.2,1.6))],mm=38); bitir(.7)
def g6a(): firtina(kesik=(26.6,30.3),H=17.,dy=11.,kapi_ac=0.); kisi('ayakta',(.3,-.9,KAT[5]+.03),0); nokta(.2,-.6,KAT[5]+2.2,70,(1,.6,.3),.15); l=spot((-18,-34,34),(0,-2,28.5),60000,14,(.95,.97,1.),.3); R=[(0,-8,31),(T*.35,-1,29),(T*.6,1.5,28.2),(T,-.3,28.5)]
def g7():                                                       # iner, iner, kapiyi acar
    firtina(kesik=KES,H=18.,dy=10.,kapi_ac=0.); mentese([(0,0),(T*.70,0),(T*.90,104),(T,104)]); m=kisi('ayakta',(0.,-3.2,9.03),0); [(o.keyframe_insert('location',frame=0),o.keyframe_insert('location',frame=T*.72*RF),setattr(o,'location',(0,-4.35,9.03)),o.keyframe_insert('location',frame=T*.96*RF)) for o in m]; cam([(0,(-.6,-12.6,21.8)),(T*.55,(.5,-12.4,12.4)),(T,(.3,-13.4,11.2))],[(0,(0,0,20.8)),(T*.55,(0,0,11.7)),(T,(0,-3,10.7))],mm=30); bitir(.5)
# --- O SANIYE
def h1(): firtina(kesik=KES); Y0(); cam([(0,(-1.5,-15.,11.6)),(T,(-20.,-16.5,14.8))],[(0,(-.2,-3,11.6)),(T,(0,0,14.5))],mm=30); bitir(.35)
def h2(): firtina(oda=False,dalga=False,gokg=1.5); kisi('ayakta',(.62,-3.4,9.03),0); h=helikopter((-6,-40,16.),-10,T); h.keyframe_insert('location',frame=0); h.location=(-2.5,-37,15.2); h.keyframe_insert('location',frame=T*RF); alan((0,-60,40),(0,-4,10),90000,20,(.85,.93,1.)); cam([(0,(-.1,-3.1,10.75)),(T,(-.25,-4.6,10.75))],[(0,(-.5,-20,11.9)),(T,(-1.,-24,12.8))],mm=26); bitir(.8)
def h3(): firtina(H=22.,dy=9.,kesik=None); cam([(0,(-17.,3.,12.)),(T,(-15.5,7.5,14.))],[(0,(0.,7,13)),(T,(1.,8,15))],mm=22,sars=1.5); bitir(.5)
def h4(): firtina(kesik=None,H=19.,dy=12.); Y0(); cam([(0,(1.,-7.,66.)),(T,(-1.5,-3.,72.))],[(0,(0,2.,9.)),(T,(0,3.,9.))],mm=32,sars=.3); bitir(.45)
def h5a(): firtina(kesik=None,H=19.,dy=11.,oda=False); Y0(); cam([(0,(-3.,-13.,47.)),(T,(3.,-19.,38.))],[(0,(0,-1.,9.)),(T,(0,-2.5,9.5))],mm=30); bitir(.45)
def h5b(): firtina(kesik=None,H=21.); Y0(); cam([(0,(3.4,-10.2,9.7)),(T,(-3.2,-10.6,9.9))],[(0,(-.3,-3.5,12.2)),(T,(.3,-3.5,12.4))],mm=20,sars=.8); bitir(.45)
def h6(): firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=3.); cam([(0,(-40,-9.,17.)),(T,(-38,-14.,23.))],[(0,(0,1,19.)),(T,(0,0,25.))],mm=30); bitir(.45)
def panel_kapi(kir_=False):
    basla('approaching_storm',.10,arka=0.); mesh('ard',[(-14,4.4,-2),(14,4.4,-2),(14,4.4,6),(-14,4.4,6)],[(0,1,2,3)],[pbr('ardm','medieval_blocks_05',.3,(.5,.53,.58),nor=1.2,uv='obj',puruz=.7)]); mesh('zem',[(-14,-5,-.32),(14,-5,-.32),(14,4.4,-.32),(-14,4.4,-.32)],[(0,1,2,3)],[pbr('zm','concrete_floor_worn_001',.5,(.6,.62,.66),uv='obj',puruz=.35)]); w=pbr('tht','dark_paneled_wood',.8,(1.6,1.2,.8),nor=1.,uv='obj',puruz=.6); return w
def h7a():                                                      # kirik kapi parcasi
    w=panel_kapi(); R=random.Random(4); L=[]
    for i in range(5):
        x=(i-2)*.24; P=[(x-.115,-.75),(x+.115,-.75)]; n=9; u=[(x+.115-.23*k/n,.55+R.uniform(-.28,.34)) for k in range(n+1)]; P+=u; o=cokgen(P,-.035,.035,w,'thta'); q=o.modifiers.new('p','BEVEL'); q.width=.006; L.append(o)
    d=duz('dem',(.09,.06,.045),.5,Metallic=.8); L.append(kutu(0,-.045,-.35,1.22,.02,.09,d)); L.append(kutu(-.1,-.045,.25,1.0,.02,.09,d)); e=bpy.data.objects.new('pr',None); bpy.context.scene.collection.objects.link(e); [setattr(o,'parent',e) for o in L]; e.location=(0,0,.55)
    e.rotation_euler=(-.35,0,-.5); e.keyframe_insert('rotation_euler',frame=0); e.rotation_euler=(-.25,.06,.45); e.keyframe_insert('rotation_euler',frame=T*RF); alan((-2,-2.4,2.4),(0,0,.5),130,.8,(.72,.86,1.)); alan((2.2,.6,1.4),(0,0,.5),90,.5,(1,.66,.36)); cam([(0,(.7,-2.7,1.0)),(T,(-.2,-2.2,.8))],[(0,(0,0,.55)),(T,(0,0,.6))],mm=36,f=3.); bitir(.85)
def h7b():                                                      # 18 ton/m2: 1 m2 kapi ustune 1,32 m kenarli celik kup
    w=panel_kapi(); d=duz('dem',(.09,.06,.045),.5,Metallic=.8); P=[kutu((i-2)*.2,0,.03,.196,1.,.07,w,pah=.006) for i in range(5)]; P+=[kutu(0,y,.075,1.0,.09,.02,d) for y in (-.32,.32)]
    for x in (-.42,.42): kutu(x,0,-.16,.12,.9,.32,pbr('tk','rough_block_wall',1.,(1,1,1),uv='obj'),pah=.02)
    c=duz('cel',(.34,.36,.38),.30,Metallic=1.); k=kutu(0,0,0,1.32,1.32,1.32,c,'kup',pah=.03); t0=T*.38
    for t,z in ((0,3.6),(t0-.42,3.6),(t0,.75),(t0+.06,.64),(T,.64)): k.location.z=z; k.keyframe_insert('location',frame=t*RF)
    for i,p in enumerate(P):
        for t,z in ((0,p.location.z),(t0,p.location.z),(t0+.08,p.location.z-.16-.03*(i%2)),(T,p.location.z-.16-.03*(i%2))): p.location.z=z if t<=t0 else z; p.keyframe_insert('location',frame=t*RF)
    alan((-3,-3.,3.4),(0,0,.5),260,1.2,(.72,.86,1.)); alan((3.,.4,1.8),(0,0,.6),150,.7,(1,.66,.36)); cam([(0,(2.3,-3.8,1.35)),(T,(1.2,-4.2,1.3))],[(0,(0,0,.45)),(T,(0,0,.62))],mm=32,f=4.); bitir(.85)
def h8(): firtina(kesik=None,H=21.); Y0(); cam([(0,(-1.,-20.,12.6)),(T,(.05,-9.4,10.9))],[(0,(0,-3,12.6)),(T,(0,-4.3,10.6))],mm=30); bitir(.4)
def h9():                                                       # bir adim geri, kapi 'shut' sozunde kapanir, hemen ardindan su iki yandan kapinin onunde birlesir (sulu.py h9)
    s0,s1,s2,d0,d1=(.35,.95,1.4,1.3,2.05) if os.environ.get('DIK')=='1' else (1.4,2.2,2.9,2.6,3.5); firtina(kesik=None,H=20.); m=Y0()
    for o in m:
        o.keyframe_insert('location',frame=0); o.keyframe_insert('location',frame=s0*RF); o.location=(0,-3.0,9.03); o.keyframe_insert('location',frame=s1*RF); o.location=(0,-2.2,9.03); o.keyframe_insert('location',frame=s2*RF)
    mentese([(0,104),(d0,104),(d1-.12,14),(d1,0),(T+.5,0)]); cam([(0,(1.6,-11.5,10.9)),(T,(1.2,-10.6,10.8))],[(0,(0,-4,10.6)),(T,(0,-4,10.6))],mm=30,sars=2.6); bitir(.4)
def h10(): firtina(kesik=None,dalga=False,su_=False,kapi_ac=0.,gokg=2.); mesh('tzem',[(2.78*math.cos(2*math.pi*k/48),2.78*math.sin(2*math.pi*k/48),9.036) for k in range(48)],[tuple(range(48))],[pbr('tzm','medieval_blocks_05',.42,(1.15,1.0,.82),nor=1.4,uv='obj',puruz=.45)]); koy('Barrel_01',-1.75,-1.55,9.03,.95,150); ic_isik(.45); kisi('ayakta',(.15,-1.6,9.03),20); koy('Lantern_01',1.35,-1.5,9.03,.42); nokta(1.3,-1.6,9.4,30,(1,.55,.25),.06); alan((0,-9,11),(0,-3,10),2600,2,(.7,.85,1.)); cam([(0,(-1.5,1.4,10.9)),(T,(-.9,.9,10.7))],[(0,(.1,-2.6,10.1)),(T,(.05,-2.8,10.1))],mm=21,sars=1.6); bitir(.8)
def h10b():                                                     # bir adim / uc adim: yukaridan
    firtina(kesik=None,dalga=False,oda=False,su_=False,gokg=1.2,H=19.); m=parla('iz',(1,.52,.18),9.); k=parla('iz2',(.9,.06,.03),9.)
    for i,y in enumerate((-4.75,-5.5,-6.25)):
        for sg in (-1,1): o=mesh('iz',[(p[0]*.075+sg*.13,p[1]*.17+y+(.18 if sg>0 else 0),9.045+p[2]*.008) for p in kure(1,18,10)[0]],kure(1,18,10)[1],[m if i==0 else k]); gos(o,(1.65,3.40,3.72)[i]+(.16 if sg>0 else 0))   # 'one step' / 'not three'
    Y0(); cam([(0,(-2.7,-9.6,14.2)),(T,(-2.1,-8.8,13.2))],[(0,(0,-5.1,9.3)),(T,(0,-5.1,9.3))],mm=32); nokta(0,-7.5,12.5,160,(.8,.9,1.),.3); bitir(.7)
def h11():                                                      # sadece ayaklari islanmis
    firtina(kesik=None,dalga=False,su_=False,kapi_ac=0.); ic_isik(.6); ic_su(9.075); kisi('ayakta',(0,-1.2,9.03),160); koy('Lantern_01',.55,-.75,9.03,.42); nokta(.55,-.72,9.36,5,(1,.55,.25),.05); cam([(0,(.5,.55,9.32)),(T,(.25,.35,9.26))],[(0,(0,-1.15,9.2)),(T,(0,-1.15,9.17))],mm=32,f=2.8); bitir(1.)
# --- NEDEN YIKILMADI
def i1(): firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=3.6,den=(0.,1.)); cam([(0,(-21,-31,16.)),(T,(-12,-36,18.))],[(0,(0,0,15.)),(T,(0,0,15.5))],mm=28); bitir(.4)
def i1b(): insaat(dolcek=2.6,den=(0.,1.)); yukselen([(0,40.),(T,40.)],ust=False); ayak(1.); cam([(0,(13,-15.,10.5)),(T,(6,-18.,9.8))],[(0,(0,-1,9.4)),(T,(0,-1,9.4))],mm=30); bitir(.5)
def sensor(x,y,z,o_=1.):
    g=duz('sn',(.62,.64,.66),.35); s=kutu(x,y,z,.42*o_,.30*o_,.24*o_,g,pah=.03*o_); q=mesh('led',*kure(.035*o_,12,8)[:2],[parla('led',(.15,1,.35),40.)]); q.location=(x+.12*o_,y-.16*o_,z+.05*o_)
    for f in range(0,int(T*RF)+3): q.scale=(1,1,1) if (f/RF*1.6)%1<.5 else (.05,)*3; q.keyframe_insert('scale',frame=f)
    return s
def i2(): ic_dekor(.6,su_=True,kapi_ac=0.); [sensor(-1.1+.7*i,-.6,KAT[i+1]+.2,1.7) for i in range(3)]; sensor(0,-.8,KAT[5]+.2,1.7); [nokta(-1.1+.7*i,-1.3,KAT[i+1]+.6,9,(.3,1,.5),.1) for i in range(3)]; cam([(0,(-3.,-15.,13.2)),(T,(1.,-15.5,20.5))],[(0,(0,0,13.4)),(T,(0,0,19.5))],mm=31); bitir(.5)
def i2b():                                                      # olcum cihazi yakin
    basla('approaching_storm',.12,arka=0.); mesh('zem',[(-4,-4,0),(4,-4,0),(4,4,0),(-4,4,0)],[(0,1,2,3)],[pbr('zm','seaside_rock',.9,(.9,.88,.84),nor=1.,uv='obj',puruz=.6)]); mesh('ard',[(-6,3.,-1),(6,3.,-1),(6,3.,5),(-6,3.,5)],[(0,1,2,3)],[pbr('ardm','medieval_blocks_05',.35,(.6,.55,.48),nor=1.2,uv='obj',puruz=.7)]); kutu(0,0,.13,.42,.30,.24,duz('sn',(.42,.44,.46),.42),pah=.03); kb=duz('kbl',(.02,.02,.02),.5); v,f=boru([(.2,.05,.1),(.5,.2,.03),(1.,.1,.03),(1.6,.6,.03),(2.6,.5,.03)],.018,8); mesh('kb',v,f,[kb]); kutu(-.05,-.152,.165,.25,.012,.10,duz('ekc',(.012,.02,.024),.12),pah=.004); iz_=parla('izk',(.10,1.,.62),5.); _y=lambda k:.165+.006*math.sin(k*1.9)+.004*math.sin(k*3.1+1)+(.030*math.exp(-((k-33)/3.)**2)*math.sin(k*2.4))
    for k in range(44): x0,x1=-.165+k*.0053,-.165+(k+1)*.0053; o=mesh('izk',[(x0,-.1592,_y(k)-.0011),(x1,-.1592,_y(k+1)-.0011),(x1,-.1592,_y(k+1)+.0011),(x0,-.1592,_y(k)+.0011)],[(0,1,2,3)],[iz_]); (gos(o,T*k/48) if k else None)          # canli titresim izi: soldan saga yazilir
    q=mesh('led',*kure(.010,12,8)[:2],[parla('led',(.15,1,.35),7.)]); q.location=(.125,-.153,.19); [(setattr(q,'scale',(1,1,1) if (f/RF*1.6)%1<.5 else (.05,)*3),q.keyframe_insert('scale',frame=f)) for f in range(0,int(T*RF)+3)]; [kutu(.125+.0*k,-.152,.155-.022*k,.030,.008,.010,duz('dgm',(.05,.05,.055),.4),pah=.002) for k in range(2)]; [mesh('vd',[(p[0]*.022+x,p[1]*.022+y,p[2]*.012+.255) for p in kure(1,12,8)[0]],kure(1,12,8)[1],[duz('vdm',(.3,.3,.32),.3,Metallic=1.)]) for x in (-.17,.17) for y in (-.11,.11)]; alan((-1.2,-1.2,1.4),(0,0,.1),22,.4,(.75,.88,1.)); alan((1.4,.3,.6),(0,0,.1),14,.3,(1,.65,.35)); cam([(0,(.75,-1.15,.55)),(T,(.15,-.95,.34))],[(0,(0,0,.12)),(T,(0,0,.14))],mm=42,f=2.4,sars=1.4); bitir(.95)
def i3(): firtina(kesik=None,H=19.,dy=8.,kapi_ac=0.); _z=4.5 if os.environ.get('DIK')=='1' else 0.; _y=[(.9,(-29.5,-18.,11.6)),(T,(-25.5,-21.5,12.8))] if _z else [(T,(-29,-16.,12.))]; cam([(0,(-34,-11.,10.))]+_y,[(0,(0,4,16.+_z)),(T,(0,2,17.+_z))],mm=29); bitir(.45)
def i4a():                                                      # titresim izi: igne kagida yazar
    basla('approaching_storm',.08,arka=0.); mesh('ard',[(-6,3.,-1),(6,3.,-1),(6,3.,5),(-6,3.,5)],[(0,1,2,3)],[pbr('ardm','dark_paneled_wood',.5,(.7,.55,.42),uv='obj')]); mesh('masa',[(-8,-8,-.012),(8,-8,-.012),(8,3.,-.012),(-8,3.,-.012)],[(0,1,2,3)],[pbr('msm','dark_paneled_wood' if 0 else 'medieval_wood' if 0 else 'wood_table_001',.35,(.8,.6,.45),uv='obj',puruz=.5)]); kg=duz('kg',(.78,.72,.60),.9); mesh('kagit',[(-3,-.7,0),(3,-.7,0),(3,.9,0),(-3,.9,0)],[(0,1,2,3)],[kg]); cz=duz('cz',(.62,.50,.36),.9); [kutu(0,-.6+i*.1,.001,6,.003,.002,cz) for i in range(15)]; t1=T*.30; P=[]; X=lambda u:-1.3+2.2*u
    for u in np.linspace(0,1,1100): t=u*T; a=.33*math.exp(-(t-t1)*.62)*(t>t1)+.006; P.append((X(u),a*math.sin(2*math.pi*3.7*t)+.1,.006))
    cu=bpy.data.curves.new('iz','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0062; s=cu.splines.new('POLY'); s.points.add(len(P)-1); [setattr(s.points[i],'co',(*p,1)) for i,p in enumerate(P)]; cu.materials.append(duz('mur',(.42,.02,.015),.5)); o=bpy.data.objects.new('iz',cu); bpy.context.scene.collection.objects.link(o)
    for t,v in ((0,0.),(T,1.)): cu.bevel_factor_end=v; cu.keyframe_insert('bevel_factor_end',frame=t*RF)
    dogrusal(cu); br=duz('brz',(.72,.48,.18),.25,Metallic=1.); e=bpy.data.objects.new('ig',None); bpy.context.scene.collection.objects.link(e); v,f=boru([(0,0,.01),(.05,.35,.12),(.12,1.2,.16)],.013,8); mesh('ign',v,f,[br]).parent=e; q=halka([(.05,.05),(.05,.25)],20,0,br,'mil'); q.location=(.12,1.2,0); q.parent=e
    for f in range(0,int(T*RF)+3): i=min(1099,int(f/RF/T*1099)); e.location=(P[i][0],P[i][1],0); e.keyframe_insert('location',frame=f)
    alan((-1.4,-1.6,1.5),(0,0,0),34,.4,(1,.82,.60)); alan((1.6,.8,1.2),(0,0,0),22,.4,(.6,.8,1.)); cam([(0,(-1.0,-1.35,.75)),(T,(.75,-1.45,.70))],[(0,(-1.15,.1,0)),(T,(.45,.1,0))],mm=36,f=3.4); bitir(.9)
def i4b():                                                      # dort kredi karti = 3,5 mm (gercekte 0,76 mm x4 = 3,04; 'about')
    basla('approaching_storm',.12,arka=0.); mesh('zem',[(-2,-2,0),(2,-2,0),(2,2,0),(-2,2,0)],[(0,1,2,3)],[pbr('zm','seaside_rock',3.,(.9,.88,.84),nor=.7,uv='obj',puruz=.55)]); mesh('ard',[(-3,1.4,-1),(3,1.4,-1),(3,1.4,2.5),(-3,1.4,2.5)],[(0,1,2,3)],[pbr('ardm','medieval_blocks_05',.8,(.55,.55,.58),nor=1.2,uv='obj',puruz=.7)]); R=[(.05,.20,.42),(.62,.42,.10),(.34,.05,.06),(.08,.10,.11)]; al=duz('cip',(.85,.62,.25),.25,Metallic=1.)
    for i in range(4):
        n=8; r=.032; w,h,d=.428,.27,.0076*1.15; P=[]
        for cx,cy,a0 in ((w-r,h-r,0),(-w+r,h-r,90),(-w+r,-h+r,180),(w-r,-h+r,270)): P+=[(cx+r*math.cos(math.radians(a0+90*k/n)),cy+r*math.sin(math.radians(a0+90*k/n))) for k in range(n+1)]
        k=len(P); o=mesh('kart',[(x,y,0) for x,y in P]+[(x,y,d) for x,y in P],[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(j,(j+1)%k,(j+1)%k+k,j+k) for j in range(k)],[duz(f'k{i}',R[i],.28,Coat_Weight=.6)],smooth=False); c=kutu(-.26,.05,d+.0006,.10,.08,.0014,al,pah=.0004); c.parent=o; [setattr(kutu(-.04+.0,-.10,d+.0005,.60,.028,.0012,duz('no',(.7,.7,.7),.3,Metallic=.8)),'parent',o)]; t0=.25+i*T*.15; rz=(-6,3,-2,5)[i]
        for t,z,rr in ((0,.9,40),(t0,.9,40),(t0+.4,.0+i*.0092,rz),(T,.0+i*.0092,rz)): o.location=(.004*i,.003*i,z); o.rotation_euler=(0,0,math.radians(rr)); o.keyframe_insert('location',frame=t*RF); o.keyframe_insert('rotation_euler',frame=t*RF)
    alan((-.9,-1.,1.1),(0,0,0),15,.4,(.78,.90,1.)); alan((1.2,.4,.5),(0,0,0),10,.3,(1,.66,.36)); cam([(0,(.55,-1.25,.55)),(T,(.25,-.95,.13))],[(0,(0,0,.05)),(T,(0,-.1,.03))],mm=40,f=3.2); bitir(.95)
def i4c(): firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=2.4,den=(0.,.8)); cam([(0,(-3,-20,8.6)),(T,(3,-22,8.8))],[(0,(0,0,22.)),(T,(0,0,24.))],mm=22); bitir(.4)
def i5(): kesit_dunya(); cam([(0,(4,-44,4.)),(T,(-2,-29,-3.))],[(0,(0,0,4.)),(T,(0,0,-3.))],mm=32); bitir(.5)
def i6():                                                       # 3.000 ton isteniyordu, ~1.000 oldu
    basla('approaching_storm',.10,arka=0.); mesh('zem',[(-34,-18,0),(34,-18,0),(34,12,0),(-34,12,0)],[(0,1,2,3)],[pbr('zm','concrete_floor_worn_001',.18,(.5,.52,.55),nor=.7,uv='obj',puruz=.3)]); mesh('ard',[(-34,9,-1),(34,9,-1),(34,9,34),(-34,9,34)],[(0,1,2,3)],[pbr('ardm','medieval_blocks_05',.10,(.42,.45,.50),nor=1.3,uv='obj',puruz=.7)]); c=duz('cel',(.40,.43,.46),.30,Metallic=1.); h=parla('hy',(1,.45,.14),5.); t0=T*.66
    for i,x in enumerate((-3.4,0,3.4)):
        for a,b in (((-1.2,-1.2),(1.2,-1.2)),((1.2,-1.2),(1.2,1.2)),((1.2,1.2),(-1.2,1.2)),((-1.2,1.2),(-1.2,-1.2))):
            for z in (.05,6.5): v,f=boru([(x+a[0],a[1],z),(x+b[0],b[1],z)],.035,6); mesh('hy',v,f,[h])
            v,f=boru([(x+a[0],a[1],.05),(x+a[0],a[1],6.5)],.035,6); mesh('hy',v,f,[h])
    for k in range(10):
        o=kutu(-3.4,0,.36+k*.64,2.2,2.2,.60,c,pah=.04); z=.36+k*.64; t=t0+k*T*.024
        for tt,zz in ((0,16),(t,16),(t+.38,z),(t+.44,z+.06),(t+.50,z)): o.location.z=zz; o.keyframe_insert('location',frame=tt*RF)
    alan((-9,-9,10),(0,0,3),2400,3,(.72,.86,1.)); alan((10,-3,4),(0,0,3),900,2,(1,.64,.34)); cam([(0,(6.5,-15,2.2)),(T,(-2.5,-16.5,3.6))],[(0,(0,0,3.3)),(T,(0,0,3.4))],mm=30); bitir(.8)
def i7(): L=halat_yakin(True,(3,4,5,12,13,14,15)); R=random.Random(3); alan((-1.6,-1.8,1.2),(0,0,.1),60,.4,(.62,.82,1.)); alan((1.8,-.8,-.6),(0,0,0),46,.4,(1,.58,.28)); cam([(0,(-.9,-2.0,-.9)),(T,(.7,-1.75,.75))],[(0,(0,0,-.5)),(T,(.05,0,.5))],mm=40,f=2.4); bitir(1.)
def i8():                                                       # halatlar soner, kule durur
    h=kesit_dunya(); b=bs(h)
    for t,v in ((0,6.),(T*.25,6.),(T*.30,1.),(T*.36,5.),(T*.42,.6),(T*.48,3.),(T*.55,.05)): b.inputs['Emission Strength'].default_value=v; b.inputs['Emission Strength'].keyframe_insert('default_value',frame=t*RF)
    b.inputs['Base Color'].default_value=(.10,.05,.03,1); cam([(0,(-2,-26,-3.)),(T,(2,-46,9.))],[(0,(0,0,-2.)),(T,(0,0,11.))],mm=32); bitir(.5)
def i9():                                                       # genisleyen ayak: yukaridan halkalar
    insaat(dolcek=2.); yukselen([(0,40.),(T,40.)],ust=False); ayak(L=[(0,.62),(T*.2,.62),(T*.36,.78),(T*.5,.78),(T*.66,1.),(T,1.)]); m=parla('hy3',(1,.45,.14),6.)
    for r,t in ((5.55,T*.05),(6.95,T*.36),(8.85,T*.66)): v,f=boru([(r*math.sin(a),-r*.92*math.cos(a),9.06) for a in np.linspace(0,2*math.pi,73)],.05,5,False); gos(mesh('hy3',v,f,[m]),t)
    cam([(0,(-9,-16,25.)),(T,(7,-17,21.))],[(0,(0,-1,9.)),(T,(0,-1,9.))],mm=30); bitir(.5)
def i10(): firtina(kesik=None,H=16.,dy=13.,ic=False,kapi_ac=0.); cam([(0,(9,-13.5,9.7)),(T,(2,-15.5,9.6))],[(0,(0,0,20.)),(T,(0,0,22.))],mm=20); bitir(.4)
# --- KAPANIS
def j1():                                                       # son bekciler gider: katlar tek tek soner
    ic_dekor(1.,su_=True,kapi_ac=0.,on=2600.,arka=5000.,gokg=.55); G=[(o,o.location.z) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT']
    for o,z in G:
        t=T*(.72-.14*sum(z>k for k in KAT[1:5])) if z>9 else .1
        o.data.keyframe_insert('energy',frame=0); o.data.keyframe_insert('energy',frame=t*RF); o.data.energy=0; o.data.keyframe_insert('energy',frame=t*RF+1)
    for n in ('barrel_stove',): pass
    cam([(0,(-4,-16,17.)),(T,(-7,-24,15.5))],[(0,(0,0,16.)),(T,(0,0,17.))],mm=32); bitir(.6)
def j2a(): ic_dekor(.0); madalyon(); alan((3.2,-3.2,20.4),(-.3,1.,17.2),260,.35,(.75,.88,1.)); cam([(0,(-1.3,-2.9,17.5)),(T,(-.7,-2.3,17.7))],[(0,(.3,.9,17.4)),(T,(.2,1.,17.6))],mm=23); bitir(1.5)
def j2b():                                                      # uc kirmizi cakis
    firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=2.6,den=(0.,.9),on=900.,arka=2200.,gokg=.16); e=isin(g=1.1,devir=.0,renk=(1,.10,.05),n=3); m=bpy.data.materials['isn'].node_tree; mu=[n for n in m.nodes if n.type=='MATH' and n.operation=='MULTIPLY'][-1]; b=bs(bpy.data.materials['isik']); l=nokta(0,0,ZT+3.1,0,(1,.12,.06),.3); K_=[(0,0.)]
    for i in range(3): t=T*(.16+.22*i); K_+=[(t,0.),(t+.10,1.),(t+.42,1.),(t+.62,0.)]
    for t,v in K_: mu.inputs[1].default_value=1.2*v; mu.inputs[1].keyframe_insert('default_value',frame=t*RF); b.inputs['Emission Strength'].default_value=2+90*v; b.inputs['Emission Strength'].keyframe_insert('default_value',frame=t*RF); l.data.energy=14000*v; l.data.keyframe_insert('energy',frame=t*RF)
    e.rotation_euler=(0,0,.5); cam([(0,(-28,-46,11.)),(T,(-24,-48,12.))],[(0,(0,0,25.)),(T,(0,0,25.))],mm=33); bitir(1.0)
def j3(): firtina(kesik=None,H=20.,dy=9.,ic=False,kapi_ac=0.,on=2600.,arka=9000.,gokg=.35); isin(g=.5,devir=.05,renk=(1,.12,.06)); cam([(0,(-8,-27,13.)),(T,(2,-24,14.))],[(0,(0,0,15.5)),(T,(0,0,15.))],mm=30); bitir(.9)
def j4(): firtina(kesik=None,dalga=False,oda=False,kapi_ac=0.,su_=False,on=2600.,arka=5000.,gokg=.4); [setattr(o.data,'energy',0) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT']; cam([(0,(.9,-10.2,10.7)),(T,(.6,-9.4,10.6))],[(0,(0,-4,10.5)),(T,(0,-4,10.5))],mm=34); bitir(1.9)
def j5():                                                       # sen olsan? lamba odasindan helikoptere bakis
    basla(None); gok((.04,.05,.07),(.26,.30,.34),1.); g=duz('dik',(.13,.025,.02),.45,Metallic=.4); r=2.6; n=14
    for i in range(n): a=2*math.pi*i/n; kutu(r*math.cos(a),r*math.sin(a),1.4,.08,.08,3.2,g)
    halka([(2.75,-.3),(2.75,.0)],48,0,g,'alt'); halka([(2.8,2.95),(1.9,3.3),(.6,4.)],48,0,g,'cati',kapak=False); [mesh('kor',*boru([(3.6*math.cos(a),3.6*math.sin(a),z) for a in np.linspace(0,2*math.pi,49)],.03,6,False),[g]) for z in (.45,1.0)]; kisi('ayakta',(.35,-.55,0.),0); d=deniz(0.,z=-40.,olcek=6.,boy=90,tekrar=4); d.location.y-=20; akit(d.modifiers['o'],'time',0.,.8); h=helikopter((-34,-95,16.),-14,T); h.keyframe_insert('location',frame=0); h.location=(-5,-34,6.); h.keyframe_insert('location',frame=T*RF); alan((0,-30,20),(0,0,1),14000,10,(.8,.9,1.)); nokta(.5,1.6,1.5,60,(1,.5,.25),.2); cam([(0,(-.5,1.9,1.75)),(T,(-.25,1.0,1.75))],[(0,(-.35,-3,1.65)),(T,(-.45,-3,1.75))],mm=24,sars=1.2); bitir(.75)

def a5():                                                       # fotografcinin gozu: helikopterden kapiya dogru
    firtina(kesik=None,H=19.,dy=9.5); Y0(); cam([(0,(7.5,-41.,19.)),(T*.4,(4.5,-39.5,18.)),(T,(1.5,-37.5,17.))],[(0,(1.4,-2.,15.5)),(T*.4,(.4,-3.,14.2)),(T,(0.,-3.5,13.4))],mm=50,sars=2.4); bitir(.4)
def h5c():                                                      # kapinin icinden: su iki yandan kapanir, siluet
    firtina(kesik=None,dalga=False,oda=False,su_=True,gokg=1.6,dolcek=4.2); kisi('ayakta',(.0,-4.6,9.03),0); alan((0,-60,40),(0,-4,10),90000,20,(.85,.93,1.)); cam([(0,(.25,-1.0,10.5)),(T,(.05,-1.9,10.6))],[(0,(0,-8,10.7)),(T,(0,-9,10.75))],mm=24,sars=2.); bitir(.7)
