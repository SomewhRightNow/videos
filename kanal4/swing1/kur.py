# blender -b --python kur.py   -> /dev/shm/sal/sahne.blend   (Eyfel dev salıncak, gerçek Paris verisi)
import bpy,math,random,sys,numpy as np
from mathutils import Vector as V,Matrix
sys.path.insert(0,'/home/user/Filmler/kanal4/swing1'); import fizik as FZ
R='/dev/shm/sal/'; VR=R+'veri/'; random.seed(5); rng=np.random.default_rng(5)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=S.collection.objects
D=V((.70711,-.70711,0)); Y=V((.70711,.70711,0)); OFF=82.; Z=V((0,0,1))
# ---------- malzeme ----------
def mal(ad,renk=(.8,.8,.8),pur=.6,pus=True,**k):
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=pur
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    if pus:   # havanın pusu: uzaklıkla ufuk rengine karışır
        o=n.nodes['Material Output']; x=n.nodes.new('ShaderNodeMixShader'); e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1.0,.58,.34,1); e.inputs[1].default_value=.55
        c=n.nodes.new('ShaderNodeCameraData'); q=n.nodes.new('ShaderNodeMath'); q.operation='DIVIDE'; q.inputs[1].default_value=-8500; p=n.nodes.new('ShaderNodeMath'); p.operation='EXPONENT'; s=n.nodes.new('ShaderNodeMath'); s.operation='SUBTRACT'; s.inputs[0].default_value=1
        n.links.new(c.outputs['View Distance'],q.inputs[0]); n.links.new(q.outputs[0],p.inputs[0]); n.links.new(p.outputs[0],s.inputs[1]); n.links.new(s.outputs[0],x.inputs[0]); n.links.new(b.outputs[0],x.inputs[1]); n.links.new(e.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],o.inputs['Surface'])
    return m
def M(n,op,a,b=None,c=None):
    q=n.nodes.new('ShaderNodeMath'); q.operation=op
    for i,v in enumerate((a,b,c)):
        if v is None: continue
        if isinstance(v,(int,float)): q.inputs[i].default_value=v
        else: n.links.new(v,q.inputs[i])
    return q.outputs[0]
def karis(n,f,a,b):
    x=n.nodes.new('ShaderNodeMix'); x.data_type='RGBA'
    for i,v in ((0,f),(6,a),(7,b)):
        if isinstance(v,tuple): x.inputs[i].default_value=(*v,1)
        elif isinstance(v,(int,float)): x.inputs[i].default_value=v
        else: n.links.new(v,x.inputs[i])
    return x.outputs[2]
def gurultu(n,ol,det=4,koord='Object'):
    c=n.nodes.new('ShaderNodeTexCoord'); t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=ol; t.inputs['Detail'].default_value=det; n.links.new(c.outputs[koord],t.inputs['Vector']); return t.outputs[0]
def nit(n,ad): a=n.nodes.new('ShaderNodeAttribute'); a.attribute_name=ad; return a.outputs['Fac']
def bag(n,x,g): n.links.new(x,n.nodes['Principled BSDF'].inputs[g])
def orgu(ad,v,f,m,r=None,uv=None):
    me=bpy.data.meshes.new(ad); k=f.shape[1]; me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype('f4').ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.astype('i4').ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype='i4')); me.update(calc_edges=True)
    if r is not None: me.attributes.new('ren','FLOAT','POINT').data.foreach_set('value',r.astype('f4'))
    if uv is not None: me.uv_layers.new(name='uv').data.foreach_set('uv',uv[f.ravel()].astype('f4').ravel())
    me.materials.append(m); o=bpy.data.objects.new(ad,me); C.link(o); return o
ORT={}
def orto(n):
    g=n.nodes.new('ShaderNodeNewGeometry'); s_=n.nodes.new('ShaderNodeSeparateXYZ'); n.links.new(g.outputs['Position'],s_.inputs[0]); x,y_=s_.outputs[0],s_.outputs[1]; x0_=x; en=M(n,'MAXIMUM',M(n,'ABSOLUTE',x),M(n,'ABSOLUTE',y_)); son=None
    for ad,R_ in (('cevre',12000),('sehir',3000),('merkez',600)):
        cb=n.nodes.new('ShaderNodeCombineXYZ'); n.links.new(M(n,'MULTIPLY_ADD',x,.5/R_,.5),cb.inputs[0]); n.links.new(M(n,'MULTIPLY_ADD',y_,.5/R_,.5),cb.inputs[1]); i=n.nodes.new('ShaderNodeTexImage'); ORT.setdefault(ad,bpy.data.images.load(R+'orto/'+ad+'.jpg',check_existing=True)); i.image=ORT[ad]; i.extension='EXTEND' if ad!='cevre' else 'MIRROR'; n.links.new(cb.outputs[0],i.inputs[0])
        son=i.outputs[0] if son is None else karis(n,M(n,'LESS_THAN',en,R_-1),son,i.outputs[0])
    h=n.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=1.6; h.inputs['Value'].default_value=.68; n.links.new(son,h.inputs['Color']); x=n.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; n.links.new(h.outputs[0],x.inputs[6]); x.inputs[7].default_value=(1.08,1.0,.88,1); bw=n.nodes.new('ShaderNodeRGBToBW'); n.links.new(x.outputs[2],bw.inputs[0]); uzk=M(n,'SQRT',M(n,'ADD',M(n,'POWER',M(n,'SUBTRACT',x0_,62),2),M(n,'POWER',M(n,'SUBTRACT',y_,52),2)))
    cim=M(n,'MULTIPLY',M(n,'LESS_THAN',bw.outputs[0],.075),M(n,'LESS_THAN',uzk,66)); ot=karis(n,gurultu(n,2.6,10),(.022,.055,.010),(.075,.12,.025)); ot=karis(n,M(n,'MULTIPLY',gurultu(n,.12,3),.5),ot,(.05,.10,.02))
    return karis(n,cim,karis(n,M(n,'MULTIPLY',gurultu(n,1.7,8),.55),x.outputs[2],(.16,.14,.11)),ot)
