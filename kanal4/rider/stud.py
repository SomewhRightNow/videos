"""Otto stüdyoda: saydam zeminde ayakta (elleri çanta askısında). blender -b -t 2 --python stud.py -- cikti.png ; env KAM='x,y,z;hx,hy,hz;odak' (ayak z=0), EN BOY ORN, BAK"""
import sys,os,math,bpy,json,numpy as np; from mathutils import Vector as V,Matrix; A=sys.argv[sys.argv.index('--')+1:]; E=os.environ.get
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; AY_='/dev/shm/swing2/ayakta/'; KAY=np.array([0,-.223,-.828])
K=bpy.data.objects.new('K',None); S.collection.objects.link(K); K.location=(0,0,.828)
def al(p,ad):
    with bpy.data.libraries.load(p) as (a,b): b.objects=[o for o in a.objects if o in ad]; b.materials=[m for m in a.materials if m in('kazak2','kot','ten2','corap2','phong1SG')]
    for o in b.objects: S.collection.objects.link(o); o.parent=K; o.matrix_parent_inverse=Matrix()
    return {o.name.split('.')[0] if o.name!='ayk.001' else o.name:o for o in b.objects},{m.name.split('.')[0]:m for m in b.materials}
OB,MT=al('/dev/shm/swing2/sahne.blend',('ayk','ayk.001')); AYK=list(OB.values()); OB,_=al(E('GOVDE',AY_+'binici.blend'),('bn_el','bn_kazak','bn_bilek')); UST=OB['bn_kazak']
for n,m in(('bn_el','ten2'),('bn_kazak','kazak2'),('bn_bilek','corap2')): OB[n].data.materials.clear(); OB[n].data.materials.append(MT[m])
def co(o,x=None):
    if x is None: a=np.empty(len(o.data.vertices)*3,'f4'); o.data.vertices.foreach_get('co',a); return a.reshape(-1,3)
    o.data.vertices.foreach_set('co',np.asarray(x,'f4').ravel()); o.data.update()
D=np.load(AY_+'binici.npz'); me=bpy.data.meshes.new('kot'); me.from_pydata([tuple(map(float,p)) for p in D['kare'][-1]],[],[tuple(int(i) for i in q if i>=0) for q in D['f']]); ul=me.uv_layers.new(name='UVMap'); ul.data.foreach_set('uv',D['uv'].ravel()); me.materials.append(MT['kot']); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); KT=bpy.data.objects.new('kotpan',me); S.collection.objects.link(KT); KT.parent=K; q=KT.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=1
for o in(*OB.values(),KT): co(o,co(o)+KAY)
def sisir(Q,us=1):
    w=np.exp(-((Q[:,2]-.24)/.19)**2)*np.clip((.25-np.abs(Q[:,0]))/.07,0,1); w=w*w*(3-2*w); k=float(E('GOBEK','.34')); Q[:,0]*=1+k*.75*w; Q[:,1]=-.16+(Q[:,1]+.16)*(1+k*w)+.02*w; return Q
