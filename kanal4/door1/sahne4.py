# sahne4.py : baglanti cekimleri (sahne.py icinden exec)
exec(open('/home/user/Filmler/kanal4/door1/sahne3.py').read())
def a9(): insaat(dolcek=3.4,den=(0.,1.)); ayak(.62); yukselen([(0,40.),(T,40.)],ust=False); [o.__setattr__('hide_render',False) for o in bpy.data.objects if o.name.split('.')[0] in ('kor','sac','fo1','fo2','fo3','lamba')]; cam([(0,(-9.5,-16,20.)),(T,(-5.,-14.5,10.2))],[(0,(0,0,17.)),(T,(0,-.5,9.4))],mm=30); bitir(.5)
def b4b():                                                      # uc isik kalir
    acik_deniz(0.,2.2,1.) if False else basla(None); gok((.03,.04,.05),(.10,.13,.16),.7); d=deniz(2.,z=0.,olcek=.55,boy=60,tekrar=3); akit(d.modifiers['o'],'time',2.,.8); d.location=(-90,-60,0); R=random.Random(4)
    for i,(x,y) in enumerate(((-3.4,3.),(.6,6.5),(4.4,1.8))):
        o=mesh('can',*boru([(x+.42*math.cos(a),y+.42*math.sin(a),0) for a in np.linspace(0,2*math.pi,33)],.11,10,False),[duz('cn',(.72,.62,.50),.6)]); l=nokta(x,y,.75,38,(1,.50,.20),.08); q=mesh('fnr',*kure(.07,12,8)[:2],[parla('fn',(1,.55,.2),50.)]); q.location=(x,y,.42)
        for f in range(0,int(T*RF)+3): z=.35*math.sin(f/RF*1.3+i*2)+.12*math.sin(f/RF*2.9+i); o.location.z=z+.05; l.location.z=z+.75; q.location.z=z+.42; [w.keyframe_insert('location',frame=f) for w in (o,l,q)]
        yansimasiz(l)
    yansimasiz(alan((-20,30,26),(0,4,0),9000,14,(.6,.78,1.))); cam([(0,(-.6,-9.,3.0)),(T,(.4,-11.5,3.8))],[(0,(0,4,.3)),(T,(.2,4,.4))],mm=30); bitir(.9)
def sapka(k=1.): 
    m=duz('sapkam',(.004,.004,.006),.34); e=bpy.data.objects.new('sapka',None); bpy.context.scene.collection.objects.link(e); o=halka([(.62,.0),(.63,.03),(.36,.05),(.34,.1),(.335,.45),(.37,.80),(.36,.83)],48,0,m,'spk',smooth=True); o.parent=e; o=halka([(.345,.09),(.342,.20)],48,0,duz('kur',(.10,.02,.02),.6),'kur',kapak=False); o.parent=e; e.scale=(k,)*3; return e
def c0():                                                       # Paris'te calisma odasi: silindir sapka, baston, eldiven
    calisma(); s=sapka(.24); s.location=(.03,.02,0); b=duz('bst',(.03,.018,.012),.25); g=altin(); v,f=boru([(-.55,-.16,.012),(.60,-.27,.012)],.011,12); mesh('bas',v,f,[b]); q=mesh('top',*kure(.024,20,14)[:2],[g]); q.location=(-.565,-.158,.022); alev(-.30,.18,.228); halka([(.035,0),(.032,.02),(.012,.03),(.012,.13),(.016,.14),(.0105,.14),(.010,.20)],24,0,g,'mumluk',smooth=True).location=(-.30,.18,0); kagit(.33,.12,0,12,muhur=False,tohum=6); alan((.7,-.8,.8),(0,0,.1),7,.5,(1,.76,.5)); cam([(0,(-.30,-.78,.24)),(T,(.02,-.66,.20))],[(0,(0,.02,.10)),(T,(.02,.02,.10))],mm=40,f=2.6); bitir(1.05)