def npz(a): return np.load(VR+a+'.npz')
# duvar: Haussmann cephesi
m=mal('duvar'); n=m.node_tree; u=n.nodes.new('ShaderNodeUVMap'); s=n.nodes.new('ShaderNodeSeparateXYZ'); n.links.new(u.outputs[0],s.inputs[0]); ux,uz=s.outputs[0],s.outputs[1]; r=nit(n,'ren')
fx=M(n,'FRACT',M(n,'DIVIDE',ux,2.5)); fz=M(n,'FRACT',M(n,'DIVIDE',uz,3.15)); ic=lambda x,a,b:M(n,'MULTIPLY',M(n,'GREATER_THAN',x,a),M(n,'LESS_THAN',x,b))
pen=M(n,'MULTIPLY',ic(fx,.30,.70),ic(fz,.16,.84)); cer=M(n,'MULTIPLY',ic(fx,.16,.84),ic(fz,.10,.90)); kor=M(n,'LESS_THAN',fz,.07)
tas=karis(n,r,(.42,.32,.21),(.58,.48,.35)); tas=karis(n,M(n,'MULTIPLY',gurultu(n,.08),.45),tas,(.45,.36,.27)); tas=karis(n,cer,tas,(.64,.55,.43)); tas=karis(n,kor,tas,(.30,.25,.21))
w=n.nodes.new('ShaderNodeTexWhiteNoise'); w.noise_dimensions='3D'; cb=n.nodes.new('ShaderNodeCombineXYZ'); n.links.new(M(n,'FLOOR',M(n,'DIVIDE',ux,2.5)),cb.inputs[0]); n.links.new(M(n,'FLOOR',M(n,'DIVIDE',uz,3.15)),cb.inputs[1]); n.links.new(r,cb.inputs[2]); n.links.new(cb.outputs[0],w.inputs[0])
bag(n,karis(n,pen,tas,(.05,.06,.08)),'Base Color'); bag(n,M(n,'SUBTRACT',.85,M(n,'MULTIPLY',pen,.72)),'Roughness'); yan=M(n,'MULTIPLY',pen,M(n,'GREATER_THAN',w.outputs[0],.86)); bag(n,yan,'Emission Strength'); n.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.62,.25,1)
d=npz('duvar'); orgu('duvar',d['v'],d['f'],m,d['r'],d['uv'])
m=mal('cati',pur=.5); n=m.node_tree; r=nit(n,'ren'); fr=M(n,'FRACT',r); man=karis(n,fr,(.075,.09,.12),(.14,.155,.185)); bag(n,karis(n,M(n,'GREATER_THAN',r,3.5),orto(n),man),'Base Color'); d=npz('cati'); cati=d['v'],d['r']; orgu('cati',d['v'],d['f'],m,d['r'])
m=mal('zemin',pur=.9); n=m.node_tree
def doku(n,ad,olc,ort):   # gerçek zemin dokusu, ortalaması 1 olacak biçimde (hava fotoğrafının rengini bozmaz)
    c=n.nodes.new('ShaderNodeTexCoord'); p=n.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value=(1/olc,)*3; i=n.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(R+'ph/'+ad+'.jpg',check_existing=True); n.links.new(c.outputs['Object'],p.inputs[0]); n.links.new(p.outputs[0],i.inputs[0]); g=n.nodes.new('ShaderNodeVectorMath'); g.operation='MULTIPLY'; g.inputs[1].default_value=tuple(1/x for x in ort); bw=n.nodes.new('ShaderNodeRGBToBW'); n.links.new(i.outputs[0],bw.inputs[0]); n.links.new(bw.outputs[0],g.inputs[0]); return g.outputs[0]
def vk(n,op,a,b):
    g=n.nodes.new('ShaderNodeVectorMath'); g.operation=op; n.links.new(a,g.inputs[0]); n.links.new(b,g.inputs[1]); return g.outputs[0]
def _ort(ad): im=bpy.data.images.load(R+'ph/'+ad+'.jpg',check_existing=True); a=np.empty(len(im.pixels),'f4'); im.pixels.foreach_get(a); a=a.reshape(-1,4)[::7,:3]; a=np.where(a<.04045,a/12.92,((a+.055)/1.055)**2.4); return [float((a@np.array([.2126,.7152,.0722])).mean())]*3
o_=orto(n); oa,oc=_ort('asphalt_04'),_ort('cim'); g_=n.nodes.new('ShaderNodeNewGeometry'); s_=n.nodes.new('ShaderNodeSeparateXYZ'); n.links.new(g_.outputs['Position'],s_.inputs[0]); cb=n.nodes.new('ShaderNodeCombineXYZ'); n.links.new(M(n,'MULTIPLY_ADD',s_.outputs[0],.5/600,.5),cb.inputs[0]); n.links.new(M(n,'MULTIPLY_ADD',s_.outputs[1],.5/600,.5),cb.inputs[1]); ci=n.nodes.new('ShaderNodeTexImage'); ci.image=bpy.data.images.load(R+'orto/cim_merkez.png'); ci.image.colorspace_settings.name='Non-Color'; ci.extension='CLIP'; n.links.new(cb.outputs[0],ci.inputs[0]); ys=M(n,'MULTIPLY',ci.outputs[0],1.0)
yer=karis(n,ys,vk(n,'MULTIPLY',doku(n,'asphalt_04',3.6,oa),doku(n,'asphalt_04',17.0,oa)),vk(n,'MULTIPLY',doku(n,'cim',2.6,oc),doku(n,'cim',9.3,oc))); yt=karis(n,ys,(1,1,1),(.86,1.16,.72)); bag(n,vk(n,'MULTIPLY',vk(n,'MULTIPLY',o_,yer),yt),'Base Color'); d=npz('zemin'); orgu('zemin',d['v'],d['f'],m); d=npz('kopru'); orgu('kopru',d['v'],d['f'],m)
m=mal('rihtim',(.40,.33,.25),.9); n=m.node_tree; bag(n,karis(n,gurultu(n,.5),(.42,.35,.26),(.24,.20,.16)),'Base Color')
for a in('rihtim','ayak'):
    d=npz(a); f=d['f']
    if a=='rihtim': z=d['v'][f][:,:,2]; f=f[z.max(1)-z.min(1)>1]
    orgu(a,d['v'],f,m)
