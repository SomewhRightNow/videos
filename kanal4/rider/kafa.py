"""Rider'ın başı (yont.py yüzeyi + göz + büyük yontma saç tutamları). blender -b -t 2 --python kafa.py -- kafa.npz bas.blend [deneme öneki]"""
import sys,bpy,math,bmesh,numpy as np; from mathutils import Vector as V; A=sys.argv[sys.argv.index('--')+1:]; f32=np.float32; rng=np.random.default_rng(11)
bpy.ops.wm.read_factory_settings(use_empty=True); SC=bpy.context.scene; D=np.load(A[0]); GZ=D['gz']; GR=float(D['gr'])
def nes(ad,v,f,m):
    me=bpy.data.meshes.new(ad); v=np.asarray(v,f32); f=np.asarray(f,np.int32); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.ravel()); k=f.shape[1]; me.loops.add(f.size); me.loops.foreach_set('vertex_index',f.ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,f.size,k)); me.update(); me.validate(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new(ad,me); SC.collection.objects.link(o); return o
def mal(ad,renk,r=.5,**k):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=r; [b.inputs[a.replace('_',' ')].__setattr__('default_value',v) for a,v in k.items()]; return m,m.node_tree,b
TN,nt,b=mal('rd_ten',(.7,.4,.25),.42,Subsurface_Weight=.25,Subsurface_Scale=.010,Coat_Weight=.10,Coat_Roughness=.35); b.inputs['Subsurface Radius'].default_value=(1,.35,.18); at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='yz'; nt.links.new(at.outputs[0],b.inputs['Base Color'])
T=nes('rd_ten',D['v'],D['f'],TN); col=T.data.color_attributes.new('yz','FLOAT_COLOR','POINT'); col.data.foreach_set('color',np.concatenate([D['c'],np.ones((len(D['c']),1),f32)],1).ravel())
m=T.modifiers.new('y','SMOOTH'); m.factor=.5; m.iterations=3
# göz: iris çukuru + parlak kornea
AK,nt,b=mal('rd_gozak',(.9,.9,.88),.10,Coat_Weight=1.,Coat_Roughness=.01); N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); se=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],se.inputs[0]); mr=N('ShaderNodeMath'); mr.operation='ARCCOSINE'; L(se.outputs[1],mr.inputs[0]); ra=N('ShaderNodeValToRGB'); L(mr.outputs[0],ra.inputs[0]); E_=ra.color_ramp.elements; E_[0].position=0; E_[0].color=(.002,.002,.003,1); E_[1].position=1; E_[1].color=(.86,.83,.80,1)
for p_,q in((.235,(.002,.002,.003)),(.255,(.30,.50,.42)),(.37,(.16,.52,.66)),(.48,(.05,.28,.46)),(.555,(.008,.035,.08)),(.585,(.70,.68,.66)),(.625,(.90,.88,.85))): e_=E_.new(p_); e_.color=(*q,1)
# ışınsal lif + alttan aydınlanan iris
at2=N('ShaderNodeMath'); at2.operation='ARCTAN2'; L(se.outputs[0],at2.inputs[0]); L(se.outputs[2],at2.inputs[1]); n=N('ShaderNodeTexNoise'); n.noise_dimensions='1D'; n.inputs['Scale'].default_value=16; n.inputs['Detail'].default_value=3; L(at2.outputs[0],n.inputs['W']); mp=N('ShaderNodeMapRange'); mp.inputs[1].default_value=.3; mp.inputs[2].default_value=.7; mp.inputs[3].default_value=.72; mp.inputs[4].default_value=1.25; L(n.outputs[0],mp.inputs[0]); alt=N('ShaderNodeMapRange'); alt.inputs[1].default_value=.45; alt.inputs[2].default_value=-.45; alt.inputs[3].default_value=.55; alt.inputs[4].default_value=1.55; L(se.outputs[2],alt.inputs[0]); ca=N('ShaderNodeMath'); ca.operation='MULTIPLY'; L(mp.outputs[0],ca.inputs[0]); L(alt.outputs[0],ca.inputs[1]); ak=N('ShaderNodeMath'); ak.operation='GREATER_THAN'; ak.inputs[1].default_value=.60; L(mr.outputs[0],ak.inputs[0]); sc=N('ShaderNodeMix'); sc.data_type='FLOAT'; L(ak.outputs[0],sc.inputs['Factor']); L(ca.outputs[0],sc.inputs[2]); sc.inputs[3].default_value=1; vm=N('ShaderNodeVectorMath'); vm.operation='SCALE'; L(ra.outputs[0],vm.inputs[0]); L(sc.outputs[0],vm.inputs['Scale']); L(vm.outputs[0],b.inputs['Base Color'])
for s in(1,-1):
    me=bpy.data.meshes.new('rd_goz'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=96,v_segments=64,radius=1); bm.to_mesh(me); bm.free(); me.materials.append(AK); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('rd_goz',me); SC.collection.objects.link(o); o.location=(s*GZ[0],GZ[1],GZ[2]); o.scale=(GR,)*3; o.rotation_euler=(math.radians(2.5),0,math.radians(s*1.5))   # bakış: hafif toplu