def c6():                                                       # en iyi lamba: mercek yanar, doner
    basla(None); gok((.002,.003,.005),(.010,.016,.024),.6); L=mercek(); e=bpy.data.objects.new('mrc',None); bpy.context.scene.collection.objects.link(e); [setattr(o,'parent',e) for o in L]; e.keyframe_insert('rotation_euler',frame=0); e.rotation_euler=(0,0,T*.9); e.keyframe_insert('rotation_euler',frame=T*RF); dogrusal(e); alan((-3,-3,4),(0,0,1.1),420,.7,(.62,.80,1.)); alan((3.5,1.5,2.5),(0,0,1.1),320,.6,(1,.66,.34)); alan((0,4,2.),(0,0,1.1),260,1.,(.6,.8,1.)); nokta(0,0,1.15,50,(1,.66,.34),.10); cam([(0,(-1.6,-3.7,.7)),(T,(.7,-3.4,1.5))],[(0,(0,0,1.05)),(T,(0,0,1.2))],mm=36,f=3.); bitir(.9)
def c7():                                                       # muhur iner: para onlarin
    calisma(); kagit(0,0,0,-4,muhur=False,tohum=11); g=altin(); mm=mumdisk('mm',.0215,.0045); mm.location=(.04,-.075,.0215); d=halka([(.0165,0),(.0165,.010),(.010,.018),(.009,.050),(.014,.062),(.015,.085),(.006,.098)],36,0,g,'dmg',smooth=True); t0=T*.42
    gos(mm,t0-.02)
    for t,z,s in ((0,.42,.05),(t0-.30,.42,.05),(t0,.0215,.05),(t0+.02,.0215,1),(t0+.75,.0215,1),(t0+1.5,.22,1)): d.location=(.04+(z>.1)*.03,-.075,z); d.keyframe_insert('location',frame=t*RF); mm.scale=(max(s,.9),max(s,.9),s); mm.keyframe_insert('scale',frame=t*RF)
    alev(-.24,.18,.228); halka([(.035,0),(.032,.02),(.012,.03),(.012,.13),(.016,.14),(.0105,.14),(.010,.20)],24,0,g,'mumluk',smooth=True).location=(-.24,.18,0); alan((.6,-.6,.7),(0,0,0),6,.4,(1,.76,.5)); cam([(0,(.30,-.46,.27)),(T,(.17,-.36,.17))],[(0,(.02,-.03,.02)),(T,(.035,-.06,.02))],mm=40,f=2.8); bitir(1.05)
def d0():                                                       # yedi yil: yedi tas; ilki yanar
    basla(None); gok((.004,.008,.012),(.03,.05,.07),.5); K=pbr('tk','rough_block_wall',.45,(.75,.78,.82),nor=1.,uv='obj',puruz=.55); Y=pbr('tky','rough_block_wall',.45,(1.25,.62,.20),nor=1.3,uv='obj',puruz=.5); b_=bs(Y); q_=b_.inputs['Base Color'].links; (Y.node_tree.links.new(q_[0].from_socket,b_.inputs['Emission Color']) if q_ else setattr(b_.inputs['Emission Color'],'default_value',(1,.5,.15,1))); b_.inputs['Emission Strength'].default_value=1.15; z=pbr('zm','concrete_floor_worn_001',.3,(.35,.38,.42),nor=.7,uv='obj',puruz=.22); mesh('zem',[(-30,-20,0),(30,-20,0),(30,30,0),(-30,30,0)],[(0,1,2,3)],[z]); t0=T*.38
    for i in range(7): kutu((i-3)*2.1,i*.25,1.6,1.35,.55,3.2,K,'t',pah=.05)
    y=kutu(-6.3,0,1.6,1.36,.57,3.21,Y,'y',pah=.05); gos(y,t0); l=nokta(-6.3,-1.3,1.8,0,(1,.5,.2),.3)
    for t,v in ((0,0),(t0-.01,0),(t0+.15,520),(t0+.6,300)): l.data.energy=v; l.data.keyframe_insert('energy',frame=t*RF)
    alan((-10,-8,9),(0,0,1.5),1500,3,(.60,.76,1.)); alan((10,-3,5),(1,0,1.5),700,2,(.7,.82,1.)); cam([(0,(2.6,-12.5,2.6)),(T*.35,(.8,-11.,2.4)),(T,(-5.4,-4.6,1.9))],[(0,(0,0,1.7)),(T*.35,(-.8,0,1.7)),(T,(-6.2,0,1.65))],mm=30); bitir(.85)
