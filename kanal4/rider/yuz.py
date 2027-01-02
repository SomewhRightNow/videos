"""Rider'ın yüzü: MPFB2 (CC0) taban + animasyon filmi oranları (kurgu kişi; gerçek kimseye benzetme yok). Çıktı: bas.blend 'rd_bas' nesneleri, baş eklemi (0,0,0), yüz +Y'ye bakar.
BLENDER_USER_RESOURCES=/dev/shm/film12/bl blender -b --addons bl_ext.user_default.mpfb --python yuz.py -- cikti.blend [deneme.jpg]"""
import sys,os,bpy,math,glob,numpy as np,bmesh; sys.path[:0]=['/home/user/Filmler/_engine/tools']; from insan import insan,_dyn
from mathutils import Vector as V,Matrix as M; from mathutils.bvhtree import BVHTree
A=sys.argv[sys.argv.index('--')+1:]; rng=np.random.default_rng(5); f32=np.float32
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); SC=bpy.context.scene
h,ar=insan(1.,.44,.60,.46); TS=_dyn('mpfb.services.targetservice','TargetService'); TD='/dev/shm/film12/mpfb2/src/mpfb/data/targets/'
def hd(y,w,iki=False):
    for a in (('l-','r-') if iki else ('',)):
        p=glob.glob(TD+y.replace('/','/'+a,1)+'.target.gz') or glob.glob(TD+y+'.target.gz'); assert p,y; TS.load_target(h,p[0],weight=w)
for y,w,i in(('eyes/eye-scale-incr',1.,1),('eyes/eye-height2-incr',.45,1),('eyes/eye-height3-incr',.4,1),('eyes/eye-trans-out',.55,1),('eyes/eye-bag-decr',.6,1),('nose/nose-scale-horiz-decr',.2,0),('nose/nose-scale-vert-decr',.8,0),('nose/nose-volume-decr',.4,0),('chin/chin-width-incr',.25,0),('nose/nose-point-up',.55,0),('nose/nose-hump-decr',.6,0),('nose/nose-width2-decr',.5,0),('chin/chin-width-incr',.30,0),('chin/chin-bones-incr',.1,0),('chin/chin-prominent-incr',.55,0),('cheek/cheek-volume-incr',.45,1),('cheek/cheek-bones-incr',.35,1),('ears/ear-scale-incr',.35,1),('ears/ear-wing-incr',.35,1),('mouth/mouth-angles-up',.55,0),('mouth/mouth-scale-horiz-incr',.15,0),('mouth/mouth-upperlip-volume-incr',.25,0),('mouth/mouth-trans-up',.35,0),('mouth/mouth-scale-vert-incr',.3,0),('mouth/mouth-dimples-in',.35,0),('mouth/mouth-lowerlip-volume-incr',.35,0),('expression/units/caucasian/mouth-corner-puller',.85,0),('expression/units/caucasian/mouth-open',.30,0),('expression/units/caucasian/mouth-upward-retraction',.25,0),('expression/units/caucasian/eyebrows-left-up',.45,0),('expression/units/caucasian/eyebrows-right-up',.15,0)): hd(y,w,i)
for m_ in h.modifiers: m_.show_viewport=False
bpy.context.view_layer.update(); e=h.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=e.to_mesh(); P=np.empty(len(me.vertices)*3,f32); me.vertices.foreach_get('co',P); P=P.reshape(-1,3).copy(); F=[tuple(p.vertices) for p in h.data.polygons]; gi={g.index:g.name for g in h.vertex_groups}; G=[{gi[g.group] for g in v.groups} for v in h.data.vertices]
J=ar.data.bones['head'].head_local.copy(); bod=np.array(['body' in g for g in G]); Jz=J.z
P=P-np.array(J); P[:,0]*=-1; P[:,1]*=-1                                   # yüz +Y'ye
# animasyon oranı: kafa büyür, boyun incelir
u=np.clip((P[:,2]+.03)/.05,0,1); u=u*u*(3-2*u); OL=1.20; P=P*(1+(OL-1)*u)[:,None]
for s in(1,-1):   # boyun inceltme
    pass
