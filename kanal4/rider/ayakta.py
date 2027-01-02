"""Binici: MPFB2 insan (CC0) + kumaş simülasyonlu kot + örgü kazak + zinciri tutan eller. Çıktı: binici.npz (diz döngüsü, her karede kumaş) ve binici.blend (sabit parçalar).
BLENDER_USER_RESOURCES=/dev/shm/film12/bl blender -b --addons bl_ext.user_default.mpfb --python binici.py"""
import os,sys,bpy,math,numpy as np,bmesh,time,re; sys.path[:0]=['/home/user/Filmler/_engine/tools','/home/user/Filmler/kanal4/swing1']; from insan import insan; from mathutils import Matrix as M,Vector as V
T0=time.time(); say=lambda *a:print('BIN',*a,round(time.time()-T0,1),flush=True); f32=np.float32; R_=os.environ.get('CIKK','/dev/shm/swing2/ayakta/'); ZX=.33
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); SC=bpy.context.scene; vl=bpy.context.view_layer
h,ar=insan(1.,.52,.55,.45); vl.update(); next(m for m in h.modifiers if m.type=='MASK').show_viewport=False; B=ar.pose.bones
def al(o,fl=f32): dg=bpy.context.evaluated_depsgraph_get(); dg.update(); e=o.evaluated_get(dg); me=e.to_mesh(); a=np.empty(len(me.vertices)*3,f32); me.vertices.foreach_get('co',a); e.to_mesh_clear(); return a.reshape(-1,3)
arm=next(m for m in h.modifiers if m.type=='ARMATURE'); arm.show_viewport=False; R=al(h); arm.show_viewport=True
gi={g.index:g.name for g in h.vertex_groups}; G=[{gi[g.group]:g.weight for g in v.groups} for v in h.data.vertices]; kb={b.name for b in ar.data.bones}; N=np.array([max(((w,n) for n,w in g.items() if n in kb),default=(0,''))[1] for g in G]); F=[tuple(p.vertices) for p in h.data.polygons]
# ---- poz
def don(b,Rt): pb=B[b]; q=pb.head.copy(); pb.matrix=M.Translation(q)@Rt.to_4x4()@M.Translation(-q)@pb.matrix; vl.update()
def d(b,a,e): don(b,M.Rotation(math.radians(a),3,e))
def nisan(b,uc,hed): v0=(uc()-B[b].head).normalized(); don(b,v0.rotation_difference((hed-B[b].head).normalized()).to_matrix())
PARM=eval(os.environ.get('PARM','(48,62,42)')); LEAN=0.
# KOL='{"L":{"w":(x,ileri,yukari),"F":parmak yönü,"K":işaret parmağı yanı,"p":{"2":(..)}}}' ; x: +dışa, y: -öne ; vermezsen eski duruş (el askıda)
KOLP=eval(os.environ.get('KOL','{}'))
def govde():
    d('neck01',0,'X')
    for s,g in (('L',1),('R',-1)): d('upperleg01.'+s,g*-3,'Y')
SON={}
def diz(b):
    for s in 'LR':
        for n in('lowerleg01.'+s,'foot.'+s):
            if n not in SON: SON[n]=B[n].matrix_basis.copy()
            B[n].matrix_basis=SON[n].copy()
        vl.update(); d('lowerleg01.'+s,2,'X')
