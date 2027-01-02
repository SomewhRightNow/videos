"""Rider'ın başı (yont.py yüzeyi + göz + büyük yontma saç tutamları). blender -b -t 2 --python kafa.py -- kafa.npz bas.blend [deneme öneki]"""
import sys,bpy,math,bmesh,numpy as np; from mathutils import Vector as V; A=sys.argv[sys.argv.index('--')+1:]; f32=np.float32; rng=np.random.default_rng(11)
bpy.ops.wm.read_factory_settings(use_empty=True); SC=bpy.context.scene; D=np.load(A[0]); GZ=D['gz']; GR=float(D['gr'])
def nes(ad,v,f,m):
    me=bpy.data.meshes.new(ad); v=np.asarray(v,f32); f=np.asarray(f,np.int32); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); k=f.shape[1]; me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,k)); me.update(); me.validate(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(ad,me); SC.collection.objects.link(o); return o
def mal(ad,renk,r=.5,**k):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=r; [b.inputs[a.replace('_',' ')].__setattr__('default_value',v) for a,v in k.items()]; return m,m.node_tree,b
TN,nt,b=mal('rd_ten',(.7,.4,.25),.42,Subsurface_Weight=.25,Subsurface_Scale=.010,Coat_Weight=.10,Coat_Roughness=.35); b.inputs['Subsurface Radius'].default_value=(1,.35,.18); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='yz'; nt.links.new(at.outputs[0],b.inputs['Base Color'])
T=nes('rd_ten',D['v'],D['f'],TN); col=T.data.color_attributes.new('yz','FLOAT_COLOR','POINT'); col.data.foreach_set('color',np.concatenate([D['c'],np.ones((len(D['c']),1),f32)],1).ravel())
m=T.modifiers.new('y','SMOOTH'); m.factor=.5; m.iterations=3
# göz: iris çukuru + parlak kornea
AK,nt,b=mal('rd_gozak',(.9,.9,.88),.10,Coat_Weight=1.,Coat_Roughness=.01); N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); se=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],se.inputs[0]); mr=N('ShaderNodeMath'); mr.operation='ARCCOSINE'; L(se.outputs[1],mr.inputs[0]); ra=N('ShaderNodeValToRGB'); L(mr.outputs[0],ra.inputs[0]); E_=ra.color_ramp.elements; E_[0].position=0; E_[0].color=(.002,.002,.003,1); E_[1].position=1; E_[1].color=(.86,.83,.80,1)
for p_,q in((.235,(.002,.002,.003)),(.255,(.42,.40,.10)),(.37,(.16,.62,.44)),(.47,(.05,.38,.34)),(.535,(.008,.05,.06)),(.565,(.70,.68,.66)),(.605,(.90,.88,.85))): e_=E_.new(p_); e_.color=(*q,1)
# ışınsal lif + alttan aydınlanan iris
at2=N('ShaderNodeMath'); at2.operation='ARCTAN2'; L(se.outputs[0],at2.inputs[0]); L(se.outputs[2],at2.inputs[1]); n=N('ShaderNodeTexNoise'); n.noise_dimensions='1D'; n.inputs['Scale'].default_value=16; n.inputs['Detail'].default_value=3; L(at2.outputs[0],n.inputs['W']); mp=N('ShaderNodeMapRange'); mp.inputs[1].default_value=.3; mp.inputs[2].default_value=.7; mp.inputs[3].default_value=.72; mp.inputs[4].default_value=1.25; L(n.outputs[0],mp.inputs[0]); alt=N('ShaderNodeMapRange'); alt.inputs[1].default_value=.45; alt.inputs[2].default_value=-.45; alt.inputs[3].default_value=.55; alt.inputs[4].default_value=1.55; L(se.outputs[2],alt.inputs[0]); ca=N('ShaderNodeMath'); ca.operation='MULTIPLY'; L(mp.outputs[0],ca.inputs[0]); L(alt.outputs[0],ca.inputs[1]); ak=N('ShaderNodeMath'); ak.operation='GREATER_THAN'; ak.inputs[1].default_value=.60; L(mr.outputs[0],ak.inputs[0]); sc=N('ShaderNodeMix'); sc.data_type='FLOAT'; L(ak.outputs[0],sc.inputs['Factor']); L(ca.outputs[0],sc.inputs[2]); sc.inputs[3].default_value=1; vm=N('ShaderNodeVectorMath'); vm.operation='SCALE'; L(ra.outputs[0],vm.inputs[0]); L(sc.outputs[0],vm.inputs['Scale']); L(vm.outputs[0],b.inputs['Base Color'])
for s in(1,-1):
    me=bpy.data.meshes.new('rd_goz'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=96,v_segments=64,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(AK); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('rd_goz',me); SC.collection.objects.link(o); o.location=(s*GZ[0],GZ[1],GZ[2]); o.scale=(GR,)*3; o.rotation_euler=(math.radians(2.5),0,math.radians(s*1.5))   # bakış: hafif toplu
# kirpik: üst kapak kenarında tek parça kalın şerit
KR,_,_=mal('rd_kirpik',(.012,.007,.005),.5); v=[];f=[]
for s in(1,-1):
    n_=40; b0=len(v)
    for i in range(n_):
        u=-.98+1.99*i/(n_-1); ic=min(1,abs(u)); zz=.0196*(1-ic**2.3)**.62+.0022*u if ic<1 else .0022; xx=u*.0285; rr=GR+.0037; yy=math.sqrt(max(1e-8,rr*rr-xx*xx-zz*zz)); p=V((s*(GZ[0]+xx),GZ[1]+yy,zz+.0002)); uz=.0034+.0052*max(0,(u+.25)/1.25)**1.6; kn=.0015+.0009*max(0,u)
        d=V((s*(.25+.75*max(0,u)),1.0,.55)).normalized(); v+=[p+V((0,-.004,-.0006)),p+V((0,-.004,kn*1.6)),p+d*uz+V((0,0,kn*.5)),p+d*uz*.96]
    for i in range(n_-1):
        for q in range(4): f.append((b0+i*4+q,b0+i*4+(q+1)%4,b0+i*4+4+(q+1)%4,b0+i*4+4+q))
nes('rd_kirpik',v,f,KR)
# saç
SA,nt,b=mal('rd_sac',(.2,.08,.03),.30,Specular_IOR_Level=.55,Coat_Weight=.25,Coat_Roughness=.25); N=nt.nodes.new; L=nt.links.new; uv=N('ShaderNodeUVMap'); uv.uv_map='uv'; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(22,.35,1); L(uv.outputs[0],mp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=2.5; n.noise_dimensions='2D'; L(mp.outputs[0],n.inputs['Vector']); ra=N('ShaderNodeValToRGB'); e=ra.color_ramp.elements; e[0].position=.33; e[1].position=.70; e[0].color=(.36,.165,.030,1); e[1].color=(.88,.53,.135,1); L(n.outputs[0],ra.inputs[0]); L(ra.outputs[0],b.inputs['Base Color']); d=N('ShaderNodeBump'); d.inputs['Distance'].default_value=.0013; d.inputs['Strength'].default_value=.75; L(n.outputs[0],d.inputs['Height']); L(d.outputs[0],b.inputs['Normal'])
C=V((0,-.014,.040)); R=(.1035,.1085,.0985)
def yz(az,po,h):                                                       # az: 0=ön, +=karakterin +x yanı ; po: tepeden açı ; h: kafa üstü yükseklik
    d=V((math.sin(po)*math.sin(az),math.sin(po)*math.cos(az),math.cos(po))); return C+V((d.x*(R[0]+h),d.y*(R[1]+h),d.z*(R[2]+h)))
vS=[];fS=[];uS=[]
def tutam(az0,po0,az1,po1,gen,kal,lift=.018,uc=.020,kiv=.0,tab=.006,nk=34,ns=20,ek=(0,0,0)):
    """kökten uca tek yontma tutam; lift: gövde kabarıklığı, uc: uçta dışa kalkma, kiv: uçta yana kıvrılma"""
    az0,po0,az1,po1=[math.radians(q) for q in(az0,po0,az1,po1)]; yol=[]
    for q in range(nk):
        t=q/(nk-1); h=tab+lift*math.sin(math.pi*min(1,t*1.02)**.75)+uc*max(0,(t-.62)/.38)**1.9; p=yz(az0+(az1-az0)*t**1.15+math.radians(kiv)*max(0,(t-.55)/.45)**2,po0+(po1-po0)*t,h); yol.append(p+V(ek)*t*t)
    b0=len(vS); a0=float(rng.uniform(0,50))
    for q,p in enumerate(yol):
        t=q/(nk-1); tg=(yol[min(q+1,nk-1)]-yol[max(q-1,0)]).normalized(); no=(p-C); no=(no-tg*no.dot(tg)).normalized(); yn=tg.cross(no); g_=gen*(.50+.50*math.sin(math.pi*.5*min(1,t/.38)))*max(0,1-max(0,(t-.50)/.50)**1.9)**.9+.0003; k_=kal*(g_/gen)**.75
        for s in range(ns):
            a=2*math.pi*s/ns; c_,s_=math.cos(a),math.sin(a); oy=1+.10*math.cos(5*math.asin(max(-1,min(1,c_)))*1.9)*(s_>0)*(1-t*.5); vS.append(p+yn*c_*g_+no*(s_*(k_ if s_>0 else k_*.45)*oy-(abs(c_)**2.2)*g_*.26)); uS.append((a0+(.5+.5*c_)*gen/.022,a0+t))
    for q in range(nk-1):
        for s in range(ns): s2=(s+1)%ns; fS.append((b0+q*ns+s,b0+q*ns+s2,b0+(q+1)*ns+s2,b0+(q+1)*ns+s))
r_=lambda a:float(rng.uniform(-a,a))
# ense ve yan: üç kat, aşağı akar, uçlar dışa kalkar
for kat,(po0,sn,adet,gen) in enumerate(((70,1.0,13,.024),(42,.86,12,.026),(12,.66,12,.027))):
    for i in range(adet):
        az=62+236*(i+.5)/adet+r_(5)+kat*6; yan=min(abs(az-90),abs(az-270)); son=(132 if yan>38 else (100 if yan>20 else 92))*sn+ (26 if kat==0 and yan<=20 else 0)*0+r_(5); yon=1 if az<180 else -1
        tutam(az-yon*12,po0,az+yon*r_(5),son,gen*1.10*(1+r_(.12)),.0105,lift=.008+.007*kat,uc=.024+.014*rng.random(),kiv=yon*-rng.uniform(4,16),tab=.002+.0045*kat)
# tepe döngüsünden öne: sağa yatan büyük perçem (karakterin soluna süpürülür), alın açık
for az0,po0,az1,po1,g,k,li,uc,kv,ta in((-150,10,-58,76,.026,.011,.022,.016,-14,.008),(-120,8,-44,72,.027,.012,.026,.018,-16,.011),(40,16,64,80,.025,.011,.018,.016,14,.008),
    (-34,30,-38,69,.024,.011,.020,.020,-16,.006),(-30,34,8,62,.024,.011,.022,.022,22,.007),(-38,22,30,64,.028,.013,.030,.022,24,.010),(-40,14,48,67,.029,.013,.034,.024,22,.013),(-34,40,-10,60,.019,.009,.016,.018,-22,.008),
    (-60,8,62,58,.027,.012,.030,.020,20,.016),(-95,12,44,50,.027,.012,.030,.020,18,.020),(-70,26,26,50,.024,.011,.026,.016,20,.014),(150,10,70,56,.026,.012,.022,.018,10,.016),(-10,42,16,74,.0105,.006,.012,.014,18,.010),(-26,44,-16,72,.0095,.0055,.010,.012,-20,.009),(8,46,34,73,.0100,.006,.010,.014,16,.009)): tutam(az0,po0,az1,po1,g,k,lift=li,uc=uc,kiv=kv,tab=ta)
for az0,po0,az1,po1,g,k,li,uc,kv,ta in((24,24,60,84,.025,.012,.022,.040,26,.018),(-28,22,-60,86,.025,.012,.022,.042,-26,.018),(60,24,92,80,.026,.012,.020,.044,18,.020),(-64,24,-94,82,.026,.012,.020,.044,-18,.020),(100,26,122,92,.026,.012,.018,.044,14,.019),(-102,26,-124,94,.026,.012,.018,.044,-14,.019),
    (20,34,46,79,.017,.009,.014,.026,24,.013),(-22,36,-44,80,.017,.009,.014,.026,-26,.012)): tutam(az0,po0,az1,po1,g,k,lift=li,uc=uc,kiv=kv,tab=ta)
tutam(170,6,10,30,.012,.006,lift=.030,uc=.040,kiv=40,tab=.016); tutam(-170,8,-70,34,.011,.006,lift=.022,uc=.034,kiv=-30,tab=.014)      # asi tutamlar
for s in(1,-1): tutam(s*80,62,s*78,101,.013,.006,lift=.005,uc=.004,kiv=0,tab=.001); tutam(s*92,66,s*96,97,.012,.006,lift=.006,uc=.008,kiv=s*-6,tab=.002)   # favori
S_=nes('rd_sac',vS,fS,SA); ul=S_.data.uv_layers.new(name='uv'); li=np.empty(len(S_.data.loops),int); S_.data.loops.foreach_get('vertex_index',li); ul.data.foreach_set('uv',np.array(uS,f32)[li].ravel())
# saç altı kabuk
v=[];f=[];na,np_=72,30
for i in range(np_+1):
    for j in range(na):
        az=2*math.pi*j/na; d_=abs((math.degrees(az)+180)%360-180); sm=np.interp(d_,[0,35,55,72,88,104,125,180],[56,60,70,92,84,98,122,128]); v.append(yz(az,math.radians(sm*i/np_),.0022*min(1,(np_-i)/2)-.0006))
for i in range(np_):
    for j in range(na): f.append((i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j))
KB,_,_=mal('rd_kabuk',(.30,.14,.028),.5); nes('rd_kabuk',v,f,KB)
# kaş: yontma, tek parça, tutam dokulu
vS,fS,uS=[],[],[]; from mathutils.bvhtree import BVHTree; VV=D['v']; bv=BVHTree.FromPolygons([tuple(map(float,q)) for q in VV],[tuple(map(int,q)) for q in D['f']]) if False else None
mk=(VV[:,1]>.03)&(np.abs(VV[:,2]-.039)<.022); Y_=VV[mk]
def yy(x,z): d=(Y_[:,0]-x)**2+(Y_[:,2]-z)**2; i=np.argsort(d)[:12]; return float(Y_[i,1].max())
for s in(1,-1):
    n_,ns=30,14; b0=len(vS); yol=[]
    for i in range(n_): t=i/(n_-1); xx=.0165+.054*t; zz=.0385+.0085*math.sin(math.pi*min(1,t*.95)**.85)-.0035*t+(.0035 if s>0 else 0); yol.append(V((s*xx,yy(s*xx,zz)+.0005,zz)))
    for i,p in enumerate(yol):
        t=i/(n_-1); g_=(.0070*(1-.68*t**1.6))*min(1,(t+.04)/.10)**.5; tg=(yol[min(i+1,n_-1)]-yol[max(0,i-1)]).normalized(); no=V((s*.25*t,1,.1)).normalized(); up=no.cross(tg)*s; up=up if up.z>0 else -up
        for q in range(ns): a=2*math.pi*q/ns; vS.append(p+up*math.cos(a)*g_+no*math.sin(a)*.0034*(1-.5*t)); uS.append((s*3+math.cos(a)*.35+t*.5,t))
    for i in range(n_-1):
        for q in range(ns): q2=(q+1)%ns; fS.append((b0+i*ns+q,b0+i*ns+q2,b0+(i+1)*ns+q2,b0+(i+1)*ns+q))
KS,nt_,b_=mal('rd_kas',(.40,.20,.045),.5)
k_=nes('rd_kas',vS,fS,KS); ul=k_.data.uv_layers.new(name='uv'); li=np.empty(len(k_.data.loops),int); k_.data.loops.foreach_get('vertex_index',li); ul.data.foreach_set('uv',np.array(uS,f32)[li].ravel())
kok=bpy.data.objects.new('rd_bas',None); SC.collection.objects.link(kok); [setattr(o,'parent',kok) for o in list(SC.objects) if o.name.startswith('rd_') and o is not kok]
bpy.ops.wm.save_as_mainfile(filepath=A[1]); print('KAYIT',len(T.data.vertices))
if len(A)>2:
    def isik(yer,g,b,r): l=bpy.data.lights.new('l','AREA'); l.energy=g; l.size=b; l.color=r; o=bpy.data.objects.new('l',l); o.location=yer; o.rotation_euler=(V((0,0,.02))-V(yer)).to_track_quat('-Z','Y').to_euler(); SC.collection.objects.link(o)
    isik((.8,1.1,.8),20,.7,(1,.90,.78)); isik((-1.2,.9,.2),9,1.2,(.75,.87,1)); isik((-.7,-1.1,.8),26,.5,(1,.85,.7)); w=bpy.data.worlds.new('w'); SC.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.55,.68,1)
    kam=bpy.data.objects.new('k',bpy.data.cameras.new('k')); SC.collection.objects.link(kam); SC.camera=kam; kam.data.lens=85; SC.render.engine='CYCLES'; SC.cycles.samples=20; SC.cycles.use_denoising=True; SC.render.resolution_x=SC.render.resolution_y=540; SC.view_settings.view_transform='AgX'; SC.view_settings.look='AgX - Medium High Contrast'; SC.render.image_settings.file_format='JPEG'; SC.render.threads_mode='FIXED'; SC.render.threads=2
    for i,y in enumerate([(.0,1.05,.04),(.72,.78,.06),(1.05,-.15,.06)]): kam.location=y; kam.rotation_euler=(V((0,0,.018))-V(y)).to_track_quat('-Z','Y').to_euler(); SC.render.filepath=f'{A[2]}{i}.jpg'; bpy.ops.render.render(write_still=True)
