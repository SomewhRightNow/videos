"""Kapanış: POV (kare 882) -> başının içinden geriye çık -> arkası -> etrafından dolan -> Yufflo'nun yüzü (kare 952). Tek çekim, kesme yok.
blender -b -t 2 sahne.blend --python son_yuz.py -- <klasör> <kareler: 882,900 | a-b> ; EN ORN. b_ = başlı, p_ = başsız; GEC aralığında ikisi de çizilir, kurguda karışır"""
import os,sys,math
os.environ.update(CEK='ozel',KAM='0,2,1;0,0,.7;50',DOL=os.environ.get('DOL','(-.55,1.5,1.25);15'),BUL='0',IKIZ='0',FPS='24'); ARG=sys.argv[sys.argv.index('--')+1:]; ISTE=ARG[1]; sys.argv[sys.argv.index('--')+2]='0'
s_=open('/home/user/Filmler/kanal4/rider/poz.py').read(); i_=s_.index("for o in bpy.data.objects:\n    if o.name.startswith(('dis','uzk'))"); exec(s_[:i_])
# arkası: önden çekilen başın ensesi keldi -> ön/yan tutamların 180° dönük kopyası (yalnız arkada kalan tutamlar) ; boyun kökü kazak kumaşıyla kapanır
def arka_sac(don,dz,ol,sinir):
    import bmesh
    o=bpy.data.objects['rd_sac']; c=o.copy(); c.data=o.data.copy(); c.name='rd_sacarka'; S.collection.objects.link(c); c.parent=o.parent; a=math.radians(don)
    bm=bmesh.new(); bm.from_mesh(c.data); C_=V((0,-.040,.06)); R_=Matrix.Rotation(a,3,'Z')
    for v in bm.verts: q=R_@(v.co-C_); v.co=C_+V((q.x*ol,q.y*ol,q.z*ol+dz))
    gor=set(); sil=[]
    for v in bm.verts:
        if v in gor: continue
        ada=[v]; gor.add(v)
        for w in ada:
            for e in w.link_edges:
                z=e.other_vert(w)
                if z not in gor: gor.add(z); ada.append(z)
        if max(q.co.y for q in ada)>sinir: sil+=ada
    bmesh.ops.delete(bm,geom=sil,context='VERTS'); print('ARKASAC',don,len(bm.verts)); bm.to_mesh(c.data); bm.free()
for q in eval(E('SAC','((180,0,.985,.02),(168,-.045,.95,-.03),(196,-.075,.90,-.05))')): arka_sac(*q)
EL=bpy.data.objects['bn_el']; x_=_al(EL); bo=(np.abs(x_[:,0])<.16)&(x_[:,2]>.45); print('BOYUN',bo.sum(),x_[bo].min(0) if bo.any() else 0,x_[bo].max(0) if bo.any() else 0)
if bo.any():
    import bmesh; bm=bmesh.new(); bm.from_mesh(EL.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.where(bo)[0]],context='VERTS'); bm.to_mesh(EL.data); bm.free()
u_=UP[(np.abs(UP[:,0])<.03)]; print('ENSE',u_[u_[:,2].argsort()[-3:]]); bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32); q=bpy.context.object; q.name='rd_ense'; q.parent=K; q.matrix_parent_inverse=Matrix(); q.location=eval(E('ENSE','(0,-.165,.585)')); q.scale=eval(E('ENSB','(.115,.105,.095)')); q.data.materials.append(bpy.data.objects['rd_yaka'].data.materials[0]); q.data.polygons.foreach_set('use_smooth',[True]*len(q.data.polygons))
for o in bpy.data.objects:
    if o.name.startswith(('dis','uzk')): o.hide_render=True