co(UST,sisir(co(UST))); co(KT,sisir(co(KT)))
# çizgi karakter oranı: bacak kısalır ve kalınlaşır; kazak eteği bantla kapanır
BACAK=float(E('BACAK','.70')); ZH=-.02
def kisa(Q): Q[:,2]=np.where(Q[:,2]<ZH,ZH+(Q[:,2]-ZH)*BACAK,Q[:,2]); return Q
q=kisa(co(KT)); ic=np.clip((q[:,2]+.06)/.05,0,1); q[:,0]*=1-.13*ic; yc=float(np.median(q[q[:,2]>.0][:,1])); q[:,1]=yc+(q[:,1]-yc)*(1-.13*ic); co(KT,q); co(OB['bn_bilek'],kisa(co(OB['bn_bilek'])))
u=co(UST); govde=np.abs(u[:,0])<.30; zd=np.percentile(u[govde][:,2],1.0); et=u[govde&(u[:,2]<zd+.05)]; ex,ey=np.percentile(np.abs(et[:,0]),97),[np.percentile(et[:,1],p) for p in(2,98)]; oy=(ey[0]+ey[1])/2; ry=(ey[1]-ey[0])/2; print('ETEK',zd,ex,ey)
v=[];f=[];n_=360; pr=[(.075,-.010),(.060,.010),(.045,.018),(.010,.020),(-.012,.016),(-.022,.004),(-.018,-.012),(.03,-.02)]
for z,r in pr:
    for a_ in range(n_): a=2*math.pi*a_/n_; rr=r+.0022*math.cos(a*90); c_,s_=math.cos(a),math.sin(a); v.append((math.copysign(abs(c_)**.9,c_)*(ex+rr),oy+math.copysign(abs(s_)**.9,s_)*(ry+rr),zd+z))
for i_ in range(len(pr)-1):
    for a_ in range(n_): f.append((i_*n_+a_,i_*n_+(a_+1)%n_,(i_+1)*n_+(a_+1)%n_,(i_+1)*n_+a_))
