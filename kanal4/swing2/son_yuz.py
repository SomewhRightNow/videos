"""Kapanış: POV (kare 882) -> başının içinden geriye çık -> arkası -> etrafından dolan -> Yufflo'nun yüzü (kare 962). Tek çekim, kesme yok.
blender -b -t 2 sahne.blend --python son_yuz.py -- <klasör> <kareler: 882,900 | a-b> ; EN ORN. b_ = başlı, p_ = başsız; GEC aralığında ikisi de çizilir, kurguda karışır"""
import os,sys,math
os.environ.update(CEK='ozel',KAM='0,2,1;0,0,.7;50',DOL=os.environ.get('DOL','(-.55,1.5,1.25);9'),BUL='0',IKIZ='0',FPS='24'); ARG=sys.argv[sys.argv.index('--')+1:]; ISTE=ARG[1]; sys.argv[sys.argv.index('--')+2]='0'
s_=open('/home/user/Filmler/kanal4/rider/poz.py').read(); i_=s_.index("for o in bpy.data.objects:\n    if o.name.startswith(('dis','uzk'))"); exec(s_[:i_].replace('swing2/bas.blend','swing2/bas3.blend'))
# boyun kökü kazak kumaşıyla kapanır (baş: kafa.py, ensesi dolu bas3.blend)
w_=np.clip((.15-np.abs(UP[:,0]))/.05,0,1)*np.clip((UP[:,2]-.575)/.02,0,1); UP[:,2]-=w_*np.maximum(0,UP[:,2]-.585)*.88; YK=bpy.data.objects['rd_yaka']; YK.scale=(1.10,1.16,1.12)
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32); q=bpy.context.object; q.name='rd_ense'; q.parent=K; q.matrix_parent_inverse=Matrix(); q.location=(0,-.225,.545); q.scale=(.125,.088,.072); q.data.materials.append(YK.data.materials[0]); q.data.polygons.foreach_set('use_smooth',[True]*len(q.data.polygons))
UST.data.polygons.foreach_set('material_index',[0]*len(UST.data.polygons)); UST.data.update()
for o in bpy.data.objects:
    if o.name.startswith(('dis','uzk')): o.hide_render=True
CK=E('CEKIM','son'); K0,K1={'son':(882,962),'a':(187,241),'b':(442,502)}[CK]; NF=K1-K0; EN=int(E('EN','360')); EH=EN*16//9
# (an 0-1, kamera yeri koltuk ekseninde, bakılan nokta, açı, başın dönüşü)
CIK=[(0,(0,-.09,.79),(0,1,.6),88,(0,0,0)),(3,(0,-.27,.90),(0,1,.6),88,(0,0,0)),(6,(-.01,-.52,.98),(.01,.95,.68),86,(0,0,0)),(10,(-.04,-.86,1.05),(.02,.8,.72),82,(0,0,0)),(16,(-.16,-1.28,1.14),(.02,.55,.75),75,(0,0,0)),(26,(-.70,-1.58,1.22),(.02,.2,.77),67,(0,0,0)),(42,(-1.50,-.42,1.16),(0,.02,.72),58,(0,0,-10)),(60,(-.78,1.18,1.02),(0,-.06,.74),48,(1,3,-28)),(80,(-.30,1.42,.98),(0,-.06,.77),42,(0,0,-12))][:4]; GIR=lambda n:[(n-f,*q) for f,*q in CIK[::-1]]
YF={'son':[(0,(0,-.09,.79),(0,1,.6),88,(0,0,0)),(3,(0,-.27,.90),(0,1,.6),88,(0,0,0)),(6,(-.01,-.52,.98),(.01,.95,.68),86,(0,0,0)),(10,(-.04,-.86,1.05),(.02,.8,.72),82,(0,0,0)),(16,(-.16,-1.28,1.14),(.02,.55,.75),75,(0,0,0)),(26,(-.70,-1.58,1.22),(.02,.2,.77),67,(0,0,0)),(42,(-1.50,-.42,1.16),(0,.02,.72),58,(0,0,-10)),(60,(-.78,1.18,1.02),(0,-.06,.74),48,(1,3,-28)),(80,(-.30,1.42,.98),(0,-.06,.77),42,(0,0,-12))],
 'a':CIK+[(19,(-.34,-1.50,1.12),(.02,.55,.84),84,(0,0,0)),(35,(.30,-1.50,1.12),(-.02,.55,.84),84,(0,0,0))]+GIR(54),
 'b':CIK+[(17,(-.75,-1.25,1.16),(.02,.25,.74),70,(0,0,0)),(23,(-1.38,-.45,1.10),(0,.05,.72),62,(0,0,-6)),(30,(-1.22,.66,1.00),(.02,.0,.74),58,(3,2,-16)),(37,(-1.38,-.45,1.10),(0,.05,.72),62,(0,0,-6)),(43,(-.75,-1.25,1.16),(.02,.25,.74),70,(0,0,0))]+GIR(60)}[CK]