m=mal('su',(.028,.06,.05),.06); n=m.node_tree; bu=n.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.45; bu.inputs['Distance'].default_value=.5; n.links.new(gurultu(n,.35,7),bu.inputs['Height']); n.links.new(bu.outputs[0],n.nodes['Principled BSDF'].inputs['Normal'])
for a in('nehir','golet'): d=npz(a); orgu(a,d['v'],d['f'],m)
# ---------- kiriş yığını ----------
class Yig:
    def __init__(s): s.v=[];s.f=[];s.n=0
    def kir(s,a,b,w,h=None):
        a,b=V(a),V(b); h=h or w; t=(b-a)
        if t.length<1e-4: return
        t.normalize(); x=t.cross(Z if abs(t.z)<.95 else V((1,0,0))).normalized()*w/2; y=t.cross(x).normalized()*h/2
        s.v+=[a-x-y,a+x-y,a+x+y,a-x+y,b-x-y,b+x-y,b+x+y,b-x+y]; i=s.n; s.f+=[(i,i+3,i+2,i+1),(i+4,i+5,i+6,i+7),(i,i+1,i+5,i+4),(i+1,i+2,i+6,i+5),(i+2,i+3,i+7,i+6),(i+3,i,i+4,i+7)]; s.n+=8
    def yap(s,ad,m): print(ad,'kiriş',s.n//8); return orgu(ad,np.array([tuple(q) for q in s.v]),np.array(s.f),m)
def P(a,b,z): return D*a+Y*b+Z*z
def ara(z,T): return float(np.interp(z,[t[0] for t in T],[t[1] for t in T]))
DIS=[(0,62.5),(20,51),(40,42),(57.6,35.0),(80,27.5),(100,22.3),(115.7,19.2),(140,15.0),(170,11.6),(200,9.3),(240,7.0),(276,5.3),(300,4.2)]
AYK=[(0,25.5),(57.6,16.0),(115.7,10.8),(150,9.2),(190,9.6)]
y=Yig()
def kafes(k0,k1,ince,alt=2):   # iki dikme arasında X kafes: k0/k1 = (alt,üst) noktalar
    a0,a1=k0;b0,b1=k1; y.kir(a0,b0,ince*1.5); 
    lrp=lambda s,t:(a0.lerp(b0,s)).lerp(a1.lerp(b1,s),t)
    for i in range(alt):
        for j in range(alt):
            s0,s1,t0,t1=i/alt,(i+1)/alt,j/alt,(j+1)/alt; y.kir(lrp(s0,t0),lrp(s1,t1),ince); y.kir(lrp(s1,t0),lrp(s0,t1),ince)
    for j in range(1,alt): y.kir(lrp(0,j/alt),lrp(1,j/alt),ince*.8)
zs=[2]
while zs[-1]<186: zs.append(zs[-1]+max(4.6,ara(zs[-1],AYK)*.52))
for sa in(-1,1):
    for sb in(-1,1):
        for z0,z1 in zip(zs,zs[1:]):
            K=[]
            for z in(z0,z1):
                o=ara(z,DIS); i=max(o-ara(z,AYK),.0); K.append([P(sa*o,sb*o,z),P(sa*i,sb*o,z),P(sa*i,sb*i,z),P(sa*o,sb*i,z)])
            kal=ara(z0,[(0,1.15),(115,.75),(190,.55)])
            for q in range(4):
                y.kir(K[0][q],K[1][q],kal); kafes((K[0][q],K[1][q]),(K[0][(q+1)%4],K[1][(q+1)%4]),kal*.34,3 if z0<115 else 2)
while zs[-1]<296: zs.append(zs[-1]+max(3.2,ara(zs[-1],DIS)*.75))
for z0,z1 in zip(zs,zs[1:]):
    if z0<185: continue
    k=[[P(a*ara(z,DIS),b*ara(z,DIS),z) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))] for z in(z0,z1)]
    for q in range(4): y.kir(k[0][q],k[1][q],.6); kafes((k[0][q],k[1][q]),(k[0][(q+1)%4],k[1][(q+1)%4]),.2,2)
# kemerler
for e in range(4):
    sgn=1 if e<2 else -1; yz=(lambda a,z,p:P(a,sgn*p,z)) if e%2==0 else (lambda a,z,p:P(sgn*p,a,z)); N=44; on=[]
    for i in range(N+1):
        t=math.pi*i/N; a,z=-math.cos(t)*37,8+math.sin(t)*31; a2,z2=-math.cos(t)*40.5,8+math.sin(t)*35; on.append((yz(a,z,ara(z,DIS)-1),yz(a2,z2,ara(z2,DIS)-1)))
    for (a,b),(c,d_) in zip(on,on[1:]): y.kir(a,c,.8); y.kir(b,d_,.9); y.kir(a,b,.3); y.kir(a,d_,.22); y.kir(b,c,.22)
# platformlar
def plat(z,h,kal,ic,kor=1.3):
    for s in(-1,1):
        for t in(0,1):
            f=(lambda a,b,zz:P(a,b,zz)) if t==0 else (lambda a,b,zz:P(b,a,zz)); mid=(h+ic)/2; y.kir(f(-h,s*mid,z),f(h,s*mid,z),h-ic,kal*.55)
            for zz in(z-kal*1.9,z-kal*.6,z+kal*.5+kor): y.kir(f(-h,s*h,zz),f(h,s*h,zz),.35)
            n_=int(h*2/1.6)
            for i in range(n_):
                a=-h+2*h*i/n_; b=a+2*h/n_; y.kir(f(a,s*h,z-kal*1.9),f(b,s*h,z-kal*.6),.16); y.kir(f(b,s*h,z-kal*1.9),f(a,s*h,z-kal*.6),.16); y.kir(f(a,s*h,z+kal*.5),f(a,s*h,z+kal*.5+kor),.09)
plat(57.6,37.5,2.4,20); plat(62.5,33,.8,22); plat(115.7,21.5,1.9,6); plat(120,18.5,.7,7); plat(276,8.6,1.6,0.5); plat(280.5,6.5,.7,.5)
for a in range(8): y.kir(P(3.4*math.cos(a*.785),3.4*math.sin(a*.785),283),P(1.2*math.cos(a*.785),1.2*math.sin(a*.785),304),.4)
y.kir(P(0,0,300),P(0,0,330),.9); 
for z in range(306,328,4): y.kir(P(-1.6,0,z),P(1.6,0,z),.25); y.kir(P(0,-1.6,z),P(0,1.6,z),.25)
m=mal('demir',(.20,.12,.07),.55,Metallic=.25); n=m.node_tree; bag(n,karis(n,gurultu(n,.35),(.20,.118,.068),(.12,.072,.045)),'Base Color'); y.yap('kule',m)
m=mal('ayaktas',(.55,.49,.40),.9)
for a in(-1,1):
    for b in(-1,1): bpy.ops.mesh.primitive_cube_add(size=1,location=P(a*49.8,b*49.8,1.2)); o=bpy.context.object; o.scale=(29,29,3); o.rotation_euler[2]=math.radians(-45); o.data.materials.append(m)
