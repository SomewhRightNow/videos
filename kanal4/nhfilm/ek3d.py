# ek3d.py : gemi (g1 ufukta siluet, g2 direkler, g3 ay isigi) ve kargo ambari (kg). blender -b -P ek3d.py -- <ad> kare k | yap
import bpy,sys,math,os,mathutils,random
V=mathutils.Vector; a=sys.argv[sys.argv.index('--')+1:]; ad=a[0]; F=24; ADIM=dict(g1=8,g2=8,g3=8,kg=12)[ad]; O=f'/dev/shm/uf/p/{ad}'; os.makedirs(O,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; PH='/dev/shm/uf/ph/'
SN=dict(g1=5.8,g2=5.,g3=4.3,kg=5.4)[ad]; n=round(SN*F)
s.render.engine='CYCLES'; s.cycles.samples=10; s.cycles.use_denoising=True; s.cycles.denoising_prefilter='FAST'; s.cycles.denoising_quality='BALANCED'; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.05; s.cycles.max_bounces=6; s.render.use_persistent_data=True; s.render.film_transparent=ad!='kg'; s.render.resolution_x,s.render.resolution_y=1600,900; s.render.fps=F; s.render.resolution_percentage=100 if ad in('a1','p1','n1','n2') else 82; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_layers[0].use_pass_vector=True
def yuk(p):
    e=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p); N=[o for o in bpy.data.objects if o not in e]; k=bpy.data.objects.new('kok',None); s.collection.objects.link(k)
    for o in N:
        if o.parent is None: o.parent=k
    return k,[o for o in N if o.type=='MESH']
def gun(az,el,gc,rk,ac=1.): l=bpy.data.lights.new('g','SUN'); l.energy=gc; l.color=rk; l.angle=math.radians(ac); o=bpy.data.objects.new('g',l); s.collection.objects.link(o); az,el=math.radians(az),math.radians(el); o.rotation_euler=V((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))).to_track_quat('Z','Y').to_euler()
def alan(p,h,g,w,rk): l=bpy.data.lights.new('a','AREA'); l.energy=g; l.color=rk; l.size=w; o=bpy.data.objects.new('a',l); s.collection.objects.link(o); o.location=p; o.rotation_euler=(V(p)-V(h)).to_track_quat('Z','Y').to_euler(); return o
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; g=w.node_tree.nodes['Background']; k=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(k); s.camera=k; bk=lambda p,h:(V(h)-V(p)).to_track_quat('-Z','Y').to_euler()
if ad!='kg':
    G,M=yuk(PH+'dutch_ship_medium/dutch_ship_medium.gltf'); bpy.context.view_layer.update(); P=[o.matrix_world@V(c) for o in M for c in o.bound_box]; mn=[min(p[i] for p in P) for i in range(3)]; mx=[max(p[i] for p in P) for i in range(3)]; print('GEMI',[round(x,2) for x in mn+mx]); L=max(mx[0]-mn[0],mx[1]-mn[1]); c=[(mn[i]+mx[i])/2 for i in range(2)]; uz=0 if mx[0]-mn[0]>mx[1]-mn[1] else 1
    olc=24/L; D=bpy.data.objects.new('d',None); s.collection.objects.link(D); G.parent=D; G.scale=[olc]*3; G.location=(-c[0]*olc,-c[1]*olc,-(mn[2]+(mx[2]-mn[2])*.055)*olc); G.rotation_euler=(0,0,0); yon=(0 if uz==0 else math.pi/2)
    if ad=='g1': gun(8,7,3.,(1,.55,.25)); g.inputs[0].default_value=(.32,.20,.13,1); g.inputs[1].default_value=.5
    if ad=='g2': gun(-120,32,4.2,(1,.93,.82)); g.inputs[0].default_value=(.34,.46,.62,1); g.inputs[1].default_value=.7
    if ad=='g3': gun(-10,30,1.4,(.6,.74,1)); g.inputs[0].default_value=(.02,.035,.06,1); g.inputs[1].default_value=.7
    if ad!='g2': bpy.ops.mesh.primitive_plane_add(size=900,location=(0,0,0)); bpy.context.object.is_holdout=True
    for f in range(-1,n+5):
        t=f/F; v=t/SN; D.rotation_euler=(math.radians(2.2*math.sin(t*.9)),math.radians(1.1*math.sin(t*1.25+1)),yon+math.radians(dict(g1=24,g2=15,g3=-30)[ad])); D.location=((-1+ 2*v)*3 if ad!='g2' else 0,0,.18*math.sin(t*1.25)); D.keyframe_insert('rotation_euler',frame=f); D.keyframe_insert('location',frame=f)
        if ad=='g1': p,h,z=(0,-88,3.2),(9,0,5.2),52
        if ad=='g3': p,h,z=(0,-74,3.0),(-2,0,11),46
        if ad=='g2': p,h,z=(-13+6*v,-15+1.5*v,2.6+1.2*v),(1.5,0,13-1.5*v),24
        k.location=p; k.rotation_euler=bk(p,h); k.data.lens=z; k.keyframe_insert('location',frame=f); k.keyframe_insert('rotation_euler',frame=f)