me=bpy.data.meshes.new('etek'); me.from_pydata(v,[],f); me.materials.append(MT['kazak2']); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new('etek',me); S.collection.objects.link(o); o.parent=K; o.modifiers.new('s','SUBSURF').render_levels=1
for o_,g_ in((UST,.012),(KT,.026)): q=o_.modifiers.new('t','DISPLACE'); q.strength=g_; q.mid_level=0
AY=D['ayak'].astype(float); A0=np.load('/dev/shm/sal/binici.npz')['ayak'].astype(float)
for o in AYK:
    s=0 if o['yan']<0 else 1; a=AY[0]; ex,ey,ez=[a[s*3+j] for j in range(3)]; M0=Matrix(A0[0][s*3:s*3+3].T.tolist()); R_=(Matrix([ex,ey,ez]).transposed()@M0.inverted()).to_quaternion().to_matrix(); tb=Matrix.Rotation(math.radians(70),3,'X')@Matrix.Rotation(math.radians(90-4*o['yan']),3,'Z'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(R_@tb).to_quaternion(); p_=kisa(np.array([a[6+s]+KAY]))[0]; o.location=V(p_)+R_@V((0,.015,.045)); o.scale=(1.2,)*3
KZM=MT['kazak2']
src=open('/home/user/Filmler/kanal4/rider/poz.py').read(); i=src.index("with bpy.data.libraries.load"); j=src.index("bl=" if "\nbl=" in src else "def sisir"); k=src.index("def canta"); l=src.index("canta()\n",k+20)+8
kare=[0]; FPS=24; bac=lambda t:None
exec(src[i:j].replace("KZ=next((m for m in bpy.data.materials if any(q in m.name.lower() for q in ('kazak','tisort','gomlek','ust'))),None)","KZ=KZM")); exec(src[k:l])
def ifade(ad):   # yüz ifadesi: 'saskin' (ağız açık, kaş kalkık), 'korku' (küçük o ağız), 'sevinc' (geniş açık gülüş)
    P=dict(saskin=(.0205,.0250,-.0690,.015),korku=(.0150,.0160,-.0650,.012),sevinc=(.0300,.0215,-.0630,.009))[ad]; a,b,zc,kas=P
    o=next(o for o in bpy.data.objects if o.name.startswith('rd_ten')); Q=co(o); C=np.empty(len(Q)*4,'f4'); ca=o.data.color_attributes['yz']; ca.data.foreach_get('color',C); C=C.reshape(-1,4)
    on=Q[:,1]>.055; x,z=Q[:,0].copy(),Q[:,2].copy()
    ust=np.clip(-(z-zc)/b,-1,1)*(ad=='sevinc')   # gülüşte üst kenar düz
    d=np.sqrt((x/(a*(1-.25*np.clip(ust,0,1))))**2+((z-zc)/(b*np.where((z>zc)&(ad=='sevinc'),.55,1)))**2); d[~on]=9
    sil=on&(np.abs(x)<.046)&(z<-.040)&(z>-.095); ten=np.array([.76,.365,.20]); k=np.clip((.046-np.abs(x))/.012,0,1)*np.clip((-.040-z)/.006,0,1); C[sil,:3]=C[sil,:3]*(1-k[sil,None])+ten*k[sil,None]
    ic=d<1; Q[:,1]-=np.where(ic,.034*(1-d**5),0); Q[:,1]+=.0030*np.exp(-((d-1.10)/.13)**2)*on; alt=on&(z<zc)&(d>=1); Q[alt,2]-=.004*np.exp(-((d[alt]-1)/.6)**2)
    du=np.clip(1-np.abs(d-1.06)/.16,0,1)[:,None]; C[:,:3]=C[:,:3]*(1-du*.75)+np.array([.60,.17,.12])*du*.75
    g=np.clip((1.0-d)/.07,0,1)[:,None]; r=np.tile(np.array([.055,.006,.006]),(len(Q),1)); zt=(z-zc)/b; dil=np.clip((-.25-zt-.35*(x/a)**2)/.12,0,1)[:,None]; r=r*(1-dil)+np.array([.68,.14,.12])*dil; us=.55 if ad=='sevinc' else 1.; dis=(np.clip((zt-(.50*us))/.05,0,1)*(np.abs(x)<a*.80))[:,None]; r=r*(1-dis)+np.array([.92,.89,.82])*dis; Q[:,1]+=np.where(ic,(.022*dis[:,0]+.012*dil[:,0])*(1-d**4),0); C[:,:3]=C[:,:3]*(1-g)+r*g
    ca.data.foreach_set('color',C.astype('f4').ravel()); co(o,Q)
    for o in bpy.data.objects:
        if o.name.startswith('rd_kas'): q=co(o); q[:,2]+=kas-.004*(np.abs(q[:,0])/.07)*(1 if ad!='korku' else 2.2); q[:,1]-=.0035; co(o,q)
    print('IFADE',ad,[o.name for o in bpy.data.objects if o.name.startswith('rd_')])
if E('IFADE'): ifade(E('IFADE'))
if E('GOZ'):   # bakış: 'sağa,yukarı' derece
    gx,gy=[math.radians(float(q)) for q in E('GOZ').split(',')]
    for o in bpy.data.objects:
        if o.name.startswith('rd_goz'): o.rotation_euler=(o.rotation_euler[0]+gy,0,o.rotation_euler[2]+gx)
b_=next(n for n in KZM.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); i_=b_.inputs['Base Color']
if i_.links: f0=i_.links[0].from_socket; mu=KZM.node_tree.nodes.new('ShaderNodeVectorMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=(1.45,1.22,.88); KZM.node_tree.links.new(f0,mu.inputs[0]); KZM.node_tree.links.new(mu.outputs[0],i_)
if E('DUNYA'):   # küçük dünya + gideceği yerler
    import bmesh; ZY=.828-(.828-.02)*BACAK-.045; RD=7.; TEP=V((0,0,ZY-RD))
    def mlz(ad,r,p=.6,**k): return dn('dn_'+ad,r,p,**k)
    def ekle(ad,bm,m,duz=True): me=bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[not duz]*len(me.polygons)); o=bpy.data.objects.new(ad,me); S.collection.objects.link(o); return o
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=7,radius=RD); CM=mlz('cim',(.16,.42,.07),.9); d_=ekle('dunya',bm,CM,False); d_.location=TEP
    nt=CM.node_tree; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.1; n.inputs['Detail'].default_value=5; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector']); ra=nt.nodes.new('ShaderNodeValToRGB'); e=ra.color_ramp.elements; e[0].position=.38; e[1].position=.66; e[0].color=(.045,.20,.018,1); e[1].color=(.14,.36,.035,1); nt.links.new(n.outputs[0],ra.inputs[0]); nt.links.new(ra.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    def dik(o,x,y,don=0,bat=.03):   # küre üstüne, yüzeye dik oturt
        u=V((x,y,math.sqrt(RD*RD-x*x-y*y))).normalized(); o.rotation_mode='QUATERNION'; o.rotation_quaternion=V((0,0,1)).rotation_difference(u)@Matrix.Rotation(math.radians(don),3,'Z').to_quaternion(); o.location=TEP+u*(RD-bat)
    def getir(p,ad,boy,x,y,don,m=None):
        with bpy.data.libraries.load(p) as (a,b): b.objects=[q for q in a.objects if q in ad]
        for o in b.objects:
            S.collection.objects.link(o); o.parent=None; o.scale=(boy,)*3; dik(o,x,y,don)
            if m: o.data.materials.clear(); o.data.materials.append(m)
    getir('/dev/shm/sal/sahne.blend',('kule',),2.55/328,*eval(E('P1','(.95,-2.3)')),20,mlz('demir',(.36,.19,.095),.55)); getir('/dev/shm/swing2/sahne.blend',('burj','burjcati'),3.3/829,*eval(E('P2','(-.78,-3.0)')),0,mlz('cam',(.42,.55,.68),.22,Metallic=.55))
    def parca(o_,x,y,don): dik(o_,x,y,don)
    # piramitler
    for x,y,b in eval(E('P3','((-3.0,-1.7,.75),(-3.6,-2.2,.55))')): bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=4,radius1=b,radius2=0,depth=b*.95,matrix=Matrix.Translation((0,0,b*.47))); o=ekle('piramit',bm,mlz('kum',(.78,.55,.27),.85)); dik(o,x,y,30)
    # Galata kulesi
    def silo(L,ad,m,x,y,sg=64,duz=False):
        bm=bmesh.new()
        for z0,h,r1,r2 in L: bmesh.ops.create_cone(bm,cap_ends=True,segments=sg,radius1=r1,radius2=r2,depth=h,matrix=Matrix.Translation((0,0,z0+h/2)))
        o=ekle(ad,bm,m,duz); q=o.modifiers.new('e','EDGE_SPLIT'); q.split_angle=.6; dik(o,x,y); return o
    gx=eval(E('P4','(-2.0,-1.9)')); silo([(0,1.05,.27,.25),(1.05,.05,.29,.29),(1.10,.22,.245,.245),(1.32,.04,.28,.28)],'galata',mlz('tas',(.66,.55,.42),.85),*gx); silo([(1.36,.52,.285,.0)],'galatacati',mlz('kursun',(.17,.20,.26),.5),*gx)
    silo([(1.14,.13,.248,.248)],'gp',mlz('pencere',(.05,.04,.035),.4),*gx)
    # Golden Gate
    def kb(bm,x,z,b,d,h): bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((x,0,z))@Matrix.Diagonal((b,d,h,1)))
    bm=bmesh.new()
    for s_ in(-1,1):
        for q in(-1,1): bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((s_*.95,q*.13,.85))@Matrix.Diagonal((.09,.07,1.9,1)))
        for z in(.55,.95,1.35,1.72): bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((s_*.95,0,z))@Matrix.Diagonal((.07,.3,.07,1)))
    bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((0,0,.48))@Matrix.Diagonal((4.2,.30,.05,1)))
    for q in(-.13,.13):
        N_=90
        for a_ in range(N_):
            x0=-2.1+4.2*a_/N_; x1=x0+4.2/N_; zf=lambda x: .55+1.22*(abs(x)/.95)**2 if abs(x)<.95 else max(.5,1.77-1.15*(abs(x)-.95)); z0,z1=zf(x0),zf(x1); dx,dz=x1-x0,z1-z0; bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation(((x0+x1)/2,q,(z0+z1)/2))@Matrix.Rotation(-math.atan2(dz,dx),4,'Y')@Matrix.Diagonal((math.hypot(dx,dz)*1.1,.026,.026,1)))
            if a_%3==0: bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Translation((x0,q,(z0+.48)/2))@Matrix.Diagonal((.009,.009,max(.01,z0-.48),1)))
    o=ekle('gg',bm,mlz('ggk',(.62,.085,.035),.5)); gx_,gy_=eval(E('P5','(3.25,-2.6)')); o.location=(gx_,gy_,ZY-1.04); o.rotation_euler=(0,0,math.radians(-10))
    # bulutlar
    rb=np.random.default_rng(3); BU=mlz('bulut',(.93,.95,.98),.9); BU.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.3
    for cx,cy,cz,b in eval(E('BUL_','((-4.3,-5.5,3.5,.9),(4.6,-6,3.7,1.0),(.6,-7,4.6,.8),(-5.6,-6,1.9,.7),(7.1,-6,2.0,.7))')):
        bm=bmesh.new()
        for q in range(15): u_=rb.uniform(-1,1); r=b*(.42*(1-.55*abs(u_))+.10*rb.random()); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=r,matrix=Matrix.Translation((cx+u_*b*1.25,cy+rb.uniform(-.25,.25)*b,cz+r*.55+rb.uniform(0,.12)*b)))
        o=ekle('bulut',bm,BU,False); q=o.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=.05*b; q.use_smooth_shade=True; q=o.modifiers.new('y','SMOOTH'); q.iterations=8