# salıncak kolu: kulenin tepesinden yana uzanan sarı kafes vinç kolu
y=Yig(); N=26
def kol(i,j): t=i/N; w=3.4*(1-t)+1.5*t; e=OFF+6; return [P(-w,t*e,302-w),P(w,t*e,302-w),P(w,t*e,302+w*.7),P(-w,t*e,302+w*.7)][j]
for i in range(N):
    for j in range(4): y.kir(kol(i,j),kol(i+1,j),.55); y.kir(kol(i,j),kol(i,(j+1)%4),.28); y.kir(kol(i,j),kol(i+1,(j+1)%4),.24); y.kir(kol(i,(j+1)%4),kol(i+1,j),.24)
for s in(-1,1): y.kir(P(s*1.5,OFF,300),P(s*3,0,328),.22); y.kir(P(s*1.5,OFF*.55,301),P(s*3,0,326),.22)
y.kir(P(-3,OFF,300),P(3,OFF,300),1.0); m=mal('sari',(.85,.42,.02),.4); y.yap('kol',m)
# ---------- ağaç / araba / baca: örnekleme ----------
GZ=bpy.data.collections.new('gizli'); S.collection.children.link(GZ); GZ.hide_render=True; GZ.hide_viewport=True
def gizle(o): C.unlink(o) if o.name in C else None; GZ.objects.link(o) if o.name not in GZ.objects else None
yap=mal('yaprak',pur=.75); n=yap.node_tree; oi=n.nodes.new('ShaderNodeObjectInfo'); g1=karis(n,oi.outputs['Random'],(.030,.085,.012),(.085,.135,.022)); bag(n,karis(n,nit(n,'ren'),g1,(.13,.18,.03)),'Base Color'); n.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=0
gov=mal('govde',(.09,.06,.04),.9); AG=[]
import agac as AGC   # yakın: 4 ayrıntılı ağaç, uzak: 3 hafif
b_=n.nodes['Principled BSDF']; b_.inputs['Roughness'].default_value=.5; b_.inputs['Specular IOR Level'].default_value=.35; ts=n.nodes.new('ShaderNodeBsdfTranslucent'); ms=n.nodes.new('ShaderNodeMixShader'); ms.inputs[0].default_value=.38; gc=n.nodes.new('ShaderNodeMix'); gc.data_type='RGBA'; gc.blend_type='MULTIPLY'; gc.inputs[0].default_value=1; gc.inputs[7].default_value=(1.7,1.9,.7,1)
n.links.new(b_.inputs['Base Color'].links[0].from_socket,gc.inputs[6]); n.links.new(gc.outputs[2],ts.inputs[0]); hed=[q.to_socket for q in b_.outputs[0].links]; n.links.new(b_.outputs[0],ms.inputs[1]); n.links.new(ts.outputs[0],ms.inputs[2]); [n.links.new(ms.outputs[0],h_) for h_ in hed]
n=gov.node_tree; bag(n,karis(n,gurultu(n,9),(.085,.065,.045),(.20,.17,.125)),'Base Color')
for k,(ty,bo) in enumerate([(34000,.0125)]*4+[(7000,.026)]*3):
    dv,df,yv,yf,tn=AGC.uret(k+1,ty,bo); v=np.vstack([yv,dv]); me=bpy.data.meshes.new(f'agac{k}'); me.from_pydata(v.tolist(),[],[tuple(q) for q in yf]+[tuple(a+len(yv) for a in q) for q in df]); me.materials.append(yap); me.materials.append(gov); me.polygons.foreach_set('material_index',[0]*len(yf)+[1]*len(df)); at=me.attributes.new('ren','FLOAT','POINT'); at.data.foreach_set('value',np.r_[tn,np.zeros(len(dv))].astype('f4')); me.polygons.foreach_set('use_smooth',[False]*len(yf)+[True]*len(df)); o=bpy.data.objects.new(f'agac{k}',me); C.link(o); AG.append(o)
BM=mal('baca',(.45,.22,.12),.9); by=Yig(); by.kir((-1.4,0,.9),(1.4,0,.9),.55,2.0); [by.kir((i*.5,0,1.8),(i*.5,0,2.5),.26) for i in(-2,-1,0,1,2)]; BAC=by.yap('bacalar',BM)
def ornek(ad,pts,olc,don,nesne):
    me=bpy.data.meshes.new(ad); me.vertices.add(len(pts)); me.vertices.foreach_set('co',np.asarray(pts,'f4').ravel()); me.attributes.new('olc','FLOAT','POINT').data.foreach_set('value',np.asarray(olc,'f4')); me.attributes.new('don','FLOAT','POINT').data.foreach_set('value',np.asarray(don,'f4')); o=bpy.data.objects.new(ad,me); C.link(o)
    g=bpy.data.node_groups.new(ad,'GeometryNodeTree'); g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry'); nn=g.nodes; i=nn.new('NodeGroupInput'); q=nn.new('NodeGroupOutput'); p=nn.new('GeometryNodeInstanceOnPoints'); ob=nn.new('GeometryNodeObjectInfo'); ob.inputs[0].default_value=nesne; ob.inputs['As Instance'].default_value=True
    a=nn.new('GeometryNodeInputNamedAttribute'); a.data_type='FLOAT'; a.inputs[0].default_value='olc'; b=nn.new('GeometryNodeInputNamedAttribute'); b.data_type='FLOAT'; b.inputs[0].default_value='don'; cx=nn.new('ShaderNodeCombineXYZ'); L_=g.links.new; L_(b.outputs[0],cx.inputs[2]); L_(i.outputs[0],p.inputs['Points']); L_(ob.outputs['Geometry'],p.inputs['Instance']); L_(cx.outputs[0],p.inputs['Rotation']); L_(a.outputs[0],p.inputs['Scale']); L_(p.outputs[0],q.inputs[0]); o.modifiers.new('g','NODES').node_group=g