# kirpik: üst kapak kenarında tek parça kalın şerit
KR,_,_=mal('rd_kirpik',(.012,.007,.005),.5); v=[];f=[]
for s in(1,-1):
    n_=40; b0=len(v)
    for i in range(n_):
        u=-.98+1.99*i/(n_-1); ic=min(1,abs(u)); zz=.0196*(1-ic**2.3)**.62+.0022*u if ic<1 else .0022; xx=u*.0285; rr=GR+.0037; yy=math.sqrt(max(1e-8,rr*rr-xx*xx-zz*zz)); p=V((s*(GZ[0]+xx),GZ[1]+yy,zz+.0002)); uz=.0034+.0052*max(0,(u+.25)/1.25)**1.6; kn=.0015+.0009*max(0,u)
        d=V((s*(.25+.75*max(0,u)),1.0,.55)).normalized(); v+=[p+V((0,-.004,-.0006)),p+V((0,-.004,kn*1.6)),p+d*uz+V((0,0,kn*.5)),p+d*uz*.96]
    for i in range(n_-1):
        for q in range(4): f.append((b0+i*4+q,b0+i*4+(q+1)%4,b0+i*4+4+(q+1)%4,b0+i*4+4+q))
nes('rd_kirpik',v,f,KR)
# saç
SA,nt,b=mal('rd_sac',(.2,.08,.03),.30,Specular_IOR_Level=.55,Coat_Weight=.25,Coat_Roughness=.25); N=nt.nodes.new; L=nt.links.new; uv=N('ShaderNodeUVMap'); uv.uv_map='uv'; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(13,.30,1); L(uv.outputs[0],mp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=2.5; n.noise_dimensions='2D'; L(mp.outputs[0],n.inputs['Vector']); ra=N('ShaderNodeValToRGB'); e=ra.color_ramp.elements; e[0].position=.33; e[1].position=.70; e[0].color=(.66,.36,.018,1); e[1].color=(1.,.70,.08,1); L(n.outputs[0],ra.inputs[0]); L(ra.outputs[0],b.inputs['Base Color']); d=N('ShaderNodeBump'); d.inputs['Distance'].default_value=.0013; d.inputs['Strength'].default_value=.55; L(n.outputs[0],d.inputs['Height']); L(d.outputs[0],b.inputs['Normal'])
C=V((0,-.014,.040)); R=(.1035,.1085,.0985)
def yz(az,po,h):                                                       # az: 0=ön, +=karakterin +x yanı ; po: tepeden açı ; h: kafa üstü yükseklik
    d=V((math.sin(po)*math.sin(az),math.sin(po)*math.cos(az),math.cos(po))); return C+V((d.x*(R[0]+h),d.y*(R[1]+h),d.z*(R[2]+h)))
vS=[];fS=[];uS=[];TEL=[];TR=[]
def tutam(az0,po0,az1,po1,gen,kal,lift=.018,uc=.020,kiv=.0,tab=.006,nk=34,ns=20,ek=(0,0,0)):
    """kökten uca tek yontma tutam; lift: gövde kabarıklığı, uc: uçta dışa kalkma, kiv: uçta yana kıvrılma"""
    az0,po0,az1,po1=[math.radians(q) for q in(az0,po0,az1,po1)]; yol=[]
    for q in range(nk):
        t=q/(nk-1); h=tab+lift*math.sin(math.pi*min(1,t*1.02)**.75)+uc*max(0,(t-.62)/.38)**1.9; p=yz(az0+(az1-az0)*t**1.15+math.radians(kiv)*max(0,(t-.55)/.45)**2,po0+(po1-po0)*t,h); yol.append(p+V(ek)*t*t)
    b0=len(vS); a0=float(rng.uniform(0,50)); EK=[]
    for q,p in enumerate(yol):
        t=q/(nk-1); tg=(yol[min(q+1,nk-1)]-yol[max(q-1,0)]).normalized(); no=(p-C); no=(no-tg*no.dot(tg)).normalized(); yn=tg.cross(no); g_=gen*(.50+.50*math.sin(math.pi*.5*min(1,t/.38)))*max(0,1-max(0,(t-.50)/.50)**1.9)**.9+.0003; k_=kal*(g_/gen)**.75
        EK.append((p,yn,no,g_,k_)); g_*=.74; k_*=.55
        for s in range(ns):
            a=2*math.pi*s/ns; c_,s_=math.cos(a),math.sin(a); oy=1+.10*math.cos(5*math.asin(max(-1,min(1,c_)))*1.9)*(s_>0)*(1-t*.5); vS.append(p+yn*c_*g_+no*(s_*(k_ if s_>0 else k_*.45)*oy-(abs(c_)**2.2)*g_*.26)); uS.append((a0+(.5+.5*c_)*gen/.022,a0+t))
    M=int(1500*gen/.028); Pq=np.array([[*e[0]] for e in EK]); Yq=np.array([[*e[1]] for e in EK]); Nq=np.array([[*e[2]] for e in EK]); Gq=np.array([e[3] for e in EK]); Kq=np.array([e[4] for e in EK]); np_=18; tt=np.linspace(0,1,np_)
    aa=rng.uniform(0,2*math.pi,M); rr=np.sqrt(rng.uniform(.25,1,M)); u0=np.cos(aa)*rr; w0=np.sin(aa)*rr; boy_=np.where(rng.random(M)<.22,rng.uniform(.55,.9,M),rng.uniform(.90,1.,M)); f1,f2=rng.uniform(0,6.28,(2,M)); ge=rng.uniform(.2,1,M)**2; kac=np.where(rng.random(M)<.035,rng.uniform(.5,1.6,M),0)
    for q_ in range(M):
        T_=tt*boy_[q_]*(nk-1); ip=lambda A_: np.stack([np.interp(T_,np.arange(nk),A_[:,z_]) for z_ in range(3)],1); g1=np.interp(T_,np.arange(nk),Gq); k1=np.interp(T_,np.arange(nk),Kq); t_=tt*boy_[q_]
        uu=u0[q_]+.10*np.sin(f1[q_]+t_*9)*ge[q_]; ww=w0[q_]*np.where(w0[q_]>0,1,.45); ek_=.0012*np.sin(f2[q_]+t_*7)*ge[q_]+kac[q_]*.006*t_**2
        TEL.append(ip(Pq)+ip(Yq)*(uu*(g1+.0006)+kac[q_]*.004*t_**2*np.sign(u0[q_]))[:,None]+ip(Nq)*(ww*(k1+.0005)-np.abs(uu)**2.2*g1*.26+ek_)[:,None]); TR.append(.00016*(1-.80*tt**3))
    for q in range(nk-1):
        for s in range(ns): s2=(s+1)%ns; fS.append((b0+q*ns+s,b0+q*ns+s2,b0+(q+1)*ns+s2,b0+(q+1)*ns+s))
r_=lambda a:float(rng.uniform(-a,a))
def teller():
    pass
# çocuksu kabarık kesim: önden hafif yana kaçık ayrım; iki yana dökülen iri tutamlar, uçlar dışa kıvrık; üç kat
for s in(1,-1):
    for kat,(po0,gen,tab,li,uc,L_) in enumerate(((34,.027,.002,.008,.026,((40,80),(62,90),(84,97),(106,104),(128,112),(150,118),(172,120))),(22,.029,.009,.014,.036,((36,68),(54,80),(77,89),(100,95),(124,101),(150,106),(174,108))),(12,.030,.017,.020,.042,((50,58),(78,70),(110,78),(142,84),(170,86))))):
        for a1,p1 in L_:
            a1=a1+r_(4)+(3 if s>0 else -2); p1=p1+r_(4); tutam(s*max(10,min(165,.62*a1))-3,po0,s*a1,p1,gen*(1+r_(.10)),.0125,lift=li,uc=uc*rng.uniform(.85,1.2),kiv=s*rng.uniform(8,18)*(1 if a1<120 else -.4),tab=tab)
    tutam(s*6-3,26,s*30-2,63,.022,.011,lift=.016,uc=.022,kiv=s*20,tab=.012)
tutam(-20,14,14,50,.021,.011,lift=.020,uc=.016,kiv=16,tab=.019)
# ense: tepeden enseye düşen kat kat gür tutamlar (arkadan görünüş; önceki sürümde arka keldi). Rastgelelik ayrı: ön taraf değişmez
_r=rng; rng=np.random.default_rng(5)
for po0,gen,tab,li,uc,L_ in((62,.026,.001,.008,.012,[(a,136) for a in range(118,246,13)]),(40,.029,.006,.012,.016,[(a,124) for a in range(112,252,15)]),(18,.031,.012,.017,.022,[(a,108) for a in range(104,262,17)]),(4,.032,.020,.019,.026,[(a,86) for a in range(112,262,21)])):
    for a1,p1 in L_: a1+=r_(4); tutam(a1+r_(5),po0,a1,p1+r_(5),gen*(1+r_(.10)),.0125,lift=li,uc=uc*rng.uniform(.8,1.2),kiv=(1 if a1<180 else -1)*rng.uniform(-10,8),tab=tab)
rng=_r
S_=nes('rd_sac',vS,fS,SA); ul=S_.data.uv_layers.new(name='uv'); li=np.empty(len(S_.data.loops),int); S_.data.loops.foreach_get('vertex_index',li); ul.data.foreach_set('uv',np.array(uS,f32)[li].ravel())
# tel tel saç (Cycles saç eğrisi)
hm=bpy.data.materials.new('rd_tel'); hm.use_nodes=True; nt=hm.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF']); hb=nt.nodes.new('ShaderNodeBsdfDiffuse'); hr=nt.nodes.new('ShaderNodeBsdfHair'); hr.component='Reflection'; hr.inputs['Color'].default_value=(1,.80,.32,1); hr.inputs['RoughnessU'].default_value=.28; hr.inputs['RoughnessV'].default_value=.9; mx=nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.36; nt.links.new(hb.outputs[0],mx.inputs[1]); nt.links.new(hr.outputs[0],mx.inputs[2])
hi=nt.nodes.new('ShaderNodeHairInfo'); ra=nt.nodes.new('ShaderNodeValToRGB'); e=ra.color_ramp.elements; e[0].color=(.80,.375,.016,1); e[1].color=(1.,.765,.19,1); e_=e.new(.45); e_.color=(1.,.585,.045,1); nt.links.new(hi.outputs['Random'],ra.inputs[0]); kr=nt.nodes.new('ShaderNodeMapRange'); kr.inputs[1].default_value=0; kr.inputs[2].default_value=.35; kr.inputs[3].default_value=.62; kr.inputs[4].default_value=1; nt.links.new(hi.outputs['Intercept'],kr.inputs[0]); vm=nt.nodes.new('ShaderNodeVectorMath'); vm.operation='SCALE'; nt.links.new(ra.outputs[0],vm.inputs[0]); nt.links.new(kr.outputs[0],vm.inputs['Scale']); nt.links.new(vm.outputs[0],hb.inputs['Color']); nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0])
hc=bpy.data.hair_curves.new('rd_teller'); hc.add_curves([18]*len(TEL)); hc.position_data.foreach_set('vector',np.concatenate(TEL).astype(f32).ravel()); ra_=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT'); ra_.data.foreach_set('value',np.concatenate(TR).astype(f32)); hc.materials.append(hm); ho=bpy.data.objects.new('rd_teller',hc); SC.collection.objects.link(ho); print('tel',len(TEL))
# saç altı kabuk
v=[];f=[];na,np_=72,30
for i in range(np_+1):
    for j in range(na):
        az=2*math.pi*j/na; d_=abs((math.degrees(az)+180)%360-180); sm=np.interp(d_,[0,14,35,55,72,88,104,125,180],[38,46,64,76,92,84,98,122,128]); v.append(yz(az,math.radians(sm*i/np_),.0022*min(1,(np_-i)/2)-.0006))
