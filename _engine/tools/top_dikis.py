import bpy, bmesh, math, random, sys
from mathutils import Vector, Matrix
a=sys.argv[sys.argv.index('--')+1:]; W,H,S=int(a[1]),int(a[2]),int(a[3]); random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
def mat(n,col,rough=.5,bump=0,scale=90,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough
    for q,v in k.items(): b.inputs[q].default_value=v
    if bump:
        t=nt.nodes.new('ShaderNodeTexCoord'); v=nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=scale; n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=7; n2.inputs['Detail'].default_value=8
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.01; nt.links.new(t.outputs['Object'],v.inputs['Vector']); nt.links.new(t.outputs['Object'],n2.inputs['Vector']); nt.links.new(v.outputs['Distance'],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
        cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(*[c*.72 for c in col],1); cr.color_ramp.elements[1].color=(*col,1); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.6; nt.links.new(n2.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],b.inputs['Base Color'])
    return m
WH=mat('beyaz',(.80,.77,.70),.42,.35); BK=mat('siyah',(.012,.012,.014),.36,.35); IN=mat('astar',(.42,.33,.22),.85,.5,160); TH=mat('ip',(.86,.80,.62),.6); ME=mat('celik',(.75,.75,.78),.18,Metallic=1.0); HO=mat('delik',(.01,.008,.006),.9)
bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1); bmesh.ops.bevel(bm,geom=bm.verts[:],offset=33.3333,offset_type='PERCENT',affect='VERTICES',segments=1); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-3); bm.normal_update()
F=[[v.co.normalized() for v in f.verts] for f in bm.faces]; print('yuz',len(F),sorted({len(f) for f in F}))
cam=Vector((0.0,-1,.42)).normalized(); hexes=[f for f in F if len(f)==6]; op=max(hexes,key=lambda f:(sum(f,Vector())/6).normalized().dot(cam))
root=bpy.data.objects.new('top',None); s.collection.objects.link(root)
def panel(P,m,back=True):
    n=len(P); c=sum(P,Vector())/n; K=26; V=[];Fc=[];ix={}
    def pt(p,t):
        q=p.normalized(); e=max(0,(t-.80)/.20); return q*(1-.050*e**2.4)
    for i in range(n):
        A,B=P[i],P[(i+1)%n]
        for r in range(K+1):
            t=r/K
            for j in range(r+1):
                u=j/r if r else 0; p=c.lerp(A.lerp(B,u),t); key=tuple(round(x,5) for x in p)
                if key not in ix: ix[key]=len(V); V.append(pt(p,t))
        g=lambda r,j: ix[tuple(round(x,5) for x in c.lerp(A.lerp(B,j/r if r else 0),r/K))]
        for r in range(K):
            for j in range(r+1):
                Fc.append((g(r,j),g(r+1,j),g(r+1,j+1)))
                if j<r: Fc.append((g(r,j),g(r+1,j+1),g(r,j+1)))
    me=bpy.data.meshes.new('p'); me.from_pydata(V,[],Fc); me.shade_smooth(); o=bpy.data.objects.new('p',me); s.collection.objects.link(o); me.materials.append(m); me.materials.append(IN); o.parent=root
    so=o.modifiers.new('k','SOLIDIFY'); so.thickness=.030; so.offset=-1; so.material_offset=1; so.material_offset_rim=1; so.use_even_offset=False
    return o
def tube(pts,r,m,parent=root,cyc=False):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=4; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1)
    for b,p in zip(sp.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    cu.use_fill_caps=True; o=bpy.data.objects.new('t',cu); s.collection.objects.link(o); cu.materials.append(m); o.parent=parent; return o
for f in F:
    if f is op: continue
    panel(f,WH if len(f)==6 else BK)
o=panel(op,WH); C=(sum(op,Vector())/6).normalized(); ed=[(op[i],op[(i+1)%6]) for i in range(6)]
up=max(range(6),key=lambda i:((ed[i][0]+ed[i][1])/2).z); A,B=ed[up]; ax=(B-A).normalized(); ang=math.radians(58)
R=lambda x:(Matrix.Translation(A)@Matrix.Rotation(x,4,ax)@Matrix.Translation(-A)); M=max((R(ang),R(-ang)),key=lambda m:(m@C).dot(C)+ (m@C).length); o.matrix_world=M
seen=set()
for f in F:
    n=len(f)
    for i in range(n):
        p,q=f[i],f[(i+1)%n]; key=tuple(sorted([tuple(round(x,3) for x in p),tuple(round(x,3) for x in q)]))
        if key in seen: continue
        seen.add(key); mid=((p+q)/2).normalized(); side=mid.cross(q-p).normalized(); isop=any((p-x).length+(q-y).length<1e-3 or (p-y).length+(q-x).length<1e-3 for x,y in ed); hinge=isop and ((p-A).length+(q-B).length<1e-3 or (p-B).length+(q-A).length<1e-3)
        for j in range(11):
            u=(j+.5)/11; x=p.lerp(q,u).normalized()
            if isop and not hinge: 
                s1=side if side.dot(C-mid)<0 else -side; h=x*.985+s1*.045; bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=.0085,location=h); z=bpy.context.object; z.data.materials.append(HO); z.parent=root; continue
            tube([x*.948-side*.022,x*.966,x*.948+side*.022],.0058,TH)
