# koylu.py : taiga1 insanlari (MPFB2 bedeni CC0 + kumas simulasyonu + gercek kumas dokusu). Gercek kisiye benzetme YOK: hep arkadan / siluet / el / bas ortusu.
# blender -b --addons bl_ext.user_default.mpfb --python koylu.py -- <ad>  -> /dev/shm/taiga/kisi/<ad>.blend (nesne adi = <ad>)
import sys,bpy,math,numpy as np,bmesh,time,os; sys.path.insert(0,'/home/user/Filmler/_engine/tools'); from insan import insan; from mathutils import Matrix as M,Vector as V,noise
PH='/dev/shm/taiga/ph'; f32=np.float32; A=sys.argv[sys.argv.index('--')+1:]; T0=time.time(); say=lambda *a:print('KOYLU',*a,round(time.time()-T0,1),flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); SC=bpy.context.scene
src=open('/home/user/Filmler/kanal4/door1/bekci.py').read(); i0=src.index('def bs(m)'); i1=src.index('def nerv('); exec(src[i0:i1].replace('/dev/shm/door','/dev/shm/taiga')); i0=src.index('YB=0.'); i1=src.index('def bekci('); exec(src[i0:i1])
def yama(renkler,sc=3.2):                                         # yamali kumas: hucre hucre ton
    def f(nt,b,tc,son):
        kivrim(.012,9.)(nt,b,tc,son); N=nt.nodes.new; L=nt.links.new; v=N('ShaderNodeTexVoronoi'); v.distance='CHEBYCHEV'; v.inputs['Scale'].default_value=sc; L(tc.outputs['Object'],v.inputs['Vector']); w=N('ShaderNodeTexWhiteNoise'); w.noise_dimensions='3D'; L(v.outputs['Position'],w.inputs[0]); r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements
        e[0].position=0; e[0].color=(*renkler[0],1); e[1].position=.55; e[1].color=(*renkler[1],1)
        for k,c in enumerate(renkler[2:]): x=e.new(.7+.12*k); x.color=(*c,1)
        L(w.outputs[0],r.inputs[0]); s=b.inputs['Base Color'].links[0].from_socket; mu=N('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1.; L(s,mu.inputs[6]); L(r.outputs[0],mu.inputs[7]); L(mu.outputs[2],b.inputs['Base Color'])
    return f
def kir(guc=.5):
    def f(nt,b,tc,son):
        kivrim(.012,9.)(nt,b,tc,son); N=nt.nodes.new; L=nt.links.new; n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=4.; n.inputs['Detail'].default_value=5; L(tc.outputs['Object'],n.inputs['Vector']); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.38; e[0].color=(1-guc,1-guc,1-guc,1); e[1].position=.6; L(n.outputs[0],r.inputs[0]); s=b.inputs['Base Color'].links[0].from_socket; mu=N('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1.; L(s,mu.inputs[6]); L(r.outputs[0],mu.inputs[7]); L(mu.outputs[2],b.inputs['Base Color'])
    return f
MAL=dict(
 siyah=lambda:mal('siyah',(.030,.030,.036),.92,'rough_linen',3.4,1.4,0.,kir(.35),Sheen_Weight=.25),
 kahve=lambda:mal('kahve',(.12,.075,.045),.92,'rough_linen',3.4,1.4,0.,yama([(1,1,1),(.72,.78,.85),(1.35,1.15,.9),(.55,.5,.5)]),Sheen_Weight=.2),
 mavi=lambda:mal('mavi',(.05,.075,.12),.92,'rough_linen',3.4,1.4,0.,yama([(1,1,1),(1.3,1.2,1.1),(.7,.7,.8)]),Sheen_Weight=.2),
 cuval=lambda:mal('cuval',(.36,.27,.17),.95,'hessian_230',2.6,1.8,.25,yama([(1,1,1),(.82,.8,.78),(1.15,1.1,1.),(.6,.58,.55)],2.4)),
 gri=lambda:mal('gri',(.16,.155,.15),.92,'rough_linen',3.,1.3,0.,kir(.4)),
 basort=lambda:mal('basort',(.060,.055,.060),.9,'rough_linen',4.,1.2,0.,kivrim(.010,10.),Sheen_Weight=.3),
 kizilort=lambda:mal('kizilort',(.30,.10,.065),.9,'rough_linen',4.,1.2,0.,kivrim(.010,10.),Sheen_Weight=.3),
 haki=lambda:mal('haki',(.13,.125,.075),.9,'rough_linen',3.,1.2,0.,kivrim(.012,9.)),
 lacivert=lambda:mal('lacivert',(.035,.055,.10),.9,'rough_linen',3.,1.2,0.,kivrim(.012,9.)),
 turuncu=lambda:mal('turuncu',(.34,.12,.03),.9,'rough_linen',3.,1.2,0.,kivrim(.012,9.)),
 cizme=lambda:mal('cizme',(.035,.028,.024),.55,None),
 kece=lambda:mal('kece',(.13,.12,.115),.95,'knitted_fleece',5.,1.,0.),
 agac=lambda:mal('agac',(.42,.30,.18),.9,None))
def kisi(ad,poz,cins=0.,yas=.93,kas=.35,kilo=.55,boy=1.55,giysi=None,tohum=1,kare=22):
    """giysi: ust(malzeme), etek(malzeme|None), etek_boy(0..1 dizden asagi), pantolon, ayak('cizme'|'ciplak'|'kece'), bas('ortu:<mal>'|'sac'|'bere:<mal>'), sakal(bool), palto(ek kalinlik)"""
    g_=dict(ust='kahve',etek='kahve',ub=1.,pan=None,ayak='kece',bas='ortu:basort',sakal=False,kalin=.012); g_.update(giysi or {})
    h,ar=insan(cins,yas,kas,kilo); vl=bpy.context.view_layer; vl.update(); next(m for m in h.modifiers if m.type=='MASK').show_viewport=False; arm=next(m for m in h.modifiers if m.type=='ARMATURE')
    def al(): dg=bpy.context.evaluated_depsgraph_get(); dg.update(); e=h.evaluated_get(dg); me=e.to_mesh(); a=np.empty(len(me.vertices)*3,f32); me.vertices.foreach_get('co',a); e.to_mesh_clear(); return a.reshape(-1,3)
    arm.show_viewport=False; R=al(); arm.show_viewport=True; kb={b.name for b in ar.data.bones}; gi={g.index:g.name for g in h.vertex_groups}; G=[{gi[g.group]:g.weight for g in v.groups} for v in h.data.vertices]; N=[max(((w,n) for n,w in g.items() if n in kb),default=(0,''))[1] for g in G]; F=[tuple(p.vertices) for p in h.data.polygons]
    def d(b,a,e):
        pb=ar.pose.bones[b]; q=pb.head.copy(); pb.matrix=M.Translation(q)@M.Rotation(math.radians(a),4,e)@M.Translation(-q)@pb.matrix; vl.update()
    def kapa(sd,A_,yon):
        B=ar.pose.bones
        for p,a in zip('2345',A_):
            for j in '123':
                b=B[f'finger{p}-{j}.{sd}']; en=(B[f'finger5-1.{sd}'].head-B[f'finger2-1.{sd}'].head).normalized(); q=b.head.copy(); b.matrix=M.Translation(q)@M.Rotation(math.radians(a*yon),4,en)@M.Translation(-q)@b.matrix; vl.update()
    d.kapa=kapa; poz(d); P=al(); grp=lambda n:np.array([n in g for g in G]); bod,tay,etk,sac=grp('body'),grp('helper-tights'),grp('helper-skirt'),grp('helper-hair'); z0,z1=R[bod,2].min(),R[bod,2].max(); s=boy/(z1-z0); tz=P[bod,2].min(); P=(P-np.array([0,0,tz]))*s; f=(R[:,2]-z0)/(z1-z0); kem=lambda b,u=0:np.array((ar.pose.bones[b].head if u==0 else ar.pose.bones[b].tail))*s-np.array([0,0,tz*s])
    has=lambda *p:np.array([n.startswith(p) for n in N]); kol=has('upperarm','lowerarm','wrist','finger','metacarpal','shoulder01','clavicle'); fz=lambda sec:[t for t in F if all(sec[i] for i in t)]
    def cikar(sec): ff=fz(sec); k=np.unique(np.concatenate([np.array(t) for t in ff])); y={int(a):i for i,a in enumerate(k)}; return k,[tuple(y[int(i)] for i in t) for t in ff]
    kb_,fb=cikar(bod); bd=mesh('beden',P[kb_],fb,[],0); bd.modifiers.new('c','COLLISION'); bd.collision.thickness_outer=.006; bd.collision.cloth_friction=14; CARP=[bd]
    def kumas(adi,k,ff,pin_f,sis,sise,it=1,mts=(),sert=(9,9,3,.25),yumus=0,kal=.006,kare=kare):
        o=mesh(adi,P[k],ff,list(mts)); bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); lay=bm.verts.layers.float.new('pin')
        for v,i in zip(bm.verts,k): v[lay]=pin_f(i)
        [bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if v[lay]<.5],factor=.6,use_axis_x=True,use_axis_y=True,use_axis_z=True) for _ in range(yumus)]
        if it: bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=2**it-1,use_grid_fill=True,smooth=1.)
        bm.normal_update()
        for v in bm.verts: v.co+=v.normal*sise(v)
        bm.to_mesh(o.data); pv=[v[lay] for v in bm.verts]; bm.free(); o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool)); vg=o.vertex_groups.new(name='pin'); [vg.add([i],float(w),'REPLACE') for i,w in enumerate(pv) if w>.02]
        cl=o.modifiers.new('k','CLOTH'); q=cl.settings; q.quality=5; q.mass=.35; q.tension_stiffness,q.compression_stiffness,q.shear_stiffness,q.bending_stiffness=sert; q.vertex_group_mass='pin'; q.pin_stiffness=1.; q.shrink_min=-sis; q.air_damping=2.; c=cl.collision_settings; c.collision_quality=2; c.distance_min=.005; c.use_self_collision=False; cl.point_cache.frame_start=1; cl.point_cache.frame_end=kare+1; SC.frame_start=1; SC.frame_end=kare+1
        for x in range(1,kare+1): SC.frame_set(x)
        m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=1 if it else 2; m=o.modifiers.new('ka','SOLIDIFY'); m.thickness=kal; m.offset=1; o=uygula(o); say(adi,len(o.data.vertices)); return o
    MM={}; mt=lambda n:MM.setdefault(n,MAL[n]()); L=[]; KA=g_['kalin']
    # etek once (govdenin altinda kalsin)
    if g_['pan']:
        ps=tay&(f<.60)&~kol&(f>.06); k,ff=cikar(ps); L.append(kumas('pantolon',k,ff,lambda i:1. if f[i]>.55 or f[i]<(.20 if g_['ayak']=='cizme' else .10) else 0.,.08,lambda v:.012,1,[mt(g_['pan'])],yumus=2))
    if g_['etek']:
        zt,zb=R[etk,2].max(),R[etk,2].min(); alt=zt-(zt-zb)*g_['ub']; ek=etk&(R[:,2]>=alt-1e-3); k,ff=cikar(ek); L.append(kumas('etek',k,ff,lambda i:1. if R[i,2]>zt-.05 else 0.,.05,lambda v:.022+KA*.5,2,[mt(g_['etek'])],sert=(12,12,4,.6),kare=kare+8))
    ks=tay&((f>(.50 if g_['etek'] else .47))|kol); wr={sd:kem('wrist.'+sd) for sd in 'LR'}
    def pin1(i):
        if kol[i] and N[i].startswith(('lowerarm','wrist')): dd=min(np.linalg.norm(P[i]-wr['L']),np.linalg.norm(P[i]-wr['R'])); return 1. if dd<.075 else 0.
        return 1. if (f[i]>.835 or f[i]<(.53 if g_['etek'] else .50)) and not kol[i] else 0.
    k,ff=cikar(ks); L.append(kumas('ust',k,ff,pin1,.10,lambda v:.012+KA,1,[mt(g_['ust'])],yumus=4))
    if g_['etek']:                                               # kusak
        bz=(R[:,2]-z0)/(z1-z0); q=P[tay&(abs(f-.585)<.012)&~kol]; c=q.mean(0); a=np.arctan2(q[:,1]-c[1],q[:,0]-c[0]); vs=[];nn=72; ex,ey=(np.abs(q[:,0]-c[0]).max()+.020+KA,np.abs(q[:,1]-c[1]).max()+.022+KA)
        for j in range(3):
            for i in range(nn): t=2*math.pi*i/nn; vs.append((c[0]+ex*(1.0+.02*(j==1))*math.cos(t),c[1]+ey*(1.0+.02*(j==1))*math.sin(t),c[2]-.022+.022*j+.004*math.sin(t*5)))
        L.append(mesh('kusak',vs,[(j*nn+i,j*nn+(i+1)%nn,(j+1)*nn+(i+1)%nn,(j+1)*nn+i) for j in range(2) for i in range(nn)],[mt('agac' if 'cuval' in (g_['ust'],) else 'gri')],1))
    TN=mal('kk_ten',(.5,.3,.2),.52,ek=ten); bas=has('head','neck','jaw','eye','tongue','levator','oculi','orbicularis','temporalis','risorius','oris','special'); el=has('wrist','finger','metacarpal')
    # ayak
    if g_['ayak']=='ciplak': aysec=has('foot','toe','lowerleg02')&(f<.22)
    else:
        aysec=np.zeros(len(P),bool); tz_=0.
        for sd,gg in (('L',1),('R',-1)):
            k,ff=cikar(bod&(f<(.235 if g_['ayak']=='cizme' else .12))&(R[:,0]*gg>0)); o=mesh('c'+sd,P[k],ff,[mt(g_['ayak'])]); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary]); bm.normal_update(); bm.to_mesh(o.data); bm.free(); m=o.modifiers.new('d','DISPLACE'); m.strength=.036 if g_['ayak']=='cizme' else .030; m.mid_level=0; m=o.modifiers.new('v','REMESH'); m.mode='VOXEL'; m.voxel_size=.009; m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=22; o=uygula(o); o.data.materials.clear(); o.data.materials.append(mt(g_['ayak'])); o.data.polygons.foreach_set('use_smooth',np.ones(len(o.data.polygons),bool)); L.append(o)
    k,ff=cikar(bod&((bas|(f>.80)&~kol)|el|has('lowerarm02')|aysec)); t=mesh('ten',P[k],ff,[TN],1); L.append(uygula(t)); TENO=L[-1]
    hb=bod&bas; kafa=P[bod&has('head')]; 
    if g_['bas'].startswith('ortu'):                              # bas ortusu: sac yardimcisi + bas kabugu, omuza dokulur
        from mathutils.bvhtree import BVHTree
        kf=bod&has('head','jaw','eye','levator','oculi','orbicularis','temporalis','risorius','oris','special'); kk,kfz=cikar(kf); T_=BVHTree.FromPolygons([V(x) for x in P[kk].tolist()],kfz); c0=P[kk].mean(0); up=kem('head',1)-kem('head'); up/=np.linalg.norm(up); go=np.mean([P[j] for j,g in enumerate(G) if 'helper-l-eye' in g or 'helper-r-eye' in g],0); on=go-c0; on-=up*(on@up); on/=np.linalg.norm(on); ya=np.cross(up,on); h_=(P[kk]-c0)@up; ht=h_.max(); hc=((P[bod&has('jaw')]-c0)@up).min(); ge=(go-c0)@up; ns=84; nr_=30; Rm=np.zeros((nr_,ns)); hz=np.concatenate([ht+.012-(ht+.012-hc)*(1-np.cos(np.linspace(.12,1.,20)*math.pi/2)),hc-np.linspace(.012,.15,10)])
        for j in range(nr_):
            for i in range(ns):
                t=2*math.pi*i/ns; dr=on*math.cos(t)+ya*math.sin(t); hh=max(hz[j],hc+.03) if j>=20 else hz[j]; o_=c0+up*hh; q=T_.ray_cast(V(o_+dr*.5),V(-dr),.5); Rm[j,i]=(.5-q[3]) if q[0] else (Rm[j-1,i] if j else .02)
        Rm=np.maximum(Rm,.02)
        for _ in range(3): Rm=.5*Rm+.25*(np.roll(Rm,1,1)+np.roll(Rm,-1,1))
        Rm[1:-1]=.5*Rm[1:-1]+.25*(Rm[2:]+Rm[:-2]); Rm[8:]=np.maximum(Rm[8:],.055); Rm[:8]=np.minimum(Rm[:8],Rm[:8].mean(1,keepdims=True)*1.18); vs=[c0+up*(ht+.016)]
        for j in range(nr_):
            for i in range(ns):
                t=2*math.pi*i/ns; dr=on*math.cos(t)+ya*math.sin(t); ark=max(0,-math.cos(t)); r=Rm[j,i]+.014
                if j>=20: u=(j-19)/10; r=r*(1-.10*math.sin(u*math.pi)*(1-ark))+.055*u**1.3+.02*ark*u; x=c0+up*(hc-.012-(.075+.13*ark**2)*u)
                else: x=c0+up*hz[j]
                vs.append(x+dr*r*(1+.012*math.sin(t*9+j*.6)*(j>8)))
        ac=lambda i:abs((i+.5)/ns*2*math.pi-(2*math.pi if (i+.5)/ns>.5 else 0)); fs=[(0,1+i,1+(i+1)%ns) for i in range(ns)]+[(1+j*ns+i,1+(j+1)*ns+i,1+(j+1)*ns+(i+1)%ns,1+j*ns+(i+1)%ns) for j in range(nr_-1) for i in range(ns) if not (hz[j]<ge+.050 and hz[j]>hc+.004 and ac(i)<1.02*math.sqrt(max(0.,1-((hz[j]-(ge+.05+hc)/2)/((ge+.05-hc)/2+.004))**2))+.25)]
        P0=P; P=np.array(vs,f32); kull=sorted({i for f_ in fs for i in f_}); ye={a:i for i,a in enumerate(kull)}; pi=lambda i:1. if i==0 or (i-1)//ns<15 else (.5 if (i-1)//ns<20 else 0.)
        o=kumas('ortu',np.array(kull),[tuple(ye[i] for i in f_) for f_ in fs],pi,.0,lambda v:.001,0,[mt(g_['bas'][5:])],sert=(14,14,5,.4),kal=.005,kare=kare+4); P=P0; L.append(o)
        for v in TENO.data.vertices:                                # ortunun altindaki kafatasi iceri: kumasi delmesin
            r_=np.array(v.co)-c0; hh=r_@up
            if hh<hc+.02: continue
            w=max(min(1,max(0,(hh-ge-.045)/.02)),min(1,max(0,(-(r_@on)-.005)/.03)))
            if w>0: r_=r_*(1-.13*w); v.co=tuple(c0+r_-up*(.012*w if hh>ge+.045 else 0))
    rn=np.random.default_rng(3+tohum); FA=fz(hb); Q=np.array([P[list(t)].mean(0) for t in FA]); nr=np.array([np.cross(P[t[2]]-P[t[0]],P[t[-1]]-P[t[1]]) for t in FA]); ar_=np.linalg.norm(nr,axis=1); nr/=ar_[:,None]+1e-12; S=[];Fk=[]
    def tel(mask,n,uz,yon,kal=.0006,dag=.22,dus=.28):
        ix=np.where(mask)[0]; pr_=ar_[ix]/ar_[ix].sum()
        for j in rn.choice(ix,n,p=pr_):
            t=FA[j]; w=rn.dirichlet(np.ones(len(t))*.9); p=(P[list(t)]*w[:,None]).sum(0); u=uz*rn.uniform(.55,1.25); dr=nr[j]*.55+np.array(yon)+rn.normal(0,dag,3); dr/=np.linalg.norm(dr); e2=np.cross(dr,[0,0,1.]); e2/=np.linalg.norm(e2)+1e-9; e1=np.cross(e2,dr); b0=len(S); q=p-nr[j]*.001; K=5
            for a in range(K):
                k_=kal*(1-.7*a/(K-1)); [S.append(q+k_*(math.cos(c)*e1+math.sin(c)*e2)) for c in (0,2.09,4.19)]; dr=dr+np.array([0,.03,-dus])*(.8+.4*rn.random()); dr/=np.linalg.norm(dr); q=q+dr*u/(K-1)
            for a in range(K-1):
                for c in range(3): i0=b0+a*3+c; i1_=b0+a*3+(c+1)%3; Fk.append((i0,i1_,i1_+3,i0+3))
    gz=np.mean([P[j] for j,g in enumerate(G) if 'helper-l-eye' in g or 'helper-r-eye' in g],0); X=np.abs(Q[:,0]-gz[0]); dud=np.array(['lips' in g for g in G]); dz=P[bod&dud] if (bod&dud).any() else P[bod&has('jaw')]; lz1=dz[:,2].max(); arkay=gz[1]+.075
    if g_['bas']=='sac':
        kel=(Q[:,2]>gz[2]-.05)&((Q[:,2]>gz[2]+.055)|(Q[:,1]>gz[1]+.07)); tel(kel,11000,.075,(0,.35,.1),.0007,.25,.42)
    if g_['sakal']:
        cene=P[bod&has('jaw')][:,2].min(); sk=(Q[:,2]<np.where(X<.03,lz1-.012,lz1+.012+X*.35))&(Q[:,2]>cene-.03)&(Q[:,1]<arkay)&(nr[:,1]<.5); tel(sk,9000,.15,(0,-.35,-.7),.0008,.2,.35); biy=(Q[:,2]>lz1+.001)&(Q[:,2]<lz1+.016)&(X<.034)&(Q[:,1]<gz[1]+.0); biy.any() and tel(biy,1600,.035,(0,-.2,-.8),.0006)
    if S: L.append(mesh('kil',S,Fk,[mal('kk_kil',(.33,.31,.29) if g_.get('kir',1) else (.07,.045,.03),.6)]))
    if g_['bas'].startswith('bere'):
        tepe=P[hb,2].max(); zb=gz[2]+.030; hp=P[hb&(P[:,2]>zb-.012)]; cx,cy=(hp[:,:2].min(0)+hp[:,:2].max(0))/2; rx,ry=(hp[:,:2].max(0)-hp[:,:2].min(0))/2; hh=tepe-zb; pr=[(-.004,1.02),(-.008,1.10),(.0,1.135),(.022,1.15),(.044,1.14),(.050,1.10),(.046,1.055),(.055,1.06),(.080,1.05)]+[(hh*u+.018*u,1.05*math.sqrt(max(0,1-((u-.45)/.565)**2.4)) if u>.45 else 1.05) for u in np.linspace(.6,1.0,10)]; ns=64; vv=[(cx+rx*r*math.cos(2*math.pi*a/ns),cy+ry*r*math.sin(2*math.pi*a/ns),zb+z-.02*max(0,math.sin(2*math.pi*a/ns))) for z,r in pr for a in range(ns)]
        L.append(uygula(mesh('bere',vv,[(j*ns+a,j*ns+(a+1)%ns,(j+1)*ns+(a+1)%ns,(j+1)*ns+a) for j in range(len(pr)-1) for a in range(ns)]+[tuple(range((len(pr)-1)*ns,len(pr)*ns))],[mt(g_['bas'][5:])],1)))
    em={b:kem(b).tolist() for b in ('wrist.L','wrist.R','head','spine03','foot.L','foot.R')}
    from mathutils.kdtree import KDTree
    ib=np.where(bod)[0]; kd=KDTree(len(ib)); [kd.insert(V(P[i].tolist()),n_) for n_,i in enumerate(ib)]; kd.balance(); kadd=[g.name for g in h.vertex_groups if g.name in kb]
    for o in (bd,h): bpy.data.objects.remove(o)
    bpy.context.view_layer.objects.active=ar; [x.select_set(False) for x in bpy.context.selected_objects]; ar.select_set(True); bpy.ops.object.mode_set(mode='POSE'); bpy.ops.pose.armature_apply(selected=False); bpy.ops.object.mode_set(mode='EDIT')
    for eb in ar.data.edit_bones: eb.use_connect=False
    for eb in ar.data.edit_bones: eb.head=(eb.head-V((0,0,tz)))*s; eb.tail=(eb.tail-V((0,0,tz)))*s
    bpy.ops.object.mode_set(mode='OBJECT'); ar.select_set(False)
    for o in bpy.context.selected_objects: o.select_set(False)
    L=[uygula(o) if o.modifiers else o for o in L]
    for o in L: o.select_set(True)
    vl.objects.active=L[0]; bpy.ops.object.join(); o=bpy.context.object; o.name=ad; o.data.name=ad; o['el']=str(em); o.vertex_groups.clear()
    nv=len(o.data.vertices); Q_=np.empty(nv*3,f32); o.data.vertices.foreach_get('co',Q_); Q_=Q_.reshape(-1,3); vg={k:o.vertex_groups.new(name=k) for k in kadd}; hc_={}; tops={k:{} for k in kadd}      # agirlik: en yakin 6 beden noktasi, 1 cm izgarada onbellek
    for i,q in enumerate(Q_):
        ky=(int(q[0]*90),int(q[1]*90),int(q[2]*90)); w=hc_.get(ky)
        if w is None:
            w={}; 
            for co,ix,ds in kd.find_n(V(q.tolist()),10):
                g=G[ib[ix]]; t_=1/(ds+.012)
                for a_,b_ in g.items():
                    if a_ in vg: w[a_]=w.get(a_,0)+b_*t_
            w=sorted(w.items(),key=lambda x:-x[1])[:4]; tt=sum(x[1] for x in w) or 1; w=[(a_,round(b_/tt,2)) for a_,b_ in w]; hc_[ky]=w
        for a_,b_ in w: tops[a_].setdefault(b_,[]).append(i)
    for a_,D_ in tops.items():
        for b_,ix in D_.items(): vg[a_].add(ix,b_,'REPLACE')
    [o.vertex_groups.remove(vg[a_]) for a_ in kadd if not tops[a_]]; m=o.modifiers.new('arm','ARMATURE'); m.object=ar; ar.name=ad+'_rig'; ar.data.name=ad+'_rig'; o.parent=ar; SC.frame_set(0); say(ad,len(o.data.vertices),'nokta',[round(x,2) for x in o.dimensions],em); return o
