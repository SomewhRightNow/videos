# ball1 3D kiti (Blender 5.2 headless, CPU). Zaman: saniye; sahne RFPS kare/sn cizilir, ara.py hareket vektorleriyle 24 fps'e cikarir + hareket bulanikligi ekler.
import bpy, math, random, sys, os
import numpy as np
from mathutils import Vector as V, Matrix as M
PH='/dev/shm/ball/ph'; RF=int(os.environ.get('RF','8'))
def basla(hdri,guc=1.,rot=0.,zemin=None,arka=1.,doy=1.):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.fps=RF
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']
    if hdri:
        e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(f'{PH}/{hdri}.hdr'); tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(rot)); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=guc
        if doy!=1.: hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=doy; nt.links.new(e.outputs[0],hs.inputs['Color']); mu=nt.nodes.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1.; nt.links.new(hs.outputs[0],mu.inputs[6]); mu.inputs[7].default_value=(1.12,.97,.78,1); nt.links.new(mu.outputs[2],bg.inputs[0])
        if arka!=1.:                                          # kameranin gordugu arka plan isiktan ayri karartilir
            b2=nt.nodes.new('ShaderNodeBackground'); nt.links.new(bg.inputs[0].links[0].from_socket,b2.inputs[0]); b2.inputs[1].default_value=guc*arka; lp=nt.nodes.new('ShaderNodeLightPath'); mx=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]); nt.links.new(bg.outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['World Output'].inputs[0])
    else: bg.inputs[0].default_value=(*(zemin or (.004,.006,.010)),1); bg.inputs[1].default_value=guc
    return s
def bs(m): return next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
def duz(ad,renk,puruz=.5,**k):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=bs(m); b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=puruz
    for q,v in k.items(): b.inputs[q.replace('_',' ')].default_value=v
    return m
def pbr(ad,tex,olcek=1.,ton=(1,1,1),kar=1.,nor=1.,puruz=None,kir=0.,uv='uv',gri=False):
    """Poly Haven dokusu + ton carpani + kir lekesi. uv='uv' ya da 'obj' (kutu izdusum)"""
    m=bpy.data.materials.new(ad); m.use_nodes=True; nt=m.node_tree; b=bs(m); N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(olcek,)*3; L(tc.outputs['UV' if uv=='uv' else 'Object'],mp.inputs[0])
    def im(f,renk):
        t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{PH}/{tex}/{f}.jpg',check_existing=True); t.image.colorspace_settings.name='sRGB' if renk else 'Non-Color'; L(mp.outputs[0],t.inputs[0])
        if uv!='uv': t.projection='BOX'; t.projection_blend=.25
        return t
    c=im('renk',1); src=c.outputs[0]
    if gri: h=N('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=0.; L(src,h.inputs['Color']); src=h.outputs[0]
    mu=N('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1.; L(src,mu.inputs[6]); mu.inputs[7].default_value=(*ton,1); src=mu.outputs[2]
    if kir:
        no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=3.1; no.inputs['Detail'].default_value=4; no.inputs['Roughness'].default_value=.62; L(tc.outputs['Object'],no.inputs['Vector']); r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.62; r.color_ramp.elements[0].color=(1-kir,1-kir*1.12,1-kir*1.3,1); r.color_ramp.elements[1].color=(1,1,1,1); L(no.outputs[0],r.inputs[0]); m2=N('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=1.; L(src,m2.inputs[6]); L(r.outputs[0],m2.inputs[7]); src=m2.outputs[2]
    L(src,b.inputs['Base Color']); nm=N('ShaderNodeNormalMap'); nm.inputs[0].default_value=nor; n=im('normal',0); L(n.outputs[0],nm.inputs[1]); L(nm.outputs[0],b.inputs['Normal'])
    if puruz is None: L(im('puruz',0).outputs[0],b.inputs['Roughness'])
    else: b.inputs['Roughness'].default_value=puruz
    return m
def mesh(ad,vs,fs,mats,uv=None,mi=None,par=None,smooth=True):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(x) for x in vs],[],fs); 
    for m in mats: me.materials.append(m)
    if uv is not None:
        l=me.uv_layers.new(name='uv'); ix=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',ix); l.data.foreach_set('uv',np.asarray(uv,np.float32)[ix].ravel())
    if mi is not None: me.polygons.foreach_set('material_index',np.asarray(mi,np.int32))
    if smooth: me.shade_smooth()
    me.update(); o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); o.parent=par; return o
