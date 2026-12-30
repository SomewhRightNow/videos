# bekci.py : gercekci fener bekcisi (30.12, kullanici 'ekran karti gibi olmamis'). Beden: MPFB2 (CC0); kazak/pantolon: kiyafet kabugu + KUMAS SIMULASYONU; cizme, yun bere, sakal teli tel. Kumas dokusu Poly Haven CC0. Gercek kisiye benzetme YOK.
# BLENDER_USER_RESOURCES=/dev/shm/film12/bl blender -b --addons bl_ext.user_default.mpfb --python bekci.py -- /dev/shm/door/kisi.blend [ayakta|oturan]
import sys,bpy,math,numpy as np,bmesh,time,os; sys.path.insert(0,'/home/user/Filmler/_engine/tools'); from insan import insan; from mathutils import Matrix as M,Vector as V,noise,kdtree
PH='/dev/shm/door/ph'; f32=np.float32; A=sys.argv[sys.argv.index('--')+1:]; T0=time.time(); say=lambda *a:print('BEKCI',*a,round(time.time()-T0,1),flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); SC=bpy.context.scene
def bs(m): return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def mal(ad,renk,p=.8,tex=None,sc=2.,nor=1.,sat=0.,ek=None,**k):
    """tex: Poly Haven dokusu kutu izdusum (Object); renk carpani; sat 0 = dokunun yalniz isik-golgesi"""
    m=bpy.data.materials.new(ad); m.use_nodes=True; nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; b=bs(m); b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=p; [b.inputs[a.replace('_',' ')].__setattr__('default_value',v) for a,v in k.items()]; tc=N('ShaderNodeTexCoord'); son=None
    if tex:
        g=lambda x:f'{PH}/{tex}/{x}.jpg'; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc,)*3; L(tc.outputs['Object'],mp.inputs[0])
        def im(f,ns): t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(f,check_existing=True); t.projection='BOX'; t.projection_blend=.35; t.image.colorspace_settings.name='Non-Color' if ns else 'sRGB'; L(mp.outputs[0],t.inputs[0]); return t.outputs[0]
        c=im(g('renk'),0); h=N('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; L(c,h.inputs['Color']); q=N('ShaderNodeMix'); q.data_type='RGBA'; q.blend_type='MULTIPLY'; q.inputs[0].default_value=1; L(h.outputs[0],q.inputs[6]); q.inputs[7].default_value=(*[v*2.4 for v in renk],1); L(q.outputs[2],b.inputs['Base Color'])
        f=g('yukseklik'); d=N('ShaderNodeBump'); d.inputs['Strength'].default_value=.75; d.inputs['Distance'].default_value=.006*nor; L(im(f,1),d.inputs['Height']); L(d.outputs[0],b.inputs['Normal']); son=d
    if ek: ek(nt,b,tc,son)
    return m
def kivrim(guc=.010,sc=14.):                                     # iri kirisiklik: doku kabartmasinin altina
    def f(nt,b,tc,son): N=nt.nodes.new; L=nt.links.new; n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=3; n.inputs['Distortion'].default_value=1.; L(tc.outputs['Object'],n.inputs['Vector']); d=N('ShaderNodeBump'); d.inputs['Distance'].default_value=guc; d.inputs['Strength'].default_value=.6; L(n.outputs[0],d.inputs['Height']); L(d.outputs[0],son.inputs['Normal'] if son else b.inputs['Normal'])
    return f
def nerv(gen=150.,g=.004):                                       # bere/manset lastik ogru: dikey cizgi (acisal)
    def f(nt,b,tc,son):
        N=nt.nodes.new; L=nt.links.new; s=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],s.inputs[0]); a=N('ShaderNodeMath'); a.operation='ARCTAN2'; oy=N('ShaderNodeMath'); oy.inputs[1].default_value=YB; L(s.outputs[1],oy.inputs[0]); L(oy.outputs[0],a.inputs[0]); L(s.outputs[0],a.inputs[1]); c=N('ShaderNodeMath'); c.operation='MULTIPLY'; c.inputs[1].default_value=gen/2; L(a.outputs[0],c.inputs[0]); e=N('ShaderNodeMath'); e.operation='SINE'; L(c.outputs[0],e.inputs[0]); q=N('ShaderNodeMath'); q.operation='ABSOLUTE'; L(e.outputs[0],q.inputs[0]); d=N('ShaderNodeBump'); d.inputs['Distance'].default_value=g; d.inputs['Strength'].default_value=1.; L(q.outputs[0],d.inputs['Height']); L(d.outputs[0],son.inputs['Normal'] if son else b.inputs['Normal'])
    return f