b_=np.clip((-.0-P[:,2])/.03,0,1)*np.clip((P[:,2]+.12)/.04,0,1); P[:,0]*=1-.14*b_
def nes(ad,v,f,mts,sub=0,mi=None):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(map(float,x)) for x in v],[],[tuple(map(int,t)) for t in f]); [me.materials.append(m) for m in mts]; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); mi is not None and me.polygons.foreach_set('material_index',mi); o=bpy.data.objects.new(ad,me); SC.collection.objects.link(o)
    if sub: q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=sub
    return o
def sec(m): ff=[t for t in F if all(m[i] for i in t)]; k=np.unique(np.concatenate([np.array(t) for t in ff])); y={int(a):i for i,a in enumerate(k)}; return k,[tuple(y[int(i)] for i in t) for t in ff]
def mal(ad,renk,r=.5,**k):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=r; [b.inputs[a.replace('_',' ')].__setattr__('default_value',v) for a,v in k.items()]; return m,m.node_tree,b
# --- göz yerleri
GZ={}
for s,n in((1,'helper-r-eye'),(-1,'helper-l-eye')): q=P[[i for i,g in enumerate(G) if n in g]]; c=(q.min(0)+q.max(0))/2; GZ[1 if c[0]>0 else -1]=(c,float((q.max(0)-q.min(0)).mean()/2))
def buyut(P,c,k,R,sig=None):
    q=P-np.array(c); r=np.linalg.norm(q*np.array([1,.55,1]),axis=1); w=np.clip(1-r/R,0,1); w=w*w*(3-2*w); w=np.minimum(1,w*1.6); return np.array(c)+q*(1+(k-1)*w)[:,None]
GK=1.20
for s in(1,-1): P=buyut(P,GZ[s][0],GK,.056); GZ[s]=(GZ[s][0],GZ[s][1]*GK)
gz=(GZ[1][0]+GZ[-1][0])/2; on=P[bod&(np.abs(P[:,0])<.008)&(P[:,2]<gz[2]-.01)&(P[:,2]>gz[2]-.06)]; bn_=on[on[:,1].argmax()]; P=buyut(P,bn_+np.array([0,-.018,0]),.80,.045); gz=(GZ[1][0]+GZ[-1][0])/2; RG=GZ[1][1]; print('GOZ',gz.round(3),GZ[1][0].round(3),round(RG,4))
# --- yüz ovali + pürüzsüzleştirme: torba/kırışık gider, yanak dolar, alt yüz kısalır
ALT=.93; zc=ag0=P[[i for i,g in enumerate(G) if 'joint-mouth' in g]].mean(0)[2]; cz=P[bod&(np.abs(P[:,0])<.02)&(P[:,1]>gz[1]-.02)&(P[:,2]<bn_[2]-.03)][:,2].min(); on_w=np.clip((P[:,1]-(gz[1]-.16))/.08,0,1)
zz=P[:,2]; yen=np.where(zz<gz[2]-.02,gz[2]-.02+(np.maximum(zz,cz)-(gz[2]-.02))*ALT+np.minimum(0,zz-cz),zz); P[:,2]=zz+(yen-zz)*on_w
kn=np.array([t for t in F if len(t)==4 and all(bod[i] for i in t)]); ke=np.unique(np.sort(np.concatenate([kn[:,[0,1]],kn[:,[1,2]],kn[:,[2,3]],kn[:,[3,0]]]),1),axis=0); der=np.bincount(ke.ravel(),minlength=len(P)).clip(1)
bt=P[[i for i,g in enumerate(G) if 'joint-mouth' in g]].mean(0); on=P[bod&(np.abs(P[:,0])<.008)&(P[:,2]<gz[2]-.01)&(P[:,2]>gz[2]-.05)]; bn_=on[on[:,1].argmax()]
def dis(c,a,b): return np.clip((np.sqrt(((P[:,0]-c[0])/a)**2+((P[:,2]-c[2])/b)**2)-1)/.35,0,1)
W=np.clip((P[:,1]-(gz[1]-.07))/.03,0,1)*np.clip((.078-np.abs(P[:,0]))/.012,0,1)*(P[:,2]>cz-.015)*(P[:,2]<gz[2]+.09)*bod
for s in(1,-1): W=W*dis(GZ[s][0],RG*1.12,RG*.86)
W=W*np.clip((P[:,2]-(bn_[2]-.030))/.012,0,1); W=W*dis(bn_+np.array([0,0,.002]),.017,.014)*dis(np.array([0,0,(bn_[2]-.0235)]),.040,.021)
for it in range(30):
    sm=np.zeros_like(P); np.add.at(sm,ke[:,0],P[ke[:,1]]); np.add.at(sm,ke[:,1],P[ke[:,0]]); P=P+(W*.5)[:,None]*(sm/der[:,None]-P)
