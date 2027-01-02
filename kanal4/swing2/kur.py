# blender -b <swing1/yedek/sahne.blend> --python kur.py -> /dev/shm/swing2/sahne.blend  (Burj Khalifa dev salıncak; binici ve zincir swing1'den)
import bpy,math,ast,random,sys,numpy as np
from mathutils import Vector as V,Matrix
sys.path[:0]=['/home/user/Filmler/kanal4/swing2','/home/user/Filmler/kanal4/swing1']; import hareket as FZ, agac as AGC
R='/dev/shm/swing2/'; VR=R+'npz/'; SAL='/dev/shm/sal/'; rng=np.random.default_rng(5); S=bpy.context.scene; C=S.collection.objects
D=V((-.258819,.965926,0)); Y=V((-.965926,-.258819,0)); OFF=100.; Z=V((0,0,1))
kal={'koltuk','gunes','kam','Torus'}|{o.name for o in bpy.data.objects if o.parent and o.parent.name=='koltuk'}|{'m186','m67','m190','m1','m133'}|{f'agac{i}' for i in range(7)}
for o in list(bpy.data.objects):
    if o.name not in kal: bpy.data.objects.remove(o)
for o in [o for o in bpy.data.objects if o.name.startswith(('Cylinder','uzk'))]: bpy.data.objects.remove(o)
bpy.ops.outliner.orphans_purge(do_recursive=True)
src=open('/home/user/Filmler/kanal4/swing1/kur.py').read(); al={'mal','M','karis','gurultu','nit','bag','orgu','Yig','ornek','gizle'}   # ortak yardımcılar swing1'den
for q in ast.parse(src).body:
    if getattr(q,'name',None) in al: exec(compile(ast.Module([q],[]),'kur1','exec'))
PUS=(.95,.74,.56); PG=.58; PU=-30000
def pus_ayar(m):
    for n in m.node_tree.nodes:
        if n.type=='EMISSION': n.inputs[0].default_value=(*PUS,1); n.inputs[1].default_value=PG
        if n.type=='MATH' and n.operation=='DIVIDE' and abs(n.inputs[1].default_value+8500)<1: n.inputs[1].default_value=PU
def npz(a): return np.load(VR+a+'.npz')
ic=lambda n,x,a,b:M(n,'MULTIPLY',M(n,'GREATER_THAN',x,a),M(n,'LESS_THAN',x,b))
def uvxy(n): u=n.nodes.new('ShaderNodeUVMap'); u.uv_map='uv'; s=n.nodes.new('ShaderNodeSeparateXYZ'); n.links.new(u.outputs[0],s.inputs[0]); return s.outputs[0],s.outputs[1]
def rast(n,*k):
    w=n.nodes.new('ShaderNodeTexWhiteNoise'); w.noise_dimensions='3D'; cb=n.nodes.new('ShaderNodeCombineXYZ')
    for i,v in enumerate(k): n.links.new(v,cb.inputs[i])
    n.links.new(cb.outputs[0],w.inputs[0]); return w.outputs[0]
def yakin(n,d0): c=n.nodes.new('ShaderNodeCameraData'); return M(n,'MINIMUM',M(n,'DIVIDE',d0,M(n,'ADD',c.outputs['View Distance'],1.)),1.)
def sil(n,a,b,en=0.):   # a metreye kadar tam ayrıntı, b metrede en: piksele sığmayan desen titremesin
    c=n.nodes.new('ShaderNodeCameraData'); t=n.nodes.new('ShaderNodeMapRange'); t.interpolation_type='SMOOTHSTEP'
    for i,q in enumerate((a,b,1.,en)): t.inputs[i+1].default_value=q
    n.links.new(c.outputs['View Distance'],t.inputs[0]); return t.outputs[0]