for i in range(np_):
    for j in range(na): f.append((i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j))
KB,_,_=mal('rd_kabuk',(.30,.14,.028),.5); nes('rd_kabuk',v,f,KB)
# kaş: yontma, tek parça, tutam dokulu
vS,fS,uS=[],[],[]; from mathutils.bvhtree import BVHTree; VV=D['v']; bv=BVHTree.FromPolygons([tuple(map(float,q)) for q in VV],[tuple(map(int,q)) for q in D['f']]) if False else None
mk=(VV[:,1]>.03)&(np.abs(VV[:,2]-.039)<.022); Y_=VV[mk]
def yy(x,z): d=(Y_[:,0]-x)**2+(Y_[:,2]-z)**2; i=np.argsort(d)[:12]; return float(Y_[i,1].max())
for s in(1,-1):
    n_,ns=30,14; b0=len(vS); yol=[]
    for i in range(n_): t=i/(n_-1); xx=.0165+.054*t; zz=.0410+.0045*math.sin(math.pi*min(1,t*.95)**.85)-.0045*t+(.0035 if s>0 else 0); yol.append(V((s*xx,yy(s*xx,zz)+.0005,zz)))
    for i,p in enumerate(yol):
        t=i/(n_-1); g_=(.0070*(1-.68*t**1.6))*min(1,(t+.04)/.10)**.5; tg=(yol[min(i+1,n_-1)]-yol[max(0,i-1)]).normalized(); no=V((s*.25*t,1,.1)).normalized(); up=no.cross(tg)*s; up=up if up.z>0 else -up
        for q in range(ns): a=2*math.pi*q/ns; vS.append(p+up*math.cos(a)*g_+no*math.sin(a)*.0034*(1-.5*t)); uS.append((s*3+math.cos(a)*.35+t*.5,t))
    for i in range(n_-1):
        for q in range(ns): q2=(q+1)%ns; fS.append((b0+i*ns+q,b0+i*ns+q2,b0+(i+1)*ns+q2,b0+(i+1)*ns+q))