else:                                              # kargo ambari: dar tunel, tavanda isik seritleri, sabitlenmis koliler
    random.seed(4); mt=lambda ad,c,r,m:(lambda q:(setattr(q,'use_nodes',True),q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].__setattr__('default_value',(*c,1)),q.node_tree.nodes['Principled BSDF'].inputs['Roughness'].__setattr__('default_value',r),q.node_tree.nodes['Principled BSDF'].inputs['Metallic'].__setattr__('default_value',m),q)[-1])(bpy.data.materials.new(ad))
    met=mt('m',(.42,.44,.46),.36,.9); pan=mt('p',(.52,.54,.55),.55,.1); kr=mt('k',(.05,.05,.055),.5,.4); sar=mt('s',(.75,.42,.03),.7,0)
    zm=mt('z',(.10,.105,.11),.42,.75)
    for M_,ko,ac,ol in((pan,(.10,.11,.12),(.34,.36,.37),1.6),(zm,(.03,.032,.035),(.17,.175,.18),3.5)):   # kir, cizik, yuzey dalgasi
        nt=M_.node_tree; N_=nt.nodes; L_=nt.links; pb=N_['Principled BSDF']; tc=N_.new('ShaderNodeTexCoord'); no=N_.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=ol; no.inputs['Detail'].default_value=4; no.inputs['Roughness'].default_value=.7; L_.new(tc.outputs['Object'],no.inputs['Vector']); cr=N_.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.36; cr.color_ramp.elements[1].position=.62; cr.color_ramp.elements[0].color=(*ko,1); cr.color_ramp.elements[1].color=(*ac,1); L_.new(no.outputs[0],cr.inputs[0]); L_.new(cr.outputs[0],pb.inputs['Base Color'])
        mr=N_.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.7; mr.inputs['To Max'].default_value=.28; L_.new(no.outputs[0],mr.inputs[0]); L_.new(mr.outputs[0],pb.inputs['Roughness']); bu=N_.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.12; L_.new(no.outputs[0],bu.inputs['Height']); L_.new(bu.outputs[0],pb.inputs['Normal'])
    def kutu(p,o,m): bpy.ops.mesh.primitive_cube_add(size=1,location=p); q=bpy.context.object; q.scale=o; q.data.materials.append(m); return q
    [kutu((0,-4+i*1.5,-.06),(5.2,1.47,.12),zm) for i in range(23)]; kutu((0,29.5,1.3),(5.4,.1,2.7),pan)
    import bmesh; b=bmesh.new(); N=22; R=[(2.62*math.cos(math.pi*i/N),2.5*math.sin(math.pi*i/N)**.8 if 0<i<N else 0) for i in range(N+1)]; vs=[[b.verts.new((x,y,z)) for x,z in R] for y in(-6,30)]; [b.faces.new((vs[0][i],vs[0][i+1],vs[1][i+1],vs[1][i])) for i in range(N)]; me=bpy.data.meshes.new('t'); b.to_mesh(me); o=bpy.data.objects.new('t',me); s.collection.objects.link(o); me.materials.append(pan); [setattr(p,'use_smooth',True) for p in me.polygons]
    for y in range(-5,30,1):                      # kaburgalar
        cu=bpy.data.curves.new('k','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.045; sp=cu.splines.new('POLY'); sp.points.add(N); [setattr(sp.points[i],'co',(R[i][0]*.985,y,R[i][1]*.985,1)) for i in range(N+1)]; o=bpy.data.objects.new('k',cu); s.collection.objects.link(o); cu.materials.append(met)
    for x in(-1.55,-.5,.5,1.55): kutu((x,12,.02),(.09,34,.05),met); [bpy.ops.mesh.primitive_cylinder_add(radius=.035,depth=.16,location=(x+.14,y*.32-4,.04),rotation=(0,math.pi/2,0)) or bpy.context.object.data.materials.append(met) for y in range(0,60)]
    km,KM=yuk(PH+'cardboard_box_01/cardboard_box_01.gltf'); bpy.context.view_layer.update(); src=KM[0]; dm=src.dimensions.copy(); km.location=(0,-50,0); TIT=[]
    for i in range(8):
        for sd in(-1,1):
            for ka in range(3 if i%3 else 2):
                for j in range(2):
                    q=src.copy(); q.parent=None; s.collection.objects.link(q); e=.62+random.random()*.14; q.scale=(e/dm.x,e/dm.y,.52/dm.z); q.location=(sd*(.95+j*.72)+random.uniform(-.03,.03),.2+i*2.6+random.uniform(-.06,.06)+(.75 if (j+ka)%2 else 0)*.2,.07+ka*.525); q.rotation_euler=(0,0,random.uniform(-.08,.08)+random.choice((0,math.pi/2,math.pi))); TIT.append((q,q.location.copy()))
    for i in range(9): m=bpy.data.materials.new('i'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.86,.93,1,1); m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=6 if i%2 else .25; q=kutu((0,-1+i*2.9,2.36),(.16,1.5,.03),m); alan((0,-1+i*2.9,2.3),(0,-1+i*2.9,0),20 if i%2 else .8,1.,(.86,.93,1))
    alan((0,28.6,1.5),(0,0,1),420,1.6,(1,.55,.22)); alan((-.3,-4.2,2.),(0,2,.8),45,.6,(.75,.86,1)); g.inputs[1].default_value=.02
    m=bpy.data.materials.new('sis'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); vo=nt.nodes.new('ShaderNodeVolumePrincipled'); vo.inputs['Density'].default_value=.028; ou=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(vo.outputs[0],ou.inputs['Volume']); None
    k.data.dof.use_dof=True; k.data.dof.aperture_fstop=2.4; k.data.dof.focus_distance=5
    for f in range(-1,n+5):
        t=f/F; v=t/SN; p=(.16+.10*math.sin(t*.8),-3.4+3.0*v,.62+.16*v); k.location=p; q=bk(p,(-.25,9,1.15)); k.rotation_euler=(q[0]+.004*math.sin(t*7.1),q[1]+.012*math.sin(t*1.1),q[2]+.003*math.sin(t*5.3)); k.data.lens=24; k.keyframe_insert('location',frame=f); k.keyframe_insert('rotation_euler',frame=f)
if ad=='kg': s.render.resolution_percentage=68; s.cycles.max_bounces=3; s.cycles.samples=8; s.cycles.light_sampling_threshold=.05
I=s.render.image_settings; fs=[round(float(x)*F) for x in a[2].split(',')] if a[1]=='kare' else range(0,n+ADIM,ADIM)
for f in fs:
    y=f'{O}/{f:04d}'
    if a[1]!='kare' and os.path.exists(y+'.exr'): continue
    s.frame_set(f); I.media_type='MULTI_LAYER_IMAGE'; I.color_depth='16'; I.exr_codec='DWAA'; s.render.filepath=y+'_t.exr'; bpy.ops.render.render(write_still=True); I.media_type='IMAGE'; I.file_format='PNG'; I.color_mode='RGBA'; I.color_depth='8'; I.compression=20; bpy.data.images['Render Result'].save_render(y+'.png'); os.rename(y+'_t.exr',y+'.exr'); print('KARE',ad,f,flush=True)
