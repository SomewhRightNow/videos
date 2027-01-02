"""Gezgin banner'ı için simge yapılar: saydam zemin, arkadan akşam güneşi. blender -b --python simge.py -- <klasör>"""
import bpy,sys,os,math,bmesh; from mathutils import Vector as V,Matrix; A=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def mlz(ad,r,p=.6,Metallic=0.): m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*r,1); b.inputs['Roughness'].default_value=p; b.inputs['Metallic'].default_value=Metallic; return m
def ekle(ad,bm,m,duz=True): me=bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new(ad,me); S.collection.objects.link(o); return o
def dik(o,x,y,don=0,bat=0): pass
def al(p,ad,ol,m,don=0):
    with bpy.data.libraries.load(p) as (a,b): b.objects=[q for q in a.objects if q in ad]
    for o in b.objects:
        S.collection.objects.link(o); o.parent=None; o.scale=(ol,)*3; o.location=(0,0,0); o.rotation_euler=(0,0,math.radians(don))
        if m: o.data.materials.clear(); o.data.materials.append(m)
GR={}
def grup(ad,f): n=set(S.objects); f(); GR[ad]=[o for o in S.objects if o not in n]
grup('eyfel',lambda:al('/dev/shm/sal/sahne.blend',('kule',),1/328,mlz('demir',(.30,.16,.08),.5),20)); grup('burj',lambda:al('/dev/shm/swing2/sahne.blend',('burj','burjcati'),1/829,None))
n_=set(S.objects)
# Galata kulesi
def silo(L,ad,m,x,y,sg=64,duz=False):
    bm=bmesh.new()
    for z0,h,r1,r2 in L: bmesh.ops.create_cone(bm,cap_ends=True,segments=sg,radius1=r1,radius2=r2,depth=h,matrix=Matrix.Translation((0,0,z0+h/2)))
    o=ekle(ad,bm,m,duz); q=o.modifiers.new('e','EDGE_SPLIT'); q.split_angle=.6; dik(o,x,y); return o
gx=(0,0); silo([(0,1.05,.27,.25),(1.05,.05,.29,.29),(1.10,.22,.245,.245),(1.32,.04,.28,.28)],'galata',mlz('tas',(.66,.55,.42),.85),*gx); silo([(1.36,.52,.285,.0)],'galatacati',mlz('kursun',(.17,.20,.26),.5),*gx)
silo([(1.14,.13,.248,.248)],'gp',mlz('pencere',(.05,.04,.035),.4),*gx)
# Golden Gate
def kb(bm,x,z,b,d,h): bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((x,0,z))@Matrix.Diagonal((b,d,h,1)))
bm=bmesh.new()
for s_ in(-1,1):
    for q in(-1,1): bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((s_*.95,q*.13,.85))@Matrix.Diagonal((.09,.07,1.9,1)))
    for z in(.55,.95,1.35,1.72): bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((s_*.95,0,z))@Matrix.Diagonal((.07,.3,.07,1)))
bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((0,0,.48))@Matrix.Diagonal((4.2,.30,.05,1)))
for q in(-.13,.13):
    N_=90
    for a_ in range(N_):
        x0=-2.1+4.2*a_/N_; x1=x0+4.2/N_; zf=lambda x: .55+1.22*(abs(x)/.95)**2 if abs(x)<.95 else max(.5,1.77-1.15*(abs(x)-.95)); z0,z1=zf(x0),zf(x1); dx,dz=x1-x0,z1-z0; bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation(((x0+x1)/2,q,(z0+z1)/2))@Matrix.Rotation(-math.atan2(dz,dx),4,'Y')@Matrix.Diagonal((math.hypot(dx,dz)*1.1,.026,.026,1)))
        if a_%3==0: bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((x0,q,(z0+.48)/2))@Matrix.Diagonal((.009,.009,max(.01,z0-.48),1)))
o=ekle('gg',bm,mlz('ggk',(.62,.085,.035),.5)); 0

Y_=[o for o in S.objects if o not in n_]; GR['gg']=[o for o in Y_ if o.name.startswith('gg')]; GR['galata']=[o for o in Y_ if not o.name.startswith('gg')]
def pir():
    for x,y,b in((0,0,.8),(.95,-.5,.62),(-.75,-.9,.38)): bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=4,radius1=b,radius2=0,depth=b*.9,matrix=Matrix.Translation((x,y,b*.45))@Matrix.Rotation(math.radians(20),4,'Z')); ekle('piramit',bm,mlz('kum',(.62,.42,.2),.9))
grup('piramit',pir)
def isik(yon,g,r,a=.03): l=bpy.data.lights.new('s','SUN'); l.energy=g; l.color=r; l.angle=a; o=bpy.data.objects.new('s',l); o.rotation_euler=V(yon).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
isik((-.75,-.75,-.22),7,(1,.50,.20)); isik((.9,-.35,-.25),3,(1,.45,.25)); isik((.2,1,-.3),.35,(.55,.62,1))
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.36,.42,1); w.node_tree.nodes['Background'].inputs[1].default_value=.35
k=bpy.data.objects.new('k',bpy.data.cameras.new('k')); S.collection.objects.link(k); S.camera=k; k.data.type='ORTHO'; S.render.engine='CYCLES'; c=S.cycles; c.samples=16; c.use_denoising=True; S.render.film_transparent=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.render.image_settings.color_mode='RGBA'
# kamera +y'den bakar; güneş arkada
B={}
for ad,L in GR.items():
    bpy.context.view_layer.update(); P=[o.matrix_world@V(q) for o in L for q in o.bound_box]; x0,x1=min(p.x for p in P),max(p.x for p in P); z0,z1=min(p.z for p in P),max(p.z for p in P); b=max(x1-x0,z1-z0)*1.04; k.data.ortho_scale=b; k.location=((x0+x1)/2,40,(z0+z1)/2+4); k.rotation_euler=(V(((x0+x1)/2,0,(z0+z1)/2))-k.location).to_track_quat('-Z','Y').to_euler(); S.render.resolution_x=int(1100*max(.25,(x1-x0)*1.06/b)); S.render.resolution_y=int(1100*min(1,(z1-z0)*1.12/b))
    for o in S.objects:
        if o.type=='MESH': o.hide_render=o not in L
    S.render.filepath=A[0]+'/'+ad+'.png'; bpy.ops.render.render(write_still=True); print('SIMGE',ad,x0,x1,z0,z1,flush=True)
