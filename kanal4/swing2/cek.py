# blender -b sahne.blend --python cek.py -- <klasör> <saniyeler ya da 'hepsi'>   ; EN=720 ORN=8 ISCI=i/n SURE=24 FPS=30
import bpy,sys,os,math,time,json,numpy as np
from mathutils import Vector as V,Matrix
sys.path[:0]=['/home/user/Filmler/kanal4/swing2','/home/user/Filmler/kanal4/swing1']; import hareket as HR, bacak as BC; FZ=HR
A=sys.argv[sys.argv.index('--')+1:]; out=A[0]; os.makedirs(out,exist_ok=True); E=os.environ.get; FPS=int(E('FPS','30')); SURE=float(E('SURE','24')); EN=int(E('EN','720'))
S=bpy.context.scene; K=bpy.data.objects['koltuk']; kam=bpy.data.objects['kam']; D=V((-.258819,.965926,0)); Y=V((-.965926,-.258819,0)); Z=V((0,0,1)); P0=Y*100+Z*FZ.PIV
# bakış: (salıncak açısı, dünya eğimi, sağa dönüş) ; gidiş
BAK=[(-85,-40,9),(-70,-38,9),(-50,-31,12),(-30,-20,22),(-12,-8,33),(3,2,26),(16,1,6),(35,9,4),(60,-14,24),(85,-16,40)]
GERI=[(85,-16,40),(60,-20,30),(30,-14,20),(0,-10,20),(-40,-26,12),(-85,-40,9)]
def ip(T,x):
    T=sorted(T)
    for a,b in zip(T,T[1:]):
        if x<=b[0]: u=max(0,min(1,(x-a[0])/(b[0]-a[0]))); u=u*u*(3-2*u); return [a[i]+(b[i]-a[i])*u for i in(1,2)]
    return list(T[-1][1:])
CEK=E('CEK','pov'); EK=json.loads(E('EK','{}'))
def dis(t,m):   # dış kameralar ; u = çekim içi saniye
    k=m@V((0,0,.5)); u=t-float(E('T0','0'))
    if CEK=='dis1': yer=-Y*(350-8*u)-D*(160-5*u)+Z*(215+2*u); hed=Y*40-D*136+Z*165; fov=88      # geniş: kule + kol + salıncak
    elif CEK=='dis6': yer=-Y*(350-8*u)+D*(160-5*u)+Z*(215+2*u); hed=Y*40+D*136+Z*165; fov=88    # genişin öbür yanı
    elif CEK=='dis2': yer=k+D*(17-u)+Y*(13-1.5*u)+Z*3; hed=k-D*3+Z*2; fov=56                     # öbür yandan, arkada kule
    elif CEK=='dis4': yer=Y*84.5+D*7+Z*1.8; hed=k.lerp(Y*82+Z*30,.12); fov=84                    # yerden: üstünden geçiş
    elif CEK=='dis5': yer=m@V((.0,-.35,1.25)); hed=Z*190; fov=80                                 # öbür tepede zincir boyunca kuleye bakış
    elif CEK=='ayk2': yer=m@V((.95-.05*u,.62,.42)); hed=m@V((0,.50,.0)); fov=74                         # yandan: dizler toplanıyor
    elif CEK in('el1','el2','el3'): hed=m@V((-.34,.05,.52)); yer=m@V({'el1':(-.05,-.12,.72),'el2':(-.75,.15,.6),'el3':(-.30,.50,.62)}[CEK]); fov=52
    elif CEK=='ayk': yer=m@V((.30-.05*u,.30+.05*u,.34)); hed=m@V((.02,1.02,-.06)); fov=70               # spor ayakkabı yakın, altında şehir
    else: yer=P0+Y*5-D*10+Z*7; hed=k.lerp(P0,.10); fov=72                                        # kolun ucundan aşağı
    f=(hed-yer).normalized(); sg=f.cross(Z).normalized(); q=Matrix((sg,sg.cross(f),-f)).transposed().to_4x4(); q.translation=yer; return q,fov
for o in bpy.data.objects:
    if o.name.startswith('dis'): o.hide_render=CEK in('pov','dis5','ayk','ayk2','el1','el2','el3')
    if o.name.startswith('uzk'): o.hide_render=CEK not in('dis1','dis3','dis4','dis6'); q_=1 if CEK in('dis1','dis6') else .3; o.scale=(q_,q_,1)