def orta(n,x,o,y): return M(n,'ADD',M(n,'MULTIPLY',x,y),M(n,'MULTIPLY',M(n,'SUBTRACT',1.,y),o))
# ---------- Burj Khalifa: paslanmaz dikey kanat + yansıtan cam ----------
m=mal('burj'); n=m.node_tree; ux,uz=uvxy(n); f=M(n,'FRACT',M(n,'DIVIDE',ux,1.35)); k=M(n,'FRACT',M(n,'DIVIDE',uz,3.7)); ya=sil(n,500.,1500.,.25); yk=sil(n,260.,650.)
kanat=M(n,'ADD',M(n,'LESS_THAN',f,.14),M(n,'GREATER_THAN',f,.90)); alin=M(n,'LESS_THAN',k,.30); metal=orta(n,M(n,'MAXIMUM',orta(n,kanat,.24,yk),alin),.47,ya); ren=rast(n,M(n,'FLOOR',M(n,'DIVIDE',ux,1.35)),M(n,'FLOOR',M(n,'DIVIDE',uz,3.7)))
cam=karis(n,ren,(.055,.085,.115),(.13,.17,.20)); ce=karis(n,alin,(.62,.64,.66),(.40,.43,.46)); tek=None
for z0,z1 in((69,77),(158,167),(276,285),(408,417),(516,524),(578,585)): q=ic(n,uz,z0,z1); tek=q if tek is None else M(n,'MAXIMUM',tek,q)
ren_=karis(n,metal,cam,ce); ren_=karis(n,M(n,'MULTIPLY',tek,.75),ren_,(.05,.055,.06)); bag(n,ren_,'Base Color'); bag(n,M(n,'MULTIPLY_ADD',metal,.20,.10),'Roughness'); bag(n,M(n,'MULTIPLY_ADD',metal,.35,.45),'Metallic')
bu=n.nodes.new('ShaderNodeBump'); bu.inputs['Distance'].default_value=.25; n.links.new(M(n,'MULTIPLY',yk,.8),bu.inputs['Strength']); n.links.new(kanat,bu.inputs['Height']); n.links.new(bu.outputs[0],n.nodes['Principled BSDF'].inputs['Normal'])
yan=M(n,'MULTIPLY',M(n,'SUBTRACT',1.,metal),M(n,'GREATER_THAN',ren,.985)); bag(n,M(n,'MULTIPLY',yan,.55),'Emission Strength'); n.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.66,.32,1)
d=npz('burj_duvar'); orgu('burj',d['v'],d['f'],m,d['r'],d['uv'])
m=mal('burjcati',(.50,.49,.47),.6); d=npz('burj_cati'); orgu('burjcati',d['v'],d['f'],m)
# ---------- şehir cephesi: villa / orta / cam kule ----------
m=mal('duvar'); n=m.node_tree; ux,uz=uvxy(n); r=nit(n,'ren'); tur=M(n,'FLOOR',r); rr=M(n,'FRACT',r); kule=M(n,'GREATER_THAN',r,2.); ya=sil(n,420.,1300.,.22)
gn=M(n,'MULTIPLY_ADD',rast(n,rr),1.6,2.2); fx=M(n,'FRACT',M(n,'DIVIDE',ux,gn)); fz=M(n,'FRACT',M(n,'DIVIDE',uz,3.5)); w=rast(n,M(n,'FLOOR',M(n,'DIVIDE',ux,gn)),M(n,'FLOOR',M(n,'DIVIDE',uz,3.5)),rr)
tas=karis(n,rr,(.46,.36,.25),(.64,.55,.43)); tas=karis(n,M(n,'MULTIPLY',gurultu(n,.06),.5),tas,(.52,.43,.33)); pen=M(n,'MULTIPLY',ic(n,fx,.24,.76),ic(n,fz,.26,.84)); bal=M(n,'LESS_THAN',fz,.10); tas=karis(n,bal,tas,(.42,.36,.29))
A_=karis(n,pen,tas,karis(n,w,(.035,.05,.065),(.11,.14,.16))); cer=M(n,'MAXIMUM',M(n,'LESS_THAN',fx,.07),M(n,'LESS_THAN',fz,.24)); cr=karis(n,rast(n,rr,rr),(.05,.11,.16),(.12,.17,.19)); B_=karis(n,cer,karis(n,M(n,'MULTIPLY',w,.5),cr,(.20,.25,.27)),karis(n,rr,(.30,.33,.36),(.62,.58,.52)))
cam_=M(n,'MULTIPLY',kule,M(n,'MAXIMUM',M(n,'GREATER_THAN',rast(n,rr,tur),.22),M(n,'GREATER_THAN',r,3.))); son=karis(n,cam_,A_,B_); ort=karis(n,cam_,(.44,.38,.31),(.20,.24,.27)); bag(n,karis(n,ya,ort,son),'Base Color'); cc=orta(n,karis(n,cam_,pen,M(n,'SUBTRACT',1.,cer)),M(n,'MULTIPLY_ADD',cam_,.4,.3),ya); bag(n,M(n,'SUBTRACT',.82,M(n,'MULTIPLY',cc,.70)),'Roughness'); bag(n,M(n,'MULTIPLY',cam_,.35),'Metallic')
bag(n,M(n,'MULTIPLY',M(n,'MULTIPLY',cc,M(n,'GREATER_THAN',w,.972)),.6),'Emission Strength'); n.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.64,.30,1); d=npz('bina_duvar'); orgu('duvar',d['v'],d['f'],m,d['r'],d['uv'])
m=mal('cati',pur=.9); n=m.node_tree; r=nit(n,'ren'); c_=karis(n,M(n,'FRACT',r),(.36,.30,.235),(.55,.50,.43)); c_=karis(n,M(n,'MULTIPLY',gurultu(n,.35,8),.6),c_,(.30,.26,.21)); c_=karis(n,M(n,'MULTIPLY',gurultu(n,.018,3),.55),c_,(.27,.245,.22)); g_=n.nodes.new('ShaderNodeNewGeometry'); s_=n.nodes.new('ShaderNodeSeparateXYZ'); n.links.new(g_.outputs['Position'],s_.inputs[0])
ca,sa=math.cos(.42),math.sin(.42); X1=M(n,'ADD',M(n,'MULTIPLY',s_.outputs[0],ca),M(n,'MULTIPLY',s_.outputs[1],sa)); Y1=M(n,'SUBTRACT',M(n,'MULTIPLY',s_.outputs[1],ca),M(n,'MULTIPLY',s_.outputs[0],sa)); lx,ly=M(n,'FRACT',M(n,'DIVIDE',X1,12.)),M(n,'FRACT',M(n,'DIVIDE',Y1,12.)); der=M(n,'MAXIMUM',M(n,'LESS_THAN',lx,.045),M(n,'LESS_THAN',ly,.045)); c_=karis(n,M(n,'MULTIPLY',der,.55),c_,(.13,.12,.11))
hu=rast(n,M(n,'FLOOR',M(n,'DIVIDE',X1,12.)),M(n,'FLOOR',M(n,'DIVIDE',Y1,12.)),M(n,'FRACT',r)); c_=karis(n,M(n,'MULTIPLY',hu,.35),c_,(.62,.57,.50)); isk=M(n,'MULTIPLY',M(n,'GREATER_THAN',hu,.90),M(n,'MULTIPLY',ic(n,lx,.25,.75),ic(n,ly,.15,.85))); bag(n,M(n,'SUBTRACT',.9,M(n,'MULTIPLY',isk,.8)),'Roughness')
bag(n,karis(n,isk,c_,(.06,.09,.11)),'Base Color'); d=npz('bina_cati'); orgu('cati',d['v'],d['f'],m,d['r'])
# ---------- zemin ----------
def uydu(n):
    g=n.nodes.new('ShaderNodeNewGeometry'); s_=n.nodes.new('ShaderNodeSeparateXYZ'); n.links.new(g.outputs['Position'],s_.inputs[0]); cb=n.nodes.new('ShaderNodeCombineXYZ'); n.links.new(M(n,'MULTIPLY_ADD',s_.outputs[0],.5/13000,.5),cb.inputs[0]); n.links.new(M(n,'MULTIPLY_ADD',s_.outputs[1],.5/13000,.5),cb.inputs[1]); o=[]
    for a in('uydu_temiz','uydu_su'):
        i=n.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(R+a+'.png',check_existing=True); i.interpolation='Cubic'; i.extension='EXTEND'; n.links.new(cb.outputs[0],i.inputs[0]); o.append(i.outputs[0])
        if a=='uydu_su': i.image.colorspace_settings.name='Non-Color'
    return o+[M(n,'SQRT',M(n,'ADD',M(n,'POWER',s_.outputs[0],2),M(n,'POWER',s_.outputs[1],2)))]