KS,nt_,b_=mal('rd_kas',(.40,.20,.045),.5)
k_=nes('rd_kas',vS,fS,KS); ul=k_.data.uv_layers.new(name='uv'); li=np.empty(len(k_.data.loops),int); k_.data.loops.foreach_get('vertex_index',li); ul.data.foreach_set('uv',np.array(uS,f32)[li].ravel())
kok=bpy.data.objects.new('rd_bas',None); SC.collection.objects.link(kok); [setattr(o,'parent',kok) for o in list(SC.objects) if o.name.startswith('rd_') and o is not kok]
bpy.ops.wm.save_as_mainfile(filepath=A[1]); print('KAYIT',len(T.data.vertices))
if len(A)>2:
    def isik(yer,g,b,r): l=bpy.data.lights.new('l','AREA'); l.energy=g; l.size=b; l.color=r; o=bpy.data.objects.new('l',l); o.location=yer; o.rotation_euler=(V((0,0,.02))-V(yer)).to_track_quat('-Z','Y').to_euler(); SC.collection.objects.link(o)
    isik((.8,1.1,.8),20,.7,(1,.90,.78)); isik((-1.2,.9,.2),9,1.2,(.75,.87,1)); isik((-.7,-1.1,.8),26,.5,(1,.85,.7)); w=bpy.data.worlds.new('w'); SC.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.55,.68,1)
    kam=bpy.data.objects.new('k',bpy.data.cameras.new('k')); SC.collection.objects.link(kam); SC.camera=kam; kam.data.lens=85; SC.render.engine='CYCLES'; SC.cycles.samples=20; SC.cycles.use_denoising=True; SC.render.resolution_x=SC.render.resolution_y=540; SC.view_settings.view_transform='AgX'; SC.view_settings.look='AgX - Medium High Contrast'; SC.render.image_settings.file_format='JPEG'; SC.render.threads_mode='FIXED'; SC.render.threads=2
    for i,y in enumerate(eval(__import__('os').environ.get('BKAM','[(.0,1.05,.04),(.72,.78,.06),(1.05,-.15,.06)]'))): kam.location=y; kam.rotation_euler=(V((0,0,.018))-V(y)).to_track_quat('-Z','Y').to_euler(); SC.render.filepath=f'{A[2]}{i}.jpg'; bpy.ops.render.render(write_still=True)
