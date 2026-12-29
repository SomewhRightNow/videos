# mont.py : bekciye kalin yagmurluk (govde kesitlerinden disbukey sargi; sekil anahtarlariyla birlikte oynar). blender -b --python mont.py -- /dev/shm/door/kisi.blend cikti.blend
import bpy,sys,math,numpy as np; from mathutils import noise,Vector
g,c=sys.argv[sys.argv.index('--')+1:][:2]; bpy.ops.wm.open_mainfile(filepath=g); o=bpy.data.objects['ayakta']; me=o.data; n=len(me.vertices)
for x in [x for x in bpy.data.objects if x.name.startswith('ayakta_')]: bpy.data.objects.remove(x)
def al(v): a=np.empty(n*3,np.float32); v.foreach_get('co',a); return a.reshape(-1,3)
KB=list(me.shape_keys.key_blocks) if me.shape_keys else []; P0=al(me.vertices); print('ANAHTAR',[k.name for k in KB])
TH=np.linspace(0,2*np.pi,64,endpoint=False); DR=np.stack([np.cos(TH),np.sin(TH)],1); Z=np.concatenate([np.linspace(.80,1.36,28),np.linspace(1.385,1.505,7)])
by=P0[P0[:,2]>1.50]; cx=float(np.median(by[:,0])); cl=P0[(P0[:,2]>1.18)&(P0[:,2]<1.36)&(np.abs(P0[:,0]-cx)<.09)]; cy=float((cl[:,1].min()+cl[:,1].max())/2); KOL=np.zeros(n,bool)
ad=[g.name for g in o.vertex_groups]; kg={g.index for g in o.vertex_groups if any(q in g.name for q in ('lowerarm','wrist','finger','metacarpal','upperarm02'))}; print('GRUP',len(ad),len(kg))
if kg:
    for v in me.vertices:
        if sum(g.weight for g in v.groups if g.group in kg)>.35: KOL[v.index]=True
# kol noktalari haric: kol ekseni govdeden cikinca x siniri yukseklige gore daralir
def kur(P):
    R=np.zeros((len(Z),64)); C=np.zeros((len(Z),2))
    for i,z in enumerate(Z):
        lim=np.interp(z,[.70,.95,1.15,1.30,1.40,1.46,1.51],[.21,.20,.185,.195,.175,.10,.075]); s=(np.abs(P0[:,2]-z)<.022)&(np.abs(P0[:,0]-cx)<lim)&(~KOL)&(np.abs(P0[:,1]-cy)<np.interp(z,[.7,.95,1.1],[.24,.20,.155])); q=P[s][:,:2]; m=np.array([(q[:,0].min()+q[:,0].max())/2,(q[:,1].min()+q[:,1].max())/2]); C[i]=m; R[i]=((q-m)@DR.T).max(0)
    for _ in range(3): R[1:-1]=.5*R[1:-1]+.25*(R[2:]+R[:-2]); C[1:-1]=.5*C[1:-1]+.25*(C[2:]+C[:-2])
    e=np.interp(Z,[.70,.95,1.04,1.10,1.36,1.46,1.51],[.055,.062,.052,.036,.032,.028,.032]); R+=e[:,None]
    f=np.interp(Z,[.70,1.0,1.06],[.0045,.003,0.]); R+=f[:,None]*np.cos(7*TH+1.6*np.sin(3*TH))[None]
    # destek fonksiyonundan egri: nokta = r*d + r'*d_perp
    dR=(np.roll(R,-1,1)-np.roll(R,1,1))/(2*2*np.pi/64); dR=np.clip(dR,-.12,.12); X=C[:,None,0]+R*DR[None,:,0]-dR*DR[None,:,1]; Y=C[:,None,1]+R*DR[None,:,1]+dR*DR[None,:,0]
    V=np.stack([X,Y,np.repeat(Z[:,None],64,1)],-1).reshape(-1,3)
    k=np.array([noise.noise(Vector((p[0]*7,p[1]*7,p[2]*4.5)))*.011+noise.noise(Vector((p[0]*17,p[1]*17,p[2]*9)))*.005 for p in V0]) if V0 is not None else 0
    d=V-np.repeat(np.c_[C,Z],64,0); d[:,2]=0; d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; return V+d*np.reshape(k,(-1,1))
V0=None; V0=kur(P0); V1=kur(P0); m=len(Z); F=[(i*64+j,i*64+(j+1)%64,(i+1)*64+(j+1)%64,(i+1)*64+j) for i in range(m-1) for j in range(64)]
M=bpy.data.meshes.new('ayakta_mont'); M.from_pydata(V1.tolist(),[],F); M.polygons.foreach_set('use_smooth',[True]*len(F)); k=bpy.data.objects.new('ayakta_mont',M); (o.users_collection[0] if o.users_collection else bpy.context.scene.collection).objects.link(k)
a=bpy.data.materials.new('musamba'); a.use_nodes=True; b=next(x for x in a.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(.030,.042,.066,1); b.inputs['Roughness'].default_value=.62; b.inputs['Coat Weight'].default_value=.06; b.inputs['Coat Roughness'].default_value=.3; M.materials.append(a)
if KB:
    k.shape_key_add(name=KB[0].name)
    for q in KB[1:]: s=k.shape_key_add(name=q.name); s.data.foreach_set('co',kur(al(q.data)).astype(np.float32).ravel())
    A=me.shape_keys.animation_data
    if A and A.action: ad=M.shape_keys.animation_data_create(); ad.action=A.action; ad.action_slot=A.action_slot; print('HAREKET bagli')
    else:
        for q in KB[1:]: M.shape_keys.key_blocks[q.name].value=q.value
sd=k.modifiers.new('kal','SOLIDIFY'); sd.thickness=.012; sd.offset=1.; k.matrix_basis=o.matrix_basis.copy()
bpy.ops.wm.save_as_mainfile(filepath=c,compress=False); print('MONT',len(V1),cx,cy)