A=np.load(VR+'agac.npy'); pd_=(A[:,0]-A[:,1])*.70711; py_=(A[:,0]+A[:,1])*.70711; A=A[~((abs(pd_)<95)&(abs(py_-82)<9))]; h_=np.hypot(A[:,0]-180,A[:,1]+180); A=A[(h_<1300)|((h_<2400)&(rng.random(len(A))<.35))]; print('ağaç',len(A)); yk=np.hypot(A[:,0]-60,A[:,1]+60)<420; k=np.where(yk,rng.integers(0,4,len(A)),rng.integers(4,7,len(A))); print('yakın ağaç',int(yk.sum()))
for j in range(7): a=A[k==j]; ornek(f'ag{j}',np.c_[a[:,:2],np.zeros(len(a))],a[:,2]*1.1*rng.uniform(.9,1.12,len(a)),rng.uniform(0,6.28,len(a)),AG[j])
A=np.load(VR+'araba.npy'); A=A[np.hypot(A[:,0],A[:,1])<1100]
with bpy.data.libraries.load(R+'arac.blend') as (a_,b2): b2.objects=['m186','m67','m190','m1','m133']
ARC=list(b2.objects); [C.link(o) for o in ARC]
def pusla(m,renk=None,car=None):   # dış modele aynı hava pusu + isteğe bağlı boya rengi
    n=m.node_tree; b=next(q for q in n.nodes if q.type=='BSDF_PRINCIPLED'); ou=next(q for q in n.nodes if q.type=='OUTPUT_MATERIAL')
    if renk:
        oi=n.nodes.new('ShaderNodeObjectInfo'); rp=n.nodes.new('ShaderNodeValToRGB'); E=rp.color_ramp; E.interpolation='CONSTANT'; E.elements[0].color=(.72,.72,.70,1); E.elements[1].position=.24; E.elements[1].color=(.022,.022,.025,1)
        for p_,c_ in((.44,(.20,.21,.225,1)),(.62,(.42,.43,.44,1)),(.76,(.025,.055,.16,1)),(.85,(.30,.018,.015,1)),(.92,(.12,.13,.10,1))): e=E.elements.new(p_); e.color=c_
        n.links.new(oi.outputs['Random'],rp.inputs[0]); s_=rp.outputs[0]
        if car and b.inputs['Base Color'].links:
            x=n.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; n.links.new(b.inputs['Base Color'].links[0].from_socket,x.inputs[6]); g_=n.nodes.new('ShaderNodeVectorMath'); g_.operation='SCALE'; g_.inputs[3].default_value=1.7; n.links.new(s_,g_.inputs[0]); n.links.new(g_.outputs[0],x.inputs[7]); s_=x.outputs[2]
        n.links.new(s_,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.28; b.inputs['Metallic'].default_value=.15; b.inputs['Coat Weight'].default_value=.6
    x=n.nodes.new('ShaderNodeMixShader'); e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1.0,.58,.34,1); e.inputs[1].default_value=.55; c=n.nodes.new('ShaderNodeCameraData'); q=n.nodes.new('ShaderNodeMath'); q.operation='DIVIDE'; q.inputs[1].default_value=-8500; p=n.nodes.new('ShaderNodeMath'); p.operation='EXPONENT'; s=n.nodes.new('ShaderNodeMath'); s.operation='SUBTRACT'; s.inputs[0].default_value=1
    gel=ou.inputs['Surface'].links[0].from_socket; n.links.new(c.outputs['View Distance'],q.inputs[0]); n.links.new(q.outputs[0],p.inputs[0]); n.links.new(p.outputs[0],s.inputs[1]); n.links.new(s.outputs[0],x.inputs[0]); n.links.new(gel,x.inputs[1]); n.links.new(e.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],ou.inputs['Surface'])
for o in ARC:
    for m in o.data.materials: pusla(m,o.name=='m186' or m.name.startswith('body-color'),o.name=='m186')
ARC[2].data.transform(Matrix.Rotation(math.pi,4,'Z'))
tp=rng.choice([0,1,2],len(A),p=[.52,.30,.18]); ob_=[]
for q in rng.permutation(len(A)):
    if len(ob_)>=22: break
    if np.hypot(*(A[q,:2]-(60,-60)))<750 and all(np.hypot(*(A[q,:2]-A[w,:2]))>60 for w in ob_): ob_.append(q)
kal=np.ones(len(A),bool)
for q in ob_: kal&=(np.hypot(A[:,0]-A[q,0],A[:,1]-A[q,1])>9.5)
for j in range(3): a=A[kal&(tp==j)]; ornek(f'ar{j}',np.c_[a[:,:2],np.full(len(a),.03)],np.ones(len(a)),a[:,2],ARC[j])
a=A[ob_]; ornek('otobus',np.c_[a[:,:2],np.full(len(a),.03)],np.ones(len(a)),a[:,2],ARC[3])
se=[]
for q in rng.permutation(len(A)):   # sokak lambaları: yol kenarı, 26 m aralık
    p=A[q,:2]+5.2*np.array([math.sin(A[q,2]),-math.cos(A[q,2])])
    if np.hypot(*(p-(60,-60)))<650 and all(np.hypot(*(p-w))>26 for w in se): se.append(p)
se=np.array(se); ornek('lamba',np.c_[se,np.zeros(len(se))],np.full(len(se),1.35),rng.uniform(0,6,len(se)),ARC[4]); print('araç',len(A),'otobüs',len(ob_),'lamba',len(se))
v,r=cati; t=v[(r>2)&(r<3)]; t=t[np.hypot(t[:,0]-150,t[:,1]+150)<1300]; t=t[rng.random(len(t))<.2]; print('baca',len(t)); ornek('bc',t-np.array([0,0,.2]),rng.uniform(.8,1.2,len(t)),rng.integers(0,4,len(t))*.785+.1,BAC)
cv=[];cr=[]
for _ in range(120):   # çim öbeği: kıvrık yapraklar (1 m boya ölçekli)
    an=rng.uniform(0,6.28); r0=rng.uniform(0,1.9); bx,by=r0*math.cos(an*1.7),r0*math.sin(an*1.7); eg=rng.uniform(.15,.6); hh=rng.uniform(.6,1.1); dx,dy=math.cos(an),math.sin(an); wx,wy=-dy*.035,dx*.035; rr=rng.uniform(0,1)
    for s0,s1 in((0,.5),(.5,1)):
        P0_=[bx+dx*eg*s0*s0,by+dy*eg*s0*s0,hh*s0]; P1_=[bx+dx*eg*s1*s1,by+dy*eg*s1*s1,hh*s1]; w0,w1=1-s0*.3,(1-s1*.95)
        cv+=[(P0_[0]-wx*w0,P0_[1]-wy*w0,P0_[2]),(P0_[0]+wx*w0,P0_[1]+wy*w0,P0_[2]),(P1_[0]+wx*w1,P1_[1]+wy*w1,P1_[2]),(P1_[0]-wx*w1,P1_[1]-wy*w1,P1_[2])]; cr+=[rr]*4