AYK=[o for o in bpy.data.objects if o.name.startswith('ayk')]; BD=np.load('/dev/shm/sal/binici.npz'); BK=BD['kare']; KL=int(BD['KL']); PR=KL+int(BD['DUR']); KT=bpy.data.objects['kotpan']; BL=bpy.data.objects['bn_bilek']; AY=BD['ayak']; BI=BD['bilek']; AR={}
_dn=lambda q:BK[int(q)]*(1-q%1)+BK[min(int(q)+1,len(BK)-1)]*(q%1)
import ruzgar as RZ; RG=float(E('RUZ','1')); UST=bpy.data.objects['bn_kazak']; BNT=bpy.data.objects['bn_bant']
def _al(o,ne='co'): a=np.empty(len(o.data.vertices)*3,'f4'); (o.data.vertices.foreach_get('co',a) if ne=='co' else o.data.vertex_normals.foreach_get('vector',a)); return a.reshape(-1,3)
UP,UN,BP=_al(UST),_al(UST,'n'),_al(BNT); WK=RZ.agir_kot(BD['fl']); WU=RZ.agir_ust(UP); TU=RZ.S((.26-UP[:,2])/.06)*(np.abs(UP[:,0])<.26); from mathutils.kdtree import KDTree; kd=KDTree(len(UP)); [kd.insert(p,i) for i,p in enumerate(UP)]; kd.balance(); 
def _kom(Q,n=48,s=.028):   # yumuşak ağırlıklı komşular: etek bandı pürüzsüz dalgalanır
    r=[kd.find_n(q,n) for q in Q]; i=np.array([[a[1] for a in q] for q in r]); d=np.array([[a[2] for a in q] for q in r]); w=np.exp(-(d/s)**2/2); return i,(w/w.sum(1)[:,None])[:,:,None]