# ---- 32 parcali top geometrisi
def ikosa():
    import bmesh
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1); bmesh.ops.bevel(bm,geom=bm.verts[:],offset=100/3,offset_type='PERCENT',affect='VERTICES',segments=1); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-3); bm.normal_update(); F=[]
    for f in bm.faces:
        P=[v.co.normalized() for v in f.verts]; c=sum(P,V())/len(P)
        if (P[1]-P[0]).cross(P[2]-P[1]).dot(c)<0: P=P[::-1]
        F.append([V(p) for p in P])
    return F
YUZ=ikosa()
def merkez(f): return (sum(f,V())/len(f)).normalized()
def yon_yuz(yon,n=6): return max((i for i,f in enumerate(YUZ) if len(f)==n),key=lambda i:merkez(YUZ[i]).dot(V(yon).normalized()))
def kenarlar():
    E={}
    for i,f in enumerate(YUZ):
        for a in range(len(f)):
            p,q=f[a],f[(a+1)%len(f)]; k=tuple(sorted((tuple(round(x,3) for x in p),tuple(round(x,3) for x in q)))); E.setdefault(k,[p,q,[]])[2].append(i)
    return list(E.values())
KEN=kenarlar()
def panel(i,mat,ic,K=30,derin=.062,kal=.028,par=None,duzluk=0.,yuv=.20,ters=False):
    """tek deri parca: kenarlari yuvarlanip dikise dalar (kapali topta ip gorunmez). duzluk=1 -> masada duz parca (yerel eksende)"""
    P=YUZ[i]; n=len(P); c=sum(P,V())/n; cn=c.normalized(); ex=(P[0]-c).normalized(); ey=cn.cross(ex); Vs=[];U=[];ix={};Fc=[]
    key=lambda p:tuple(round(x,5) for x in p)
    def pt(p,t):
        e=max(0,(t-(1-yuv))/yuv); d=p-c; u,v=d.dot(ex),d.dot(ey); q=p.normalized()*(1-derin*e**2.6)
        if duzluk: q=q.lerp(cn+ex*u*1.03+ey*v*1.03-cn*(derin*.5*e**2.6),duzluk)
        return q,(u*.5+.5+i*.37,v*.5+.5+i*.61)
    def g(r,j,A,B): return ix[key(c.lerp(A.lerp(B,j/r if r else 0),r/K))]
    for a in range(n):
        A,B=P[a],P[(a+1)%n]
        for r in range(K+1):
            t=(r/K)
            for j in range(r+1):
                p=c.lerp(A.lerp(B,j/r if r else 0),t); k=key(p)
                if k not in ix: ix[k]=len(Vs); q,u=pt(p,t); Vs.append(q); U.append(u)
        for r in range(K):
            for j in range(r+1):
                Fc.append((g(r,j,A,B),g(r+1,j,A,B),g(r+1,j+1,A,B)))
                if j<r: Fc.append((g(r,j,A,B),g(r+1,j+1,A,B),g(r,j+1,A,B)))
    o=mesh(f'p{i}',Vs,Fc,[mat,ic],U,par=par); so=o.modifiers.new('k','SOLIDIFY'); so.thickness=kal; so.offset=-1; so.material_offset=1; so.material_offset_rim=1; so.use_even_offset=False; o['yuz']=i; return o
def boru(P,r,n=8,kapa=True):
    """nokta listesi -> tup koseleri (paralel tasima)"""
    P=[V(p) for p in P]; m=len(P); vs=[];fs=[]; T=[(P[min(i+1,m-1)]-P[max(i-1,0)]).normalized() for i in range(m)]; a=T[0].orthogonal().normalized(); R=r if callable(r) else (lambda t:r)
    for i in range(m):
        a=(a-T[i]*a.dot(T[i])).normalized(); b=T[i].cross(a); rr=R(i/(m-1))
        for k in range(n): w=2*math.pi*k/n; vs.append(P[i]+(a*math.cos(w)+b*math.sin(w))*rr)
    for i in range(m-1):
        for k in range(n): fs.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    if kapa: fs+= [tuple(range(n))[::-1],tuple((m-1)*n+k for k in range(n))]
    return vs,fs