def kollar(d,yana=50,on=(6,6),dir_=(14,10)):
    d('upperarm01.L',yana,'Y'); d('upperarm01.R',-yana,'Y'); d('upperarm01.L',-on[0],'X'); d('upperarm01.R',-on[1],'X'); d('lowerarm01.L',-dir_[0],'X'); d('lowerarm01.R',-dir_[1],'X')
# yuz -Y'ye bakar; X ekseni cevresinde eksi aci = one
def ayakta(d): kollar(d); d('spine03',6,'X'); d('neck01',6,'X'); d.kapa('L',(20,24,27,30),1); d.kapa('R',(24,28,31,34),-1)
def bakar(d): ayakta(d); d('neck01',-22,'X'); d('head',-16,'X')                                     # goge bakiyor
def oturan(d):
    for s,g in (('L',1),('R',-1)): d('upperleg01.'+s,-g*4,'Y'); d('upperleg01.'+s,-84,'X'); d('lowerleg01.'+s,82,'X')
    kollar(d,38,(26,26),(58,58)); d('spine03',12,'X'); d('neck01',14,'X'); d('head',6,'X')
def yurur(d,b=1,egik=8,kol=(4,4)):
    kollar(d,50,kol,(14,12)); d('spine04',egik*.6,'X'); d('spine03',egik*.4,'X'); d('neck01',-4,'X'); d.kapa('L',(20,24,27,30),1); d.kapa('R',(24,28,31,34),-1)