YOL=[(f/NF,*q) for f,*q in YF]
def kat(u):   # Catmull-Rom (zamanı düzensiz)
    T=[y[0] for y in YOL]; X=[np.array([*y[1],*y[2],y[3],*y[4]],float) for y in YOL]; j=max(0,min(len(T)-2,sum(t<=u for t in T)-1)); h=T[j+1]-T[j]; w=(u-T[j])/h
    eg=lambda q:(X[q+1]-X[q-1])/(T[q+1]-T[q-1]) if 0<q<len(T)-1 else (X[1]-X[0])/(T[1]-T[0])*.3 if q==0 else (X[-1]-X[-2])/(T[-1]-T[-2])
    return (2*w**3-3*w**2+1)*X[j]+(w**3-2*w**2+w)*h*eg(j)+(-2*w**3+3*w**2)*X[j+1]+(w**3-w**2)*h*eg(j+1)
GIZ=[o for o in bpy.data.objects if o.name.startswith('rd_')]; BAS_=lambda o: o.name.startswith('rd_') and not o.name.startswith(('rd_canta','rd_aski','rd_ense','rd_yaka')); TM=[(m,m.strength) for o in(UST,KT) for m in o.modifiers if m.name.startswith('tombul')]; LI=bpy.data.objects['dolgu'].data; LG=LI.energy; SM=lambda x:(lambda q:q*q*(3-2*q))(max(0,min(1,x)))
ESK=[o.hide_render for o in GIZ]
def kur(k,bas=True):
    global CEK
    t=k/FPS; u=(k-K0)/NF; d=k-K0 if CK=='son' else min(k-K0,K1-k); S.frame_set(0); bac(t); CEK='pov'; poz(t); M=K.matrix_world.copy(); R=M.inverted()@kam.matrix_world; a1=kam.data.angle; x=kat(u); y,h=V(x[:3]),V(x[3:6]); f=(h-y).normalized(); sg=f.cross(V((0,0,1))).normalized(); q=Matrix((sg,sg.cross(f),-f)).transposed().to_quaternion(); w=1-SM((d-1.6)/17)
    q=q.slerp(R.to_quaternion(),w); m=q.to_matrix().to_4x4(); m.translation=y.lerp(R.translation,1-SM(d/6)); kam.matrix_world=M@m; kam.data.angle=math.radians(x[6])*(1-w)+a1*w; kam.data.clip_start=.01
    BS.rotation_euler=tuple(math.radians(v) for v in x[7:10]); z=SM((d-5)/9); LI.energy=LG*SM((d-32)/20)
    for m_,g in TM: m_.strength=g*z
    for o,e in zip(GIZ,ESK): o.hide_render=e or not bas
S.render.resolution_x=EN; S.render.resolution_y=EH; out=ARG[0]; os.makedirs(out,exist_ok=True); KR=range(*map(int,ISTE.split('-'))) if '-' in ISTE else [int(q) for q in ISTE.split(',')]
for k in KR:   # baş saçın içinden geçerken iki sürüm: d=5
    d=k-K0 if CK=='son' else min(k-K0,K1-k)
    for bas,ad in((True,'b'),(False,'p')):
        if bas and d<5 or not bas and d>5: continue
        p=f'{out}/{ad}_{k:05d}.jpg'
        if '-' in ISTE and os.path.exists(p): continue
        t0=time.time(); kur(k,bas); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('KARE',ad,k,round(time.time()-t0,1),flush=True)