def kol(s,g):
    hy=B['upperleg01.L'].head.y; Sh=B['upperarm01.'+s].head; W=V((g*float(os.environ.get('WX','.165')),Sh.y-float(os.environ.get('WY','.27')),Sh.z-float(os.environ.get('WZ','.17')))); P_=KOLP.get(s); W=V((g*P_['w'][0],Sh.y-P_['w'][1],Sh.z+P_['w'][2])) if P_ else W; u='upperarm01.'+s; l='lowerarm01.'+s; w='wrist.'+s; S=B[u].head.copy(); a=(B[l].head-S).length; c=(B[w].head-B[l].head).length; D=W-S; dd=min(D.length,a+c-.01); D.normalize(); x=(a*a-c*c+dd*dd)/2/dd; y=math.sqrt(max(0,a*a-x*x)); yon=V((g*.75,.15,-1)); yon=(yon-D*yon.dot(D)).normalized(); dir=S+D*x+yon*y
    nisan(u,lambda:B[l].head.copy(),dir); nisan(l,lambda:B[w].head.copy(),W)
    FF=(B['finger3-1.'+s].head-B[w].head).normalized(); KK=(B['finger2-1.'+s].head-B['finger5-1.'+s].head); KK=(KK-FF*KK.dot(FF)).normalized(); hF=V((-g*.80,-.50,.30)).normalized(); hK=V((-g*.25,.10,1)); hF,hK=(V((g*P_['F'][0],*P_['F'][1:])).normalized(),V((g*P_['K'][0],*P_['K'][1:]))) if P_ else (hF,hK); hK=(hK-hF*hK.dot(hF)).normalized()
    A=M((FF,KK,FF.cross(KK))).transposed(); Z=M((hF,hK,hF.cross(hK))).transposed(); Rt=Z@A.transposed()
    q=Rt.to_quaternion(); ek=(B[w].head-B[l].head).normalized(); bur=2*math.atan2(V((q.x,q.y,q.z)).dot(ek),q.w); bur=(bur+math.pi)%(2*math.pi)-math.pi; don('lowerarm02.'+s,M.Rotation(bur*.6,3,ek)); FF=(B['finger3-1.'+s].head-B[w].head).normalized(); KK=(B['finger2-1.'+s].head-B['finger5-1.'+s].head); KK=(KK-FF*KK.dot(FF)).normalized(); A=M((FF,KK,FF.cross(KK))).transposed(); don(w,Z@A.transposed())
    for p in '2345':                                                  # parmaklar zinciri kavrar (düşey eksen etrafında içe)
        for j,an in zip('123',(P_['p'].get(p,PARM) if P_ else PARM)): don(f'finger{p}-{j}.{s}',M.Rotation(math.radians(-an*g),3,hK))
    for j,an in zip('123',(P_['p'].get('1',(8,26,30)) if P_ else (8,26,30))): don(f'finger1-{j}.{s}',M.Rotation(math.radians(-an*g),3,(hK*.75+hF*.5).normalized()))
    SON['el'+s]=(W[:],)
govde(); [kol(s,g) for s,g in(('L',1),('R',-1))]; diz(0.); P0=al(h); hip=B['upperleg01.L'].head.copy(); O=np.array([0,hip.y-.05,0.])   # koltuk ortası K: (0,.05,-.0075)
def K_(X): X=(np.asarray(X,np.float64)-O); return np.stack([-X[...,0],-X[...,1]+.05,X[...,2]],-1).astype(f32)
say('hip',K_(hip),'goz',K_(np.mean([P0[i] for i in range(len(N)) if 'helper-l-eye' in G[i] or 'helper-r-eye' in G[i]],0)),'diz',K_(B['lowerleg01.L'].head),'bilek',K_(B['wrist.L'].head))
body=np.array(['body' in g for g in G]); tay=np.array(['helper-tights' in g for g in G]); has=lambda *p:np.array([n.startswith(p) for n in N]); z0=R[body,2].min(); f=(R[:,2]-z0)/(R[body,2].max()-z0); kolm=has('upperarm','lowerarm','wrist','finger','metacarpal','shoulder01','clavicle')
def parca(ad,sec,agir=True,X=None):
    ff=[t for t in F if all(sec[i] for i in t)]; k=np.unique(np.concatenate([np.array(t) for t in ff])); y={int(a):i for i,a in enumerate(k)}; me=bpy.data.meshes.new(ad); me.from_pydata([tuple(map(float,x)) for x in (R if X is None else X)[k]],[],[tuple(y[int(i)] for i in t) for t in ff]); o=bpy.data.objects.new(ad,me); SC.collection.objects.link(o); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    if agir:
        VG={}
        for i,a in enumerate(k):
            for n,w in G[a].items():
                if n in kb:
                    if n not in VG: VG[n]=o.vertex_groups.new(name=n)
                    VG[n].add([i],float(w),'REPLACE')
        m=o.modifiers.new('a','ARMATURE'); m.object=ar
    return o,k
# ---- çarpışma bedeni (dinlenme pozundan oturmaya canlanır)
bd,_=parca('beden',body&~has('finger','metacarpal','head','jaw','eye','tongue','levator','oculi','orbicularis','temporalis','risorius','oris','special')); bd.modifiers.new('c','COLLISION'); bd.collision.thickness_outer=.004; bd.collision.cloth_friction=8
def anahtar(fr):
    for b in B: b.rotation_mode='QUATERNION'; b.keyframe_insert('rotation_quaternion',frame=fr); b.keyframe_insert('location',frame=fr)
