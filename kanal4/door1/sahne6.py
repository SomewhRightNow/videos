# sahne6.py : b1, b3 = gercek uydu + yukseklik haritasi (arazi.py), minyatur fener ve buharlilar
from mathutils import Vector
def arazi(ad,adim,kat=12.,dz=0.):
    q=np.load(f'/dev/shm/door/hr2/{ad}.npz'); E=q['E']; z,x0,y0=int(q['z']),int(q['x0']),int(q['y0']); H,W=E.shape; ix=np.arange(0,W,adim); iy=np.arange(0,H,adim); ix[-1]=W-1; iy[-1]=H-1; X,Y=np.meshgrid(ix,iy)
    lo=(x0+X/256)/2**z*360-180; la=np.degrees(np.arctan(np.sinh(np.pi*(1-2*(y0+Y/256)/2**z)))); P=np.stack([(lo-LO)*73.8/10,(la-LA)*111.2/10,E[Y,X]/10000*kat+dz],-1).astype(np.float32)
    if ad=='genis': n=np.load('/dev/shm/door/hr2/yakin.npz'); u=2**(int(n['z'])-z); h,w=n['E'].shape; cx=((x0+X/256)*u-int(n['x0']))*256; cy=((y0+Y/256)*u-int(n['y0']))*256; ic=(cx>90)&(cx<w-90)&(cy>90)&(cy<h-90); P[ic,2]=-.05
    h,w=P.shape[:2]; me=bpy.data.meshes.new(ad); me.vertices.add(h*w); me.vertices.foreach_set('co',P.reshape(-1)); i=np.arange(h*w).reshape(h,w); F=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],-1).reshape(-1,4); n=len(F); me.loops.add(n*4); me.loops.foreach_set('vertex_index',F.reshape(-1)); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,n*4,4)); me.polygons.foreach_set('use_smooth',np.ones(n,bool)); uv=me.uv_layers.new(name='uv'); U=np.stack([(X+.5)/W,1-(Y+.5)/H],-1).reshape(-1,2)[F.reshape(-1)]; uv.data.foreach_set('uv',U.astype(np.float32).reshape(-1)); me.update(); me.validate()
    m=duz('m_'+ad,(.5,.5,.5),.8); nt=m.node_tree; b=bs(m); N=nt.nodes.new; L=nt.links.new; t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/dev/shm/door/hr2/{ad}.jpg'); k=N('ShaderNodeTexImage'); k.image=bpy.data.images.load(f'/dev/shm/door/hr2/{ad}_m.png'); k.image.colorspace_settings.name='Non-Color'; L(t.outputs[0],b.inputs['Base Color'])
    r=N('ShaderNodeMapRange'); r.inputs['To Min'].default_value=.92; r.inputs['To Max'].default_value=.24; L(k.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Roughness']); tc=N('ShaderNodeTexCoord'); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=9.; no.inputs['Detail'].default_value=9; no.inputs['Roughness'].default_value=.66; L(tc.outputs['Object'],no.inputs['Vector']); bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.02; mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.55; L(k.outputs[0],mu.inputs[0]); L(mu.outputs[0],bu.inputs['Strength']); L(no.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
    me.materials.append(m); o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); return o
def toparla(once,ad): e=bpy.data.objects.new(ad,None); bpy.context.scene.collection.objects.link(e); [setattr(o,'parent',e) for o in set(bpy.data.objects)-once-{e} if o.parent is None]; return e
def harita3():
    basla(None); gok((.05,.075,.11),(.17,.24,.32),1.); arazi('genis',4); arazi('yakin',4,dz=.0008)
    mesh('uzak',[(-160,-160,-.004),(160,-160,-.004),(160,160,-.004),(-160,160,-.004)],[(0,1,2,3)],[duz('uzakm',(.0025,.0075,.018),.24)])
    g=bpy.data.lights.new('dolgu','SUN'); g.energy=1.15; g.angle=.6; g.color=(.72,.85,1.); o=bpy.data.objects.new('dolgu',g); bpy.context.scene.collection.objects.link(o); o.rotation_euler=Vector((-.45,.75,-.55)).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=False
    g=bpy.data.lights.new('gunes','SUN'); g.energy=4.2; g.angle=.03; g.color=(1,.80,.56); o=bpy.data.objects.new('gunes',g); bpy.context.scene.collection.objects.link(o); o.rotation_euler=Vector((.80,.38,-.46)).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=False