YB=0.
def ten(nt,b,tc,son):
    N=nt.nodes.new; L=nt.links.new; n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=6; L(tc.outputs['Object'],n.inputs['Vector']); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.33; e[1].position=.68; e[0].color=(.42,.215,.145,1); e[1].color=(.56,.33,.235,1); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); p=N('ShaderNodeTexNoise'); p.inputs['Scale'].default_value=260; p.inputs['Detail'].default_value=3; L(tc.outputs['Object'],p.inputs['Vector']); w=N('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=38; w.inputs['Distortion'].default_value=1.6; w.inputs['Detail'].default_value=4; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.55,1,1.9); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],w.inputs['Vector']); d=N('ShaderNodeBump'); d.inputs['Distance'].default_value=.0016; d.inputs['Strength'].default_value=.55; L(w.outputs[0],d.inputs['Height']); d2=N('ShaderNodeBump'); d2.inputs['Distance'].default_value=.0006; d2.inputs['Strength'].default_value=.5; L(p.outputs[0],d2.inputs['Height']); L(d.outputs[0],d2.inputs['Normal']); L(d2.outputs[0],b.inputs['Normal'])
def mesh(ad,v,f,mts,ince=0,mi=None):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(map(float,x)) for x in v],[],[tuple(map(int,x)) for x in f]); [me.materials.append(m) for m in mts]; o=bpy.data.objects.new(ad,me); SC.collection.objects.link(o); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    if mi is not None: me.polygons.foreach_set('material_index',np.asarray(mi,np.int32))
    if ince: m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=ince
    return o