def kayak(d): yurur(d,1,20,(48,10)); d('lowerarm01.L',-30,'X'); d('lowerarm01.R',-26,'X'); d.kapa('L',(70,70,70,70),1); d.kapa('R',(70,70,70,70),-1)
def dua(d):                                                      # diz cokmus, one egik, eller goguste
    for s,g in (('L',1),('R',-1)): d('upperleg01.'+s,-30,'X'); d('lowerleg01.'+s,118,'X')
    kollar(d,50,(16,16),(96,96)); d.kapa('L',(40,40,40,40),1); d.kapa('R',(40,40,40,40),-1); d('spine04',18,'X'); d('spine03',16,'X'); d('neck01',22,'X'); d('head',12,'X')
def comel(d):
    for s,g in (('L',1),('R',-1)): d('upperleg01.'+s,g*6,'Y'); d('upperleg01.'+s,-112,'X'); d('lowerleg01.'+s,128,'X'); d('foot.'+s,-18,'X')
    kollar(d,34,(52,44),(30,40)); d('spine04',14,'X'); d('spine03',14,'X'); d('neck01',8,'X')
def tasir(d,b=1): yurur(d,b,24,(30,34)); d('lowerarm01.L',-70,'X'); d('lowerarm01.R',-74,'X')      # sirtinda yuk
def tufek(d): yurur(d,1,4,(30,30)); d('lowerarm01.L',-50,'X'); d('lowerarm01.R',-60,'X')
def yatan(d): kollar(d,46,(4,4),(20,20))
def uzat(d): ayakta(d); d('upperarm01.R',-58,'X'); d('lowerarm01.R',-14,'X')
AG=dict(ust='siyah',etek='siyah',bas='ortu:basort',ayak='kece',kalin=.030)
K=dict(
 ag_ayak=(ayakta,{},AG),ag_otur=(oturan,{},AG),ag_kayak=(kayak,dict(boy=1.5),AG),ag_bak=(bakar,dict(yas=.45,kilo=.4),dict(ust='kahve',etek='kahve',bas='ortu:kizilort',ayak='kece')),ag_yuru=(yurur,{},AG),ag_uyan=(oturan,dict(yas=.6),dict(ust='kahve',etek='kahve',bas='ortu:basort')),
 karp=(ayakta,dict(cins=1.,yas=.9,boy=1.68,kilo=.35),dict(ust='cuval',etek='cuval',ub=.42,pan='kahve',ayak='ciplak',bas='sac',sakal=True)),
 karp_otur=(oturan,dict(cins=1.,yas=.9,boy=1.68,kilo=.35),dict(ust='cuval',etek='cuval',ub=.42,pan='kahve',ayak='ciplak',bas='sac',sakal=True)),
 karp_yuru=(tasir,dict(cins=1.,yas=.55,boy=1.72,kilo=.4),dict(ust='gri',etek='gri',ub=.42,pan='kahve',ayak='cizme',bas='bere:gri',sakal=True,kir=0)),
 akulina=(lambda d:tasir(d,-1),dict(yas=.5,boy=1.6),dict(ust='kahve',etek='mavi',bas='ortu:kizilort',ayak='cizme')),
 akulina2=(ayakta,dict(yas=.5,boy=1.6),dict(ust='kahve',etek='mavi',bas='ortu:kizilort',ayak='cizme')),
 kiz1=(dua,dict(yas=.6,kilo=.4),dict(ust='kahve',etek='kahve',bas='ortu:basort')),kiz2=(comel,dict(yas=.55,kilo=.4),dict(ust='mavi',etek='kahve',bas='ortu:kizilort')),
 cocuk=(yurur,dict(cins=1.,yas=.30,boy=1.18,kilo=.4),dict(ust='gri',etek='gri',ub=.36,pan='kahve',ayak='cizme',bas='bere:gri')),
 ogul=(ayakta,dict(cins=1.,yas=.6,boy=1.70,kilo=.4),dict(ust='gri',etek='gri',ub=.40,pan='kahve',ayak='ciplak',bas='sac',sakal=True,kir=0)),
 ogul2=(comel,dict(cins=1.,yas=.6,boy=1.70,kilo=.4),dict(ust='cuval',etek='cuval',ub=.36,pan='kahve',ayak='ciplak',bas='sac',sakal=True,kir=0)),
 jeo1=(yurur,dict(cins=0.,yas=.55,boy=1.68,kilo=.5),dict(ust='haki',etek='haki',ub=.36,pan='lacivert',ayak='cizme',bas='ortu:haki',kalin=.02)),
 jeo2=(lambda d:yurur(d,-1,12),dict(cins=1.,yas=.55,boy=1.80,kilo=.5),dict(ust='lacivert',etek='lacivert',ub=.36,pan='haki',ayak='cizme',bas='bere:lacivert',kalin=.02)),
 jeo3=(ayakta,dict(cins=1.,yas=.55,boy=1.78,kilo=.55),dict(ust='turuncu',etek='turuncu',ub=.36,pan='lacivert',ayak='cizme',bas='sac',kir=0,kalin=.02)),
 jeo4=(ayakta,dict(cins=0.,yas=.55,boy=1.68,kilo=.5),dict(ust='haki',etek='haki',ub=.36,pan='lacivert',ayak='cizme',bas='ortu:haki',kalin=.02)),
 asker2=(ayakta,dict(cins=1.,yas=.55,boy=1.78,kilo=.5),dict(ust='haki',etek='haki',ub=.55,pan='haki',ayak='cizme',bas='bere:haki',kalin=.02)),asker=(yurur,dict(cins=1.,yas=.55,boy=1.78,kilo=.5),dict(ust='haki',etek='haki',ub=.55,pan='haki',ayak='cizme',bas='bere:haki',kalin=.02)),
 yatan=(yatan,dict(cins=1.,yas=.85,boy=1.68,kilo=.35),dict(ust='gri',etek='gri',ub=.36,pan='kahve',ayak='ciplak',bas='sac',sakal=True)))
if __name__=='__main__':
    os.makedirs('/dev/shm/taiga/kisi',exist_ok=True)
    for ad in A:
        if ad not in K: continue
        poz,k,g=K[ad]; kisi(ad,poz,giysi=g,**k); f=f'/dev/shm/taiga/kisi/{ad}.blend'; bpy.data.libraries.write(f,{bpy.data.objects[ad],bpy.data.objects[ad+'_rig']},fake_user=True); bpy.data.objects.remove(bpy.data.objects[ad]); bpy.data.objects.remove(bpy.data.objects[ad+'_rig']); say('KAYIT',f)