def d7(): insaat(dolcek=3.,den=(0.,1.2),on=9000.); ayak(.62); yukselen([(0,17.2),(T,17.9)],ust=False); hayalet(18.6,30.4,7,g=4.); cam([(0,(-16,-30,7.)),(T,(-10,-31,8.5))],[(0,(0,0,18.)),(T,(0,0,18.5))],mm=30); bitir(.5)
def e2():                                                       # ilk aksam: sakin deniz, altin isik
    basla(None); gok((.20,.15,.22),(.72,.36,.17),1.); kule(kesik=None,kapi=True,ic=False,kapi_ac=0.); ayak(.62); kaya(4.4,11.,7.,5); d=deniz(0.,olcek=1.1); akit(d.modifiers['o'],'time',0.,.8); [setattr(alan(*q),'visible_glossy',False) for q in (((-42,-12,13),(0,0,15),230000,12,(1,.50,.20)),((20,-30,34),(0,0,14),16000,14,(.6,.72,1.)))]; isin(g=.35,devir=.05,renk=(1,.62,.36)); cam([(0,(19,-38,17.)),(T,(9,-43,19.))],[(0,(-4,0,14.5)),(T,(-3,0,15.))],mm=27); bitir(.35)
def e3b(): firtina(kesik=None,H=18.,dy=8.,kapi_ac=0.); ayak(.62); cam([(0,(-19,-20,18.)),(T,(-17.5,-19,18.6))],[(0,(0,0,20.)),(T,(0,0,20.4))],mm=28,sars=7.); bitir(.45)
def e3c(): e3(True)
def e4b():                                                      # kirik fener odasi, bekci alevin basinda, su iceri savrulur
    basla(None); gok((.010,.016,.028),(.07,.10,.14),.8); L=mercek(); [setattr(o.location,'z',o.location.z+.2) for o in L]; g=duz('dik',(.16,.03,.02),.4,Metallic=.4); r=2.3; n=12
    for i in range(n):
        a=2*math.pi*(i+.5)/n
        if i not in (8,9,10): kutu(r*math.cos(a+math.pi/n),r*math.sin(a+math.pi/n),1.4,.09,.09,3.2,g)
    halka([(2.4,-.3),(2.4,.0)],48,0,g,'alt'); halka([(2.45,2.95),(1.9,3.3),(.6,4.)],48,0,g,'cati',kapak=False); z=pbr('zm','concrete_floor_worn_001',.8,(.5,.5,.52),uv='obj',puruz=.22); mesh('zem',[(-3,-3,.0),(3,-3,.0),(3,3,.0),(-3,3,.0)],[(0,1,2,3)],[z]); kisi('ayakta',(-1.2,-.35,0.),75); nokta(-.1,-.75,1.45,60,(1,.60,.28),.12); alan((1.8,5.,3.4),(0,0,1.4),1100,2,(.62,.80,1.)).visible_camera=False; cam([(0,(1.2,-3.4,1.6)),(T,(.5,-3.1,1.5))],[(0,(-.45,.1,1.35)),(T,(-.4,.1,1.35))],mm=24,sars=4.5); bitir(1.0)