def uygula(o,ad=None):
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); n=bpy.data.objects.new(ad or o.name+'_u',me); SC.collection.objects.link(n); bpy.data.objects.remove(o); return n
def bekci(ad,poz,boy=1.78,tohum=1,kare=26):
    global YB
    h,ar=insan(1.,.66,.50,.55); vl=bpy.context.view_layer; vl.update(); mk=next(m for m in h.modifiers if m.type=='MASK'); mk.show_viewport=False; arm=next(m for m in h.modifiers if m.type=='ARMATURE')
    def al(): dg=bpy.context.evaluated_depsgraph_get(); dg.update(); e=h.evaluated_get(dg); me=e.to_mesh(); a=np.empty(len(me.vertices)*3,f32); me.vertices.foreach_get('co',a); e.to_mesh_clear(); return a.reshape(-1,3)
    arm.show_viewport=False; R=al(); arm.show_viewport=True; kb={b.name for b in ar.data.bones}; gi={g.index:g.name for g in h.vertex_groups}; G=[{gi[g.group]:g.weight for g in v.groups} for v in h.data.vertices]; N=[max(((w,n) for n,w in g.items() if n in kb),default=(0,''))[1] for g in G]; F=[tuple(p.vertices) for p in h.data.polygons]
    def d(b,a,e):
        pb=ar.pose.bones[b]; q=pb.head.copy(); pb.matrix=M.Translation(q)@M.Rotation(math.radians(a),4,e)@M.Translation(-q)@pb.matrix; vl.update()
    def bur(b,a):                                                # kemigin kendi ekseni cevresinde burma (bilek dondurme)
        pb=ar.pose.bones[b]; q=pb.head.copy(); pb.matrix=M.Translation(q)@M.Rotation(math.radians(a),4,(pb.tail-pb.head).normalized())@M.Translation(-q)@pb.matrix; vl.update()
    def kapa(sd,A_,yon):                                           # parmaklari avuca dogru gevsek kapat
        B=ar.pose.bones
        for p,a in zip('2345',A_):
            for j in '123':
                b=B[f'finger{p}-{j}.{sd}']; en=(B[f'finger5-1.{sd}'].head-B[f'finger2-1.{sd}'].head).normalized(); q=b.head.copy(); b.matrix=M.Translation(q)@M.Rotation(math.radians(a*yon),4,en)@M.Translation(-q)@b.matrix; vl.update()
    d.bur=bur; d.kapa=kapa; poz(d); P=al(); bod=np.array(['body' in g for g in G]); z0,z1=R[bod,2].min(),R[bod,2].max(); H=z1-z0; s=boy/H; tz=P[bod,2].min() if ad=='ayakta' else z0; W=lambda X:(X-np.array([0,0,tz]))*s; P=W(P); f=(R[:,2]-z0)/H; kem=lambda b,u=0:np.array((ar.pose.bones[b].head if u==0 else ar.pose.bones[b].tail))*s-np.array([0,0,tz*s])
    has=lambda *p:np.array([n.startswith(p) for n in N]); tay=np.array(['helper-tights' in g for g in G]); kol=has('upperarm','lowerarm','wrist','finger','metacarpal','shoulder01','clavicle'); fz=lambda sec:[t for t in F if all(sec[i] for i in t)]
    def cikar(sec): ff=fz(sec); k=np.unique(np.concatenate([np.array(t) for t in ff])); y={int(a):i for i,a in enumerate(k)}; return k,[tuple(y[int(i)] for i in t) for t in ff]
    # carpisma bedeni
    kb_,fb=cikar(bod); bd=mesh('beden',P[kb_],fb,[],0); bd.modifiers.new('c','COLLISION'); bd.collision.thickness_outer=.006; bd.collision.cloth_friction=12
    def kumas_sim(adi,sec,pin_f,sis,sise,it=1,mts=(),sert=(9,9,3,.25),bol=.0,yumus=0):
        k,ff=cikar(sec); o=mesh(adi,P[k],ff,list(mts)); bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); lay=bm.verts.layers.float.new('pin')
        for v,i in zip(bm.verts,k): v[lay]=pin_f(i)
        [bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if v[lay]<.5],factor=.6,use_axis_x=True,use_axis_y=True,use_axis_z=True) for _ in range(yumus)]; bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=2**it-1,use_grid_fill=True,smooth=1.) if it else None; bm.normal_update(); 
        for v in bm.verts: v.co+=v.normal*sise(v)
        bm.to_mesh(o.data); pv=[v[lay] for v in bm.verts]; bm.free(); o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool)); vg=o.vertex_groups.new(name='pin'); [vg.add([i],float(w),'REPLACE') for i,w in enumerate(pv) if w>.02]
        cl=o.modifiers.new('k','CLOTH'); q=cl.settings; q.quality=5; q.mass=.35; q.tension_stiffness,q.compression_stiffness,q.shear_stiffness,q.bending_stiffness=sert; q.vertex_group_mass='pin'; q.pin_stiffness=1.; q.shrink_min=-sis; q.air_damping=2.; c=cl.collision_settings; c.collision_quality=2; c.distance_min=.004; c.use_self_collision=True; c.self_distance_min=.004; cl.point_cache.frame_start=1; cl.point_cache.frame_end=kare+1
        SC.frame_start=1; SC.frame_end=kare+1
        for x in range(1,kare+1): SC.frame_set(x)
        m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=2; m=o.modifiers.new('ka','SOLIDIFY'); m.thickness=.007; m.offset=1; o=uygula(o); say(adi,len(o.data.vertices)); return o
    seat=ad!='ayakta'
    KZ=mal('bk_kazak',(.52,.385,.225),.92,'knitted_fleece',3.4,1.6,0.,kivrim(.012,9.),Sheen_Weight=.35,Sheen_Roughness=.5); PN=mal('bk_pantolon',(.050,.062,.090),.9,'denim_fabric_06',3.,.8,.1,kivrim(.014,10.)); CZ=mal('bk_cizme',(.012,.012,.013),.34,None,Coat_Weight=.4,Coat_Roughness=.2); TN=mal('bk_ten',(.5,.3,.2),.46,ek=ten,Subsurface_Weight=.12,Subsurface_Scale=.01); SK=mal('bk_kil',(.16,.125,.095),.55); 
    # kazak: govde + kollar ; yaka, bilek ve etek lastigi sabit, araya bol kumas
    ll=lambda a,b,i:float(np.clip((P[i]-kem(a))@(kem(b)-kem(a))/max(1e-6,((kem(b)-kem(a))**2).sum()),-1,2)); wr={sd:kem('wrist.'+sd) for sd in 'LR'}
    ks=tay&((f>.50)|kol); 
    def pin1(i):
        if kol[i] and N[i].startswith(('lowerarm','wrist')): dd=min(np.linalg.norm(P[i]-wr['L']),np.linalg.norm(P[i]-wr['R'])); return 1. if dd<.075 else 0.
        return 1. if (f[i]>.835 or f[i]<.525) and not kol[i] else 0.
    kz=kumas_sim('kazak',ks,pin1,.13,lambda v:.014,mts=[KZ],yumus=5)
    ps=tay&(f<.60)&~kol&(f>.10); pn=kumas_sim('pantolon',ps,lambda i:1. if f[i]>.565 or f[i]<.17 else 0.,.10,lambda v:.013,mts=[PN],yumus=2); bm=bmesh.new(); bm.from_mesh(pn.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>(kem('upperleg01.L')[2]-.015 if ad=='ayakta' else 9)],context='VERTS'); bm.to_mesh(pn.data); bm.free()
    # cizme: ayak+baldir, parmaklar kaybolsun diye voksel birlestirme
    L=[kz,pn]
    for sd,g in (('L',1),('R',-1)):
        k,ff=cikar(bod&(f<.235)&(R[:,0]*g>0)); o=mesh('c'+sd,P[k],ff,[CZ]); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary]); bm.normal_update(); bm.to_mesh(o.data); bm.free(); m=o.modifiers.new('d','DISPLACE'); m.strength=.024; m.mid_level=0; m=o.modifiers.new('v','REMESH'); m.mode='VOXEL'; m.voxel_size=.007; m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=26; o=uygula(o); me=o.data; n=len(me.vertices); q=np.empty(n*3,f32); me.vertices.foreach_get('co',q); q=q.reshape(-1,3); zt=q[:,2].min()
        if not seat: q[:,2]=np.maximum(q[:,2],zt+.012); w=np.clip((.034-(q[:,2]-zt))/.01,0,1); c=q[q[:,2]<zt+.05][:,:2].mean(0); q[:,:2]+=(q[:,:2]-c)*(.05*w)[:,None]; q[:,2]-=zt+.012
        me.vertices.foreach_set('co',q.ravel()); me.materials.clear(); me.materials.append(CZ); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); L.append(o)
    # ten: bas + boyun + eller
    bas=has('head','neck','jaw','eye','tongue','levator','oculi','orbicularis','temporalis','risorius','oris','special'); el=has('wrist','finger','metacarpal'); k,ff=cikar(bod&((bas|(f>.80)&~kol)|el|has('lowerarm02'))); t=mesh('ten',P[k],ff,[TN],2); L.append(uygula(t))
    # goz
    AK=mal('bk_goz',(.75,.72,.68),.12); nt=AK.node_tree; N_=nt.nodes.new; tc=N_('ShaderNodeTexCoord'); ga=N_('ShaderNodeUVMap'); ga.uv_map='UVMap'; r_=N_('ShaderNodeSeparateXYZ'); nt.links.new(ga.outputs[0],r_.inputs[0]); ra=N_('ShaderNodeValToRGB'); e=ra.color_ramp.elements; e[0].position=0; e[0].color=(.004,.004,.005,1); e[1].position=1; e[1].color=(.62,.57,.53,1); x=e.new(.16); x.color=(.004,.004,.005,1); x=e.new(.18); x.color=(.15,.22,.25,1); x=e.new(.42); x.color=(.06,.10,.13,1); x=e.new(.46); x.color=(.60,.55,.51,1); nt.links.new(r_.outputs[0],ra.inputs[0]); nt.links.new(ra.outputs[0],bs(AK).inputs['Base Color'])
    bd_=kem('head'); 
    for nm in ('helper-l-eye','helper-r-eye'):
        i=[j for j,g in enumerate(G) if nm in g]; q=P[i]; c=(q.min(0)+q.max(0))/2; r=(q.max(0)-q.min(0)).max()/2*.985; bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=24,radius=r,location=(0,0,0)); o=bpy.context.object; me=o.data; me.transform(M.Rotation(math.pi/2,4,'X')); u=me.uv_layers[0].data
        for p in me.polygons:
            for l,v in zip(p.loop_indices,p.vertices): co=me.vertices[v].co; u[l].uv=(math.acos(max(-1,min(1,-co.y/r)))/1.2,0)
        me.transform(M.Translation(V(c))); me.materials.append(AK); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); L.append(o)
    # bere: basin olculen elips kesitine oturan torna yuzey + kivrik kenar
    gz=np.mean([P[j] for j,g in enumerate(G) if 'helper-l-eye' in g or 'helper-r-eye' in g],0); hb=bod&bas; tepe=P[hb,2].max(); zb=gz[2]+.036; hp=P[hb&(P[:,2]>zb-.012)]; cx,cy=(hp[:,:2].min(0)+hp[:,:2].max(0))/2; rx,ry=(hp[:,:2].max(0)-hp[:,:2].min(0))/2; YB=-cy; hh=tepe-zb
    pr=[(-.004,1.02),(-.008,1.10),(.0,1.135),(.022,1.15),(.044,1.14),(.050,1.10),(.046,1.055),(.055,1.06),(.080,1.05)]+[(hh*u+.018*u,1.05*math.sqrt(max(0,1-((u-.45)/.565)**2.4)) if u>.45 else 1.05) for u in np.linspace(.6,1.0,10)]; ns=96; vv=[];rn=np.random.default_rng(tohum)
    for z,r in pr:
        for a in range(ns): t_=2*math.pi*a/ns; w=1+.012*noise.noise(V((math.cos(t_)*2,math.sin(t_)*2,z*18+tohum))); arka=max(0,math.sin(t_)); vv.append((cx+rx*r*w*math.cos(t_),cy+ry*r*w*math.sin(t_)+.012*arka*max(0,z)/hh*3,zb+z-.020*arka*(1-min(1,max(0,z)/hh))))
    fc=[(j*ns+a,j*ns+(a+1)%ns,(j+1)*ns+(a+1)%ns,(j+1)*ns+a) for j in range(len(pr)-1) for a in range(ns)]+[tuple(range((len(pr)-1)*ns,len(pr)*ns))]; BR=mal('bk_bere',(.030,.055,.105),.95,'knitted_fleece',5.,1.2,0.,nerv(110.,.005),Sheen_Weight=.4); o=mesh('bere',vv,fc,[BR],1); m=o.modifiers.new('ka','SOLIDIFY'); m.thickness=.004; L.append(uygula(o))
    # sakal, biyik, kas: tel tel (ince uc yuzlu serit)
    dud=np.array(['lips' in g for g in G]); dz=P[bod&dud]; lz0,lz1=dz[:,2].min(),dz[:,2].max(); ly=dz[:,1].min(); lx=np.abs(dz[:,0]-gz[0]).max(); cene=P[hb&(np.abs(P[:,0]-gz[0])<.02)&(P[:,1]<ly+.05)][:,2].min(); FA=[t for t in fz(hb) if not any(dud[i] for i in t)]; Q=np.array([P[list(t)].mean(0) for t in FA]); nr=np.array([np.cross(P[t[2]]-P[t[0]],P[t[-1]]-P[t[1]]) for t in FA]); ar_=np.linalg.norm(nr,axis=1); nr/=ar_[:,None]+1e-12; X=np.abs(Q[:,0]-gz[0]); Yd=Q[:,1]-ly; Zq=Q[:,2]
    kul=gz[1]+.075                                                 # kulak hizasi (y)
    ust=np.where(X<.030,lz1+.012,np.interp(X,[.030,.045,.075],[lz1+.004,lz1+.000,gz[2]-.010])); sakal=(Zq<ust)&(Zq>cene-.035)&(Q[:,1]<kul)&((Zq<lz0-.001)|(X>lx*.98)|(Zq>lz1)); sakal&=(nr[:,1]<.55)
    kas_=(np.abs(Zq-(gz[2]+.019))<.0055)&(X>.012)&(X<.050)&(Yd<.045); S=[]; Fk=[]; rn=np.random.default_rng(3+tohum)
    def tel(mask,n,uz,yon,kal=.00042):
        ix=np.where(mask)[0]; pr_=ar_[ix]/ar_[ix].sum(); 
        for j in rn.choice(ix,n,p=pr_):
            t=FA[j]; w=rn.dirichlet(np.ones(len(t))*.9); p=(P[list(t)]*w[:,None]).sum(0); u=uz*rn.uniform(.55,1.25); dr=nr[j]*.55+np.array(yon)+rn.normal(0,.22,3); dr/=np.linalg.norm(dr); e2=np.cross(dr,[0,0,1.]); e2/=np.linalg.norm(e2)+1e-9; e1=np.cross(e2,dr); b0=len(S); q=p-nr[j]*.001
            for a in range(4):
                k_=kal*(1-.75*a/3); [S.append(q+k_*(math.cos(c)*e1+math.sin(c)*e2)) for c in (0,2.09,4.19)]; dr=dr+np.array([0,.05,-.28])*(.8+.4*rn.random()); dr/=np.linalg.norm(dr); q=q+dr*u/3
            for a in range(3):
                for c in range(3): i0=b0+a*3+c; i1=b0+a*3+(c+1)%3; Fk.append((i0,i1,i1+3,i0+3))
    tel(sakal,9000,.017,(0,-.1,-.75)); biy=(Zq>lz1+.001)&(Zq<lz1+.014)&(X<.034)&(Yd<.025); biy.any() and tel(biy,1600,.012,(0,-.2,-.8)); [tel(kas_&((Q[:,0]-gz[0])*g>0),420,.0065,(g*1.6,.5,-.1),.00032) for g in (1,-1)]; ens=(Zq<zb+.01)&(Zq>gz[2]-.03)&(X>.055)&(Q[:,1]>gz[1]+.045); ens.any() and tel(ens,5000,.012,(0,.25,-.8)); L.append(mesh('kil',S,Fk,[SK])); say('sakal',int(sakal.sum()),int(biy.sum()),int(kas_.sum()))
    bpy.data.objects.remove(bd); bpy.data.objects.remove(h); bpy.data.objects.remove(ar)
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in L: o.select_set(True)
    vl.objects.active=L[0]; bpy.ops.object.join(); o=bpy.context.object; o.name=ad; o.data.name=ad; SC.frame_set(0); say(ad,len(o.data.vertices),'nokta',[round(x,2) for x in o.dimensions],[m.name for m in o.data.materials]); return o