m=mal('zemin',pur=.92); n=m.node_tree; u_,sm,uz_=uydu(n); h=n.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=1.45; h.inputs['Value'].default_value=.62; n.links.new(u_,h.inputs['Color']); g1=gurultu(n,.045,9); g2=gurultu(n,1.3,8)
ya_=karis(n,g1,(.36,.27,.18),(.56,.45,.32)); ya_=karis(n,M(n,'MULTIPLY',g2,.45),ya_,(.30,.24,.17)); t=n.nodes.new('ShaderNodeMapRange'); t.inputs[1].default_value=700; t.inputs[2].default_value=2000; n.links.new(uz_,t.inputs[0]); kr=karis(n,M(n,'MULTIPLY_ADD',t.outputs[0],.65,.35),ya_,h.outputs[0]); bag(n,karis(n,sm,kr,(.008,.060,.085)),'Base Color'); bag(n,M(n,'MULTIPLY_ADD',sm,-.80,.92),'Roughness'); d=npz('zemin'); orgu('zemin',d['v'],d['f'],m)
def poliH(ad,im,olc,ton,pur=.9,dosya=None):
    m=mal(ad,pur=pur); n=m.node_tree; c=n.nodes.new('ShaderNodeTexCoord'); son=None
    for o_ in(olc,olc*4.7):
        p=n.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value=(1/o_,)*3; i=n.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(im,check_existing=True); n.links.new(c.outputs['Object'],p.inputs[0]); n.links.new(p.outputs[0],i.inputs[0]); son=i.outputs[0] if son is None else karis(n,.5,son,i.outputs[0])
    x=n.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; n.links.new(son,x.inputs[6]); x.inputs[7].default_value=(*ton,1); bag(n,x.outputs[2],'Base Color'); d=npz(dosya or ad); orgu(ad,d['v'],d['f'],m,d['r']); return m