def minik(olcek=.0125):
    o0=set(bpy.data.objects); kule(kesik=None,kapi=True,ic=False,kapi_ac=0.); kaya(4.4,11.,7.,5); [setattr(o,'hide_render',True) for o in set(bpy.data.objects)-o0 if o.type=='LIGHT']; e=toparla(o0,'minik'); e.scale=(olcek,)*3; e.location=(0,0,-.045); x=mesh('ig',*kure(.017,12,8)[:2],[parla('igm',(1,.60,.24),55.)]); x.location=(0,0,.0125*34.6-.045); nokta(0,0,.0125*36-.045,2.2,(1,.55,.25),.03); return e
def b1(): harita3(); minik(); cam([(0,(17.,-13.,11.5)),(T*.55,(3.2,-5.6,3.6)),(T,(.75,-2.0,.62))],[(0,(9.,1.5,0)),(T*.55,(.6,.3,0)),(T,(0,.05,.21))],mm=34); bitir(.62)
def b3():                                                       # koseden gecen gemiler + 31 batik
    harita3(); minik(.016); R=random.Random(7); k=parla('bt',(1,.05,.02),24.); s=bpy.context.scene.collection.objects; o0=set(bpy.data.objects); gemi(); iz=duz('iz',(.95,.97,1.),.7); nt=iz.node_tree; b=bs(iz); N=nt.nodes.new; L=nt.links.new; uv=N('ShaderNodeUVMap'); sx=N('ShaderNodeSeparateXYZ'); L(uv.outputs[0],sx.inputs[0]); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.9; no.inputs['Detail'].default_value=6; tc=N('ShaderNodeTexCoord'); L(tc.outputs['Object'],no.inputs['Vector']); r=N('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.36; r.inputs['From Max'].default_value=.62; L(no.outputs[0],r.inputs[0])
    pw=N('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=1.7; L(sx.outputs[0],pw.inputs[0]); ab=N('ShaderNodeMath'); ab.operation='MULTIPLY'; L(pw.outputs[0],ab.inputs[0]); L(r.outputs[0],ab.inputs[1]); a2=N('ShaderNodeMath'); a2.operation='MULTIPLY'; L(ab.outputs[0],a2.inputs[0]); L(sx.outputs[1],a2.inputs[1]); L(a2.outputs[0],b.inputs['Alpha'])
    V=[];Fc=[];U=[]; n=14                                        # V bicimli dumen suyu: ortasi seyrek, iki kolu parlak, geriye dogru soner
    for k_ in range(n+1):
        t_=k_/n; x=4.6-26*t_; h=.55+2.3*t_
        for y_,g_ in ((-h,0),(-h*.72,.95),(-h*.30,.28),(h*.30,.28),(h*.72,.95),(h,0)): V.append((x,y_,.16)); U.append((1-t_,g_))
    for k_ in range(n):
        for q_ in range(5): a_=k_*6+q_; Fc.append((a_,a_+6,a_+7,a_+1))
    q=mesh('izm',V,Fc,[iz],[U[v] for f in Fc for v in f] if False else U); c=bpy.data.collections.new('gemic')
    for o in set(bpy.data.objects)-o0: [x.objects.unlink(o) for x in list(o.users_collection)]; c.objects.link(o)
    for i in range(96):
        o=bpy.data.objects.new('g',None); o.instance_type='COLLECTION'; o.instance_collection=c; s.link(o); o.scale=(.046,)*3; u0=R.random(); of=(R.gauss(0,.75),R.gauss(0,.75)); yn=R.choice((-1,1)); son=None
        for f in range(0,int(T*RF)+3,2):
            u=(u0+yn*f/RF*.012)%1; p=yol(u,of); d=(yol(min(u+.01,1),of)-yol(max(u-.01,0),of))*yn; a=math.atan2(d[1],d[0])
            if son is not None: a=son+(a-son+math.pi)%(2*math.pi)-math.pi
            son=a; o.location=(p[0],p[1],.012); o.rotation_euler=(0,0,a); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
        dogrusal(o)
    B=mesh('bt0',*kure(.062,10,8)[:2],[k]); B.location=(0,0,-5); t0=float(os.environ.get('T31','4.6'))
    for i in range(31):
        o=B.copy(); s.link(o); p=yol(R.uniform(.20,.62),(R.gauss(.8,.55),R.gauss(-.3,.6))); o.location=(p[0],p[1],.08); gos(o,t0+i*.07)
        if i%3==0: nokta(p[0],p[1],.3,0,(1,.08,.04),.05)
    cam([(0,(5.,-13.5,10.5)),(T,(-4.5,-11.5,8.6))],[(0,(.6,1.,0)),(T,(-.6,.6,0))],mm=34); bitir(.62)