def e4c(): firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=5.,den=(0.,1.5),on=700.,arka=2400.,gokg=.2); ayak(.62); isin(g=1.,devir=.10,renk=(1,.60,.34)); l=nokta(0,0,ZT+3.1,9000,(1,.55,.28),.3); cam([(0,(-22,-44,10.)),(T,(-14,-46,12.))],[(0,(0,0,21.)),(T,(0,0,21.))],mm=32,sars=1.6); bitir(1.)
def e6a(): firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=3.6,den=(0.,1.2)); ayak(.62); cam([(0,(24,-27,19.)),(T,(15,-33,17.5))],[(0,(0,0,15.)),(T,(0,0,15.5))],mm=28); bitir(.45)
def e9(): kesit_dunya(halat=False,yakin=True); cam([(0,(3.2,-7.,-15.2)),(T,(-2.6,-9.,-12.2))],[(0,(0,0,-15.)),(T,(0,0,-11.4))],mm=30); bitir(.9)
def f2d():                                                      # bronz portre, sallanan isik
    ic_dekor(.35); md=madalyon(); l=spot((-1.0,-.9,19.3),(0,2.4,18.15),150,26,(1,.80,.52),.25)
    for f in range(0,int(T*RF)+3): t=f/RF; l.location.x=-1.0+.75*math.sin(t*1.5); l.keyframe_insert('location',frame=f)
    cam([(0,(-.9,-.3,17.7)),(T,(-.45,.35,17.85))],[(0,(-.05,2.4,18.12)),(T,(0,2.4,18.15))],mm=40,f=3.4,sars=2.2); bitir(.85)