poliH('yol',SAL+'asphalt_04.jpg',3.6,(.62,.60,.58)); poliH('yesil',SAL+'cim.jpg',2.6,(.80,1.10,.60))
for ad,a,b,ks in(('kaldirim',(.50,.44,.36),(.62,.55,.45),.6),('yaya',(.56,.47,.36),(.70,.60,.47),1.2)):
    m=mal(ad,pur=.8); n=m.node_tree; br=n.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value=1/ks; br.inputs['Color1'].default_value=(*a,1); br.inputs['Color2'].default_value=(*b,1); br.inputs['Mortar'].default_value=(.24,.20,.16,1); br.inputs['Mortar Size'].default_value=.02; c=n.nodes.new('ShaderNodeTexCoord'); n.links.new(c.outputs['Object'],br.inputs[0]); bag(n,karis(n,M(n,'MULTIPLY',gurultu(n,.2,7),.5),br.outputs[0],(.40,.33,.25)),'Base Color'); d=npz(ad); orgu(ad,d['v'],d['f'],m)
m=mal('serit',(.72,.71,.68),.7); d=npz('serit'); orgu('serit',d['v'],d['f'],m); m=mal('rihtim',(.55,.47,.37),.8); d=npz('rihtim'); orgu('rihtim',d['v'],d['f'],m)
def suyap(ad,renk,dal,ol): 
    m=mal(ad,renk,.05); n=m.node_tree; bu=n.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=dal; bu.inputs['Distance'].default_value=.35; n.links.new(gurultu(n,ol,8),bu.inputs['Height']); n.links.new(bu.outputs[0],n.nodes['Principled BSDF'].inputs['Normal']); bag(n,karis(n,gurultu(n,.03,5),tuple(x*.75 for x in renk),tuple(x*1.25 for x in renk)),'Base Color'); d=npz(ad); orgu(ad,d['v'],d['f'],m)
suyap('su',(.012,.155,.175),.55,.42); suyap('havuz',(.03,.30,.38),.3,1.2)
# ---------- salıncak kolu ----------
def P(a,b,z): return D*a+Y*b+Z*z
y=Yig(); N=30
def kol(i,j): t=i/N; w=3.4*(1-t)+1.5*t; e=OFF+6; return [P(-w,t*e,802-w),P(w,t*e,802-w),P(w,t*e,802+w*.7),P(-w,t*e,802+w*.7)][j]
for i in range(N):
    for j in range(4): y.kir(kol(i,j),kol(i+1,j),.55); y.kir(kol(i,j),kol(i,(j+1)%4),.28); y.kir(kol(i,j),kol(i+1,(j+1)%4),.24); y.kir(kol(i,(j+1)%4),kol(i+1,j),.24)