def ip_mal():
    """bukumlu ip: UV.x = ip boyu, UV.y = cevre; lif cizgileri ip boyunca"""
    m=bpy.data.materials.new('ipm'); m.use_nodes=True; nt=m.node_tree; b=bs(m); N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(5.,42.,1.); L(tc.outputs['UV'],mp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.; n.inputs['Detail'].default_value=5; L(mp.outputs[0],n.inputs['Vector'])
    c=N('ShaderNodeValToRGB'); c.color_ramp.elements[0].position=.30; c.color_ramp.elements[0].color=(.40,.32,.22,1); c.color_ramp.elements[1].position=.62; c.color_ramp.elements[1].color=(.86,.79,.66,1); L(n.outputs[0],c.inputs[0]); L(c.outputs[0],b.inputs['Base Color']); bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.55; bu.inputs['Distance'].default_value=.004; L(n.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.62; b.inputs['Sheen Weight'].default_value=.35; return m
class Halat:
    """3 kat bukumlu, tuylu ip. F(u)->kontrol noktalari; malzeme korunur: capa ('bas','orta','son') noktasindan disari dogru sabit adimla ornekler, ip cekilince kayar"""
    def __init__(s,F,r=.021,capa='orta',n=18,tuy=46,tohum=1,ornek=12,ad=8):
        s.F,s.r,s.n,s.ad=F,r,n,ad; s.ds=r*.62; L=max(s.boy(egri(F(i/ornek),ad)) for i in range(ornek+1)); s.N=N=max(8,int(L/s.ds)+2); s.c={'bas':0,'orta':N//2,'son':N-1}[capa]; s.capa=capa; R=random.Random(tohum); s.ph=2*math.pi*s.ds/(r*9.5)
        s.w=[(q*2*math.pi/n)-math.pi/3 for q in range(n+1)]; s.rr=[r*(.80+.27*abs(math.cos(1.5*w))**.75) for w in s.w]; K=int(L*tuy); s.t=[(R.randrange(1,N-1),R.uniform(0,6.283),(.35+1.0*R.random()**2)*r,R.uniform(-1.2,1.2),R.uniform(-1.2,1.2)) for _ in range(K)]
        m=n+1; f=[(i*m+q,i*m+q+1,(i+1)*m+q+1,(i+1)*m+q) for i in range(N-1) for q in range(n)]+[tuple(range(n))[::-1],tuple((N-1)*m+q for q in range(n))]; b=N*m
        for q in range(K): o=b+q*5; f+=[(o,o+1,o+3,o+2),(o+2,o+3,o+4)]
        s.fs=f; s.uv=[(i*s.ds,q/n) for i in range(N) for q in range(m)]+[(s.t[q][0]*s.ds,.5) for q in range(K) for _ in range(5)]
    def boy(s,P): return sum((b-a).length for a,b in zip(P,P[1:]))
    def __call__(s,u):
        P=np.asarray([tuple(p) for p in egri(s.F(u),s.ad)]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)+1e-9)]; L=d[-1]; o={'bas':0.,'orta':L/2,'son':L}[s.capa]; q=o+(np.arange(s.N)-s.c)*s.ds; ic=(q>0)&(q<L); q=np.clip(q,0,L); h=min(s.ds,L/4); g=lambda x:np.stack([np.interp(x,d,P[:,j]) for j in range(3)],1); C=g(q); T=g(np.clip(q+h,0,L))-g(np.clip(q-h,0,L)); T/=np.linalg.norm(T,axis=1)[:,None]+1e-12
        T_=[V(t) for t in T]; A=[None]*s.N; a=V((.31,.87,.38)); a=(a-T_[s.c]*a.dot(T_[s.c])).normalized(); A[s.c]=a
        for R in (range(s.c+1,s.N),range(s.c-1,-1,-1)):
            a=A[s.c]
            for i in R: a=(a-T_[i]*a.dot(T_[i])).normalized(); A[i]=a
        A=np.asarray([tuple(a) for a in A]); B=np.cross(T,A); W=np.asarray(s.w)[None]+((np.arange(s.N)-s.c)*s.ph)[:,None]; rr=np.asarray(s.rr)[None]; k_=np.arange(s.N); i_=np.flatnonzero(ic); rr=rr*((k_>=i_[0]-1)&(k_<=i_[-1]+1) if len(i_) else np.ones(s.N))[:,None]; X=C[:,None]+(A[:,None]*np.cos(W)[...,None]+B[:,None]*np.sin(W)[...,None])*rr[...,None]; V_=[X.reshape(-1,3)]
        if s.t:
            i=np.asarray([t[0] for t in s.t]); w,l,e,y=(np.asarray([t[j] for t in s.t]) for j in (1,2,3,4)); l=l*ic[i]; dn=A[i]*np.cos(w)[:,None]+B[i]*np.sin(w)[:,None]; yan=-A[i]*np.sin(w)[:,None]+B[i]*np.cos(w)[:,None]; k0=C[i]+dn*s.r*.9; k1=k0+(dn*.8+T[i]*e[:,None]*.6+yan*y[:,None]*.4)*l[:,None]*.6; k2=k1+(dn*.35+T[i]*e[:,None]*.8+yan*y[:,None]*.8)*l[:,None]*.7; g_=yan*(s.r*.028*ic[i])[:,None]; V_.append(np.stack([k0-g_,k0+g_,k1-g_*.8,k1+g_*.8,k2],1).reshape(-1,3))
        return np.concatenate(V_)
def egri(P,adim=10):
    """Catmull-Rom"""
    P=[V(p) for p in P]; Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for k in range(adim): t=k/adim; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-1]]