def f3a():                                                      # 20 gun icerde, 10 gun evde: duvara cizikler
    basla('approaching_storm',.06,arka=0.); mesh('dv',[(-5,0,-2),(5,0,-2),(5,0,4),(-5,0,4)],[(0,1,2,3)],[pbr('dvm','concrete_floor_worn_001',.45,(.95,.74,.50),nor=.9,uv='obj',puruz=.9)]); A=parla('t1',(1,.46,.14),7.); B=parla('t2',(.35,.72,1.),6.); R=random.Random(7)
    for i in range(30):
        b=i<20; k=i if b else i-20; x=-1.30+(k//5)*.72+(k%5)*.115 if b else -.94+(k//5)*.72+(k%5)*.115+.36; z=1.45 if b else .55; m=A if b else B; t=.25+i*.085 if b else .25+20*.085+.55+k*.085
        if k%5==4: c=k//5; P=[((-1.30+c*.72-.05) if b else (-.58+c*.72-.05),-.012,z-.16),((-1.30+c*.72+.41) if b else (-.58+c*.72+.41),-.012,z+.15)]
        else: P=[(x+R.uniform(-.012,.012),-.012,z-.21),(x+R.uniform(-.012,.012),-.012,z+.21)]
        o=mesh('cz',*boru([tuple(np.array(P[0])*(1-u)+np.array(P[1])*u+np.array([R.uniform(-.004,.004),0,0])) for u in np.linspace(0,1,8)],.014,6),[m]); gos(o,t)
    alan((-2.6,-2.6,3.),(0,0,1),70,.6,(1,.70,.42)); alan((2.4,-1.4,-.4),(0,0,1),24,.4,(.5,.7,1.)); cam([(0,(-1.0,-3.1,1.35)),(T,(.35,-3.3,1.1))],[(0,(-.35,0,1.2)),(T,(.05,0,1.05))],mm=36); bitir(.9)
def f3b():                                                      # tekne yanasamaz
    firtina(kesik=None,dalga=False,ic=False,kapi_ac=0.,dolcek=3.8,den=(0.,1.1)); kayik(13.,-17.,3.1,25,7.5); cam([(0,(19.,-31.,6.)),(T,(16.,-34.,7.))],[(0,(7.,-8.,8.)),(T,(6.,-7.,9.))],mm=30,sars=2.2); bitir(.45)
def f6c():                                                      # parlatilan pirincler
    basla('approaching_storm',.10,arka=0.); mesh('masa',[(-3,-1.2,0),(3,-1.2,0),(3,1.6,0),(-3,1.6,0)],[(0,1,2,3)],[pbr('mw','dark_paneled_wood',1.6,(1.5,1.1,.75),nor=.5,uv='obj',puruz=.34)]); mesh('ard',[(-4,1.6,-1),(4,1.6,-1),(4,1.6,4),(-4,1.6,4)],[(0,1,2,3)],[pbr('ar','concrete_floor_worn_001',.6,(1.1,.8,.5),uv='obj',puruz=.9)]); koy('brass_goblets',.10,.02,0,.34); koy('Lantern_01',-.52,.18,0,.62,30); nokta(-.52,.18,.28,14,(1,.55,.24),.05); l=spot((-1.4,-1.6,1.3),(0,0,.15),90,22,(1,.86,.62),.3)
    for f in range(0,int(T*RF)+3): l.location.x=-1.4+2.6*f/RF/T; l.keyframe_insert('location',frame=f)
    alan((1.2,.7,1.),(0,0,.2),12,.4,(.6,.8,1.)); cam([(0,(.75,-1.10,.42)),(T,(.05,-1.0,.36))],[(0,(-.08,.05,.18)),(T,(-.12,.05,.19))],mm=42,f=2.4); bitir(1.5)
def a5h():                                                      # helikopter yakindan, arkada fener ve dalga (deklansor oncesi)
    firtina(kesik=None,ic=False,H=17.,dy=11.,kapi_ac=0.,dolcek=4.4,den=(0.,.8)); h=helikopter((0,0,0),0,T)
    for f in range(0,int(T*RF)+3): t=f/RF; h.location=(-13.5+t*1.1,-45.5+.3*math.sin(t*1.7),20.4+.35*math.sin(t*2.6)); h.rotation_euler=(math.radians(7+2*math.sin(t*2.1)),math.radians(5*math.sin(t*1.6)),math.radians(66-4*t)); h.keyframe_insert('location',frame=f); h.keyframe_insert('rotation_euler',frame=f)
    alan((-34,-62,38),(-12,-45,20),30000,12,(.78,.89,1.)); alan((4,-30,34),(-12,-45,20),16000,10,(.6,.8,1.)); cam([(0,(-19.5,-57.5,18.9)),(T,(-16.5,-58.,19.3))],[(0,(-10.,-43,20.1)),(T,(-9.,-43,20.2))],mm=33,sars=3.); bitir(.5)
def g4():                                                       # helikopter firtina denizinin ustunde (yandan)
    basla(None); gok((.05,.065,.085),(.24,.31,.37),1.); d=deniz(1.,z=0.,olcek=5.,boy=90,tekrar=5); d.location=(-160,-60,0); h=helikopter((0,0,17.),-90,T); h.rotation_euler=(math.radians(10),0,math.radians(-90)); d.keyframe_insert('location',frame=0); d.location.x+=-T*24; d.keyframe_insert('location',frame=T*RF); dogrusal(d)
    for f in range(0,int(T*RF)+3): t=f/RF; h.location=(1.2*math.sin(t*.9),.5*math.sin(t*1.3),17+.7*math.sin(t*2.1)); h.rotation_euler=(math.radians(10+3*math.sin(t*1.7)),math.radians(4*math.sin(t*2.3)),math.radians(-90)); h.keyframe_insert('location',frame=f); h.keyframe_insert('rotation_euler',frame=f)
    alan((-30,-30,50),(0,0,17),60000,16,(.75,.88,1.)); alan((20,40,40),(0,0,17),50000,16,(.6,.8,1.)); cam([(0,(4.,-14.,18.5)),(T,(-3.,-12.5,18.))],[(0,(-.5,0,17.)),(T,(0,0,17.2))],mm=30,sars=2.2); bitir(.45)
def g4b():                                                      # kuleye dogru ucus
    firtina(kesik=None,H=15.,dy=16.,kapi_ac=0.,ic=False,dolcek=4.8); isin(g=.35,devir=.05,renk=(1,.30,.16)); h=helikopter((8,-84,25.),180,T); 
    for f in range(0,int(T*RF)+3): t=f/RF; h.location=(7-3*t/T+.6*math.sin(t*1.3),-82+34*t/T,25.+.6*math.sin(t*2.)); h.rotation_euler=(math.radians(9),math.radians(5*math.sin(t*1.1)),math.radians(180)); h.keyframe_insert('location',frame=f); h.keyframe_insert('rotation_euler',frame=f)
    cam([(0,(11.,-99.,30.)),(T,(6.5,-66.,29.))],[(0,(4.,-60,23.)),(T,(1.5,-20,21.5))],mm=30,yumusak=False,sars=2.); bitir(.45)
def g6a():                                                      # projektor tepeyi tarar
    firtina(kesik=(26.6,30.3),H=17.,dy=11.,kapi_ac=0.,on=9000.,arka=14000.,gokg=.6); kisi('ayakta',(.3,-.9,KAT[5]+.03),0); nokta(.2,-.6,KAT[5]+2.2,70,(1,.6,.3),.15); l=spot((-18,-34,36),(0,-2,28.5),90000,7,(.95,.97,1.),.3); e=bpy.data.objects.new('hdf',None); bpy.context.scene.collection.objects.link(e); [l.constraints.remove(c) for c in list(l.constraints)]; c=l.constraints.new('TRACK_TO'); c.target=e; c.track_axis='TRACK_NEGATIVE_Z'; c.up_axis='UP_Y'
    for t,p in ((0,(-3,-4,33.)),(T*.35,(2.,-4,30.5)),(T*.65,(-1.5,-4,26.5)),(T,(.2,-2,28.4))): e.location=p; e.keyframe_insert('location',frame=t*RF)
    cam([(0,(-9,-19,30.)),(T,(-5,-16.5,29.4))],[(0,(0,0,29.2)),(T,(0,0,28.7))],mm=32,sars=1.8); bitir(.6)
def ok_(P,m,r=.16,uc=.55):                                      # yerde kayan kalin ok
    P=[np.array(p,float) for p in P]; v,f=boru([tuple(p) for p in P],r,8); o=[mesh('ok',v,f,[m])]; d=P[-1]-P[-2]; d/=np.linalg.norm(d); n=np.array([-d[1],d[0],0]); a=P[-1]; o.append(mesh('uc',[tuple(a+n*uc),tuple(a-n*uc),tuple(a+d*uc*1.7),tuple(a+n*uc+[0,0,.12]),tuple(a-n*uc+[0,0,.12]),tuple(a+d*uc*1.7+[0,0,.12])],[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],[m],smooth=False)); return o
def h4p():                                                      # ustten plan: dalga batidan, kapi karaya bakar
    insaat(dolcek=2.6,su_=False,on=12000.); d=deniz(0.,z=3.2,olcek=1.5); yukselen([(0,12.2),(T,12.2)],ust=False); ayak(1.); M=parla('mv',(.05,.34,1.),1.5); K_=parla('kr',(1,.30,.05),1.9); r=3.75
    for i,x in enumerate((-5.6,-2.8,0,2.8,5.6)):
        yy=9.6-.05*x*x; L=ok_([(x,yy+5.5,10.6),(x,yy,10.6)] if abs(x)<4 else [(x,yy+5.5,10.6),(x,1.,10.6),(x*.97,-4.5,10.6)],M)
        for o in L:
            for t,y in ((0,13.+i%2),(T*.42,0.),(T,0.)): o.location.y=y; o.keyframe_insert('location',frame=t*RF)
    L=ok_([(0,-4.5,10.3),(0,-7.9,10.3)],K_,.17,.60); [gos(o,T*.52) for o in L]; q=kutu(0,-4.05,10.4,1.3,.35,1.9,K_); gos(q,T*.46); nokta(0,-6.,12.,300,(1,.5,.2),.3); nokta(0,.4,11.6,420,(1,.62,.30),.25); kisi('ayakta',(0,-2.7,9.05),0); cam([(0,(-3.,-5.5,41.)),(T,(2.,-9.,38.))],[(0,(0,.6,9.)),(T,(0,-1.3,9.))],mm=33,sars=.4); bitir(.7)
def i6a():                                                      # eski kayitlar
    calisma(); R=random.Random(6)
    for i in range(9):
        o=kagit(0,0,0,0,muhur=False,tohum=20+i,kiv=.006); t=.2+i*T*.085; x,y,r=R.uniform(-.06,.06),R.uniform(-.04,.04),R.uniform(-9,9)
        for tt,xx,zz,rr in ((0,.9,.05,r+30),(t,.9,.05,r+30),(t+.35,x,.004+i*.003,r),(T,x,.004+i*.003,r)): o.location=(xx,y,zz); o.rotation_euler=(0,0,math.radians(rr)); o.keyframe_insert('location',frame=tt*RF); o.keyframe_insert('rotation_euler',frame=tt*RF)
    alan((-.6,-.7,.8),(0,0,0),8,.4,(1,.80,.56)); alan((.9,.2,.6),(0,0,0),5,.3,(.6,.8,1.)); koy('Lantern_01',-.36,.22,0,.30,20); nokta(-.36,.22,.14,3,(1,.55,.24),.03); cam([(0,(.26,-.56,.36)),(T,(.02,-.44,.30))],[(0,(0,0,.02)),(T,(0,-.01,.03))],mm=36,f=2.8); bitir(1.05)
def i11():                                                      # acele: altin cep saati
    calisma(); g=altin(); e=bpy.data.objects.new('s',None); bpy.context.scene.collection.objects.link(e); k=duz('kad',(.80,.76,.66),.35); s=duz('sya',(.01,.01,.012),.4); r=.09
    for o in (halka([(r*1.02,0),(r*1.10,.008),(r*1.12,.016),(r*1.06,.026),(r*.98,.026),(r*.98,.018)],64,0,g,'gv',kapak=False,smooth=True),mesh('kd',[(0,0,.0177)]+[(r*.985*math.cos(2*math.pi*i/64),r*.985*math.sin(2*math.pi*i/64),.0177) for i in range(64)],[(0,1+i,1+(i+1)%64) for i in range(64)],[k])): o.parent=e
    for i in range(60): a=2*math.pi*i/60; u=.80 if i%5==0 else .89; o=kutu(r*(u+.94)/2*math.sin(a),r*(u+.94)/2*math.cos(a),.0182,.0030 if i%5==0 else .0010,r*(.94-u),.0006,s,rot=-math.degrees(a)); o.parent=e
    for n_,l,w,h in (('ak',.52,.0050,2*math.pi*T*.16),('yk',.78,.0034,2*math.pi*T*1.9)): q=bpy.data.objects.new(n_,None); bpy.context.scene.collection.objects.link(q); q.parent=e; o=kutu(0,r*l/2-.006,.0205 if n_=='ak' else .0215,w,r*l+.012,.0009,s); o.parent=q; q.rotation_euler=(0,0,1.); q.keyframe_insert('rotation_euler',frame=0); q.rotation_euler=(0,0,1.-h); q.keyframe_insert('rotation_euler',frame=T*RF); dogrusal(q)
    o=halka([(.010,0),(.010,.02),(.012,.024)],24,0,g,'kurma'); o.parent=e; o.location=(0,r*1.10,.012); o.rotation_euler=(-math.pi/2,0,0); v,f=boru([(.018*math.cos(a),r*1.38+.018*math.sin(a),.012) for a in np.linspace(0,2*math.pi,25)],.003,8,False); mesh('hlk',v,f,[g]).parent=e; e.rotation_euler=(0,0,.35); kagit(.20,.12,0,14,tohum=3); alan((-.5,-.6,.6),(0,0,0),6,.35,(1,.82,.58)); alan((.6,.3,.5),(0,0,0),5,.3,(.6,.8,1.)); cam([(0,(.16,-.30,.24)),(T,(.03,-.20,.20))],[(0,(0,0,.01)),(T,(0,.005,.015))],mm=40,f=2.8); bitir(1.05)
def j6(): firtina(kesik=None,H=16.,dy=15.,kapi_ac=0.,ic=False,dolcek=3.8,den=(0.,.9),on=5000.,arka=14000.,gokg=.6); isin(g=.5,devir=.04,renk=(1,.12,.06)); cam([(0,(17,-37,12.)),(T,(9,-46,14.))],[(0,(-7,0,17.)),(T,(-9,0,17.5))],mm=30); bitir(.6)
