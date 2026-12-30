# door1 ana dekor: La Jument benzeri fener (gercek olcu, metre). Kaya ustu z=0, sahanlik z=9, govde 26.2 m, sekizgen ~8.5 m, lamba dahil ~42 m sahanliktan yukari 33.
# Kamera -Y tarafindan bakar: kapi yuzu = ruzgar alti (kuzeydogu), dalga +Y'den (arkadan) gelir.
import bpy,math,random,sys,os,numpy as np
sys.path.insert(0,'/home/user/Filmler/kanal4/ball1'); import kit; kit.PH='/dev/shm/door/ph'; from kit import *
SUSUZ=os.environ.get('SUSUZ')=='1'                      # 30.12: su/dalga/gok cizilmez (alfa kalir); gercek goruntu gercek_su.py ile arkaya/one bindirilir
OR=[2.75,2.45,2.40,2.35,2.25,2.15,2.1]      # oda yaricaplari (duvar ~1,8 m -> yukarida ~1,2 m)
KAT=[9.,12.6,16.2,19.8,23.4,27.,30.6]; ZT=35.2
def Rd(z): return 4.6-(z-9)/21.5*1.0 if z<30.5 else 3.6+min(1,max(0,(z-30.5)/1.6))**1.4*.85      # dis yaricap (kose)
def tas(ad='tas',islak=.55,ton=(1,1,1)):
    """duzgun granit orgu: UV (metre) uzerinde tugla dokusu + tas basina ton + islaklik izi"""
    m=bpy.data.materials.new(ad); m.use_nodes=True; nt=m.node_tree; b=bs(m); N=nt.nodes.new; L=nt.links.new; uv=N('ShaderNodeUVMap'); uv.uv_map='uv'; ob=N('ShaderNodeTexCoord')
    br=N('ShaderNodeTexBrick'); br.offset=.5; [br.inputs[k].__setattr__('default_value',v) for k,v in (('Scale',1.),('Mortar Size',.018),('Mortar Smooth',.35),('Bias',0.),('Brick Width',.95),('Row Height',.42),('Color1',(.30,.285,.255,1)),('Color2',(.15,.15,.145,1)),('Mortar',(.045,.045,.042,1)))]; L(uv.outputs[0],br.inputs['Vector'])
    t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{kit.PH}/seaside_rock/renk.jpg',check_existing=True); t.projection='BOX'; t.projection_blend=.3; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.45,)*3; L(ob.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],t.inputs[0])
    ov=N('ShaderNodeMix'); ov.data_type='RGBA'; ov.blend_type='OVERLAY'; ov.inputs[0].default_value=.85; L(br.outputs['Color'],ov.inputs[6]); L(t.outputs[0],ov.inputs[7])
    no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.; no.inputs['Detail'].default_value=5; ms=N('ShaderNodeMapping'); ms.inputs['Scale'].default_value=(1.3,1.3,.10); L(ob.outputs['Object'],ms.inputs[0]); L(ms.outputs[0],no.inputs['Vector']); r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.40; r.color_ramp.elements[1].position=.62; r.color_ramp.elements[0].color=(.34,.36,.34,1); r.color_ramp.elements[1].color=(*ton,1); L(no.outputs[0],r.inputs[0])
    mu=N('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1.; L(ov.outputs[2],mu.inputs[6]); L(r.outputs[0],mu.inputs[7]); L(mu.outputs[2],b.inputs['Base Color'])
    rr=N('ShaderNodeMapRange'); rr.inputs['From Min'].default_value=.35; rr.inputs['From Max'].default_value=.65; rr.inputs['To Min'].default_value=.18; rr.inputs['To Max'].default_value=.18+islak; L(no.outputs[0],rr.inputs[0]); L(rr.outputs[0],b.inputs['Roughness'])
    h=N('ShaderNodeMath'); h.operation='MULTIPLY_ADD'; h.inputs[1].default_value=-1.; h.inputs[2].default_value=1.; L(br.outputs['Fac'],h.inputs[0]); bw=N('ShaderNodeRGBToBW'); L(t.outputs[0],bw.inputs[0]); h2=N('ShaderNodeMath'); h2.operation='MULTIPLY_ADD'; h2.inputs[1].default_value=.55; L(bw.outputs[0],h2.inputs[0]); L(h.outputs[0],h2.inputs[2]); bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.9; bu.inputs['Distance'].default_value=.035; L(h2.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); return m
def halka(prof,n,don,mat,ad,uvo=1.,kapak=True,smooth=False):
    """prof [(r,z)] cokgen donel govde (n kenar), UV metre"""
    vs=[];fs=[];uv=[]; m=len(prof); cev=2*math.pi*prof[0][0]
    for r,z in prof:
        for k in range(n+1): a=don+2*math.pi*k/n; vs.append((r*math.sin(a),-r*math.cos(a),z)); uv.append((cev*k/n*uvo,z*uvo))
    for i in range(m-1):
        for k in range(n): a=i*(n+1)+k; fs.append((a,a+1,a+n+2,a+n+1))
    if kapak:
        fs.append(tuple(range(n))[::-1]); fs.append(tuple((m-1)*(n+1)+k for k in range(n)))
    o=mesh(ad,vs,fs,[mat],uv,smooth=smooth)
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def kutu(x,y,z,sx,sy,sz,mat,ad='k',rot=0.,pah=0.):
    v=[(a*sx/2,b*sy/2,c*sz/2) for a in (-1,1) for b in (-1,1) for c in (-1,1)]; o=mesh(ad,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],[mat],smooth=False); o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(rot))
    if pah: q=o.modifiers.new('p','BEVEL'); q.width=pah; q.segments=2
    return o