low=[i for i in range(6) if i!=up]
def hole(i,u,flap):
    p,q=ed[i]; x=p.lerp(q,u).normalized(); d=(C-((p+q)/2).normalized()).normalized(); return M@(x*.975+d*.045) if flap else x*.985-d*.045
order=[(up+1)%6,(up+5)%6]
for i in order:
    for j in range(11):
        u=(j+.5)/11; w=u if i==order[0] else 1-u
        if w>.80: continue
        a1,b1=hole(i,u,False),hole(i,u,True); m1=(a1+b1)/2; sag=(a1-b1).length; tube([a1*.97,a1+C*.02,m1+C*(.05+.10*sag)+Vector((0,0,-.12*sag)),b1+C*.015,b1*.985],.0068,TH)
i=order[0]; st=hole(i,.86,False); nd=Vector((.62,-1.62,-.30)); tube([st*.97,st+C*.05,Vector((.60,-1.18,.02)),Vector((.40,-1.42,-.42)),Vector((.18,-1.52,-.30)),nd+Vector((-.21,0,-.06))],.0068,TH)
pts=[nd+Vector((-.24+.62*t,-.02,-.07+.30*t+.16*t*t)) for t in [k/14 for k in range(15)]]; ob=tube(pts,.017,ME); 
for k,b in enumerate(ob.data.splines[0].bezier_points): b.radius=.55 if k==0 else max(.03,1-(k/14)**3)
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=.86,location=(0,0,0)); bl=bpy.context.object; bl.data.shade_smooth(); bl.data.materials.append(mat('balon',(.02,.016,.014),.45)); bl.scale=(1,1,.94)
root.rotation_euler=(0,0,math.radians(-8))
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,-.985)); p=bpy.context.object; m=mat('masa',(.10,.05,.025),.45); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED')
tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.35,3.2,1); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.4; no.inputs['Detail'].default_value=12; no.inputs['Distortion'].default_value=1.2; cr=nt.nodes.new('ShaderNodeValToRGB')
cr.color_ramp.elements[0].color=(.018,.008,.004,1); cr.color_ramp.elements[1].color=(.17,.075,.03,1); cr.color_ramp.elements[0].position=.33; cr.color_ramp.elements[1].position=.72
for x,y in((tc.outputs['Object'],mp.inputs[0]),(mp.outputs[0],no.inputs['Vector']),(no.outputs[0],cr.inputs[0]),(cr.outputs[0],b.inputs['Base Color'])): nt.links.new(x,y)
p.data.materials.append(m)
def area(loc,to,e,sz,col):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=sz; l.color=col; q=bpy.data.objects.new('l',l); q.location=loc; q.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(q)
area((-3.2,-3.6,3.6),(0,0,0),330,1.5,(1,.86,.68)); area((3.8,2.2,2.4),(0,0,0),420,1.6,(.45,.68,1)); area((2.6,-4,.6),(0,0,0),45,2.5,(1,.92,.85))
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.024,.032,1)
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); s.collection.objects.link(co); s.camera=co; c.lens=62; tx=-1.02 if W>H else 0; co.location=(tx,-6.6,1.15); co.rotation_euler=(Vector((tx,0,.10))-co.location).to_track_quat('-Z','Y').to_euler(); c.dof.use_dof=True; c.dof.focus_distance=5.7; c.dof.aperture_fstop=.9
s.render.engine='CYCLES'; s.cycles.samples=S; s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.04
s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.5
s.render.resolution_x=W; s.render.resolution_y=H; s.render.filepath=a[0]; bpy.ops.render.render(write_still=True)