POZ={b.name:b.matrix_basis.copy() for b in B}
for b in B: b.matrix_basis=M()
vl.update(); anahtar(1)
for n,m_ in POZ.items(): B[n].matrix_basis=m_
vl.update(); anahtar(34)
S=lambda x:(lambda u:u*u*(3-2*u))(max(0,min(1,x))); KL=28; DUR=16; C0=48; PER=KL+DUR
def bkare(fr):   # 48'den sonra döngü: topla, dur, uzat, dur
    q=fr-C0
    if q<0: return 0.
    k,r=divmod(q,PER); u=S(r/KL); return u if k%2==0 else 1-u
SONF=82
for fr in range(C0,SONF+1):
    diz(bkare(fr))
    for s in 'LR':
        for n in('lowerleg01.'+s,'foot.'+s): B[n].rotation_mode='QUATERNION'; B[n].keyframe_insert('rotation_quaternion',frame=fr); B[n].keyframe_insert('location',frame=fr)
SC.frame_start=1; SC.frame_end=SONF+1
# ---- kot
jn,k=parca('kot',tay&(f<.60)&~kolm&(f>.040)); fv=f[k]; RR=R[k]; bm=bmesh.new(); bm.from_mesh(jn.data); bm.verts.ensure_lookup_table(); pin=bm.verts.layers.float.new('pin'); ly=bm.verts.layers.float.new('f')
for v in bm.verts: v[pin]=float(np.clip((fv[v.index]-.535)/.02,0,1)); v[ly]=float(fv[v.index])
bmesh.ops.smooth_vert(bm,verts=list(bm.verts),factor=.5,use_axis_x=True,use_axis_y=True); bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=2,use_grid_fill=True,smooth=.6); bm.normal_update(); say('kot nokta',len(bm.verts))
for v in bm.verts: q=v[ly]; v.co+=v.normal*(.008+.010*max(0,min(1,(.50-q)/.1))+.010*max(0,min(1,(.25-q)/.15)))
bm.to_mesh(jn.data); pv=[v[pin] for v in bm.verts]; fl=np.array([v[ly] for v in bm.verts]); XR=np.array([v.co[:] for v in bm.verts]); bm.free(); vg=jn.vertex_groups.new(name='pin'); [vg.add([i],float(w),'REPLACE') for i,w in enumerate(pv) if w>0]
# UV: u = bacağın çevresi (dikiş dışta ve içte), v = boy
Bn={b.name:b for b in ar.data.bones}; uv=np.zeros((len(XR),2))
for s,g in(('L',1),('R',-1)):
    J=np.array([Bn[n+s].head_local[:] for n in('upperleg01.','lowerleg01.','foot.')]); m_=XR[:,0]*g>0; z=XR[m_,2]; cx=np.interp(z,J[::-1,2],J[::-1,0]); cy=np.interp(z,J[::-1,2],J[::-1,1]); a=np.arctan2(XR[m_,1]-cy,(XR[m_,0]-cx)*g); uv[m_,0]=a/2/math.pi+.41+(.37 if g<0 else 0)*0; uv[m_,1]=z/.46+(.31 if g<0 else 0)
fa=[tuple(p.vertices) for p in jn.data.polygons]; lo=[]
for p in fa:
    u0=uv[p[0]].copy()
    for i in p: u_=uv[i].copy(); u_[0]-=round(u_[0]-u0[0]); lo.append(u_)