for s in(-1,1): y.kir(P(s*1.5,OFF,801),P(s*.6,0,827),.25); y.kir(P(s*1.5,OFF*.55,802),P(s*.6,0,827),.25); y.kir(P(s*2,OFF*.66,800),P(s*5,4,646),.9); y.kir(P(s*2,OFF*.33,800),P(s*5,4,646),.7)
y.kir(P(-3,OFF,800),P(3,OFF,800),1.0)
for z in range(606,800,12):   # kule başı ile kol arasında taşıyıcı direk
    for a,b in((1,1),(1,-1),(-1,-1),(-1,1)): y.kir(P(a*3,b*3,z),P(a*3,b*3,z+12),.5); y.kir(P(a*3,b*3,z),P(-b*3,a*3,z+12),.22); y.kir(P(a*3,b*3,z),P(-b*3,a*3,z),.25)
m=mal('sari',(.85,.42,.02),.4); y.yap('kol',m)
# ---------- ağaç / hurma ----------
GZ=bpy.data.collections.new('gizli2'); S.collection.children.link(GZ); GZ.hide_render=True; GZ.hide_viewport=True
def gizle(o):
    for c in list(o.users_collection): c.objects.unlink(o)
    GZ.objects.link(o)
def hurma(t):   # kıvrık gövde + 26 tüysü yaprak ; 1 birim boy
    q=np.random.default_rng(t); v=[];f=[];mi=[];rn=[]; eg=q.normal(0,.035,2); tp=.70
    hal=[(np.array([eg[0]*s*s,eg[1]*s*s,tp*s]),.021*(1.25-.5*s)*(1.06 if i%2 else .94)) for i,s in enumerate(np.linspace(0,1,15))]
    for i,(c,rr) in enumerate(hal): v+=[c+rr*np.array([math.cos(j*.785),math.sin(j*.785),0]) for j in range(8)]; rn+=[0.]*8
    for i in range(14): f+=[(i*8+j,i*8+(j+1)%8,i*8+8+(j+1)%8,i*8+8+j) for j in range(8)]; mi+=[1]*8
    top=hal[-1][0]
    for k in range(30):
        az=k*2.39996+q.normal(0,.1); el=q.uniform(-.35,1.25); L=q.uniform(.30,.38); u=np.array([math.cos(az),math.sin(az),0]); yn=np.array([-u[1],u[0],0]); pts=[]
        for s in np.linspace(0,1,15): e=el-1.55*s*s; pts.append((e,s))
        p=top.copy(); omur=[p]
        for (e,s) in pts[1:]: p=p+(u*math.cos(e)+np.array([0,0,1])*math.sin(e))*L/14; omur.append(p)
        ton=q.uniform(.1,.9) if el>0 else q.uniform(0,.25)
        for i in range(1,15):
            a,b=omur[i-1],omur[i]; t_=(b-a)/np.linalg.norm(b-a); w=.115*math.sin(math.pi*min(1,.12+.88*i/14)**.8)+.012
            for s in(-1,1):
                dr=yn*s*.82+t_*.55-np.array([0,0,.32]); dr/=np.linalg.norm(dr); g=t_*.0042
                for o_ in(0,.25,.5,.75):
                    a2=a+(b-a)*o_; w_=w*q.uniform(.86,1.06); dk=dr-np.array([0,0,q.uniform(-.12,.16)]); n0=len(v); v+=[a2,a2+g*1.3,a2+dk*w_*.55+g*1.5-np.array([0,0,.004]),a2+dk*w_-np.array([0,0,.02])]; f.append((n0,n0+1,n0+2,n0+3)); mi.append(0); rn+=[float(np.clip(ton+q.normal(0,.12),0,1))]*4
    me=bpy.data.meshes.new(f'hurma{t}'); me.from_pydata([tuple(x) for x in v],[],f); me.materials.append(bpy.data.materials['yaprak']); me.materials.append(bpy.data.materials['govde']); me.polygons.foreach_set('material_index',mi); me.attributes.new('ren','FLOAT','POINT').data.foreach_set('value',np.array(rn,'f4')); o=bpy.data.objects.new(f'hurma{t}',me); C.link(o); return o
HR_=[hurma(i) for i in range(3)]; AG=[bpy.data.objects[f'agac{i}'] for i in range(7)]; A=np.load(VR+'agac.npy'); dz=np.hypot(A[:,0]-60*Y[0],A[:,1]); A=A[(dz<1500)|(rng.random(len(A))<.5)]; dz=np.hypot(A[:,0],A[:,1]); k=rng.integers(0,3,len(A)); ya_=rng.integers(0,2,len(A))
for j in range(3): a=A[(A[:,3]>.5)&(k==j)]; ornek(f'hr{j}',np.c_[a[:,:2],np.full(len(a),.1)],a[:,2]*1.05,rng.uniform(0,6.28,len(a)),HR_[j])
for j in range(2):
    a=A[(A[:,3]<.5)&(ya_==j)&(dz<350)]; ornek(f'ag{j}',np.c_[a[:,:2],np.full(len(a),.1)],a[:,2],rng.uniform(0,6.28,len(a)),AG[j]); a=A[(A[:,3]<.5)&(ya_==j)&(dz>=350)]; ornek(f'agu{j}',np.c_[a[:,:2],np.full(len(a),.1)],a[:,2],rng.uniform(0,6.28,len(a)),AG[4+j])