cmm=mal('cimen',pur=.7); n=cmm.node_tree; oi=n.nodes.new('ShaderNodeObjectInfo'); bag(n,karis(n,nit(n,'ren'),karis(n,oi.outputs['Random'],(.030,.085,.012),(.075,.13,.02)),(.15,.19,.045)),'Base Color'); CMN=orgu('cimobek',np.array(cv),np.arange(len(cv)).reshape(-1,4),cmm,np.array(cr)); A=np.load(VR+'cimen.npy'); ornek('cimler',np.c_[A[:,:2],np.zeros(len(A))],A[:,2],rng.uniform(0,6.28,len(A)),CMN)
for o in AG+ARC+[BAC,CMN]: gizle(o)
# uzak şehir (3-11 km): gerçek veri dışı dolgu, pusun içinde
N=52000; ra=np.sqrt(rng.uniform(2900**2,11000**2,N)); th=rng.uniform(0,6.2832,N); bo=rng.uniform(8,26,(N,2)); yk=rng.uniform(9,26,N); uz=rng.random(N)<.004; yk[uz]=rng.uniform(40,110,uz.sum()); f=rng.choice([0,.4,.8,1.2],N)+th*.5; cx,cy=np.cos(f),np.sin(f); kx=np.array([-1,1,1,-1]);ky=np.array([-1,-1,1,1]); v=[]
for z in(0,1): v.append(np.stack([ (ra*np.cos(th))[:,None]+kx*bo[:,:1]*cx[:,None]-ky*bo[:,1:]*cy[:,None],(ra*np.sin(th))[:,None]+kx*bo[:,:1]*cy[:,None]+ky*bo[:,1:]*cx[:,None],np.repeat((yk*z)[:,None],4,1)],2))
v=np.concatenate(v,1); v[:,4:,2]*=1; v=v.reshape(-1,3); i=(np.arange(N)*8)[:,None]; f=np.concatenate([i+np.array(q) for q in((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]); m=mal('uzak',pur=.8); n=m.node_tree; bag(n,karis(n,.45,orto(n),(.38,.31,.24)),'Base Color'); orgu('uzak',v,f,m,np.repeat(rng.random(N),8))
# ---------- ışık ----------
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; n=w.node_tree; b=n.nodes['Background']; b.inputs[1].default_value=.9; e=n.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(R+'ph/qwantani_sunset_puresky.hdr'); c=n.nodes.new('ShaderNodeTexCoord'); p=n.nodes.new('ShaderNodeMapping'); p.name='gok'; n.links.new(c.outputs['Generated'],p.inputs[0]); n.links.new(p.outputs[0],e.inputs[0]); n.links.new(e.outputs[0],b.inputs[0])
im=e.image; W_,H_=im.size; px=np.empty(W_*H_*4,'f4'); im.pixels.foreach_get(px); px=px.reshape(H_,W_,4)[:,:,:3].sum(2); iy,ix=np.unravel_index(px.argmax(),px.shape); hel=math.pi*((iy+.5)/H_-.5); haz=-2*math.pi*((ix+.5)/W_-.5); print('güneş yüksekliği',math.degrees(hel))
AZ=218; p.inputs['Rotation'].default_value[2]=haz-math.radians(90-AZ)
l=bpy.data.lights.new('gunes','SUN'); l.energy=5.0; l.color=(1,.62,.34); l.angle=.012; o=bpy.data.objects.new('gunes',l); C.link(o); az=math.radians(AZ); el=max(hel,math.radians(15)); yon=V((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))); o.rotation_euler=yon.to_track_quat('Z','Y').to_euler()
# ---------- salıncak + binici (koltuk çerçevesi: x sağ, y ileri, z zincir yönü) ----------
K=bpy.data.objects.new('koltuk',None); C.link(K); 
def bagla(o): o.parent=K; return o
def doku(ad,klas,ol,ton=(1,1,1),nor=1.):
    m=mal(ad,pus=False); n=m.node_tree; b=n.nodes['Principled BSDF']; c=n.nodes.new('ShaderNodeTexCoord'); p=n.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value=(ol,)*3; n.links.new(c.outputs['Object'],p.inputs[0]); import os
    def im(f,veri):
        i=n.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'{R}ph/{klas}/{f}.jpg'); i.projection='BOX'; i.projection_blend=.3; i.image.colorspace_settings.name='Non-Color' if veri else 'sRGB'; n.links.new(p.outputs[0],i.inputs[0]); return i.outputs[0]
    x=n.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; n.links.new(im('renk',0),x.inputs[6]); x.inputs[7].default_value=(*ton,1); n.links.new(x.outputs[2],b.inputs['Base Color']); n.links.new(im('puruz',1),b.inputs['Roughness']); q=n.nodes.new('ShaderNodeNormalMap'); q.inputs[0].default_value=nor; n.links.new(im('normal',1),q.inputs[1]); n.links.new(q.outputs[0],b.inputs['Normal']); return m
ah=doku('ahsap','wood_planks',2.2,(.9,.6,.4)); pas=doku('pas','rusty_metal_02',6,(.9,.75,.65)); pas.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.6; kot=doku('kot','denim_fabric',1,(.43,.51,.66),1.3)
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,.05,-.03)); o=bpy.context.object; o.scale=(.74,.30,.045); bpy.ops.object.transform_apply(location=False); q=o.modifiers.new('b','BEVEL'); q.width=.012; q.segments=3; o.data.materials.append(ah); bagla(o)
bpy.ops.mesh.primitive_torus_add(major_radius=.0225,minor_radius=.0066,major_segments=36,minor_segments=12); hal=bpy.context.object; hal.scale=(1,1.75,1); bpy.ops.object.transform_apply(); hal.rotation_euler=(math.pi/2,0,0); bpy.ops.object.transform_apply(); hal.data.materials.append(pas); hal.data.polygons.foreach_set('use_smooth',[True]*len(hal.data.polygons)); ZX=.33
hv=np.array([q.co for q in hal.data.vertices]); hf=np.array([q.vertices[:] for q in hal.data.polygons]); VV=[];FF=[]
for s in(-1,1):
    for i in range(450): VV.append(np.array((hv@np.array(Matrix.Rotation(-(i%2)*math.pi/2-.2*s,3,'Z'))))+(s*ZX,.05,.03+i*.0654)); FF.append(hf+len(hv)*len(FF))
    bpy.ops.mesh.primitive_cylinder_add(radius=.03,depth=FZ.L-29.3,location=(s*ZX,.05,29.3+(FZ.L-29.3)/2)); o=bpy.context.object; o.data.materials.append(pas); bagla(o)
