# orman.py : taiga1 dekor kiti (Blender). Karli ladin ormani, arazi, tomruk kulube, bahce, esya. Olculer metre. Kamera genelde -Y tarafindan bakar.
from motor import *; import bmesh; from mathutils import noise as NZ
PH=kit.PH; R_=random.Random
def nodlar(m): return m.node_tree.nodes.new,m.node_tree.links.new
def kar_ort(m,az=.25,cok=.6,sc=2.2,renk=(.80,.86,.95),guc=1.):
    """malzemenin ustune kar: yukari bakan yuzler + gurultu -> beyaz (dunya normali)"""
    N,L=nodlar(m); out=next(n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL'); eski=out.inputs[0].links[0].from_socket
    g=N('ShaderNodeNewGeometry'); s=N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'],s.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=3; L(g.outputs['Position'],n.inputs['Vector'])
    a=N('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.7; L(n.outputs[0],a.inputs[0]); L(s.outputs[2],a.inputs[2]); r=N('ShaderNodeMapRange'); r.inputs['From Min'].default_value=az+.35; r.inputs['From Max'].default_value=cok+.35; r.inputs['To Max'].default_value=guc; L(a.outputs[0],r.inputs[0])
    b=N('ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=.75; mx=N('ShaderNodeMixShader'); L(r.outputs[0],mx.inputs[0]); L(eski,mx.inputs[1]); L(b.outputs[0],mx.inputs[2]); L(mx.outputs[0],out.inputs[0]); return m
def kar_mal(ad='kar',tex='snow_02',sc=.35,ton=(.83,.89,.98),nor=1.):
    m=pbr(ad,tex,sc,ton,nor=nor,puruz=.62,uv='obj'); b=bs(m); N,L=nodlar(m); tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.55; n.inputs['Detail'].default_value=5; L(tc.outputs['Object'],n.inputs['Vector']); bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.25; bu.inputs['Strength'].default_value=.5; L(n.outputs[0],bu.inputs['Height']); q=b.inputs['Normal'].links[0].from_socket; L(q,bu.inputs['Normal']); L(bu.outputs[0],b.inputs['Normal'])
    b.inputs['Specular IOR Level'].default_value=.35; return m
_AG=None
def agaclar(kar=.5,yesil=(1,1,1)):
    """3 ladin (Poly Haven CC0, 5,7-8,7 m) -> tek mesh kaynaklari; kar 0..1"""
    global _AG
    if _AG: return _AG
    e=model('fir_sapling_medium'); L=[]
    for o in [x for x in bpy.data.objects if x.type=='MESH' and x.name.startswith('fir_sapling_medium') and 'LOD0' in x.name]:
        bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.data.update(); L.append(o.data)
    for o in [x for x in bpy.data.objects if x.name.startswith('fir_sapling_medium')]: bpy.data.objects.remove(o)
    for m in {x for me in L for x in me.materials}:
        b=bs(m); c=b.inputs['Base Color']; N,Lk=nodlar(m)
        if c.links: s=c.links[0].from_socket; h=N('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=.75; h.inputs['Value'].default_value=.62; Lk(s,h.inputs['Color']); mu=N('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; Lk(h.outputs[0],mu.inputs[6]); mu.inputs[7].default_value=(*yesil,1); Lk(mu.outputs[2],c)
        b.inputs['Transmission Weight'].default_value=0
        if kar: kar_ort(m,.75-kar*1.1,1.05-kar*1.1,1.6)
    for me in L:                                                  # tabani 0'a, merkeze
        a=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',a); a=a.reshape(-1,3); z=a[:,2]<a[:,2].min()+.15; a-=[*a[z][:,:2].mean(0),a[:,2].min()+.05]; me.vertices.foreach_set('co',a.ravel()); me.update()
    _AG=L; return L
def dik(yer,boy,tohum=0,tur=None,yat=0.):
    """tek agac: boy metre"""
    A=agaclar(); r=R_(tohum*7919+3); k=r.randrange(3) if tur is None else tur; o=bpy.data.objects.new('ag',A[k]); bpy.context.scene.collection.objects.link(o); s=boy/(8.74,7.68,5.75)[k]; e=r.uniform(.72,.92); o.scale=(s*e,s*e,s); o.location=yer; o.rotation_euler=(math.radians(r.uniform(-2,2)+yat),math.radians(r.uniform(-2,2)),r.uniform(0,6.28)); return o
def orman(zf,kutu,n,bos=lambda x,y:False,boy=(9,19),tohum=1,ara=1.6):
    """zf(x,y)->z ; kutu=(x0,x1,y0,y1); bos True ise agac yok; Poisson aralik"""
    r=R_(tohum); P=[]; g=0
    while len(P)<n and g<n*30:
        g+=1; x,y=r.uniform(*kutu[:2]),r.uniform(*kutu[2:])
        if bos(x,y) or any((x-a)**2+(y-b)**2<ara*ara for a,b in P[-400:]): continue
        P.append((x,y)); dik((x,y,zf(x,y)),r.uniform(*boy)*(.6+.4*r.random()),tohum*1000+len(P))
    return P
def arazi(zf,kutu,adim,mat,ad='yer',uv=.2):
    xs=np.arange(kutu[0],kutu[1]+adim/2,adim); ys=np.arange(kutu[2],kutu[3]+adim/2,adim); X,Y=np.meshgrid(xs,ys); Z=np.array([[zf(x,y) for x in xs] for y in ys]); h,w=X.shape; V_=np.stack([X,Y,Z],-1).reshape(-1,3); I=np.arange(h*w).reshape(h,w); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
    return mesh(ad,V_,[tuple(map(int,f)) for f in F],[mat],np.stack([X*uv,Y*uv],-1).reshape(-1,2))
def nz(x,y,sc,t=0): return NZ.noise(V((x*sc,y*sc,t)))
# ------------------------------------------------------------------ kulube
def odun_mal(ad,ton=(1,1,1),tex='medieval_wood',sc=.9,kir=.5): return pbr(ad,tex,sc,ton,kir=kir,uv='uv')
def kutuk(a,b,r,mat,uc=None,tohum=0,n=14,ad='kutuk'):
    """a->b tomruk; hafif egri, capi degisken; uclari acik renk"""
    a,b=V(a),V(b); d=b-a; L=d.length; d.normalize(); u=d.orthogonal().normalized(); w=d.cross(u); m=max(3,int(L/.35)); R=R_(tohum); f=R.uniform(0,50); vs=[];uv=[];fs=[]
    for i in range(m+1):
        t=i/m; c=a+d*(L*t)+u*.03*NZ.noise(V((t*L*.6,f,0)))+w*.03*NZ.noise(V((t*L*.6,f,9)))
        for j in range(n+1): q=2*math.pi*j/n; rr=r*(1+.05*NZ.noise(V((t*L*1.3,math.cos(q)+f,math.sin(q))))); vs.append(c+u*rr*math.cos(q)+w*rr*math.sin(q)); uv.append((t*L*.55+f,j/n*r*6.28*.9+f))
    for i in range(m):
        for j in range(n): k=i*(n+1)+j; fs.append((k,k+1,k+n+2,k+n+1))
    mi=[0]*len(fs); k0=len(vs)
    for i,s in ((0,1),(m,-1)):
        c=vs[i*(n+1):i*(n+1)+n]; k=len(vs); o_=sum(c,V())/n; vs+= [o_]+[V(x) for x in c]; uv+=[(f+.5,f+.5)]+[(f+.5+.12*math.cos(6.28*j/n),f+.5+.12*math.sin(6.28*j/n)) for j in range(n)]
        for j in range(n): t=(k,k+1+j,k+1+(j+1)%n); fs.append(t if s<0 else t[::-1]); mi.append(1 if uc else 0)
    return mesh(ad,vs,fs,[mat]+([uc] if uc else []),uv,mi)
def duvar(eks,sabit,u0,u1,r,sira,mat,uc,bosluk=(),z0=0.,tohum=0,kay=0.):
    """eks 'x'/'y' boyunca uzanan tomruk duvar; bosluk=[(u0,u1,z0,z1)] kapi/pencere"""
    O=[]
    for k in range(sira):
        z=z0+r+(k+kay)*2*r*.93; P=[(u0,u1)]
        for a,b,c,d in bosluk:
            if c<z<d: P=[q for (s,e) in P for q in ((s,min(e,a)),(max(s,b),e)) if q[1]-q[0]>.08]
        for i,(s,e) in enumerate(P):
            t=lambda q:(q,sabit,z) if eks=='x' else (sabit,q,z); O.append(kutuk(t(s),t(e),r*R_(tohum+k).uniform(.94,1.05),mat,uc,tohum*50+k*3+i))
    return O
def cati(w,d,z0,yuk,sac,mat,kar=.28,on=True,arka=True,ust=None,tohum=3):
    """besik cati: mahya X boyunca; tahtalar + ustunde kalin yuvarlak kar"""
    O=[]
    for s in ([-1] if on else [])+([1] if arka else []):
        eg=math.hypot(d/2+sac,yuk*(d/2+sac)/(d/2)); n=int((w+2*sac)/.24)
        for i in range(n):
            x=-w/2-sac+(i+.5)*(w+2*sac)/n; o=kutu(0,0,0,.225,eg*R_(tohum+i).uniform(.97,1.03),.03,mat,'ct'); a=math.atan2(yuk,d/2); o.rotation_euler=(-s*a,R_(i*3).uniform(-.02,.02),0); y=s*(d/2+sac)/2; o.location=(x,y,z0+yuk-abs(y)*yuk/(d/2)+R_(i*5).uniform(0,.018))
            me=o.data; l=me.uv_layers.new(name='uv'); ko=np.array([me.vertices[v].co for p in me.polygons for v in p.vertices]); l.data.foreach_set('uv',np.stack([ko[:,1]*.5+i*.37,ko[:,0]*.5+i*.21],-1).astype(np.float32).ravel()); O.append(o)
    if kar:
        nx,ny=70,46; hx=w/2+sac+.10; hy=d/2+sac+.12; vs=[];fs=[]
        for k,al in ((0,0),(1,1)):
            for j in range(ny+1):
                for i in range(nx+1):
                    x=-hx+2*hx*i/nx; y=-hy+2*hy*j/ny; k_=min(1,min(hx-abs(x),hy-abs(y))/.22); h=kar*math.sqrt(max(0,1-(1-k_)**2))*(1+.35*nz(x,y,.9,tohum)+.12*nz(x,y,3.1,4)); base=z0+yuk-math.sqrt(y*y+.02)*yuk/(d/2)+.05; vs.append((x+(.05*nz(y,2,2.) if k_<1 else 0),y,base+(h if al==0 else -.02)))
        M_=(nx+1)*(ny+1)
        for j in range(ny):
            if not on and -hy+2*hy*(j+.5)/ny<0: continue
            for i in range(nx): a=j*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1)); fs.append((a+M_,a+nx+1+M_,a+nx+2+M_,a+1+M_))
        o=mesh('catikar',vs,fs,[ust or kar_mal('ckar',sc=.8)]); O.append(o)
    return O
def nokta2(x,y,z,g,renk=(1,.55,.22),r=.08):
    l=bpy.data.lights.new('n','POINT'); l.energy=g; l.color=renk; l.shadow_soft_size=r; o=bpy.data.objects.new('n',l); o.location=(x,y,z); bpy.context.scene.collection.objects.link(o); return o
def titre(l,T,g,guc=.22,tohum=0,hz=(7.3,11.9,3.1)):              # ates isigi titremesi
    for f in range(int(T*RF)+3): t=f/RF; l.data.energy=g*(1+guc*(.5*math.sin(hz[0]*t+tohum)+.3*math.sin(hz[1]*t+tohum*2)+.4*math.sin(hz[2]*t))); l.data.keyframe_insert('energy',frame=f)
def gunes(guc,yon,renk,aci=1.):
    l=bpy.data.lights.new('g','SUN'); l.energy=guc; l.color=renk; l.angle=math.radians(aci); o=bpy.data.objects.new('g',l); o.rotation_euler=V(yon).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def sis(kutu,yog,renk=(.7,.8,1.),ani=.2):
    a,b,c,d,e,f=kutu; o=globals()['kutu']((a+b)/2,(c+d)/2,(e+f)/2,b-a,d-c,f-e,None,'sis') if 0 else mesh('sis',[(x,y,z) for x in (a,b) for y in (c,d) for z in (e,f)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],[duz('sm',(0,0,0))],smooth=False)
    m=o.data.materials[0]; N,L=nodlar(m); v=N('ShaderNodeVolumePrincipled'); v.inputs['Color'].default_value=(*renk,1); v.inputs['Density'].default_value=yog; v.inputs['Anisotropy'].default_value=ani; out=next(n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL'); [m.node_tree.links.remove(l) for l in list(out.inputs[0].links)]; L(v.outputs[0],out.inputs['Volume']); return o