def oy(o,c,sil=True,op='DIFFERENCE'):
    m=o.modifiers.new('b','BOOLEAN'); m.object=c; m.operation=op; m.solver='EXACT'; m.material_mode='TRANSFER'; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='b')
    if sil: bpy.data.objects.remove(c)
def cokgen(P,y0,y1,mat,ad='c'):
    n=len(P); vs=[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P]; fs=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; o=mesh(ad,vs,fs,[mat],smooth=False)
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def kule(kesik=(12.75,23.),kapi=True,yar=.98,ic=True,kapi_ac=104.):
    """kesik=(z0,z1): on duvarda ic odalari gosteren kemerli kesit; None = kapali kule"""
    T=tas(); K=pbr('kesit','seaside_rock',.5,(1.5,1.35,1.15),nor=.9,uv='obj',puruz=.85); siva=pbr('siva','concrete_floor_worn_001',.35,(2.1,1.75,1.25),nor=.5,uv='obj',puruz=.85,kir=.35); s=halka([(Rd(z),z) for z in [7.5,9,12,16,20,24,28,30.4,30.9,31.4,31.9,32.3,33.5,ZT]],8,math.pi/8,T,'kule')
    P=pbr('lambri','dark_paneled_wood',.42,(4.2,2.9,1.9),uv='obj',puruz=.42)
    if ic:
        for i,z in enumerate(KAT): c=halka([(OR[i],z),(OR[i],z+2.85)],48,0,P if i==2 else siva,'oda',smooth=True); oy(s,c)
    if kapi:
        c=cokgen([(-.62,9.02)]+[(.62*math.cos(a),10.75+.62*math.sin(a)) for a in np.linspace(math.pi,0,37)]+[(.62,9.02)],-9,-2.2,K); oy(s,c)
    if kesik:
        z0,z1=kesik; R=random.Random(3); w=2.12; k=lambda:R.uniform(-.10,.10); P2=[(-w+k(),z0+.1*j*0+z) for j,z in enumerate(np.linspace(0,z1-z0-1.6,12))]+[(w*math.cos(a)+k(),z1-1.6+1.6*math.sin(a)+k()) for a in np.linspace(math.pi,0,14)[1:-1]]+[(w+k(),z0+z) for z in np.linspace(z1-z0-1.6,0,12)]; oy(s,cokgen(P2,-9,-.35,K))
    # sahanlik + kaya + kapi soviesi
    B=halka([(9.6,-3),(9.3,0),(8.9,4),(8.6,7.6),(8.75,7.75),(8.75,8.6),(8.6,9.)],40,0,T,'sahanlik',smooth=False); B.scale=(1.,.92,1)
    if SUSUZ:                                                    # 30.12: sahanlik ustu islak kesme tas (eski hali kar gibi gorunuyordu)
        uz=pbr('ustzm','medieval_blocks_05',.30,(.42,.45,.48),nor=1.5,uv='obj',puruz=.30,kir=.35); nt=uz.node_tree; b=bs(uz); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.55; no.inputs['Detail'].default_value=6; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],no.inputs['Vector']); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.38; mr.inputs['From Max'].default_value=.62; mr.inputs['To Min'].default_value=.09; mr.inputs['To Max'].default_value=.52; nt.links.new(no.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Roughness'])
        mesh('ustz',[(8.56*math.cos(2*math.pi*k/96),8.56*.92*math.sin(2*math.pi*k/96),9.012) for k in range(96)],[tuple(range(96))],[uz],smooth=False)
    sv=pbr('sove','seaside_rock',.8,(1.7,1.6,1.45),nor=.8,uv='obj',puruz=.55)
    if kapi:
        ya=-Rd(9.8)*math.cos(math.pi/8)
        for i in range(5):
            for x in (-1,1): w=.42 if i%2 else .30; kutu(x*(.63+w/2),ya+.05,9.18+i*.355,w,.36,.345,sv,pah=.018)
        n=9
        for i in range(n):
            a=math.pi*(i+.5)/n; P=[(.63*math.cos(q),.63*math.sin(q)) for q in np.linspace(a-math.pi/n/2+.008,a+math.pi/n/2-.008,7)]+[(1.02*math.cos(q),1.02*math.sin(q)) for q in np.linspace(a+math.pi/n/2-.008,a-math.pi/n/2+.008,7)]; o=cokgen([(x,z+10.77) for x,z in P],ya-.13,ya+.25,sv,'kemer'); q=o.modifiers.new('p','BEVEL'); q.width=.014
        mv=pbr('kapi','weathered_planks',.55,(.20,.42,.50),uv='obj',puruz=.42,kir=.5,nor=1.4) if SUSUZ else pbr('kapi','dark_paneled_wood',.9,(.55,1.9,4.2),uv='obj',puruz=.38,kir=.55); h=bpy.data.objects.new('mentese',None); bpy.context.scene.collection.objects.link(h); h.location=(-.61,ya-.05,0); P=[(.02,9.04)]+[(.61+.59*math.cos(a),10.75+.59*math.sin(a)) for a in np.linspace(math.pi,0,33)]+[(1.20,9.04)]; g=cokgen(P,-.05,.05,mv,'kanat'); g.parent=h; dk=duz('dem',(.06,.05,.045),.4,Metallic=.8); q=g.modifiers.new('p','BEVEL'); q.width=.012
        for z in (9.5,10.1,10.7):
            for yy in (-.06,.06): q=kutu(.61,yy,z,1.12,.03,.09,dk,pah=.01); q.parent=h
        q=kutu(1.08,-.10,10.05,.05,.10,.20,dk,pah=.012); q.parent=h; h.rotation_euler=(0,0,math.radians(-kapi_ac)); h.name='mentese'
    # ust: korkuluk + fener odasi
    kr=duz('kirmizi',(.30,.022,.016),.42); halka([(4.75,ZT),(4.75,ZT+.28)],8,math.pi/8,T,'sac'); dm=duz('dem2',(.12,.02,.018),.4,Metallic=.3)
    for k in range(24): a=2*math.pi*k/24; kutu(4.45*math.sin(a),-4.45*math.cos(a),ZT+.85,.05,.05,1.15,dm)
    for z in (ZT+.8,ZT+1.4):
        v,f=boru([(4.45*math.sin(a),-4.45*math.cos(a),z) for a in np.linspace(0,2*math.pi,49)],.03,6,False); mesh('kor',v,f,[dm])
    halka([(1.9,ZT+.28),(1.9,ZT+2.0)],16,0,kr,'fo1',smooth=False); cam_=duz('cam',(1,.9,.8),.05,Transmission_Weight=1.,IOR=1.1); halka([(1.75,ZT+2.0),(1.75,ZT+4.3)],16,0,cam_,'fo2',kapak=False); halka([(2.05,ZT+4.3),(1.9,ZT+4.6),(1.0,ZT+5.7),(.35,ZT+6.1),(.35,ZT+6.5)],16,0,kr,'fo3',smooth=False)
    for k in range(16): a=2*math.pi*k/16; kutu(1.78*math.sin(a),-1.78*math.cos(a),ZT+3.15,.06,.06,2.3,kr)
    is_=duz('isik',(1,.75,.5),.5,Emission_Strength=30.); bs(is_).inputs['Emission Color'].default_value=(1,.30,.14,1); mesh('lamba',*kure(.32,16,10),[is_]).location=(0,0,ZT+3.1); return s
def nokta(x,y,z,guc,renk=(1,.56,.24),r=.10):
    l=bpy.data.lights.new('n','POINT'); l.energy=guc; l.color=renk; l.shadow_soft_size=r; o=bpy.data.objects.new('n',l); o.location=(x,y,z); bpy.context.scene.collection.objects.link(o); return o
def sigdir(e,boy,eksen=2):
    """modeli hedef olcuye getir, tabani 0'a oturt"""
    bpy.context.view_layer.update(); mn=np.array([1e9]*3); mx=-mn
    def dolas(o):
        nonlocal mn,mx
        if o.type=='MESH':
            for c in o.bound_box: p=np.array(e.matrix_world.inverted()@o.matrix_world@V(c)); mn=np.minimum(mn,p); mx=np.maximum(mx,p)
        for c in o.children: dolas(c)
    dolas(e); k=boy/(mx-mn)[eksen]; e.scale=(k,)*3; return -mn[2]*k,(mx-mn)*k
def koy(ad,x,y,z,boy,rot=0,eksen=2):
    e=model(ad); dz,ol=sigdir(e,boy,eksen); e.location=(x,y,z+dz); e.rotation_euler=(0,0,math.radians(rot)); return e
def merdiven(z0=9.,z1=12.55,r0=1.45,r1=2.74,tur=.72,n=19,a0=.12):
    """duvar boyunca donen tas basamaklar"""
    m=pbr('bas','seaside_rock',.6,(1.25,1.12,.95),nor=.8,uv='obj',puruz=.45)
    for i in range(n):
        a,b=[a0+2*math.pi*tur*(i+k)/n for k in (0,1.12)]; z=z0+(z1-z0)*(i+1)/n; P=[(r*math.cos(q),r*math.sin(q)) for r,q in ((r0,a),(r1,a),(r1,(a+b)/2),(r1,b),(r0,b))]; k=len(P); vs=[(x,y,z-.24) for x,y in P]+[(x,y,z) for x,y in P]; o=mesh('basamak',vs,[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(j,(j+1)%k,(j+1)%k+k,j+k) for j in range(k)],[m],smooth=False); q=o.modifiers.new('p','BEVEL'); q.width=.02
def odalar():
    """KAT[1]=mutfak, KAT[2]=seref salonu (mese lambri + baliksirti parke), KAT[3]=yatak odasi"""
    pk=pbr('parke','herringbone_parquet',.42,(1.05,.85,.62),uv='obj',puruz=.35); ta=duz('dosm',(.23,.14,.08),.6)
    for i in (0,1,2,3): halka([(OR[i]-.01,KAT[i]+.0),(OR[i]-.01,KAT[i]+.03)],48,0,pk if i==2 else ta,'zemin')
    z=KAT[1]+.03; koy('barrel_stove',-1.45,.75,z,.92); v,f=boru([(-1.45,.75,z+.9),(-1.45,.75,z+2.1),(-1.8,1.9,z+2.45)],.07,10); mesh('baca',v,f,[duz('bacam',(.03,.03,.03),.5,Metallic=.7)]); koy('Rockingchair_01',-.62,.15,z,1.12,35); koy('WoodenTable_02',.72,.15,z,.80); koy('Lantern_01',.56,.10,z+.80,.42); koy('brass_goblets',.98,.0,z+.80,.16); koy('WoodenChair_01',1.55,.15,z,1.02,-75); koy('GothicCabinet_01',.25,1.75,z,1.75); koy('alarm_clock_01',.0,1.70,z+1.75,.22); koy('Shelf_01',1.35,1.70,z+1.35,.6); koy('life_jacket',-.75,2.05,z+1.15,.75)
    z=KAT[2]+.03; koy('ArmChair_01',-.95,.30,z,1.15,28); koy('GothicCabinet_01',.95,1.45,z,1.95,-20); koy('WoodenTable_02',.45,.05,z,.72); koy('Lantern_01',.28,.05,z+.72,.40); koy('dutch_ship_medium',.70,.10,z+.72,.46,60); koy('book_encyclopedia_set_01',-.35,1.6,z+.0,.30); koy('Shelf_01',-.9,1.75,z+1.3,.6)
    z=KAT[3]+.03; koy('old_bed_frame',.25,.85,z,1.05,90); yt=duz('yatak',(.42,.38,.31),.95); bt=duz('battaniye',(.30,.045,.035),.97); y=kutu(.25,.85,z+.50,1.86,.84,.17,yt,'dosek',pah=.06); y=kutu(.45,.82,z+.61,1.42,.92,.09,bt,'bat',pah=.04); kutu(-.52,.85,z+.65,.34,.62,.13,yt,'yastik',pah=.055); koy('Barrel_01',-1.55,.85,z,.62); koy('alarm_clock_01',-1.55,.80,z+.62,.16); koy('Lantern_01',-1.40,.62,z+.62,.38); koy('Shelf_01',1.1,1.75,z+1.3,.6)
    for i,(x,y,g,r) in enumerate(((.40,-.10,80,(1,.55,.23)),(.35,.0,260,(1,.60,.28)),(-1.2,.3,60,(1,.52,.22)))): nokta(x,y-.2,KAT[i+1]+1.75,g,r,.16)
    nokta(-1.40,.25,KAT[1]+.55,40,(1,.30,.08),.12); nokta(0,-1.4,KAT[0]+2.2,150,(1,.60,.28),.14)
def deniz(t=0.,z=2.2,olcek=3.4,tohum=2,boy=70,tekrar=4):
    me=bpy.data.meshes.new('deniz'); o=bpy.data.objects.new('deniz',me); bpy.context.scene.collection.objects.link(o); m=o.modifiers.new('o','OCEAN'); m.geometry_mode='GENERATE'; m.repeat_x=m.repeat_y=tekrar; m.spatial_size=boy; m.size=1.; m.resolution=m.viewport_resolution=2 if SUSUZ else 13; o.visible_camera=not SUSUZ; m.wave_scale=olcek; m.wind_velocity=26; m.choppiness=1.25; m.wave_scale_min=.01; m.wave_alignment=.35; m.wave_direction=math.radians(-90); m.random_seed=tohum; m.time=t; m.use_foam=True; m.foam_layer_name='kopuk'; m.foam_coverage=.28; m.use_normals=False; o.location=(-boy*tekrar/2,-boy*tekrar/2+20,z)
    q=bpy.data.materials.new('su'); q.use_nodes=True; nt=q.node_tree; b=bs(q); N=nt.nodes.new; L=nt.links.new; a=N('ShaderNodeAttribute'); a.attribute_name='kopuk'; n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.72; tc=N('ShaderNodeTexCoord'); L(tc.outputs['Object'],n.inputs['Vector']); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; L(a.outputs['Fac'],mu.inputs[0]); L(n.outputs[0],mu.inputs[1]); r=N('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.10; r.inputs['From Max'].default_value=.42; L(mu.outputs[0],r.inputs[0]); c=N('ShaderNodeMix'); c.data_type='RGBA'; L(r.outputs[0],c.inputs[0]); c.inputs[6].default_value=(.006,.040,.048,1); c.inputs[7].default_value=(.62,.70,.72,1); L(c.outputs[2],b.inputs['Base Color']); rr=N('ShaderNodeMapRange'); rr.inputs['To Min'].default_value=.10; rr.inputs['To Max'].default_value=.8; L(r.outputs[0],rr.inputs[0]); L(rr.outputs[0],b.inputs['Roughness']); b.inputs['IOR'].default_value=1.33; bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.12; bu.inputs['Strength'].default_value=.5; L(n.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); me.materials.append(q); bpy.context.view_layer.update(); return o
def serpinti(t=.9,n=450000,tohum=5,guc=1.,acik=118,rmin=.014,rmax=.10,on=7.5,ham=False):
    """dalga t=0'da kuleye arkadan carpar. Fiskiye parmaklari: her jetin kendi hizi; yercekimi + hava direnci; analitik -> her kare bagimsiz hesaplanir. Donus: Nx3 konum, yaricap"""
    R=np.random.default_rng(tohum); J=260; ph=R.normal(0,.42,J)*acik/60; ph=np.clip(ph,-math.radians(acik),math.radians(acik)); us=(20+7.5*R.random(J)**.6)*guc*np.clip(np.cos(ph*.62),.15,1)**.75; out=R.uniform(1.0,6.5,J)+3.2*np.abs(np.sin(ph)); wr=on*np.abs(np.sin(ph))**1.3+R.uniform(0,2,J); te0=.10*np.abs(ph)+R.uniform(0,.30,J); sp=R.uniform(.03,.16,J); w=R.random(J)**1.5+.12; w/=w.sum()
    j=R.choice(J,n,p=w); u=R.random(n); vz=us[j]*(1-.80*u**1.25)*(1+R.normal(0,.05,n)); p=ph[j]+R.normal(0,1,n)*sp[j]*.55; te=te0[j]+R.uniform(0,.22,n); a=np.maximum(t-te,0); k=.38+R.random(n)*.25; e=(1-np.exp(-k*a))/k; r0=5.3+R.random(n)*2.4; dx,dy=np.sin(p),np.cos(p); yay=1+R.normal(0,.35,n)
    x=dx*r0+(dx*out[j]*yay+np.cos(p)*np.sign(p)*wr[j]*.30)*e+R.normal(0,1,n)*sp[j]*4.2*a; y=dy*r0+(dy*out[j]*yay*.5-wr[j])*e+R.normal(0,1,n)*sp[j]*3.*a; z=7.+vz*e-9.81*.5*a*a*.8+R.normal(0,1,n)*sp[j]*3.*a; rad=rmin+(rmax-rmin)*R.random(n)**5*(1-.45*np.clip(a,0,1)); 
    if ham: rad=np.where(a>0,rad,0.); return np.stack([x,y,z],1).astype(np.float32),rad.astype(np.float32)
    ok=(a>0)&(z>2)&~((np.hypot(x,y)<4.9)&(z>9)); return np.stack([x,y,z],1)[ok].astype(np.float32),rad[ok].astype(np.float32)
def serpinti_iz(t=.9,sure=1/70,**k):
    """ayni damlanin sure sonraki yeri: hizdan uzayan cizgi (deklansor izi)"""
    k2=dict(k); A,r=serpinti(t,ham=True,**k); B,_=serpinti(t+sure,ham=True,**k2); ok=(A[:,2]>2)&(B[:,2]>2)&(r>0)&~((np.hypot(A[:,0],A[:,1])<4.9)&(A[:,2]>9)); return A[ok],B[ok],r[ok]
def cizgi_bulut(A,B,r,ad='iz',renk=(.80,.88,.92)):
    c=bpy.data.hair_curves.new(ad); n=len(A); c.add_curves([2]*n); q=np.empty((2*n,3),np.float32); q[0::2]=A; q[1::2]=B; c.attributes['position'].data.foreach_set('vector',q.ravel()); a=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT'); a.data.foreach_set('value',np.repeat(r,2).astype(np.float32)); m=duz(ad,renk,.35,Transmission_Weight=.25,IOR=1.33); c.materials.append(m); o=bpy.data.objects.new(ad,c); bpy.context.scene.collection.objects.link(o); return o
def fbm(P,sc,okt=4,tohum=0):
    from mathutils import noise
    return np.array([noise.fractal(V((x*sc+tohum*7.3,y*sc,z*sc)),1.,2.1,okt) for x,y,z in P])
def dalga_duvar(H=20.,y0=8.,en=95.,nu=300,nv=110,tohum=3,kapan=1.,orta=0.):
    """kirilan dev dalganin kameraya donuk ic yuzu + one atilan dudak. H tepe yuksekligi (m)"""
    from mathutils import noise
    u=np.linspace(-en/2,en/2,nu); v=np.linspace(0,1,nv); hh=np.array([.80+.20*math.cos((x-orta)/en*3.0)+.10*noise.fractal(V((x*.06+tohum,2.2,0)),1.,2.,3) for x in u])*H; U,VV=np.meshgrid(u,v); tp=np.clip((en/2-np.abs(u))/(en*.24),0,1); tp=tp*tp*(3-2*tp); hh=1.6+(hh-1.6)*tp; hh=np.broadcast_to(hh,U.shape); tp=np.broadcast_to(.25+.75*tp,U.shape)      # dalga iki ucta denize yatar
    f=np.clip(VV/.70,0,1); d=np.clip((VV-.70)/.30,0,1); y=y0+11.*np.sin(f*math.pi/2)**1.5*(1-.25*f); z=1.6+(hh-1.6)*f**1.65; th=d*math.pi*.95*kapan; Rk=(2.6+.9*np.sin(U*.21+tohum))*tp; y=y-Rk*(1-np.cos(th))*1.35; z=z+Rk*np.sin(th)*.55-d**2*Rk*.9
    P=np.stack([U,y,z],-1).reshape(-1,3); g1=fbm(P*np.array([1,.55,.35]),.16,4,tohum); g2=fbm(P*np.array([1.,.4,.25]),.75,4,tohum+3); yk=np.clip((P[:,2]-1.6)/H,0,1); P[:,1]+=(g1*1.5+g2*.42)*(.35+yk); P[:,2]+=(g1*.9+g2*.40)*(.25+yk); P[:,0]+=g1*.8
    i=np.arange((nv-1)*nu).reshape(nv-1,nu)[:,:-1].ravel(); F=np.stack([i,i+1,i+nu+1,i+nu],1).tolist(); q=bpy.data.materials.new('dalga'); q.use_nodes=True; nt=q.node_tree; b=bs(q); N=nt.nodes.new; L=nt.links.new; o=mesh('dalga',P,F,[q],np.stack([U.ravel()/6,VV.ravel()*3],1)); a=o.data.attributes.new('yk','FLOAT','POINT'); a.data.foreach_set('value',yk.astype(np.float32)); a=o.data.attributes.new('dd','FLOAT','POINT'); a.data.foreach_set('value',VV.ravel().astype(np.float32))
    at=N('ShaderNodeAttribute'); at.attribute_name='yk'; dd=N('ShaderNodeAttribute'); dd.attribute_name='dd'; cr=N('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=.0; e[0].color=(.004,.030,.040,1); e[1].position=1.; e[1].color=(.10,.42,.42,1); k=e.new(.55); k.color=(.012,.105,.125,1); L(at.outputs['Fac'],cr.inputs[0])
    uv=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(2.6,.55,1); L(uv.outputs['UV'],mp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; n.inputs['Detail'].default_value=10; n.inputs['Roughness'].default_value=.68; n.inputs['Distortion'].default_value=1.1; L(mp.outputs[0],n.inputs['Vector']); ad=N('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.30; L(dd.outputs['Fac'],ad.inputs[0]); L(n.outputs[0],ad.inputs[2]); r=N('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.66; r.inputs['From Max'].default_value=.84; L(ad.outputs[0],r.inputs[0]); c=N('ShaderNodeMix'); c.data_type='RGBA'; L(r.outputs[0],c.inputs[0]); L(cr.outputs[0],c.inputs[6]); c.inputs[7].default_value=(.72,.80,.83,1); L(c.outputs[2],b.inputs['Base Color']); rr=N('ShaderNodeMapRange'); rr.inputs['To Min'].default_value=.12; rr.inputs['To Max'].default_value=.85; L(r.outputs[0],rr.inputs[0]); L(rr.outputs[0],b.inputs['Roughness']); b.inputs['IOR'].default_value=1.33; b.inputs['Subsurface Weight'].default_value=.0
    em=N('ShaderNodeMix'); em.data_type='RGBA'; L(r.outputs[0],em.inputs[0]); L(cr.outputs[0],em.inputs[6]); em.inputs[7].default_value=(.1,.12,.13,1); L(em.outputs[2],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.16      # arkadan gelen isigin suyun icinden gecmesi
    bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.25; bu.inputs['Strength'].default_value=.6; L(n.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); n3=N('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value=2.6; n3.inputs['Detail'].default_value=9; n3.inputs['Roughness'].default_value=.74; tc=N('ShaderNodeTexCoord'); L(tc.outputs['Object'],n3.inputs['Vector']); mr=N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.74; mr.inputs['From Max'].default_value=.985; mr.inputs['To Min'].default_value=.22; mr.inputs['To Max'].default_value=.80; L(dd.outputs['Fac'],mr.inputs[0]); fa=N('ShaderNodeMath'); fa.operation='SUBTRACT'; L(n3.outputs[0],fa.inputs[0]); L(mr.outputs[0],fa.inputs[1]); al_=N('ShaderNodeMapRange'); al_.inputs['From Min'].default_value=-.03; al_.inputs['From Max'].default_value=.05; L(fa.outputs[0],al_.inputs[0]); L(al_.outputs[0],b.inputs['Alpha'])   # dudak ucu gurultuyle asinir
    o['H']=H; o.hide_render=SUSUZ; k=int(nv*.74); return o,P.reshape(nv,nu,3)[k:]
def tepe_puskurtu(T,n=260000,tohum=2,r=(.008,.05)):
    """dalga dudagindan ruzgarla kopan su: dudak noktalarindan sacilir"""
    R=np.random.default_rng(tohum); Q=T.reshape(-1,3); q=Q[R.integers(0,len(Q),n)]; d=np.abs(R.normal(0,1,(n,3)))**1.6*R.choice([-1,1],(n,3)); p=q+d*np.array([.9,.9,.9]); p[:,2]+=np.abs(R.normal(0,1,n))**2*.9; v=np.stack([R.normal(0,3,n),R.normal(-9,3,n),R.normal(1,4,n)],1); rad=r[0]+(r[1]-r[0])*R.random(n)**4; return p.astype(np.float32),(p+v/60).astype(np.float32),rad.astype(np.float32)
def buhar(P,guc=.30,oran=.10,r=.75,vox=.40):
    """sicrama icindeki ince su sisi: noktalardan hacim (OpenVDB yok, geometri dugumu ile)"""
    Q=P[np.random.default_rng(1).random(len(P))<oran]; me=bpy.data.meshes.new('bh'); me.vertices.add(len(Q)); me.vertices.foreach_set('co',Q.ravel()); o=bpy.data.objects.new('buhar',me); bpy.context.scene.collection.objects.link(o)
    g=bpy.data.node_groups.new('bh','GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); N=g.nodes.new; i=N('NodeGroupInput'); c=N('NodeGroupOutput'); a=N('GeometryNodeMeshToPoints'); b=N('GeometryNodePointsToVolume'); d=N('GeometryNodeSetMaterial')
    m=bpy.data.materials.new('sis'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); ou=nt.nodes.new('ShaderNodeOutputMaterial'); v=nt.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Color'].default_value=(.86,.93,.97,1); v.inputs['Density'].default_value=guc; v.inputs['Anisotropy'].default_value=.25; nt.links.new(v.outputs[0],ou.inputs['Volume'])
    b.inputs['Density'].default_value=1.; b.inputs['Radius'].default_value=r
    for k in b.inputs:
        if k.name=='Resolution Mode':
            try: k.default_value='Size'
            except Exception: pass
        if k.name=='Voxel Size': k.default_value=vox
    d.inputs['Material'].default_value=m; L=g.links.new; L(i.outputs[0],a.inputs[0]); L(a.outputs[0],b.inputs[0]); L(b.outputs[0],d.inputs[0]); L(d.outputs[0],c.inputs[0]); o.modifiers.new('g','NODES').node_group=g; return o
def nokta_bulut(P,r,ad='serpinti',renk=(.80,.88,.92)):
    pc=bpy.data.pointclouds.new(ad); pc.resize(len(P)); pc.attributes['position'].data.foreach_set('vector',P.ravel()); a=pc.attributes.get('radius') or pc.attributes.new('radius','FLOAT','POINT'); a.data.foreach_set('value',r); m=duz(ad,renk,.35,Transmission_Weight=.35,IOR=1.33,Emission_Strength=.0); pc.materials.append(m); o=bpy.data.objects.new(ad,pc); bpy.context.scene.collection.objects.link(o); return o
def gok(koyu=(.012,.022,.036),acik=(.13,.20,.27),guc=1.):
    """firtina gogu: dunya golgelendiricisinde bulut gurultusu"""
    w=bpy.context.scene.world; nt=w.node_tree; bg=nt.nodes['Background']; N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.6,1.6,4.2); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.5; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.58; n.inputs['Distortion'].default_value=.55; r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.34; r.color_ramp.elements[1].position=.70; r.color_ramp.elements[0].color=(*koyu,1); r.color_ramp.elements[1].color=(*acik,1); L(tc.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=guc
def kumas(m):
    """giysi/yagmurluk: kirisik + dokuma kabartmasi (duz plastik yuzey yok)"""
    if m.get('kms') or not m.name.startswith(('giysi','musamba')): return
    m['kms']=1; nt=m.node_tree; b=bs(m); N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); mu=m.name.startswith('musamba'); n1=N('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=11 if mu else 16; n1.inputs['Detail'].default_value=5; n1.inputs['Distortion'].default_value=1.4; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.42); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],n1.inputs['Vector']); w=N('ShaderNodeTexWave'); w.inputs['Scale'].default_value=95 if mu else 60; w.inputs['Distortion'].default_value=1.2; w.bands_direction='Z'; L(tc.outputs['Object'],w.inputs['Vector']); b1=N('ShaderNodeBump'); b1.inputs['Distance'].default_value=.030 if mu else .016; b1.inputs['Strength'].default_value=.9; L(n1.outputs[0],b1.inputs['Height']); b2=N('ShaderNodeBump'); b2.inputs['Distance'].default_value=.0012 if mu else .003; b2.inputs['Strength'].default_value=.6; L(w.outputs[1],b2.inputs['Height']); L(b1.outputs[0],b2.inputs['Normal']); L(b2.outputs[0],b.inputs['Normal'])
def kisi(ad,yer,rot=0,olcek=1.):
    with bpy.data.libraries.load('/dev/shm/door/kisi.blend') as (s,d): d.objects=[x for x in s.objects if x.startswith(ad)]; print('KISI',s.objects)
    for o in d.objects: print(o.name,[round(v,2) for v in o.dimensions],o.hide_render)
    for o in d.objects: bpy.context.scene.collection.objects.link(o); o.location=yer; o.rotation_euler=(0,0,math.radians(rot)); o.scale=(olcek,)*3
    for m in {m for o in d.objects if o.type=='MESH' for m in o.data.materials if m}: kumas(m)
    return d.objects
def cek(ad,W,H,S=24,poz=0.,f=0):
    import time; s=bpy.context.scene; r=s.render; r.engine='CYCLES'; c=s.cycles; c.samples=S; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.transparent_max_bounces=8; c.sample_clamp_indirect=5; c.caustics_reflective=c.caustics_refractive=False; c.use_light_tree=True; r.resolution_x=W; r.resolution_y=H; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=poz; s.frame_set(f); a=time.time(); r.image_settings.file_format='PNG'; r.filepath=f'/dev/shm/door/k/{ad}.png'; bpy.ops.render.render(write_still=True); print('KARE',ad,round(time.time()-a,1),flush=True)