for s in(-1,1): bpy.ops.mesh.primitive_cylinder_add(radius=.16,depth=FZ.L,location=(s*.33,.05,FZ.L/2)); o=bpy.context.object; o.data.materials.append(pas); o.name='uzk'; bagla(o)
zo=orgu('zincir',np.vstack(VV),np.vstack(FF),pas); zo.data.polygons.foreach_set('use_smooth',[True]*len(zo.data.polygons)); bagla(zo)
hal.hide_render=True
# binici: binici.py çıktısı (simülasyonlu kot, örgü kazak, eller)
BD=np.load(R+'binici.npz'); fs=[[int(q) for q in p if q>=0] for p in BD['f']]; me=bpy.data.meshes.new('kotpan'); me.from_pydata(BD['kare'][0].tolist(),[],fs); o=bpy.data.objects.new('kotpan',me); C.link(o); u_=me.uv_layers.new(name='uv'); u_.data.foreach_set('uv',BD['uv'].astype('f4').ravel()); me.polygons.foreach_set('use_smooth',[True]*len(fs)); me.materials.append(kot); bagla(o)
q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2; q=o.modifiers.new('so','SOLIDIFY'); q.thickness=.0035; q.offset=1
n=kot.node_tree; uvn=n.nodes.new('ShaderNodeUVMap'); uvn.uv_map='uv'; n.links.new(uvn.outputs[0],n.nodes['Mapping'].inputs[0]); n.nodes['Mapping'].inputs['Scale'].default_value=(1,1,1)
for q in n.nodes:
    if q.type=='TEX_IMAGE': q.projection='FLAT'
kz2=doku('kazak2','knitted_fleece',3.2,(1.0,.16,.10),1.6); cr=doku('corap2','knitted_fleece',9,(1,1,1),1.); cr.node_tree.nodes['Principled BSDF'].inputs['Base Color'].links and cr.node_tree.links.remove(cr.node_tree.nodes['Principled BSDF'].inputs['Base Color'].links[0]); cr.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.62,.62,.60,1)
t2=bpy.data.materials.new('ten2'); t2.use_nodes=True; n=t2.node_tree; b_=n.nodes['Principled BSDF']; tc=n.nodes.new('ShaderNodeTexCoord'); L_=n.links.new
def gur(sc,det=3,dis=0.): x=n.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=sc; x.inputs['Detail'].default_value=det; x.inputs['Distortion'].default_value=dis; L_(tc.outputs['Object'],x.inputs['Vector']); return x
rr=n.nodes.new('ShaderNodeValToRGB'); e_=rr.color_ramp.elements; e_[0].position=.33; e_[1].position=.68; e_[0].color=(.40,.19,.125,1); e_[1].color=(.54,.30,.21,1); L_(gur(22,6).outputs[0],rr.inputs[0]); L_(rr.outputs[0],b_.inputs['Base Color']); b_.inputs['Roughness'].default_value=.45; b_.inputs['Subsurface Weight'].default_value=.12; b_.inputs['Subsurface Scale'].default_value=.008
d1=n.nodes.new('ShaderNodeBump'); d1.inputs['Distance'].default_value=.0022; d1.inputs['Strength'].default_value=.7; L_(gur(130,4,1.4).outputs[0],d1.inputs['Height']); d2=n.nodes.new('ShaderNodeBump'); d2.inputs['Distance'].default_value=.0003; d2.inputs['Strength'].default_value=.5; L_(gur(700,2).outputs[0],d2.inputs['Height']); L_(d1.outputs[0],d2.inputs['Normal']); L_(d2.outputs[0],b_.inputs['Normal'])
with bpy.data.libraries.load(R+'binici.blend') as (a_,b2): b2.objects=[x for x in a_.objects if x.startswith('bn_')]
for o in b2.objects:
    C.link(o); o.data.materials.clear(); o.data.materials.append({'bn_el':t2,'bn_kazak':kz2,'bn_bilek':cr}[o.name]); bagla(o)
    if o.name=='bn_kazak':   # etek: kotun içinde/altında kalan kumaşı kes, belde kotun üstüne otursun
        import bmesh; from mathutils.bvhtree import BVHTree; X0=[V(p) for p in BD['kare'].mean(0)]; bv=BVHTree.FromPolygons(X0,fs); bm=bmesh.new(); bm.from_mesh(o.data); nk=V((0,1,-1)).normalized(); dz=V((0,-.075,.165))
        g_=[q for q in list(bm.verts)+list(bm.edges)+list(bm.faces) if all(abs(v.co.x)<.30 and v.co.z<.34 for v in ([q] if isinstance(q,bmesh.types.BMVert) else q.verts))]; bmesh.ops.bisect_plane(bm,geom=g_,plane_co=dz,plane_no=nk,clear_outer=True); bmesh.ops.remove_doubles(bm,verts=[v for v in bm.verts if v.is_boundary and abs((v.co-dz).dot(nk))<.004],dist=.006); bm.verts.ensure_lookup_table()
        sil=[v for v in bm.verts if v.is_boundary and abs((v.co-dz).dot(nk))<.004]
        for _ in range(3):
            for v in bm.verts:
                if v.co.z<.34:
                    p,nr,_d,ds=bv.find_nearest(v.co); ic=(v.co-p).dot(nr)
                    if ic<.016: v.co=p+nr*.016
            kom={v:[e.other_vert(v) for e in v.link_edges if e.is_boundary] for v in sil}
            for _s in range(14):
                yn={v:v.co*.4+(a[0].co+a[1].co)*.3 for v,a in kom.items() if len(a)==2}
                for v,c_ in yn.items(): v.co=c_
            bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary and v.co.z<.30],factor=.4,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        # lastik bant: kenar boyunca düzgün örgü fitil
        sil=[v for v in sil if v.is_valid]; mk=sum((v.co for v in sil),V())/len(sil); e2=nk.cross(V((1,0,0))); ac=lambda v:math.atan2((v.co-mk).dot(e2),(v.co-mk).x); KV={}
        for v in sil: KV.setdefault(int((ac(v)+math.pi)/6.2832*36),[]).append(v)
        yol=[max(KV[q],key=lambda v:(v.co-mk).length) for q in sorted(KV)]
        Q=np.array([v.co[:] for v in yol]); n_=160; u=np.linspace(0,len(Q),n_,endpoint=False); Q=np.stack([np.interp(u,np.arange(len(Q)+1),np.r_[Q[:,i],Q[:1,i]]) for i in range(3)],1)
        for _ in range(25): Q=.5*Q+.25*(np.roll(Q,1,0)+np.roll(Q,-1,0))
        for i in range(n_):
            p,nr,_d,ds=bv.find_nearest(V(Q[i])); ic=(V(Q[i])-p).dot(nr); Q[i]+=np.array(nr)*max(0,.014-ic)
        for _ in range(8): Q=.5*Q+.25*(np.roll(Q,1,0)+np.roll(Q,-1,0))
        from mathutils.kdtree import KDTree as KD_   # kazağın kenarını bandın ortasına dik: arada boşluk kalmaz
        kq=KD_(n_); [kq.insert(q,i) for i,q in enumerate(Q)]; kq.balance(); sl=[v for v in bm.verts if v.is_boundary and v.co.z<.34 and abs(v.co.x)<.30]; dl=[kq.find(v.co)[0]-v.co for v in sl]; ks=KD_(len(sl)); [ks.insert(v.co,i) for i,v in enumerate(sl)]; ks.balance(); yeni={}
        for v in bm.verts:
            if v.co.z<.36 and abs(v.co.x)<.30:
                rr=ks.find_n(v.co,6); dm=rr[0][2]
                if dm<.09: ww=[1/(r_[2]+.002)**2 for r_ in rr]; u_=1-dm/.09; yeni[v]=v.co+sum((dl[r_[1]]*w_ for r_,w_ in zip(rr,ww)),V())/sum(ww)*(u_*u_*(3-2*u_))
        for v,c_ in yeni.items(): v.co=c_
        for v,d in zip(sl,[kq.find(v.co)[0] for v in sl]): v.co=d
        print('dikiş en çok',round(max(d.length for d in dl)*1000,1),'mm')
        VT=[];FT=[]; mer=Q.mean(0)
        for i in range(n_):
            t_=Q[(i+1)%n_]-Q[i-1]; t_/=np.linalg.norm(t_); a_=Q[i]-mer; a_-=t_*a_.dot(t_); a_/=np.linalg.norm(a_); b__=np.cross(t_,a_)
            for j in range(10): w_=6.2832*j/10; VT.append((Q[i]+a_*math.cos(w_)*.018+b__*math.sin(w_)*.033).tolist()); FT.append((i*10+j,i*10+(j+1)%10,((i+1)%n_)*10+(j+1)%10,((i+1)%n_)*10+j))
        o2=bpy.data.meshes.new('bant'); o2.from_pydata(VT,[],FT); o2.polygons.foreach_set('use_smooth',[True]*len(FT)); o2.materials.append(kz2); o2=bpy.data.objects.new('bn_bant',o2); C.link(o2); bagla(o2)
        bm.to_mesh(o.data); bm.free(); print('etek',len(sil),len(yol),[round(x,3) for x in mk])
    if o.name=='bn_kazak':   # yaka içi: boyun/göğüs teni (siyah delik görünmesin)
        import bmesh; o.data.materials.append(t2); bm=bmesh.new(); bm.from_mesh(o.data); kn=[e for e in bm.edges if e.is_boundary and abs(e.verts[0].co.x)<.16 and e.verts[0].co.z>.45]; r_=bmesh.ops.holes_fill(bm,edges=kn,sides=0); print('yaka',len(kn),len(r_['faces']))
        q=bmesh.ops.inset_region(bm,faces=r_['faces'],thickness=.012,depth=-.012); p_=bmesh.ops.poke(bm,faces=r_['faces'],offset=.03)
        for f_ in p_['faces']+q['faces']: f_.material_index=1; f_.smooth=True
        bm.to_mesh(o.data); bm.free()