def topla(ad,L,mat,par=None):
    """cok sayida (vs,fs) -> tek mesh"""
    vs=[];fs=[]
    for v,f in L: b=len(vs); vs+=v; fs+=[tuple(x+b for x in q) for q in f]
    return mesh(ad,vs,fs,[mat],par=par)
def dikisler(ip,flap,par=None,disari=1,n=7,boy=.055,atla=(),kir=.0,ayri=None):
    """dikis payi (iki deri dudak) + kenar basina 7 cift dikis + kose dikisi. disari=1: ters cevrilmis top (dikis disarida), -1: topun ici"""
    T=[];fv=[];ff=[];AY=[]; tab=0. if disari>0 else .055
    for ke,(p,q,yz) in enumerate(KEN):
        if set(yz)&set(atla): continue
        mid=((p+q)/2).normalized(); side=mid.cross(q-p).normalized(); S=14
        for sg in (-1,1):
            b=len(fv)
            for s in range(S+1):
                u=s/S; x=p.lerp(q,u).normalized(); w=.004*math.sin(u*17+sg)+.003*random.random(); uc=min(1,min(u,1-u)*9+.35)
                for h,o in ((0,.030),(.45,.013),(1,.010+.010*random.random()),(1,-.0)): fv.append(x*(1-tab+disari*boy*h*uc)+side*sg*(o+w*h+(.006 if h==1 and o<=0 else 0)))
            for s in range(S):
                for k in range(3): a=b+s*4+k; ff.append((a,a+1,a+5,a+4) if sg>0 else (a,a+4,a+5,a+1))
        for j in range(n):
            u=(j+.62)/(n+.24); x=p.lerp(q,u).normalized(); d=(q-p).normalized(); h=1-tab+disari*boy*.55; T0=len(T)
            for z in (-.0105,.0105): a=x*h+d*z; T.append(boru(egri([a-side*.017,a-side*.019+x*disari*.004,a+x*disari*boy*.62,a+side*.019+x*disari*.004,a+side*.017],5),.0036,6))
            T.append(boru(egri([x*h-side*.019-d*.0105,x*h-side*.0215,x*h-side*.019+d*.0105],4),.0036,6)); T.append(boru(egri([x*h+side*.019-d*.0105,x*h+side*.0215,x*h+side*.019+d*.0105],4),.0036,6))
            if ayri and ke in ayri: AY.append((ke,j,T[T0:])); del T[T0:]
    a=mesh('pay',fv,ff,[flap],[(v.x*2.2+v.z,v.y*2.2-v.z) for v in fv],par=par); so=a.modifiers.new('k','SOLIDIFY'); so.thickness=.007; r=topla('ipler',T,ip,par); return (a,r,AY) if ayri else (a,r)