K0,K1=882,952; EN=int(E('EN','360')); EH=EN*16//9
# (an 0-1, kamera yeri koltuk ekseninde, bakılan nokta, açı, başın dönüşü)
YOL=[(0,(0,-.09,.79),(0,1,.6),88,(0,0,0)),(.10,(-.06,-.95,1.00),(.02,.9,.72),78,(0,0,0)),(.26,(-.55,-1.60,1.24),(.02,.3,.78),68,(0,0,0)),(.48,(-1.50,-.45,1.16),(0,.02,.72),58,(0,0,-10)),(.72,(-.78,1.18,1.02),(0,-.06,.74),48,(1,3,-28)),(1.,(-.34,1.46,.98),(0,-.06,.76),44,(0,0,-13))]
if E('YOL'): YOL=eval(E('YOL'))
def kat(u):   # Catmull-Rom (zamanı düzensiz)
    T=[y[0] for y in YOL]; X=[np.array([*y[1],*y[2],y[3],*y[4]],float) for y in YOL]; j=max(0,min(len(T)-2,sum(t<=u for t in T)-1)); h=T[j+1]-T[j]; w=(u-T[j])/h
    eg=lambda q:(X[q+1]-X[q-1])/(T[q+1]-T[q-1]) if 0<q<len(T)-1 else (X[1]-X[0])/(T[1]-T[0])*.3 if q==0 else (X[-1]-X[-2])/(T[-1]-T[-2])
    return (2*w**3-3*w**2+1)*X[j]+(w**3-2*w**2+w)*h*eg(j)+(-2*w**3+3*w**2)*X[j+1]+(w**3-w**2)*h*eg(j+1)
GIZ=[o for o in bpy.data.objects if o.name.startswith('rd_')]; BAS_=lambda o: o.name.startswith('rd_') and not o.name.startswith(('rd_canta','rd_aski','rd_ense','rd_yaka')); TM=[(m,m.strength) for o in(UST,KT) for m in o.modifiers if m.name.startswith('tombul')]; LI=bpy.data.objects['dolgu'].data; LG=LI.energy; SM=lambda x:(lambda q:q*q*(3-2*q))(max(0,min(1,x)))
ESK=[o.hide_render for o in GIZ]
def kur(k,bas=True):
    global CEK
    t=k/FPS; u=(k-K0)/(K1-K0); S.frame_set(0); bac(t); CEK='pov'; poz(t); M=K.matrix_world.copy(); R=M.inverted()@kam.matrix_world; a1=kam.data.angle; x=kat(u); y,h=V(x[:3]),V(x[3:6]); f=(h-y).normalized(); sg=f.cross(V((0,0,1))).normalized(); q=Matrix((sg,sg.cross(f),-f)).transposed().to_quaternion(); w=1-SM((u-.02)/.22)
    q=q.slerp(R.to_quaternion(),w); m=q.to_matrix().to_4x4(); m.translation=y.lerp(R.translation,1-SM(u/.08)); kam.matrix_world=M@m; kam.data.angle=math.radians(x[6])*(1-w)+a1*w; kam.data.clip_start=.01
    BS.rotation_euler=tuple(math.radians(v) for v in x[7:10]); z=SM((u-.06)/.12); LI.energy=LG*(SM((u-.40)/.25))
    for m_,g in TM: m_.strength=g*z
    for o,e in zip(GIZ,ESK): o.hide_render=e or (not bas if BAS_(o) else u<.045)
S.render.resolution_x=EN; S.render.resolution_y=EH; out=ARG[0]; os.makedirs(out,exist_ok=True); KR=range(*map(int,ISTE.split('-'))) if '-' in ISTE else [int(q) for q in ISTE.split(',')]
GEC=eval(E('GEC','(.03,.085)'))   # bu aralıkta iki sürüm de çizilir, kurguda karışır
for k in KR:
    u=(k-K0)/(K1-K0)
    for bas,ad in((True,'b'),(False,'p')):
        if bas and u<GEC[0] or not bas and u>GEC[1]: continue
        p=f'{out}/{ad}_{k:05d}.jpg'
        if '-' in ISTE and os.path.exists(p): continue
        t0=time.time(); kur(k,bas); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('KARE',ad,k,round(time.time()-t0,1),flush=True)