def ayakta(d):                                                   # rahat durus: kollar yanda, dirsek hafif kirik, agirlik sol bacakta
    d('upperarm01.L',44,'Y'); d('upperarm01.R',-42,'Y'); d('upperarm01.L',6,'X'); d('upperarm01.R',4,'X'); d('lowerarm01.L',float(os.environ.get('DL','12')),'X'); d('lowerarm01.R',float(os.environ.get('DR','6')),'X')
    for s,g in (('L',1),('R',-1)): d('upperleg01.'+s,g*2.,'Y')
    d('upperleg01.R',-7,'X'); d('lowerleg01.R',9,'X'); d('foot.R',-2,'X'); d('spine03',-1,'X'); d('neck01',-2,'X'); d('head',1,'X'); d('head',6,'Z')
    B1,B2,Y_=float(os.environ.get('B1','-28')),float(os.environ.get('B2','-34')),float(os.environ.get('YON','1'))
    d.bur('lowerarm02.L',-B1); d.bur('lowerarm02.R',B1); d.bur('wrist.L',-B2); d.bur('wrist.R',B2); d.kapa('L',(20,24,27,30),Y_); d.kapa('R',(24,28,31,34),-Y_)
def oturan(d):
    for s,g in (('L',1),('R',-1)): d('upperleg01.'+s,-g*4,'Y'); d('upperleg01.'+s,-84,'X'); d('lowerleg01.'+s,82,'X'); d('upperarm01.'+s,g*36,'Y'); d('upperarm01.'+s,-22,'X'); d('lowerarm01.'+s,-52,'X')
    d('spine03',7,'X'); d('neck01',10,'X'); d('head',5,'X')
L=[n for n in ('ayakta','oturan') if len(A)<2 or n in A[1]]
for n in L: bekci(n,globals()[n],tohum=1 if n=='ayakta' else 2)
bpy.ops.file.pack_all() if 'paket' in A else None; bpy.ops.wm.save_as_mainfile(filepath=A[0],compress=False); say('KAYIT',A[0])