def alan(yer,hedef,guc,boy,renk):
    l=bpy.data.lights.new('l','AREA'); l.energy=guc; l.size=boy; l.color=renk; o=bpy.data.objects.new('l',l); o.location=yer; o.rotation_euler=(V(hedef)-V(yer)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def spot(yer,hedef,guc,aci,renk,boy=.15):
    l=bpy.data.lights.new('s','SPOT'); l.energy=guc; l.spot_size=math.radians(aci); l.spot_blend=.7; l.shadow_soft_size=boy; l.color=renk; o=bpy.data.objects.new('s',l); o.location=yer; o.rotation_euler=(V(hedef)-V(yer)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def masa(tex='wood_table_worn',z=-1.,olcek=.16,ton=(1,1,1),boy=14.):
    m=pbr('masa',tex,1.,ton); return mesh('masa',[(-boy,-boy,z),(boy,-boy,z),(boy,boy,z),(-boy,boy,z)],[(0,1,2,3)],[m],[(x*olcek,y*olcek) for x,y in ((-boy,-boy),(boy,-boy),(boy,boy),(-boy,boy))])
def model(ad,yer=(0,0,0),olcek=1.,rot=(0,0,0)):
    once=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{PH}/{ad}/{ad}.gltf'); y=[o for o in bpy.data.objects if o not in once]; e=bpy.data.objects.new(ad,None); bpy.context.scene.collection.objects.link(e)
    for o in y:
        if o.parent is None: o.parent=e
    e.location=yer; e.scale=(olcek,)*3; e.rotation_euler=[math.radians(a) for a in rot]; return e
def toz(n=160,kutu=((-3,3),(-4,2),(-1,2)),r=.0045,sur=.10,guc=1.6,renk=(1,.86,.66),T=10,tohum=1):
    """havada suzulen toz: kucuk isiyan kureler. Film icin KAPALI: ara kare hesabinda yirtiliyor -> toz film.py icinde 2B parcacik olarak eklenir (TOZ=1 acar)"""
    if os.environ.get('TOZ')!='1': return
    R=random.Random(tohum); m=duz('toz',renk,1.,Emission_Strength=guc); bs(m).inputs['Emission Color'].default_value=(*renk,1); m.cycles.emission_sampling='NONE'; me=mesh('tz',*kure(r,6,4),[m]).data; bpy.data.objects.remove(bpy.data.objects['tz'])
    for i in range(n):
        o=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(o); a=V([R.uniform(*k) for k in kutu]); d=V((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-.5,.9)))*sur*T/10; o.scale=(R.uniform(.4,1.5),)*3; kf(o,'location',[(0,a),(T,a+d)],'LINEAR')
def kure(r=1,a=32,b=16):
    vs=[(0,0,r)];fs=[]
    for i in range(1,b):
        for j in range(a): t=math.pi*i/b; p=2*math.pi*j/a; vs.append((r*math.sin(t)*math.cos(p),r*math.sin(t)*math.sin(p),r*math.cos(t)))
    vs.append((0,0,-r)); g=lambda i,j:1+(i-1)*a+j%a
    for j in range(a): fs.append((0,g(1,j),g(1,j+1))); fs.append((len(vs)-1,g(b-1,j+1),g(b-1,j)))
    for i in range(1,b-1):
        for j in range(a): fs.append((g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1)))
    return vs,fs
def kf(o,yol,L,ip='BEZIER',ix=-1):
    for t,v in L:
        if ix>=0: getattr(o,yol)[ix]=v
        else: setattr(o,yol,v)
        o.keyframe_insert(yol,index=ix,frame=t*RF)
    ad=o.animation_data.action
    for f in (fc for la in ad.layers for st in la.strips for cb in st.channelbags for fc in cb.fcurves):
        if f.data_path==yol:
            for k in f.keyframe_points: k.interpolation=ip; k.handle_left_type=k.handle_right_type='AUTO_CLAMPED'
def anahtar(o,F,n,T,t0=0.):
    """sekil anahtarlari: F(u) -> kose listesi (u 0..1), n ornek, t0..t0+T arasinda dogrusal gecis (vektor gecisi icin topoloji sabit)"""
    o.shape_key_add(name='b')
    for i in range(n+1):
        k=o.shape_key_add(name=str(i)); k.data.foreach_set('co',(lambda z:np.asarray(z if isinstance(z,np.ndarray) else [tuple(x) for x in z],np.float32).ravel())(F(i/n))); k.value=0
        for d,v in ((-1,0),(0,1),(1,0)):
            f=(t0+T*(i+d)/n)*RF
            if (i==0 and d<0) or (i==n and d>0): continue
            k.value=v; k.keyframe_insert('value',frame=f)
    for la in o.data.shape_keys.animation_data.action.layers:
        for st in la.strips:
            for cb in st.channelbags:
                for fc in cb.fcurves:
                    for q in fc.keyframe_points: q.interpolation='LINEAR'