for s in(1,-1): P=buyut(P,(s*.040,bn_[1]-.045,bn_[2]-.006),1.06,.045)
# --- ten
TN,nt,b=mal('rd_ten',(.66,.335,.19),.46,Subsurface_Weight=.22,Subsurface_Scale=.012,Coat_Weight=.06); b.inputs['Subsurface Radius'].default_value=(1,.35,.18); N=nt.nodes.new; L=nt.links.new; at=N('ShaderNodeVertexColor'); at.layer_name='yz'; L(at.outputs[0],b.inputs['Base Color'])
tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=420; n.inputs['Detail'].default_value=2; L(tc.outputs['Object'],n.inputs['Vector']); d=N('ShaderNodeBump'); d.inputs['Distance'].default_value=.0004; d.inputs['Strength'].default_value=.35; L(n.outputs[0],d.inputs['Height']); L(d.outputs[0],b.inputs['Normal'])
m_=bod&(P[:,2]>-.118)&(np.abs(P[:,0])<.10+.0*P[:,0]); k,ff=sec(m_); T=nes('rd_ten',P[k],ff,[TN],2); bpy.context.view_layer.objects.active=T; T.select_set(True); bpy.ops.object.modifier_apply(modifier='s')
Q=np.empty(len(T.data.vertices)*3,f32); T.data.vertices.foreach_get('co',Q); Q=Q.reshape(-1,3); c=np.tile(np.array([.66,.335,.19]),(len(Q),1)); gs=lambda q,r:np.exp(-((Q-np.array(q))**2).sum(1)/(2*r*r))[:,None]
ag=P[[i for i,g in enumerate(G) if 'joint-mouth' in g]].mean(0); on=Q[np.abs(Q[:,0])<.01]; on=on[(on[:,2]<gz[2])&(on[:,2]>ag[2])]; bu=on[on[:,1].argmax()]; print('agiz',ag.round(3),'burun',bu.round(3))
al=lambda a,ren,g:a*(1-g)+np.array(ren)*g
for s in(1,-1): c=al(c,(.70,.20,.13),gs((s*.047,bu[1]-.03,bu[2]-.004),.019)*.28); c=al(c,(.66,.20,.13),gs((s*.088,gz[1]-.07,gz[2]-.02),.022)*.30)
c=al(c,(.70,.21,.14),gs(bu,.011)*.28)
li=np.array([i for i,g in enumerate(G) if 'lips' in g],int)
if len(li): l_=P[li]; w=np.exp(-np.maximum(0,np.array([0]))) 
col=T.data.color_attributes.new('yz','FLOAT_COLOR','POINT')
# çiller
for _ in range(26):
    s=rng.choice([1,-1]); x=abs(rng.normal(.032,.015)); z=bu[2]+.010+rng.normal(0,.008); q=Q[(np.abs(Q[:,0]-s*x)<.004)&(np.abs(Q[:,2]-z)<.004)&(Q[:,1]>gz[1]-.02)]
    if len(q): c=al(c,(.40,.16,.08),gs(q[q[:,1].argmax()],rng.uniform(.0007,.0013))*.55)