def elip(y_,z_,a,b,c,mt,x=0,rx=0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=1,location=(x,y_,z_),rotation=(rx,0,0)); o=bpy.context.object; o.scale=(a,b,c); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.materials.append(mt); o.name='dis'; bagla(o)
trn=mal('mont2',(.80,.16,.02),.7,pus=False); ten=mal('ten',(.55,.33,.22),.5,pus=False); sac=mal('sac',(.05,.03,.02),.6,pus=False)
elip(-.33,.36,.185,.13,.30,trn); elip(-.34,.56,.21,.11,.12,trn); elip(-.33,.80,.078,.095,.115,ten); elip(-.36,.83,.088,.10,.11,sac)
for s in(-1,1): elip(-.20,.55,.05,.19,.055,trn,s*.25,.25); elip(.00,.60,.042,.05,.05,ten,s*.33)
# ayakkabı (Shopify, CC BY 4.0)
once=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=R+'repo/ayakkabi.glb'); yn=[o for o in bpy.data.objects if o not in once]; me=[o for o in yn if o.type=='MESH']; print('ayakkabı',[(o.name,[round(x,3) for x in o.dimensions],[round(x,2) for x in (o.matrix_world@V(o.bound_box[0]))]) for o in me])
for o in me: o.data.transform(o.matrix_world); o.parent=None; o.matrix_world=Matrix()
bb=np.array([q.co for o in me for q in o.data.vertices]); lo,hi=bb.min(0),bb.max(0); print('kutu',lo,hi); uz_=int(np.argmax(hi-lo)); ol=.30/(hi-lo)[uz_]
for o in me: o.data.transform(Matrix.Translation(-V((lo+hi)/2))); o.data.transform(Matrix.Scale(ol,4)); o['uz']=uz_
for o in [q for q in yn if q.type!='MESH']: bpy.data.objects.remove(o)
for s in(-1,1):
    for o in me:
        k=o.copy(); C.link(k) if k.name not in C else None; k.scale=(1,1 if s>0 else -1,1); k.name='ayk'; k.rotation_mode='XYZ'; k.location=(s*.146,.945,-.10); k.rotation_euler=(Matrix.Rotation(math.radians(38),3,'X')@Matrix.Rotation(math.radians(90-4*s),3,'Z')).to_euler(); k['yan']=s; bagla(k)
for o in me: bpy.data.objects.remove(o)
cam=bpy.data.cameras.new('c'); kam=bpy.data.objects.new('kam',cam); C.link(kam); S.camera=kam; cam.sensor_fit='VERTICAL'; cam.clip_start=.02; cam.clip_end=40000
bpy.ops.wm.save_as_mainfile(filepath=R+'sahne.blend'); print('KURULDU',len(bpy.data.objects))