def kamera(yol,bak,mm=50,f=2.,odak=None,sars=.35,T=10,tohum=0,yumusak=True):
    """yol/bak: [(t,(x,y,z))]; odak: [(t,mesafe)] ya da None (bakilan nokta). elde cekim titremesi eklenir"""
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; c.lens=mm; c.clip_start=.002; c.dof.use_dof=f is not None
    if f: c.dof.aperture_fstop=f
    def ara(L,t):
        if t<=L[0][0]: return V(L[0][1]) if hasattr(L[0][1],'__len__') else L[0][1]
        for (a,x),(b,y) in zip(L,L[1:]):
            if t<=b: u=(t-a)/(b-a); u=u*u*(3-2*u) if yumusak else u; return V(x).lerp(V(y),u) if hasattr(x,'__len__') else x+(y-x)*u
        return V(L[-1][1]) if hasattr(L[-1][1],'__len__') else L[-1][1]
    n=int(T*RF)+2; sh=[[sum(a*math.sin(2*math.pi*fr*t/RF+ph+tohum*1.7+e*2.1) for a,fr,ph in ((.5,.31,0),(.3,.73,1.3),(.12,1.7,2.2))) for e in range(3)] for t in range(-1,n)]; onc=None
    for i,t in enumerate(range(-1,n)):
        tt=t/RF; p=ara(yol,tt); h=ara(bak,tt); d=h-p; L=d.length; h=h+V(sh[i])*L*.0035*sars; q=(h-p).to_track_quat('-Z','Y')
        if onc: q.make_compatible(onc)
        onc=q; o.rotation_mode='QUATERNION'; o.location=p+V(sh[i][::-1])*L*.0016*sars; o.rotation_quaternion=q; o.keyframe_insert('location',frame=t); o.keyframe_insert('rotation_quaternion',frame=t); c.dof.focus_distance=ara(odak,tt) if odak else L; c.dof.keyframe_insert('focus_distance',frame=t)
    if __import__('os').environ.get('INCE'):                       # 24 kare/sn gercek kamera yolu (ara.py bununla yeniden izdusurur)
        sf=lambda t:[[sum(a*math.sin(2*math.pi*fr*t+ph+tohum*1.7+e*2.1) for a,fr,ph in ((.5,.31,0),(.3,.73,1.3),(.12,1.7,2.2))) for e in range(3)]][0]
        o.animation_data_clear(); onc=None
        for i in range(-24//max(1,RF)-1,int(T*24)+30):
            tt=i/24; p=ara(yol,tt); h=ara(bak,tt); d=h-p; L=d.length; w=sf(tt); h=h+V(w)*L*.0035*sars; q=(h-p).to_track_quat('-Z','Y')
            if onc: q.make_compatible(onc)
            onc=q; o.location=p+V(w[::-1])*L*.0016*sars; o.rotation_quaternion=q; o.keyframe_insert('location',frame=tt*RF); o.keyframe_insert('rotation_quaternion',frame=tt*RF)
    return o
def ciz(ad,T,W=1280,H=720,S=8,poz=0.,bak='AgX - Medium High Contrast',sic=4,tek=None,cam=0,th=0):
    """tek=[sn,...] -> deneme kareleri PNG; yoksa RF fps EXR(vektor)+PNG dizisi"""
    if os.environ.get('DIK'): W,H=H,W; bpy.context.scene.camera.data.lens*=float(os.environ.get('LENS','1'))   # dikey cizim (kisa videolar)
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; c=s.cycles; c.samples=S; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.max_bounces=sic; c.diffuse_bounces=min(3,sic); c.glossy_bounces=min(3,sic); c.transmission_bounces=cam or 2; c.transparent_max_bounces=6; c.use_adaptive_sampling=False; c.use_light_tree=os.environ.get('LT','0')=='1'; c.sample_clamp_indirect=4; c.sample_clamp_direct=0; c.caustics_reflective=c.caustics_refractive=False; c.blur_glossy=1.; r.use_persistent_data=True; r.use_motion_blur=False; r.resolution_x=W; r.resolution_y=H; c.seed=0
    if th: r.threads_mode='FIXED'; r.threads=th
    s.view_settings.view_transform='AgX'; s.view_settings.look=bak; s.view_settings.exposure=poz; v=s.view_layers[0]; v.use_pass_vector=RF<24; r.use_motion_blur=RF>=24; r.motion_blur_shutter=.5;   # RF 24 = gercek kareler + gercek hareket bulanikligi (ara kare hesabi yok)
    v.use_pass_z=True; s.frame_start=0; s.frame_end=int(T*RF)+1
    import time
    if tek:
        for t in tek: s.frame_set(round(t*RF)); a=time.time(); r.image_settings.file_format='PNG'; r.filepath=f'/dev/shm/ball/k/{ad}_{(tek.index(t) if os.environ.get("PROVA") else t):g}.png'; bpy.ops.render.render(write_still=True); print('KARE',ad,t,round(time.time()-a,1),flush=True)
        return
    O=f'/dev/shm/ball/{"sd" if os.environ.get("DIK") else "s"}/{ad}'; os.makedirs(O,exist_ok=True); a=time.time(); n0=0
    for f in range(0,int(math.ceil(min(T,float(os.environ.get('KES','999')))*RF))+1):
        if os.path.exists(f'{O}/{f:04d}.exr'): continue
        s.frame_set(f); bpy.ops.render.render(); im=bpy.data.images['Render Result']; g=r.image_settings; g.media_type='IMAGE'; g.file_format='PNG'; g.color_mode='RGB'; g.color_depth='8'; g.compression=10; im.save_render(f'{O}/{f:04d}.png')
        if RF>=24: open(f'{O}/{f:04d}.exr','w').close(); n0+=1; continue
        g.media_type='MULTI_LAYER_IMAGE'; g.file_format='OPEN_EXR_MULTILAYER'; g.color_depth='16'; g.exr_codec='DWAA'; im.save_render(f'{O}/.{f:04d}.exr'); os.rename(f'{O}/.{f:04d}.exr',f'{O}/{f:04d}.exr'); n0+=1
    print('BITTI',ad,n0,'kare',round((time.time()-a)/max(1,n0),2),'sn/kare',flush=True)
def gren(m,olcek=34.,guc=.55,uzak=.006,leke=.10,yum=.17):
    """makro deri greni: gozenekli hucre + ince kirisik, eldeki normalin ustune; renge de hafif isler"""
    nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; b=bs(m); tc=N('ShaderNodeTexCoord'); w=N('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=olcek*.35; w.inputs['Detail'].default_value=3; L(tc.outputs['Object'],w.inputs['Vector']); mv=N('ShaderNodeMix'); mv.data_type='VECTOR'; mv.inputs[0].default_value=.035; L(tc.outputs['Object'],mv.inputs[4]); L(w.outputs[1],mv.inputs[5])
    H=[]
    for sc,rn in ((olcek,.9),(olcek*2.7,1.)):
        v=N('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=sc; v.inputs['Randomness'].default_value=rn; L(mv.outputs[1],v.inputs['Vector']); q=N('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'; q.inputs['From Min'].default_value=0; q.inputs['From Max'].default_value=yum; L(v.outputs[0],q.inputs['Value']); H.append(q)
    mu=N('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; mu.inputs[1].default_value=.35; L(H[1].outputs[0],mu.inputs[0]); L(H[0].outputs[0],mu.inputs[2]); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=guc; bp.inputs['Distance'].default_value=uzak; L(mu.outputs[0],bp.inputs['Height'])
    g=b.inputs['Normal']
    if g.is_linked: L(g.links[0].from_socket,bp.inputs['Normal'])
    L(bp.outputs[0],g); g=b.inputs['Base Color']
    if g.is_linked:
        k=N('ShaderNodeMapRange'); k.inputs['To Min'].default_value=1-leke*2.6; k.inputs['To Max'].default_value=1.; L(H[0].outputs[0],k.inputs['Value']); x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L(g.links[0].from_socket,x.inputs[6]); L(k.outputs[0],x.inputs[7]); L(x.outputs[2],g)
    return m
