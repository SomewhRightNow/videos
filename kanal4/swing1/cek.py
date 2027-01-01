# blender -b sahne.blend --python cek.py -- <klasör> <saniyeler ya da 'hepsi'>   ; EN=720 ORN=8 ISCI=i/n SURE=24 FPS=30
import bpy,sys,os,math,time
from mathutils import Vector as V,Matrix
sys.path.insert(0,'/home/user/Filmler/kanal4/swing1'); import fizik as FZ
A=sys.argv[sys.argv.index('--')+1:]; out=A[0]; os.makedirs(out,exist_ok=True); E=os.environ.get; FPS=int(E('FPS','30')); SURE=float(E('SURE','24')); EN=int(E('EN','720'))
S=bpy.context.scene; K=bpy.data.objects['koltuk']; kam=bpy.data.objects['kam']; D=V((.70711,-.70711,0)); Y=V((.70711,.70711,0)); Z=V((0,0,1)); P0=Y*82+Z*FZ.PIV
# bakış: (salıncak açısı, dünya eğimi, sağa dönüş) ; gidiş
BAK=[(-85,-40,9),(-70,-38,9),(-50,-31,12),(-30,-20,22),(-12,-8,33),(3,2,26),(16,-2,6),(35,4,0),(60,14,-4),(85,26,-8)]
GERI=[(85,26,-8),(60,10,-6),(30,-10,0),(0,-10,20),(-40,-26,12),(-85,-40,9)]
def ip(T,x):
    T=sorted(T)
    for a,b in zip(T,T[1:]):
        if x<=b[0]: u=max(0,min(1,(x-a[0])/(b[0]-a[0]))); u=u*u*(3-2*u); return [a[i]+(b[i]-a[i])*u for i in(1,2)]
    return list(T[-1][1:])
CEK=E('CEK','pov')
def dis(t,m):   # sabit/yavaş dış kameralar
    k=m@V((0,0,.4)); u=t-float(E('T0','0'))
    if CEK=='dis1': yer=-Y*150-D*(330-6*u)+Z*(150+2*u); hed=Y*40+D*40+Z*150; fov=62          # Trocadéro tarafı, kule + bütün salıncak
    elif CEK=='dis2': yer=k+Y*9-D*(5-u*.5)+Z*1.6; hed=k+Z*.3; fov=58                        # yandan yakın takip
    else: yer=P0+Y*6-D*14+Z*9; hed=k.lerp(P0,.12); fov=74                                   # kolun ucundan aşağı
    f=(hed-yer).normalized(); sg=f.cross(Z).normalized(); q=Matrix((sg,sg.cross(f),-f)).transposed().to_4x4(); q.translation=yer; return q,fov
for o in bpy.data.objects:
    if o.name.startswith('dis'): o.hide_render=CEK=='pov'
def poz(t):
    a,w=FZ.aci(t); g=math.degrees(a); up=(-D*math.sin(a)+Z*math.cos(a)); il=D*math.cos(a)+Z*math.sin(a); sg=il.cross(up); M=Matrix((sg,il,up)).transposed().to_4x4(); M.translation=P0-up*FZ.L; K.matrix_world=M
    hiz=abs(w)*FZ.L; e,y=ip(BAK if w>=0 else GERI,g); sar=(hiz/72)**2; s=math.sin
    e+=sar*.35*(s(t*31)+s(t*47.3))+.5*s(t*1.1); y+=sar*.3*(s(t*37.7)+s(t*53.1))+.6*s(t*.8); ro=1.1*s(t*.9)+sar*.4*s(t*41)
    e,y=math.radians(e),math.radians(-y); ile=(D*math.cos(y)+Y*math.sin(y))*math.cos(e)+Z*math.sin(e); sag=ile.cross(Z).normalized(); ust=sag.cross(ile); R=Matrix((sag,ust,-ile)).transposed()@Matrix.Rotation(math.radians(ro),3,'Z')
    m=R.to_4x4(); m.translation=M@V((0,-.17,.79)); kam.matrix_world=m; kam.data.angle=math.radians(88+10*sar)
    if CEK!='pov': kam.matrix_world,fv=dis(t,M); kam.data.angle=math.radians(fv)
    return g,hiz
S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=int(E('ORN','8')); c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.use_adaptive_sampling=False; c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=1; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
S.render.use_persistent_data=True; S.render.resolution_x=EN; S.render.resolution_y=EN*16//9; S.render.fps=FPS; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=float(E('POZ','0.0')); S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=97
hepsi=A[1]=='hepsi'; kare=range(int(SURE*FPS)) if hepsi else [round(float(x)*FPS) for x in A[1].split(',')]; i,n=map(int,E('ISCI','0/1').split('/'))
bul=E('BUL','1')=='1'; S.render.use_motion_blur=bul; S.render.motion_blur_shutter=.45
def fh(sc,dg=None): poz(sc.frame_current/FPS+sc.frame_subframe/FPS)
# hareket bulanıklığı için anahtar kare
if bul:
    for f in sorted({q for k in kare for q in(k-1,k,k+1)}):
        poz(max(f,0)/FPS)
        for o in(K,kam): o.rotation_mode='QUATERNION'; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
        kam.data.keyframe_insert('lens',frame=f)
for j,k in enumerate(kare):
    if j%n!=i: continue
    p=f'{out}/{k:05d}.jpg'
    if hepsi and os.path.exists(p): continue
    t0=time.time(); S.frame_set(k)
    if not bul: poz(k/FPS)
    S.render.filepath=p; bpy.ops.render.render(write_still=True); print('KARE',k,round(k/FPS,2),'sn; süre',round(time.time()-t0,1),flush=True)