def isik(y,g,b,r,h=(0,.05,1.2)): q=bpy.data.lights.new('l','AREA'); q.energy=g; q.size=b; q.color=r; o=bpy.data.objects.new('l',q); o.location=y; o.rotation_euler=(V(h)-V(y)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
if E('SINEMA'):   # akşam: güneş arkada solda, yumuşak ön ışık
    isik((1.5,2.6,2.5),62,1.5,(1,.86,.72)); isik((-2.6,1.6,1.3),9,2.,(.62,.78,1)); isik((1.5,-1.9,2.3),330,.5,(1,.55,.24)); isik((-1.7,-1.7,2.4),110,.6,(1,.66,.40)); isik((0,1.9,2.0),7,.3,(1,.95,.9))
else: isik((-1.6,2.4,2.6),95,1.1,(1,.93,.84)); isik((2.4,1.8,1.5),34,1.6,(.78,.88,1)); isik((1.5,-1.8,2.7),120,.8,(1,.84,.62)); isik((-1.8,-1.6,2.2),60,.8,(.75,.88,1))
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.50,.62,.80,1); w.node_tree.nodes['Background'].inputs[1].default_value=float(E('GOK','.55'))
a_,b_,f_=E('KAM','.55,3.4,1.25;0,.05,.93;62').split(';'); kam=bpy.data.objects.new('k',bpy.data.cameras.new('k')); S.collection.objects.link(kam); S.camera=kam; kam.data.lens=float(f_); y=V(eval('('+a_+')')); kam.location=y; kam.rotation_euler=(V(eval('('+b_+')'))-y).to_track_quat('-Z','Y').to_euler()
if E('DUNYA'): q=bpy.data.lights.new('gs','SUN'); q.energy=2.3; q.angle=.02; q.color=(1,.93,.82); o=bpy.data.objects.new('gs',q); o.rotation_euler=V((.55,-.75,-.62)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
S.render.engine='CYCLES'; c=S.cycles; c.samples=int(E('ORN','16')); c.use_denoising=True; S.render.resolution_x=int(E('EN','500')); S.render.resolution_y=int(E('BOY','800')); S.render.film_transparent=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.render.filepath=A[0]; bpy.ops.render.render(write_still=True); print('CIZILDI')