jm=P[bod&(np.abs(P[:,0])<.004)&(P[:,1]>gz[1]-.01)&(P[:,2]<bu[2]-.008)&(P[:,2]>bu[2]-.060)]; zz=jm[:,2]; ic_=[x for x in zz]; 
# dudak: orta hatta en derin girinti = ağız çizgisi
yy=np.array([on_ for on_ in jm[np.argsort(-zz)]]); on2=Q[(np.abs(Q[:,0])<.0025)&(Q[:,2]<bu[2]-.016)&(Q[:,2]>bu[2]-.045)]; zb_=np.arange(bu[2]-.044,bu[2]-.017,.0015); pr=np.array([on2[np.abs(on2[:,2]-z)<.0016][:,1].max() if (np.abs(on2[:,2]-z)<.0016).any() else 9 for z in zb_]); ar_=pr-np.minimum(np.roll(pr,3),np.roll(pr,-3)); ar_[:4]=9; ar_[-4:]=9; mz=zb_[ar_.argmin()]; print('agiz cizgisi',round(float(mz),4),pr.round(3)[::2])
egr=.16*np.abs(Q[:,0])**1.0; hz=Q[:,2]-(mz-.0065)-egr*.55; ld=(Q[:,0]/.025)**2+np.where(hz>0,hz/.0050,hz/.0085)**2; lm=np.clip((1.05-ld)/.45,0,1)[:,None]*(Q[:,1]>gz[1]-.01)[:,None]; c=al(c,(.52,.135,.10),lm*.38)
col.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype(f32).ravel())
DS,_,_=mal('rd_dis',(.86,.84,.78),.18,Coat_Weight=.6,Subsurface_Weight=.15); AG,_,_=mal('rd_agiz',(.12,.015,.015),.5)
for gr in('helper-upper-teeth','helper-lower-teeth'):
    k,ff=sec(np.array([gr in g for g in G])); nes('rd_dis',P[k],ff,[DS],2)
