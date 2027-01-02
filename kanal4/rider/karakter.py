"""The Rider: aynalı kask + sarı ördek, salıncaktaki binicinin üstüne. kur(K) -> nesneler (koltuk K'ye bağlı). Yerel eksen: x sağ, y ileri, z yukarı (m)."""
import bpy,math,bmesh,numpy as np
from mathutils import Vector as V,Matrix as M
def mal(ad,renk,rough=.4,met=0.,coat=0.,sss=0.):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=met; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.06
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.02,.012,.004)
    return m
def nes(ad,v,f,m,ust,mi=None):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(map(float,x)) for x in v],[],[tuple(map(int,q)) for q in f]); [me.materials.append(q) for q in (m if isinstance(m,list) else [m])]
    if mi is not None: me.polygons.foreach_set('material_index',mi)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); o.parent=ust; return o
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def kask(ust,yer=(0,-.135,.80),egim=0.):
    """Tam yüz kaskı: küre ızgarası; yüksekliğe göre biçim, çene çıkıntısı, vizör penceresi içe oyuk."""
    nu,nv=900,600; az=np.linspace(-math.pi,math.pi,nu,endpoint=False); el=np.linspace(-1.02,math.pi/2,nv); A,E=np.meshgrid(az,el)   # az 0 = ileri
    cx,cy,cz=np.sin(A)*np.cos(E),np.cos(A)*np.cos(E),np.sin(E); on=ss(.2,.95,cy); alt=ss(.05,-.75,np.sin(E)*-1*-1) if 0 else ss(-.05,-.7,-(-cz))
    alt=np.clip(-cz,0,1); X=.128*cx*(1+.03*alt); Yy=.158*cy+.030*np.clip(cy,0,1)*ss(.05,.55,alt)-.0*alt; Zz=.150*cz; Zz=np.where(cz<0,Zz*1.0,Zz)
    # vizör penceresi
    w=1.30; ust_=.50-.10*(A/w)**2; al_=-.26+.16*np.abs(A/w)**2.2; ic=np.minimum.reduce([(w-np.abs(A))*1.0,ust_-E,E-al_]); d=ss(0,.05,ic); k=1-.035*d; kab=.010*np.exp(-((ic+.035)/.03)**2); P=np.stack([X,Yy,Zz],-1); n=P/np.linalg.norm(P,axis=-1,keepdims=True); S=P*k[...,None]+n*kab[...,None]
    v=S.reshape(-1,3); f=[];mi=[]
    cizgi=(np.abs(cx)<.20)
    for j in range(nv-1):
        for i in range(nu):
            i2=(i+1)%nu; f.append((j*nu+i,j*nu+i2,(j+1)*nu+i2,(j+1)*nu+i)); q=ic[j,i]; mi.append(2 if q>.02 else 3 if q>-.018 else 1 if .060<abs(cx[j,i])<.19 and E[j,i]>.5 or (.060<abs(cx[j,i])<.19 and cy[j,i]<0) else 0)
    kabuk=mal('rd_kabuk',(.80,.75,.66),.28,0,.9); kirm=mal('rd_kirmizi',(.62,.022,.015),.28,0,.9); viz=mal('rd_vizor',(.95,.80,.52),.035,1.); lastik=mal('rd_lastik',(.012,.012,.013),.55)
    o=nes('rd_kask',v,f,[kabuk,kirm,viz,lastik],ust,mi); o.location=yer; o.rotation_euler=(egim,0,0); md=o.modifiers.new('k','SOLIDIFY'); md.thickness=.006; md.offset=-1
    b=nes('rd_boyun',*silindir(.066,.085,.0,-.16,40),lastik,ust); b.location=V(yer)+V((0,-.02,-.04)); return o
def silindir(r0,r1,z0,z1,n):
    v=[];f=[]
    for k in range(9):
        t=k/8; r=r0+(r1-r0)*t+.004*math.sin(t*26); v+=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z0+(z1-z0)*t) for i in range(n)]
    for k in range(8): f+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
    return v,f
def ordek(ust,yer,boy=.11,don=0.,yat=0.):
    """Klasik banyo ördeği (kendi çizimimiz): küreler birleşir, voxel + yumuşatma."""
    sc=bpy.context.scene; bos=bpy.data.objects.new('rd_ordek',None); sc.collection.objects.link(bos); bos.parent=ust; bos.location=yer; bos.rotation_euler=(yat,0,don); bos.scale=(boy,)*3
    bm=bmesh.new()
    def top(c,s,r=(0,0,0)): bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=32,radius=1,matrix=M.Translation(c)@__import__('mathutils').Euler(r).to_matrix().to_4x4()@M.Diagonal((*s,1)))
    top((0,0,.30),(.40,.52,.30)); top((0,-.42,.43),(.20,.26,.13),(-.75,0,0)); top((0,.26,.56),(.20,.20,.24)); top((0,.28,.82),(.285,.29,.275))
    for s in(1,-1): top((s*.36,-.06,.36),(.10,.30,.17),(-.25,0,s*.12))
    me=bpy.data.meshes.new('o'); bm.to_mesh(me); bm.free(); g=bpy.data.objects.new('rd_ordek_govde',me); sc.collection.objects.link(g); g.parent=bos; me.materials.append(mal('rd_sari',(.95,.56,.004),.28,0,.6))
    q=g.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=.016; q.use_smooth_shade=True; q=g.modifiers.new('s','SMOOTH'); q.factor=.5; q.iterations=14
    bm=bmesh.new(); top((0,.585,.775),(.155,.17,.040),(.16,0,0)); top((0,.565,.735),(.125,.13,.030),(-.10,0,0)); me=bpy.data.meshes.new('g'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); a=bpy.data.objects.new('rd_gaga',me); sc.collection.objects.link(a); a.parent=bos; me.materials.append(mal('rd_turuncu',(.85,.14,.008),.30,0,.5))
    bm=bmesh.new(); [top((s*.135,.505,.895),(.050,.040,.064),(0,0,-s*.25)) for s in(1,-1)]; me=bpy.data.meshes.new('z'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); a=bpy.data.objects.new('rd_goz',me); sc.collection.objects.link(a); a.parent=bos; me.materials.append(mal('rd_goz',(.004,.004,.005),.08,0,1.))
    return bos