# ---------- araç, lamba, klima ----------
ARC=[bpy.data.objects[a] for a in('m186','m67','m190','m1','m133')]; A=np.load(VR+'araba.npy'); tp=rng.choice([0,1,2,3],len(A),p=[.50,.27,.21,.02])
for j in range(4): a=A[tp==j]; ornek(f'ar{j}',np.c_[a[:,:2],np.full(len(a),.11)],np.ones(len(a)),a[:,2],ARC[j])
a=np.load(VR+'lamba.npy'); a=a[np.hypot(a[:,0]*D.x+a[:,1]*D.y,(a[:,0]*Y.x+a[:,1]*Y.y-OFF)*9)>60]; ornek('lamba',np.c_[a[:,:2],np.zeros(len(a))],np.full(len(a),1.9),a[:,2],ARC[4])
by=Yig(); by.kir((-1.5,0,.75),(1.5,0,.75),1.9,1.3); [by.kir((i*.75,0,1.4),(i*.75,0,1.58),.62) for i in(-1,0,1)]; by.kir((-1.5,1.4,.3),(2.6,1.4,.3),.35); KL=by.yap('klima',mal('klm',(.52,.51,.49),.6)); a=np.load(VR+'klima.npy'); ornek('kl',a[:,:3],a[:,3],a[:,4],KL)
for o in AG+HR_+ARC+[KL]: gizle(o)
for m in bpy.data.materials:
    if m.node_tree: pus_ayar(m)
# ---------- zincir (yeni boy), ışık ----------
K=bpy.data.objects['koltuk']; pas=bpy.data.materials['pas']
for s in(-1,1): bpy.ops.mesh.primitive_cylinder_add(radius=.03,depth=FZ.L-29.3,location=(s*.33,.05,29.3+(FZ.L-29.3)/2)); o=bpy.context.object; o.data.materials.append(pas); o.parent=K
w=S.world.node_tree.nodes; p=w['gok']; AZ0,AZ=218,248; p.inputs['Rotation'].default_value[2]+=math.radians(AZ-AZ0); g=bpy.data.objects['gunes']; az,el=math.radians(AZ),math.radians(25); g.rotation_euler=V((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))).to_track_quat('Z','Y').to_euler(); g.data.energy=6.6; g.data.color=(1,.66,.38); w['Background'].inputs[1].default_value=1.0
# ---------- kıyafet rengi (kullanıcı 02.01: Eyfel'dekinden farklı) ----------
def boya(ad,hue=.5,sat=1.,val=1.,ton=(1,1,1)):
    m=bpy.data.materials[ad]; n=m.node_tree; b=next(q for q in n.nodes if q.type=='BSDF_PRINCIPLED'); g=b.inputs['Base Color']; l=g.links[0].from_socket; h=n.nodes.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value=hue; h.inputs['Saturation'].default_value=sat; h.inputs['Value'].default_value=val; n.links.new(l,h.inputs['Color']); x=n.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; n.links.new(h.outputs[0],x.inputs[6]); x.inputs[7].default_value=(*ton,1); n.links.new(x.outputs[2],g)
def tonu(ad,ton): next(q for q in bpy.data.materials[ad].node_tree.nodes if q.type=='MIX' and q.blend_type=='MULTIPLY').inputs[7].default_value=(*ton,1)
tonu('kazak2',(1.,1.,1.)); boya('kazak2',.5,.22,3.6,(1.,.95,.86)); boya('kot',.5,.10,.13); boya('phong1SG',.912,1.5,.85)
print('EKSİK RESİM',[i.filepath for i in bpy.data.images if i.source=='FILE' and not i.packed_file and not __import__('os').path.exists(bpy.path.abspath(i.filepath))])
bpy.ops.wm.save_as_mainfile(filepath=R+'sahne.blend'); print('KURULDU',len(bpy.data.objects))