BI_,BW=_kom(BP); AL=np.where((UP[:,2]<BP[:,2].max()+.06)&(np.abs(UP[:,0])<.28))[0]; AI,AW=_kom(UP[AL]); AG_=RZ.S((BP[:,2].max()+.06-UP[AL,2])/.04)[:,None]
FL=BD['fl']; TJ=RZ.S((.24-FL)/.10); ICI=FL>FL.min()+.02
def bac(t):   # kumaş: diz döngüsünde doğru ana git
    tt=t+HR.BAS; TB=[x-.30 for x in HR.T0]; k=max([i for i in range(len(TB)) if TB[i]<=tt],default=0); r=min((tt-TB[k])/1.15*KL,PR-1e-3); uz=k%2==0; r=PR-1e-3 if k==0 else r; x=_dn(1+(PR if uz else 0)+r)
    if r<7: e=_dn(1+(PR-1 if uz else 2*PR-1)); u=r/7; u=u*u*(3-2*u); x=e*(1-u)+_dn(1+(PR if uz else 0)+r)*u   # döngü eki
    v=HR.aci(t)[1]*HR.L*.42; x=np.asarray(x,'f4'); KT.data.vertices.foreach_set('co',x.ravel()); KT.data.update(); N_=np.empty(len(x)*3,'f4'); KT.data.vertex_normals.foreach_get('vector',N_); x=x+RZ.dalga(x,N_.reshape(-1,3),t,v,WK,.0155*RG,TJ); XJ,NJ=x,N_.reshape(-1,3)
    KT.data.vertices.foreach_set('co',x.astype('f4').ravel()); KT.data.update(); d_=RZ.dalga(UP,UN,t+.37,v,WU,.0125*RG,TU); b_=(d_[BI_]*BW).sum(1); d_[AL]=d_[AL]*(1-AG_)+(d_[AI]*AW).sum(1)*AG_; UST.data.vertices.foreach_set('co',(UP+d_).astype('f4').ravel()); UST.data.update(); BNT.data.vertices.foreach_set('co',(BP+b_).astype('f4').ravel()); BNT.data.update()
    b=HR.bukum(t)*(len(AY)-1); i=min(int(b),len(AY)-2); w=b-i; a=AY[i]*(1-w)+AY[i+1]*w; C_=(BI[i]*(1-w)+BI[i+1]*w).astype('f4'); alt=np.where(FL<.34)[0]; kj=KDTree(len(alt)); [kj.insert(XJ[q],int(q)) for q in alt]; kj.balance()
    for n_,p_ in enumerate(C_):   # çorap kumaşı delmesin: paçanın içindeki kısmı kumaşın 7 mm altında tut
        q=kj.find(p_)[1]; h=float((p_-XJ[q])@NJ[q])
        if ICI[q] and h>-.007: C_[n_]=p_-NJ[q]*(h+.007)
    BL.data.vertices.foreach_set('co',C_.ravel()); BL.data.update()
    for o in AYK:
        s=0 if o['yan']<0 else 1; ex,ey,ez=[a[s*3+j] for j in range(3)]; bas=a[6+s]; M0=Matrix(AR0[s]); M1=Matrix([ex,ey,ez]).transposed(); R_=(M1@M0.inverted()).to_quaternion().to_matrix()
        tb=Matrix.Rotation(math.radians(AYE),3,'X')@Matrix.Rotation(math.radians(90-4*o['yan']),3,'Z'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(R_@tb).to_quaternion(); o.location=V(bas)+R_@V(AYO)
GY,GZ_=[float(x) for x in E('GOZ','-.09,.79').split(',')]; AR0=[np.array(AY[0][s*3:s*3+3]).T.tolist() for s in(0,1)]; AYE=float(E('AYE','70')); AYO=json.loads(E('AYO','[0,0.015,0.045]'))
def poz(t):
    a,w=FZ.aci(t); g=math.degrees(a); up=(-D*math.sin(a)+Z*math.cos(a)); il=D*math.cos(a)+Z*math.sin(a); sg=il.cross(up); M=Matrix((sg,il,up)).transposed().to_4x4(); M.translation=P0-up*FZ.L; K.matrix_world=M
    hiz=abs(w)*FZ.L*.42; e,y=HR.bakis(t) if not E('BX') else map(float,E('BX').split(',')); sar=min(1,hiz/260)**2; s=math.sin
    e+=sar*.35*(s(t*31)+s(t*47.3))+.5*s(t*1.1); y+=sar*.3*(s(t*37.7)+s(t*53.1))+.6*s(t*.8); ro=1.1*s(t*.9)+sar*.4*s(t*41)
    e,y=math.radians(e),math.radians(-y); ile=(D*math.cos(y)+Y*math.sin(y))*math.cos(e)+Z*math.sin(e); sag=ile.cross(Z).normalized(); ust=sag.cross(ile); R=Matrix((sag,ust,-ile)).transposed()@Matrix.Rotation(math.radians(ro),3,'Z')
    m=R.to_4x4(); m.translation=M@V((0,GY,GZ_)); kam.matrix_world=m; kam.data.angle=math.radians(88+20*sar)
    if CEK!='pov': kam.matrix_world,fv=dis(t,M); kam.data.angle=math.radians(fv)
    return g,hiz
if E('IKIZ','1')=='1':   # her ağa ikinci kullanıcı: Cycles şehri her karede yeniden kurmaz (örnek sayar, hızlandırma ağacı saklanır)
    for o in [q for q in bpy.data.objects if q.type=='MESH' and not q.name.startswith(('agac','hurma','klima')) and q.name not in('araba','bacalar') and len(q.data.polygons)>800 and not q.hide_render]:
        k_=o.copy(); S.collection.objects.link(k_); k_.parent=None; k_.matrix_world=Matrix.Translation((0,0,-400))@Matrix.Scale(.001,4); k_.name='ikiz'
for q in bpy.data.materials: q.cycles.emission_sampling='NONE'   # pus lamba sayılmasın (ışık ağacı 2,4 milyon -> 0)
S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=int(E('ORN','8')); c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.use_adaptive_sampling=False; c.denoising_prefilter=E('ONS','ACCURATE'); c.denoising_quality=E('GKAL','HIGH'); c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=1; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
S.render.use_persistent_data=True; S.render.resolution_x=EN; S.render.resolution_y=EN*16//9; S.render.fps=FPS; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=float(E('POZ','0.0')); S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95
hepsi='-' in A[1]; kare=range(round(float(A[1].split('-')[0])*FPS),round(float(A[1].split('-')[1])*FPS)) if hepsi else [round(float(x)*FPS) for x in A[1].split(',')]; i,n=map(int,E('ISCI','0/1').split('/'))
bul=E('BUL','1')=='1'; S.render.use_motion_blur=bul; S.render.motion_blur_shutter=.45
def fh(sc,dg=None): poz(sc.frame_current/FPS+sc.frame_subframe/FPS)
# hareket bulanıklığı için anahtar kare
if bul:
    for f in sorted({q for k in kare for q in(k-1,k,k+1)}):
        poz(max(f,0)/FPS)
        for o in(K,kam): o.rotation_mode='QUATERNION'; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
        kam.data.keyframe_insert('lens',frame=f)
from bpy_extras.object_utils import world_to_camera_view as wcv
if CEK!='pov' and hepsi:   # binicinin ekrandaki yeri (YOU etiketi)
    Q={}
    for k in kare: poz(k/FPS); bpy.context.view_layer.update(); q=wcv(S,kam,K.matrix_world@V((0,0,.4))); Q[k]=[q.x,1-q.y,q.z]
    json.dump(Q,open(out+'/iz.json','w'))
for j,k in enumerate(kare):
    if j%n!=i: continue
    p=f'{out}/{k:05d}.jpg'
    if hepsi and os.path.exists(p): continue
    if E('UYAR')=='1': import boy; w_,o_=boy.en(k); S.render.resolution_x=w_; S.render.resolution_y=w_*16//9; c.samples=o_   # hareketli karede küçük boy
    t0=time.time(); S.frame_set(k)
    bac(k/FPS)
    if not bul: poz(k/FPS)
    S.render.filepath=p; bpy.ops.render.render(write_still=True); print('KARE',k,round(k/FPS,2),'sn; süre',round(time.time()-t0,1),flush=True)