cl=jn.modifiers.new('k','CLOTH'); q=cl.settings; q.quality=6; q.mass=.45; q.tension_stiffness=25; q.compression_stiffness=25; q.shear_stiffness=8; q.bending_stiffness=.9; q.vertex_group_mass='pin'; q.pin_stiffness=1.; q.shrink_min=-.085; q.air_damping=1.5; c=cl.collision_settings; c.use_collision=True; c.distance_min=.004; c.collision_quality=3; c.use_self_collision=True; c.self_distance_min=.003; cl.point_cache.frame_start=1; cl.point_cache.frame_end=SONF+1
# ---- kazak
def pk(i): return 1. if kolm[i] and N[i].startswith(('wrist','lowerarm02')) and np.linalg.norm(R[i]-np.array(Bn['wrist.'+N[i][-1]].head_local[:]))<.06 else (1. if f[i]>.84 and not kolm[i] else 0.)
kz,k2=parca('kazak',tay&((f>.515)|kolm)); bm=bmesh.new(); bm.from_mesh(kz.data); pin=bm.verts.layers.float.new('pin'); ly=bm.verts.layers.float.new('f')
for v,i in zip(bm.verts,k2): v[pin]=pk(i); v[ly]=float(f[i])
gv=[v for v,i in zip(bm.verts,k2) if v[pin]<.5 and not kolm[i] and abs(R[i][0])<.13]; hv=[v for v in bm.verts if v[pin]<.5]
[bmesh.ops.smooth_vert(bm,verts=gv if _>4 else hv,factor=.6,use_axis_x=True,use_axis_y=True,use_axis_z=True) for _ in range(30)]; bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=1,use_grid_fill=True,smooth=.6); bm.normal_update()
f_=lambda v: abs(v.co.x)<.16
for v in bm.verts: v.co+=v.normal*((.024 if f_(v) else .030) if v[pin]<.5 else .010)
bm.to_mesh(kz.data); vg=kz.vertex_groups.new(name='pin'); [vg.add([v.index],float(v[pin]),'REPLACE') for v in bm.verts if v[pin]>0]; fk=np.array([v[ly] for v in bm.verts]); bm.free()
cl=kz.modifiers.new('k','CLOTH'); q=cl.settings; q.quality=6; q.mass=.4; q.tension_stiffness=12; q.compression_stiffness=12; q.shear_stiffness=4; q.bending_stiffness=.6; q.vertex_group_mass='pin'; q.shrink_min=-.07; q.air_damping=1.5; c=cl.collision_settings; c.distance_min=.006; c.collision_quality=3; cl.point_cache.frame_start=1; cl.point_cache.frame_end=90
import os; SADE=os.environ.get('SADE')=='1'   # yalnız kazak
if SADE: jn.modifiers['k'].show_viewport=False; SONF=82
EL=os.environ.get('EL')=='1'
if EL: kz.modifiers['k'].show_viewport=False; SONF=1; anahtar(1); SC.frame_end=1; KZ0=al(kz)
KARE=[]; KZ=None; W0=82
for fr in range(1,SONF+1):
    SC.frame_set(fr)
    if fr==80: KZ=al(kz); kz.modifiers['k'].show_viewport=False; say('kazak',len(KZ))
    if fr>=W0: KARE.append(al(jn))
    if fr%40==0: say('kare',fr,'nan',bool(np.isnan(al(jn)).any()))
# ayak yerleri ve çorap/bilek, 29 diz adımı
ay=[]; bil=[]; so,ks=parca('bilek',body&(f<.17)&(f>.036),False); 
for b in [0.]:
    diz(b); ay.append([[*(M.Translation(V((0,0,0)))@B['foot.'+s].matrix).to_3x3().col[i][:],] for s in 'LR' for i in range(3)]+[B['foot.'+s].head[:] for s in 'LR']); bil.append(al(h)[ks])
if EL: KZ=KZ0
diz(0); PE=al(h); mt={n:bpy.data.materials.new(n) for n in('ten2','kazak2','corap2')}
def yaz(ad,X,ff,m,ince=0): me=bpy.data.meshes.new(ad); me.from_pydata([tuple(map(float,x)) for x in K_(X)],[],ff); o=bpy.data.objects.new(ad,me); SC.collection.objects.link(o); me.materials.append(mt[m]); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=ince; return o
el=body&has('wrist','finger','metacarpal','lowerarm02'); ff=[t for t in F if all(el[i] for i in t)]; k=np.unique(np.concatenate([np.array(t) for t in ff])); y={int(a):i for i,a in enumerate(k)}; E1=yaz('bn_el',PE[k],[tuple(y[i] for i in t) for t in ff],'ten2',2); keep=[E1]
fz=[tuple(p.vertices) for p in kz.data.polygons]; E2=yaz('bn_kazak',KZ,fz,'kazak2',1); q=E2.modifiers.new('ka','SOLIDIFY'); q.thickness=.006; keep.append(E2); E3=yaz('bn_bilek',bil[0],[tuple(p.vertices) for p in so.data.polygons],'corap2',1); keep.append(E3)
if SADE: bpy.data.libraries.write(R_+'binici.blend',set(keep),fake_user=True); say('BITTI kazak'); sys.exit()
dr=np.array([K_(x) for x in KARE]); ay=np.array(ay,np.float64); Fy=np.array([(-1,-1,1)]); A_=ay.copy(); A_[:,:6]=ay[:,:6]*Fy; A_[:,6:]=K_(ay[:,6:])
np.savez(R_+'binici.npz',kare=dr,f=np.array([(*p,-1) if len(p)==3 else p for p in fa]),uv=np.array(lo,f32),ayak=A_,bilek=np.array([K_(x) for x in bil]),KL=KL,DUR=DUR,fl=fl)
bpy.data.libraries.write(R_+'binici.blend',set(keep),fake_user=True); say('BITTI',dr.shape,z0,dr.min((0,1)),dr.max((0,1)),'döngü farkı cm',round(float(np.abs(dr[0]-dr[-1]).max()*100),2))