# --- göz
AK,nt,b=mal('rd_gozak',(.9,.88,.85),.06,Coat_Weight=1.,Coat_Roughness=.02); N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); se=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],se.inputs[0]); ra=N('ShaderNodeValToRGB'); mr=N('ShaderNodeMath'); mr.operation='ARCCOSINE'; L(se.outputs[1],mr.inputs[0]); L(mr.outputs[0],ra.inputs[0]); R_=ra.color_ramp; E_=R_.elements; E_[0].position=0; E_[0].color=(.003,.003,.004,1); E_[1].position=1; E_[1].color=(.86,.82,.78,1)
for p_,q in((.29,(.003,.003,.004)),(.315,(.40,.20,.05)),(.42,(.25,.115,.03)),(.52,(.10,.045,.016)),(.57,(.02,.009,.005)),(.595,(.50,.47,.45)),(.63,(.88,.85,.82))): e_=E_.new(p_); e_.color=(*q,1)
L(ra.outputs[0],b.inputs['Base Color'])
for s in(1,-1):
    me=bpy.data.meshes.new('goz'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=64,v_segments=48,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(AK); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('rd_goz',me); SC.collection.objects.link(o); cc,r=GZ[s]; o.location=cc; o.scale=(r*1.0,)*3; o.rotation_euler=(0,0,math.radians(0))
# --- kirpik
KR,_,_=mal('rd_kirpik',(.015,.009,.006),.6); k,ff=sec(np.array([any('eyelashes' in x for x in g) for g in G])); 
X_=P[k].copy()
for s in(1,-1):
    cc,r=GZ[s]; q=X_[:,0]*s>0; dv=X_[q]-cc; ln=np.linalg.norm(dv,axis=1,keepdims=True); X_[q]=cc+dv/ln*(r*1.01+(ln-r*1.01).clip(0)*.75)
orta=np.array([X_[list(t)].mean(0)[2] for t in ff]); ff=[t for t,o_ in zip(ff,orta) if o_>gz[2]+.002]; nes('rd_kirpik',X_,ff,[KR])
# --- saç: uca incelen kalın tutamlar
SA,nt,b=mal('rd_sac',(.075,.030,.012),.34,Specular_IOR_Level=.6,Anisotropic=.5); N=nt.nodes.new; L=nt.links.new; uv=N('ShaderNodeUVMap'); uv.uv_map='uv'; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(34,1.2,1); L(uv.outputs[0],mp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=4; L(mp.outputs[0],n.inputs['Vector']); ra=N('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position=.3; ra.color_ramp.elements[1].position=.72; ra.color_ramp.elements[0].color=(.060,.024,.010,1); ra.color_ramp.elements[1].color=(.34,.155,.055,1); L(n.outputs[0],ra.inputs[0]); L(ra.outputs[0],b.inputs['Base Color']); d=N('ShaderNodeBump'); d.inputs['Distance'].default_value=.0012; d.inputs['Strength'].default_value=.8; L(n.outputs[0],d.inputs['Height']); L(d.outputs[0],b.inputs['Normal'])
T.data.calc_loop_triangles(); tri=[tuple(t.vertices) for t in T.data.loop_triangles]; bv=BVHTree.FromPolygons([tuple(q) for q in Q],tri); tepe=Q[:,2].max()
nr=np.empty(len(Q)*3,f32); T.data.vertex_normals.foreach_get('vector',nr); nr=nr.reshape(-1,3); xk=np.abs(Q[:,0]); arka=gz[1]-Q[:,1]                 # yüzden geriye uzaklık
alin=gz[2]+.074*OL-.010*(xk/.05)**2; sin_=np.interp(arka,[-.03,.035,.055,.075,.10,.14,.3],[alin.mean(),gz[2]+.055,gz[2]+.030,gz[2]+.012,gz[2]-.010,gz[2]-.055,gz[2]-.065]); sin_=np.where(arka<.035,np.minimum(alin,gz[2]+.085),sin_); kul=(xk>.073*OL)&(Q[:,2]<gz[2]+.028)&(arka>.055)&(arka<.115); sc_=(Q[:,2]>sin_)&~kul&(xk<.098)
# ikinci kat (kulak içi) elenir; kafa derisini saç rengine boya
c2=c.copy(); c2[sc_]=(.06,.026,.012); col.data.foreach_set('color',np.concatenate([c2,np.ones((len(c),1))],1).astype(f32).ravel())
ix=np.where(sc_)[0]; secili=[]; kalan=list(rng.permutation(ix))
for i in kalan:
    if all(((Q[i]-Q[j])**2).sum()>.0054**2 for j in secili): secili.append(i)
    if len(secili)>=2200: break
print('tutam',len(secili)); v=[];f=[];U=[]; nk,ns=14,8
TEP=V((-.030,gz[1]-.110,tepe))   # saç döngüsü: tepenin arkası; tutamlar oradan dışa akar, alında yana yatar
for i in secili:
    p=V(Q[i]); nn=V(nr[i]); on_=max(0,min(1,(p.y-(gz[1]-.085))/.06)); ust_=max(0,min(1,(p.z-(gz[2]+.045))/.05)); gr_=V((rng.normal(0,.22),rng.normal(0,.22),rng.normal(0,.10)))
    def akis(po,no,t):
        r=po-TEP; r=V((r.x,r.y,0)).normalized() if r.length>.01 else V((0,1,0)); w=r*(.9*ust_+.15)+V((1.0*on_*ust_,-1.55*on_*ust_,.55*on_*ust_*(1-t)))+V((0,-.35*(1-ust_),-1.15*(1-ust_)-.10))+gr_; w=w-no*w.dot(no); return w.normalized()
    boy=(.030+.046*ust_+.034*on_*ust_)*rng.uniform(.8,1.25); kal=.0050*rng.uniform(.8,1.25); dr=(nn*(.35+.9*ust_+1.1*on_*ust_)+V((.15,.35,1.25))*on_*ust_+akis(p,nn,0)*.6).normalized(); kat=rng.uniform(.002,.010)+.012*ust_*rng.random(); yol=[p-nn*.002]; uc=rng.random()<.12
    for q in range(nk-1):
        t=q/(nk-1); co,nm,_,_=bv.find_nearest(yol[-1]); ak=akis(yol[-1],nm,t); uz_=(yol[-1]-co).dot(nm); dr=(dr*.70+ak*.34-nm*(.10+4*max(0,uz_-.018-.030*on_*ust_-.008*ust_))*(0 if uc else 1)).normalized(); yeni=yol[-1]+dr*boy/(nk-1); co,nm,_,ds=bv.find_nearest(yeni); h_=(yeni-co).dot(nm); hm=kat*min(1,(q+1)/4)
        if h_<hm: yeni+=nm*(hm-h_); dr=(yeni-yol[-1]).normalized()
        yol.append(yeni)
    b0=len(v); a0=rng.uniform(0,99)
    for q,pp in enumerate(yol):
        t=q/(nk-1); tg=(yol[min(q+1,nk-1)]-yol[max(q-1,0)]).normalized(); co,nm,_,_=bv.find_nearest(pp); yk=tg.cross(nm).normalized(); dk=yk.cross(tg).normalized(); g_=kal*(.55+.45*min(1,t*4))*(1-max(0,(t-.45)/.55)**1.7)+.0002
        for s in range(ns): a=2*math.pi*s/ns; v.append(pp+yk*math.cos(a)*g_+dk*math.sin(a)*g_*.50); U.append((a0+s/ns,a0+t*3))
    for q in range(nk-1):
        for s in range(ns): s2=(s+1)%ns; f.append((b0+q*ns+s,b0+q*ns+s2,b0+(q+1)*ns+s2,b0+(q+1)*ns+s))
S_=nes('rd_sac',v,f,[SA]); ul=S_.data.uv_layers.new(name='uv'); li=np.empty(len(S_.data.loops),int); S_.data.loops.foreach_get('vertex_index',li); ul.data.foreach_set('uv',np.array(U,f32)[li].ravel())
# --- kaş
v=[];f=[]
for s in(1,-1):
    for q in range(420):
        t=rng.random(); xx=GZ[1][0][0]+(-.022+.050*t)*OL; zz=gz[2]+(.0300+.0075*math.sin(min(1,t*1.35)*math.pi*.62)-.004*max(0,t-.7)/.3+(.003 if s<0 else 0))*OL+rng.normal(0,.0021*(1-.6*t)); hit=bv.ray_cast(V((s*xx,gz[1]+.1,zz)),V((0,-1,0)))
        if hit[0] is None: continue
        p,nm=hit[0],hit[1]; yd=V((s*1.,-.2,.55-1.05*t+rng.normal(0,.18))).normalized(); yd=(yd-nm*yd.dot(nm)).normalized(); sg=yd.cross(nm); Lb=.0095*rng.uniform(.7,1.2); gg=.0011
        b0=len(v); v+=[p+nm*.0002-sg*gg,p+nm*.0002+sg*gg,p+yd*Lb*.55+nm*.0022+sg*gg*.8,p+yd*Lb*.55+nm*.0022-sg*gg*.8,p+yd*Lb+nm*.0014]; f+=[(b0,b0+1,b0+2,b0+3),(b0+3,b0+2,b0+4)]
KS,_,_=mal('rd_kas',(.045,.018,.008),.6); nes('rd_kas',v,f,[KS])
kok=bpy.data.objects.new('rd_bas',None); SC.collection.objects.link(kok)
for o in list(SC.objects):
    if o.name.startswith('rd_') and o is not kok: o.parent=kok
for o in(h,ar): bpy.data.objects.remove(o,do_unlink=True)
bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('KAYIT')
if len(A)>1:
    def isik(yer,g,b,r): l=bpy.data.lights.new('l','AREA'); l.energy=g; l.size=b; l.color=r; o=bpy.data.objects.new('l',l); o.location=yer; o.rotation_euler=(V((0,0,.05))-V(yer)).to_track_quat('-Z','Y').to_euler(); SC.collection.objects.link(o)
    isik((.9,1.1,.9),22,.6,(1,.86,.7)); isik((-1.2,.7,.3),7,1.2,(.65,.8,1)); isik((-.6,-1.1,.9),26,.5,(1,.8,.6)); w=bpy.data.worlds.new('w'); SC.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.16,.27,.45,1)
    kam=bpy.data.objects.new('k',bpy.data.cameras.new('k')); SC.collection.objects.link(kam); SC.camera=kam; kam.data.lens=85; SC.render.engine='CYCLES'; SC.cycles.samples=24; SC.cycles.use_denoising=True; SC.render.resolution_x=SC.render.resolution_y=620; SC.view_settings.view_transform='AgX'; SC.view_settings.look='AgX - Medium High Contrast'; SC.render.image_settings.file_format='JPEG'; SC.render.threads_mode='FIXED'; SC.render.threads=2
    for i,y in enumerate([(.0,1.25,.07),(.85,.95,.10),(1.2,-.2,.1)]): kam.location=y; kam.rotation_euler=(V((0,.02,.065))-V(y)).to_track_quat('-Z','Y').to_euler(); SC.render.filepath=f'{A[1]}{i}.jpg'; bpy.ops.render.render(write_still=True)
