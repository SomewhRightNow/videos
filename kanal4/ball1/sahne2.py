# sahne.py icine exec edilir: dekorlar
G=9.1; DK='/dev/shm/ball/dk'
def resim(ad,f,puruz=.6,**k):
    m=duz(ad,(1,1,1),puruz,**k); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f); nt.links.new(t.outputs[0],bs(m).inputs['Base Color']); return m
def isikli(ad,renk,guc): m=duz(ad,renk,.5,Emission_Strength=guc); bs(m).inputs['Emission Color'].default_value=(*renk,1); return m
def kutu(ad,a,b,mat,par=None,uvo=.25,pah=.02):
    (x0,y0,z0),(x1,y1,z1)=a,b; vs=[];fs=[];uv=[]
    for P in (((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)),((x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)),((x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)),((x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)),((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)),((x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0))):
        b_=len(vs); vs+=P; fs.append((b_,b_+1,b_+2,b_+3)); e=V(P[1])-V(P[0]); f=V(P[3])-V(P[0]); L,K_=e.length*uvo,f.length*uvo; o=(x0*.37+z0*.21)%1; uv+= [(o,o),(o+L,o),(o+L,o+K_),(o,o+K_)] if L>K_ else [(o,o),(o,o+L),(o+K_,o+L),(o+K_,o)]
    o=mesh(ad,vs,fs,[mat],uv,par=par,smooth=False)
    if pah: import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bm.to_mesh(o.data); bm.free(); m=o.modifiers.new('p','BEVEL'); m.width=pah; m.segments=2
    return o
def duvar(tex,y=6,z=-1,olcek=.10,ton=(1,1,1),boy=16,yuk=14): return mesh('duvar',[(-boy,y,z),(boy,y,z),(boy,y,z+yuk),(-boy,y,z+yuk)],[(0,1,2,3)],[pbr('dv',tex,1.,ton)],[(x*olcek,q*olcek) for x,q in ((-boy,0),(boy,0),(boy,yuk),(-boy,yuk))])
def cim(n=52000,x=(-9,9),y=(-5,16),z=-1.,boy=.55,renk=(.10,.19,.035),bosluk=None,tohum=2,kuru=.25):
    """gercek ot yapraklari (tek mesh, numpy); bosluk=(x,y,r) topun altinda ezik"""
    R=np.random.default_rng(tohum); px=R.uniform(*x,n); py=y[0]+(y[1]-y[0])*R.random(n)**1.5; h=boy*R.uniform(.35,1.,n)*(1+.25*np.sin(px*1.7)*np.sin(py*1.3)); a=R.uniform(0,2*np.pi,n); e=R.uniform(.1,.75,n)*h; w=R.uniform(.010,.020,n)*(1+.10*np.maximum(0,py+2))
    if bosluk: d=np.hypot(px-bosluk[0],py-bosluk[1])/bosluk[2]; h*=np.clip(d*1.1-.15,.12,1)
    A=[];K_=4
    for k in range(K_+1):
        u=k/K_; ww=w*(1-u**1.6)+.0008; cx=px+np.cos(a)*e*u*u; cy=py+np.sin(a)*e*u*u; cz=z+h*u*(1-.18*u*(e/h)); 
        for s in (-1,1): A.append(np.stack([cx-np.sin(a)*ww*s,cy+np.cos(a)*ww*s,cz],1))
    P=np.stack(A,1).reshape(-1,3); m=K_*2+2; b=(np.arange(n)*m)[:,None]; F=np.concatenate([b+np.array([[2*k,2*k+1,2*k+3,2*k+2]]) for k in range(K_)],1).reshape(-1,4)
    me=bpy.data.meshes.new('ot'); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.update(); 
    c=me.color_attributes.new('r','FLOAT_COLOR','POINT'); t=R.random(n); g=np.array(renk)[None]*(0.55+.9*t[:,None]); q=R.random(n)<kuru; g[q]=np.array([.30,.24,.09])*(.5+.6*t[q][:,None]); u=np.repeat(np.linspace(.35,1.15,K_+1),2); col=np.ones((n,m,4)); col[...,:3]=g[:,None]*u[None,:,None]; c.data.foreach_set('color',col.astype(np.float32).ravel())
    mt=duz('ot',(1,1,1),.55); nt=mt.node_tree; at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='r'; nt.links.new(at.outputs[0],bs(mt).inputs['Base Color']); tr=nt.nodes.new('ShaderNodeBsdfTranslucent'); nt.links.new(at.outputs[0],tr.inputs[0]); mx=nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.30; nt.links.new(bs(mt).outputs[0],mx.inputs[1]); nt.links.new(tr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0]); me.materials.append(mt); me.shade_smooth(); o=bpy.data.objects.new('ot',me); bpy.context.scene.collection.objects.link(o); return o
def zemin(tex='leafy_grass',z=-1.,olcek=.12,ton=(.6,.7,.5),boy=60): return mesh('zem',[(-boy,-boy,z),(boy,-boy,z),(boy,boy,z),(-boy,boy,z)],[(0,1,2,3)],[pbr('zem',tex,1.,ton)],[(x*olcek,y*olcek) for x,y in ((-boy,-boy),(boy,-boy),(boy,boy),(-boy,boy))])
def stirling(par):
    """1540'lar: kucuk, yamru, birkac parca kalin deriden; disaridan kaba dikis"""
    R=random.Random(5); Fz=[R.uniform(0,6.28) for _ in range(9)]; N=7; al=math.radians(44)
    def yr(d):
        r=.80+.030*math.sin(3*d.x+Fz[0])*math.sin(2.3*d.y+Fz[1])+.022*math.sin(5*d.z+Fz[2]+2*d.x)+.012*math.sin(9*d.x+Fz[3])*math.sin(8*d.y+Fz[4]); r*=1-.05*max(0,-d.z)**2
        l=math.asin(max(-1,min(1,d.z))); s=min(abs(abs(l)-al),9)
        if abs(l)<al+.02: p=(math.atan2(d.y,d.x)+.14*math.sin(3*l))%(2*math.pi/N); s=min(s,min(p,2*math.pi/N-p)*math.cos(l))
        return r-.050*math.exp(-(s/.030)**2)+.016*math.exp(-((s-.085)/.04)**2)
    vs,fs=kure(1,300,150); D=[V(v) for v in vs]; k=pbr('deri','brown_leather',1.7,(1.15,.88,.62),nor=2.2,kir=.6,uv='obj'); o=mesh('st',[d*yr(d) for d in D],fs,[k],par=par); T=[]
    P=lambda l,p,h=0:(lambda d:d*(yr(d)+h))(V((math.cos(l)*math.cos(p),math.cos(l)*math.sin(p),math.sin(l))))
    for sg in (1,-1):
        for i in range(64): p=2*math.pi*i/64; q=.030*(1 if i%2 else -1); T.append(boru(egri([P(sg*al-.065,p,-.004),P(sg*al-.045,p+q*.3,.012),P(sg*al,p+q*.5,.030),P(sg*al+.045,p+q*.7,.012),P(sg*al+.065,p+q,-.004)],4),.0075,6))
    for g in range(N):
        for i in range(15): l=-al+2*al*(i+.5)/15; p=2*math.pi*g/N-.14*math.sin(3*l); w=.060/math.cos(l); T.append(boru(egri([P(l,p-w,-.004),P(l+.01,p-w*.7,.012),P(l+.015,p,.028),P(l+.02,p+w*.7,.012),P(l+.03,p+w,-.004)],4),.0075,6))
    topla('kaba',T,pbr('sicim','fabric_leather_02',3,(1.7,1.4,1.0),gri=True),par); return o
def b1():                                                       # Stirling topu, tavan arasinda
    basla('industrial_wooden_attic',.55,20,arka=.6); masa('dark_wooden_planks',z=-.78,olcek=.10,ton=(.9,.8,.7)); m=pbr('kiris','old_planks_02',1.,(.75,.62,.5)); [kutu('k',(x,3.2,-.8),(x+.7,3.9,8),m) for x in (-5.2,-1.9,1.7,4.6)]; duvar('castle_brick_07',4.4,ton=(.8,.75,.68)); R=bos(); stirling(R); spot((3.6,-2.6,4.6),(0,0,0),3200,34,(1,.80,.52),.2); alan((-3.5,-2.5,1.5),(0,0,0),260,1.5,(.5,.68,1)); toz(150,kutu=((-2.6,2.8),(-2.2,2.2),(-.7,2.4)),r=.0030,T=T)
    kf(R,'rotation_euler',[(0,rad(16,6,-20)),(T,rad(16,6,16))],'LINEAR'); kamera([(0,(-2.0,-3.8,1.4)),(T,(.4,-2.8,.55))],[(0,(0,0,-.05)),(T,(0,0,-.02))],50,2.2,T=T,odak=[(0,3.9),(T,2.1)])
def b1c():                                                      # ahsap duvar kaplamasinin arkasindan cikar
    basla('industrial_wooden_attic',.16,20,arka=.3); m=pbr('lam','dark_wooden_planks',1.,(1.2,1.0,.8)); masa('dark_wooden_planks',z=-2.6,olcek=.10,ton=(.7,.6,.5)); w=1.42
    for i in range(-5,6):
        if i in (0,): continue
        kutu('l',(i*w-w/2+.02,0,-2.6),(i*w+w/2-.02,.16,6),m,pah=.03); 
    [kutu('y',(-9,-.12,z),(9,.0,z+.22),m,pah=.04) if z>2 or z<-2 else None for z in (-2.5,2.6)]
    e=bos('kapak',(-w/2+.02,0,0)); kutu('l0',(0.01,0,-2.3),(w-.04,.16,2.58),m,par=e,pah=.03); kf(e,'rotation_euler',[(0,rad(0,0,0)),(T*.12,rad(0,0,0)),(T*.55,rad(0,0,-104)),(T,rad(0,0,-112))]); duvar('castle_brick_07',2.6,z=-2.6,ton=(.7,.62,.55)); kutu('raf',(-3,.3,-1.05),(3,2.5,-.80),pbr('raf','old_planks_02',1.,(.7,.58,.46))); R=bos(yer=(0,1.15,-.02)); stirling(R); R.rotation_euler=rad(18,4,30)
    spot((1.7,-5.4,2.6),(0,1.1,-.1),3600,22,(1,.83,.58),.12); alan((-4,-3,2),(0,0,0),45,2,(.45,.62,1)); toz(170,kutu=((-1.6,1.8),(-3,1.0),(-1.2,1.6)),r=.0032,T=T,sur=.2); kamera([(0,(.9,-6.4,.7)),(T,(.10,-2.4,.25))],[(0,(0,0,0)),(T,(0,1.1,-.05))],46,2.4,T=T,odak=[(0,6.3),(T*.5,4.6),(T,2.9)])
def ince_cam(o):                                                 # cift duvarli cam 2 sicramada kara cikar -> saydam + yuzey parlamasi
    for x in [o]+list(o.children_recursive):
        for sl in getattr(x,'material_slots',[]):
            m=sl.material
            if not m or not m.node_tree: continue
            b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None); g=any(n.type=='BSDF_GLASS' for n in m.node_tree.nodes)
            print('MAT',x.name,m.name,b and round(b.inputs['Transmission Weight'].default_value,2),b and b.inputs['Transmission Weight'].is_linked,b and b.inputs['Alpha'].is_linked,g)
            if not (g or 'glass' in m.name.lower() or (b and (b.inputs['Transmission Weight'].default_value>.3))): continue
            nt=m.node_tree; nt.nodes.clear(); a=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.97,.97,.95,1); gl=nt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.05; fr=nt.nodes.new('ShaderNodeLayerWeight'); fr.inputs['Blend'].default_value=.22
            nt.links.new(fr.outputs['Fresnel'],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(gl.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],a.inputs[0])
def ampul(par,yer,guc=60,yan=None):
    e=model('lightbulb_01',(0,0,0),G*1.5,(180,0,0)); ince_cam(e); e.parent=par; e.location=yer; fl=isikli('filaman',(1,.55,.18),guc); P=[V((.10*math.sin(k*1.3),.0+.02*math.cos(k*2.6),-.55-.10*math.cos(k*2.1)*(k%2))) for k in range(12)]; P=[V((-.12+.24*k/14,.03*math.sin(k*1.57),-.62+(.07 if k%2 else 0))) for k in range(15)]; t=mesh('fil',*boru(egri(P,4),.008,6),[fl],par=par); t.location=yer; l=bpy.data.lights.new('am','POINT'); l.energy=guc*6; l.color=(1,.66,.32); l.shadow_soft_size=.18; o=bpy.data.objects.new('am',l); bpy.context.scene.collection.objects.link(o); o.parent=par; o.location=V(yer)+V((0,0,-.6))
    if yan:
        for t_,v in yan: bs(fl).inputs['Emission Strength'].default_value=guc*v; bs(fl).inputs['Emission Strength'].keyframe_insert('default_value',frame=t_*RF); l.energy=guc*6*v; l.keyframe_insert('energy',frame=t_*RF)
    return e,l
def soldur(e,doy=.12,par=.42):                                  # modelin rengini sondur (plastik saplari koyu celige cevirir)
    for o in e.children_recursive:
        for y in (o.material_slots if o.type=='MESH' else ()):
            t=y.material.node_tree; b=bs(y.material); g=b.inputs['Base Color']
            if g.links: f=g.links[0].from_socket; h=t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=doy; h.inputs['Value'].default_value=par; t.links.new(f,h.inputs['Color']); t.links.new(h.outputs['Color'],g)
def bobin(yer,r=.62,n=26,kal=.030,tohum=3):                      # bakir tel kangali
    R=random.Random(tohum); P=[]; N=n*44
    for i in range(N+1): a=2*math.pi*i/44; u=i/44; q=r+.11*math.sin(u*2.4)+.012*math.sin(a*3+u); P.append(V((yer[0]+q*math.cos(a),yer[1]+q*math.sin(a),yer[2]+.05+.10*(1+math.cos(u*2.4*1.31))+.010*math.sin(a*5+u*3))))
    P+=[P[-1]+V((.25*k,-.10*k*k,-.02*k)) for k in range(1,5)]; mesh('bakir',*boru(P,kal,8),[duz('bakir',(.72,.27,.11),.24,Metallic=1.)])
def c1():                                                       # uc meslek: ampul - testere/mengene - yazar kasa; ortada top
    basla('old_room',.7,200,arka=.3); masa('wood_table',z=-1.,ton=(.8,.7,.6)); duvar('painted_plaster_wall',7,ton=(.42,.40,.34)); k,i,l=kahve(); R=bos(yer=(-6.2,.6,0)); serit_top(R,k,i,ip=l); R.rotation_euler=rad(0,-20,-80); e=bos('a',(-3.4,.2,0)); ampul(e,(0,0,1.95),70); mesh('kablo',*boru([(-3.4,.2,2.0),(-3.4,.2,9)],.03,8),[duz('kablo',(.03,.02,.02),.6)]); bobin((-4.0,.9,-1)); bobin((-3.96,.94,-.76),.55,14,.030,5); soldur(model('pliers',(-2.6,-.9,-.93),G*1.1,(90,0,50)))
    model('handsaw_wood',(1.0,1.6,-.10),G*.9,(8,0,78)); model('bench_vice_01',(1.5,.6,-1.),G,(0,0,-28)); model('cross_pein_hammer',(.3,-1.0,-.86),G*.95,(90,0,-60)); model('CashRegister_01',(7.9,1.5,-1),4.6,(0,0,-4)); 
    for x in (-3.4,1.6,7.9): spot((x-1.5,-2.8,4.6),(x,.6,-.2),2200,44,(1,.78,.52),.25)
    alan((0,-4,1),(0,2,0),120,3,(.45,.62,1)); toz(150,kutu=((-6,7),(-2.6,2),(-.8,2.6)),r=.004,T=T); kamera([(0,(1.5,-11.5,3.2)),(4.9,(-3.6,-6.6,1.5)),(5.7,(-3.2,-4.6,1.1)),(6.5,(-3.0,-4.4,1.0)),(7.3,(1.3,-4.7,1.1)),(8.1,(1.5,-4.5,1.05)),(9.0,(8.7,-6.0,2.4)),(T,(9.0,-5.5,2.2))],[(0,(.4,.5,.2)),(4.9,(-3.6,.4,.3)),(5.7,(-3.4,.3,.62)),(6.5,(-3.45,.3,.66)),(7.3,(1.4,.6,.0)),(8.1,(1.4,.6,.0)),(9.0,(7.5,1.1,.62)),(T,(7.5,1.1,.62))],36,2.4,T=T)
ALZ=.50
def lamba(yer,guc=1.,L=None,olcek=G*.62):
    e=model('vintage_oil_lamp',yer,olcek); a=[o for o in bpy.data.objects if o.name.startswith('vintage_oil_lamp_flame')]
    for o in a: o.data.materials.clear(); o.data.materials.append(isikli('alev',(1,.50,.13),26*guc))
    l=bpy.data.lights.new('al','POINT'); l.energy=700*guc; l.color=(1,.60,.27); l.shadow_soft_size=.12; o=bpy.data.objects.new('al',l); bpy.context.scene.collection.objects.link(o); o.location=V(yer)+V((0,0,ALZ*olcek)); n=int(T*RF)+2
    for f in range(n):
        t=f/RF; q=(1+.10*math.sin(t*9.1)+.07*math.sin(t*15.7+1)); k=1.
        if L: 
            for (x,u),(y,v) in zip(L,L[1:]):
                if x<=t<=y: k=u+(v-u)*(t-x)/(y-x); break
            else: k=L[-1][1]
        l.energy=700*guc*q*k; l.keyframe_insert('energy',frame=f)
        for z in a: m=bs(z.data.materials[0]).inputs['Emission Strength']; m.default_value=26*guc*q*k; m.keyframe_insert('default_value',frame=f)
    return e
def c2():                                                       # kunduraci tezgahi
    basla('old_room',.45,200,arka=.3); masa('wood_table_worn',ton=(.85,.75,.65)); duvar('castle_brick_02_red' if os.path.exists(PH+'/castle_brick_02_red') else 'old_planks_02',5,ton=(.45,.38,.32)); k,i,l=kahve(); R=bos(); serit_top(R,k,i,ip=l); R.rotation_euler=rad(4,-18,-96); lamba((2.2,1.3,-1.),1.); model('cross_pein_hammer',(-1.9,-1.1,-.86),G*.95,(90,0,-64)); soldur(model('pliers',(1.45,-1.3,-.93),G,(90,0,28))); D=pbr('parca','brown_leather',.8,(1.1,.9,.7),nor=1.4); [kutu('d',(-3.4+.1*a,.5+.13*a,-1+.06*a),(-1.6+.07*a,1.9+.1*a,-.95+.06*a),D,pah=.02).__setattr__('rotation_euler',rad(0,0,a*4)) for a in range(6)]
    alan((-4,-2,2.6),(0,0,0),520,1.6,(.55,.70,1)); spot((-2.4,-4.4,3.8),(.3,.3,-.2),1500,46,(1,.76,.48),.3); toz(110,T=T,r=.0035); kamera([(0,(-2.6,-4.6,1.5)),(T,(.9,-3.9,.8))],[(0,(.2,.2,-.1)),(T,(.35,.1,.0))],42,2.,T=T)
def balon_f(o_,H=1.,uz=.0):
    """domuz mesanesi / lastik ic: u=0 sonuk burusuk, 1 dolu; boyun yukari"""
    vs,fs=kure(1,96,56); D=[V(v) for v in vs]; R=random.Random(4); fz=[R.uniform(0,6.28) for _ in range(6)]
    def F(u):
        o=[]
        for d in D:
            a=math.atan2(d.y,d.x); s=max(0,-d.z*0+1); k=1-u; r=.34+.50*u; q=1+k*(.24*math.sin(5*a+fz[0]+2.2*d.z)+.13*math.sin(11*a+fz[1]-3*d.z)+.07*math.sin(19*a+4*d.z)); c=math.hypot(d.x,d.y); x=d.x*r*q*(1+.35*k); y=d.y*r*q*(1-.25*k); z=d.z*(.44+.40*u)*(1-.20*k*math.sin(3*a+fz[2])*c)-.10*k*c*c
            if d.z>.90: g=(d.z-.90)/.10; z+=g*.42; sc=1-.60*min(1,g*1.4); sc=max(sc,.085/max(c*r,1e-3)) if c>1e-3 else 1; x*=min(1,sc); y*=min(1,sc)
            o.append(V((x,y,z)))
        return o
    return fs,F
def f2():                                                       # domuz mesanesi agizla sisirilir
    basla('old_room',.30,200,arka=.30); masa('wood_table_worn',ton=(.85,.75,.65)); duvar('old_planks_02',6,ton=(.5,.42,.34)); m=duz('zar',(.78,.58,.40),.34,Subsurface_Weight=.45,Subsurface_Scale=.25,Coat_Weight=.35,Transmission_Weight=.25); nt=m.node_tree; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.3; n.inputs['Detail'].default_value=11; n.inputs['Distortion'].default_value=2.2; r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.44; r.color_ramp.elements[0].color=(.80,.62,.44,1); e=r.color_ramp.elements.new(.505); e.color=(.60,.36,.22,1); r.color_ramp.elements[-1].position=.56; r.color_ramp.elements[-1].color=(.78,.59,.41,1); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],bs(m).inputs['Base Color'])
    fs,F=balon_f(None); w=lambda u:min(1,.08+.92*(.62*sm(u/.42)+.38*sm((u-.55)/.40))); o=mesh('mesane',F(w(0)),fs,[m]); o.location=(0,0,-.30); anahtar(o,lambda u:F(w(u)),16,T*.9,T*.05); mesh('kamis',*boru([(0,0,.62),(0,.02,1.2),(.05,.05,1.9)],.055,12),[duz('kamis',(.75,.62,.36),.5)]); mesh('dugum',*boru([V((.105*math.cos(a/3),.105*math.sin(a/3),.80+.012*a/3)) for a in range(60)],.014,6),[duz('ip',(.6,.5,.35),.8)]); lamba((2.6,1.6,-1.),1.2); alan((-1.2,2.6,1.6),(0,0,.1),420,.8,(1,.62,.36)); alan((-3,-3,2),(0,0,0),90,1.4,(.5,.66,1)); toz(80,T=T,r=.003); kamera([(0,(-1.5,-3.6,1.0)),(T,(.5,-3.0,.55))],[(0,(0,0,.1)),(T,(0,0,.15))],48,2.4,T=T)
def f3():                                                       # Lindon: lastik ic + pirinc pompa
    basla('old_room',.34,200,arka=.4); masa('wood_table',ton=(.85,.75,.65)); duvar('old_planks_02',6,ton=(.5,.42,.34)); fs,F=balon_f(None); ks=duz('kaucuk',(.23,.050,.028),.36,Coat_Weight=.2); N=3; w=lambda u:min(1,.10+.90*sum(sm((u*N-k-.45)/.5) for k in range(N))/N); tepe=lambda L:max(v[2] for v in L); Z1=tepe(F(1.)); Fs=lambda u:(lambda L:[(v[0],v[1],v[2]+Z1-tepe(L)) for v in L])(F(w(u))); o=mesh('lastik',Fs(0),fs,[ks]); o.location=(.9,.2,-.28); anahtar(o,Fs,32,T*.92,T*.03); p=duz('pirinc',(.72,.46,.16),.20,Metallic=1.); e=bos('pompa',(-1.75,-.1,-1)); mesh('gov',*boru([(0,0,.10),(0,0,1.75)],.21,32),[p],par=e); mesh('ayak',*boru([(0,0,0),(0,0,.10)],.42,32),[p],par=e); mesh('tepe',*boru([(0,0,1.70),(0,0,1.84)],.25,32),[p],par=e); q=bos('kol'); q.parent=e; mesh('mil',*boru([(0,0,-.2),(0,0,1.5)],.045,16),[duz('celik',(.7,.7,.72),.2,Metallic=1.)],par=q); mesh('sap',*boru(egri([(-.42,0,1.5),(-.2,0,1.53),(.2,0,1.53),(.42,0,1.5)],6),lambda t:.075+.025*math.sin(t*math.pi),16),[pbr('sapa','wood_table',.6,(1.1,.7,.45),uv='obj')],par=q); L=[]
    for k in range(N): a=T*.03+T*.92*(k+.0)/N; b=T*.92/N; L+=[(a,(0,0,1.10+.0)),(a+b*.40,(0,0,1.62)),(a+b*.95,(0,0,.45))]
    kf(q,'location',L); mesh('hort',*boru(egri([(-1.75,-.1,-.80),(-1.25,-.45,-.88),(-.62,-.40,-.80),(-.30,-.05,-.35),(-.17,.12,.22),(.15,.2,.74),(.55,.2,1.0),(.82,.2,1.0),(.9,.2,.80)],10),.055,14),[duz('hortum',(.05,.035,.03),.6)]); lamba((3.1,1.9,-1.),1.); alan((-3,-3,3),(0,0,0),700,1.6,(1,.84,.66)); alan((3,-1.5,1),(0,0,0),70,1.,(.5,.66,1)); toz(80,T=T,r=.003); kamera([(0,(-2.4,-4.6,1.5)),(T,(.7,-4.0,.9))],[(0,(-.7,0,.1)),(T,(.0,0,.15))],42,2.6,T=T)
def c3():                                                       # sandalye bos, lamba soner
    basla('old_room',.35,200,arka=.2); masa('dark_wooden_planks',z=-4.2,olcek=.08,ton=(.8,.7,.6)); duvar('painted_plaster_wall',4.5,z=-4.2,ton=(.55,.50,.44),yuk=22); model('WoodenChair_01',(-1.5,1.6,-4.2),3.0,(0,0,28)); m=pbr('ms','old_planks_02',1.,(.7,.58,.46)); kutu('ms',(.7,-.2,-.62),(5.5,2.6,-.42),m,pah=.04); [kutu('b',(x,y,-4.2),(x+.28,y+.28,-.62),m,pah=.03) for x in (.9,5) for y in (0,2.2)]; lamba((2.7,1.1,-.42),1.1,[(0,1),(8.0,1),(9.0,.10),(9.15,.22),(9.35,0),(T+1,0)]); fs,F=balon_f(None); z=duz('zar',(.80,.56,.42),.35,Subsurface_Weight=.6,Subsurface_Scale=.2)
    for x,y,u,s in ((1.5,.5,.10,.8),(3.7,.4,.25,.7),(4.4,1.4,.02,.8)): o=mesh('me',F(u),fs,[z]); o.location=(x,y,-.42+.27*s); o.scale=(s,)*3; o.rotation_euler=rad(70,20,x*60)
    spot((-6.5,-2.4,6.5),(-1.2,2.4,-2.6),9000,34,(.50,.66,1),.5); alan((5,-6,4),(1,1,-2),500,3,(.5,.62,1)); toz(120,kutu=((-4.5,3),(-2,2),(-3.5,3)),r=.006,T=T,renk=(.6,.75,1)); kamera([(0,(1.7,-7.4,.3)),(T,(.2,-8.6,.0))],[(0,(1.1,1.0,-.9)),(T,(.1,1.0,-1.3))],36,2.6,T=T)
def b3():
    masa_isik('old_room',200,.7,.5,ana=1000,tex='wood_table'); R=bos(); k,i,l=kahve(); serit_top(R,k,i,ip=l); R.rotation_euler=rad(4,-14,-92); kamera([(0,(-.75,-1.95,.62)),(T,(.55,-1.75,.30))],[(0,(-.28,-.98,.22)),(T,(.20,-.98,.20))],50,3.,T=T)
def b4():                                                       # bagcik sikilir
    masa_isik('old_room',200,.7,.5,ana=1000,tex='wood_table'); R=bos(); k,i,l=kahve(); serit_top(R,k,i,bagcik=False); R.rotation_euler=rad(4,-14,-92); nx,uu,vv=V((1,0,0)),V((0,1,0)),V((0,0,1)); Pq=lambda u,v,h=1.:(nx+uu*math.tan(u*math.pi/4)+vv*math.tan(v*math.pi/4)).normalized()*h; us=[-.42+.168*q for q in range(6)]; kar=duz('delik',(.010,.006,.004),.9)
    def yar(u): w=.075*(1-u)+.004; return [p for x in range(25) for p in (Pq(-.47+.94*x/24,-w*math.sin(math.pi*x/24)**.6,1.011),Pq(-.47+.94*x/24,w*math.sin(math.pi*x/24)**.6,1.011))]
    wv=lambda u,x:sm(u*1.5-.5*(x+.42)/.84); o=mesh('yarik',yar(0),[(2*x,2*x+1,2*x+3,2*x+2) for x in range(24)],[kar],par=R); anahtar(o,lambda u:yar(sm(u)),16,T*.7,T*.12); mesh('dl',*[z for z in (lambda L:([p for v,_ in L for p in v],[tuple(q+sum(len(L[j][0]) for j in range(n)) for q in f) for n,(_,F_) in enumerate(L) for f in F_]))([boru([Pq(x,s*.13,.985),Pq(x,s*.13,1.006)],.020,12) for x in us for s in (-1,1)])],[duz('prc',(.45,.30,.12),.3,Metallic=1.)],par=R)
    def bag(u):
        L=[]
        def kop(a,va,b,vb,h): g=1-wv(u,(a+b)/2); return boru(egri([Pq(a,va,.975),Pq(a,va*.93,1.014),Pq((a+b)/2,(va+vb)/2,h+.16*g),Pq(b,vb*.93,1.014),Pq(b,vb,.975)],7),.0165,8)[0]
        for q in range(5): L+=kop(us[q],-.13,us[q+1],.13,1.034); L+=kop(us[q],.13,us[q+1],-.13,1.050)
        L+=kop(us[0],-.13,us[0],.13,1.03)
        for s in (-1,1): c=sm(u); L+=boru(egri([Pq(us[5],s*.13,.985),Pq(us[5]+.02,s*.10,1.03),Pq(.50+.05*c,s*(.16+.05*c),1.10+.10*c),Pq(.60+.12*c,s*(.30+.12*c),1.16+.30*c),Pq(.70+.2*c,s*(.42+.3*c),1.18+.55*c),Pq(.8+.25*c,s*(.5+.35*c),1.2+.85*c)],8),.0165,8)[0]
        return L
    fs=[];b=0
    for n_ in [29]*11+[41]*2: f=boru([(0,0,z) for z in range(n_)],.1,8)[1]; fs+=[tuple(q+b for q in t) for t in f]; b+=n_*8
    o=mesh('bagcik',bag(0),fs,[l],par=R); anahtar(o,bag,20,T*.75,T*.10); kamera([(0,(-.95,-2.5,.95)),(T,(.5,-2.15,.45))],[(0,(0,-.95,.22)),(T,(.1,-.98,.16))],48,3.,T=T)
def yagmur(n=420,kutu=((-5,5),(-3,7),(-3,5)),hiz=-2.6,boy=.42,T=10):
    R=random.Random(8); m=duz('dam',(.75,.85,1),.05,Emission_Strength=.30,Transmission_Weight=.9,Alpha=.42); bs(m).inputs['Emission Color'].default_value=(.65,.78,1,1); L=[]
    for i in range(n): p=V([R.uniform(*k) for k in kutu]); L.append(boru([p,p+V((.01,0,boy*R.uniform(.5,1.2)))],.0043*R.uniform(.6,1.3),5))
    o=topla('yag',L,m); kf(o,'location',[(0,(0,0,1.5)),(T,(0,0,1.5+hiz*T*.5))],'LINEAR'); return o
def islak(m,g=.8): b=bs(m); b.inputs['Coat Weight'].default_value=g; b.inputs['Coat Roughness'].default_value=.08; [m.node_tree.links.remove(l) for l in list(b.inputs['Roughness'].links)]; b.inputs['Roughness'].default_value=.34
def yagmurlu():
    basla('suburban_football_field',.32,200,arka=.55,doy=.5); k,i,l=kahve(); k.node_tree.nodes; islak(k); islak(l); alan((-3,3.5,3.5),(0,0,0),900,1.2,(.72,.84,1)); alan((3.4,-1,2),(0,0,0),240,1.,(1,.80,.60)); spot((0,6,2),(0,0,0),1400,50,(.75,.86,1),.4); return k,i,l
def b5():                                                       # islak top gokten duser
    k,i,l=yagmurlu(); R=bos(); serit_top(R,k,i,ip=l); kf(R,'location',[(0,(.35,2.6,4.6)),(T,(-.05,0,.10))],'LINEAR'); kf(R,'rotation_euler',[(0,rad(10,-30,-30)),(T,rad(60,10,-200))],'LINEAR'); yagmur(T=T); kamera([(0,(0,-4.6,-1.5)),(T,(.1,-4.1,-.9))],[(0,(.25,2.0,3.2)),(T,(0,0,.1))],38,2.6,T=T,odak=[(0,8.6),(T,3.2)])
def b6():                                                       # doner: duz yuz / bagcik yuzu
    k,i,l=yagmurlu(); R=bos(); serit_top(R,k,i,ip=l); kf(R,'rotation_euler',[(0,rad(6,-12,60)),(T,rad(6,-20,-420))],'LINEAR'); yagmur(T=T,hiz=-3.2); kamera([(0,(.2,-3.3,-.35)),(T,(-.1,-2.6,-.1))],[(0,(0,0,.0)),(T,(0,0,.02))],50,2.4,T=T,odak=[(0,2.4),(T,1.7)])
def b8():                                                       # bagcik kameraya carpar
    k,i,l=yagmurlu(); R=bos(); serit_top(R,k,i,ip=l); kf(R,'location',[(0,(.6,9.5,2.6)),(T*.92,(0,-1.92,0)),(T,(0,-2.1,0))],'LINEAR'); kf(R,'rotation_euler',[(0,rad(20,-10,60)),(T,rad(2,-6,-92))],'LINEAR'); alan((-1.4,-3.6,1.6),(0,-1.9,0),70,.8,(1,.86,.68)); alan((1.6,-3.6,.6),(0,-1.9,0),40,.8,(.7,.84,1)); yagmur(T=T,hiz=-3.2); kamera([(0,(0,-3.4,-.1)),(T,(0,-3.4,0))],[(0,(.4,6,1.6)),(T*.8,(0,0,.1)),(T,(0,0,0))],34,2.6,T=T,odak=[(0,10.),(T*.75,2.4),(T,.55)])
def saha(hdri='suburban_football_field',rot=0,guc=1.,arka=1.,gunes=(1,.72,.42),yer=(-6,5,3.2),ot=(.10,.19,.035),doy=1.):
    basla(hdri,guc,rot,arka=arka,doy=doy); zemin(ton=(.35,.42,.25)); cim(bosluk=(0,0,1.0),renk=ot); spot(yer,(0,0,0),5200,40,gunes,.35); spot((-4.5,-6.5,4.6),(0,0,0),2600,34,(1,.84,.62),.5)
def b7():                                                       # 1930: bagcikli top cimde
    saha('stadium_01',120,.8,.75,doy=.12); k,i,l=kahve(); R=bos(); serit_top(R,k,i,ip=l); R.rotation_euler=rad(4,-20,-98); toz(140,kutu=((-3,3),(-3,3),(-.8,2.4)),r=.004,T=T,guc=2.5); kamera([(0,(-2.9,-4.4,-.30)),(T*.6,(-.4,-3.9,.15)),(T,(.8,-3.2,.5))],[(0,(0,0,-.05)),(T,(0,0,.08))],44,2.2,T=T)
def h1():                                                       # kagit harita, igneler, kirmizi ip
    import json; J=json.load(open(DK+'/harita.json')); W=9.; H=W/J['oran']; basla('old_room',.55,200,arka=.5); m=resim('kagit',DK+'/harita.png',.85); N=60; z=lambda x,y:.05*math.sin(x*1.3+.4)*math.sin(y*1.1)+.06*max(0,abs(x)-3.6)**2+.018*math.sin(x*4+y*3); vs=[(x,y,z(x,y)) for a in range(N+1) for b in range(N+1) for x,y in ((-W/2+W*a/N,-H/2+H*b/N),)]; mesh('harita',vs,[(a*(N+1)+b,(a+1)*(N+1)+b,(a+1)*(N+1)+b+1,a*(N+1)+b+1) for a in range(N) for b in range(N)],[m],[(a/N,b/N) for a in range(N+1) for b in range(N+1)]); masa('wood_table',z=-.12,ton=(.7,.6,.5)); Q=lambda c:V((-W/2+W*c[0],-H/2+H*c[1],0)); A,B=Q(J['Buenos Aires']),Q(J['Bell Ville']); ky=duz('kirmizi',(.62,.03,.02),.28,Coat_Weight=.5); cl=duz('ig',(.8,.8,.82),.2,Metallic=1.)
    def igne(p,t0): e=bos('ig',p); mesh('g',*boru([(0,0,-.1),(.05,0,.62)],.013,8),[cl],par=e); g=mesh('b',*kure(.105,24,16),[ky],par=e); g.location=(.055,0,.68); kf(e,'location',[(0,p+V((0,0,4))),(max(.01,t0-.35),p+V((0,0,4))),(t0,p+V((0,0,0)))],'LINEAR'); return e
    igne(A,.8); igne(B,5.35); Y=[Q(c) for c in J['yol']]; Y=Y[:[i for i,c in enumerate(J['yol']) if abs(c[0]-J['Bell Ville'][0])<1e-6][0]+1]; Y=[p+V((0,0,.07+z(p.x,p.y))) for p in Y]; Y=egri([A+V((.03,0,.30))]+Y[1:-1]+[B+V((.03,0,.30))],10); m_=len(Y); L=[0]
    for a,b in zip(Y,Y[1:]): L.append(L[-1]+(b-a).length)
    def at(s): 
        s*=L[-1]
        for k in range(m_-1):
            if L[k+1]>=s: return Y[k].lerp(Y[k+1],(s-L[k])/max(1e-9,L[k+1]-L[k]))
        return Y[-1]
    F=lambda u:boru([at(max(.002,u)*k/59) for k in range(60)],.024,8)[0]; o=mesh('ipk',F(0),boru([(0,0,k) for k in range(60)],.02,8)[1],[ky]); anahtar(o,F,24,2.5,2.7); spot((-4,3.5,5),(0,0,0),1300,60,(1,.80,.56),.3); alan((4,-3,4),(0,0,0),160,2,(.55,.7,1)); toz(80,kutu=((-3,4),(-4,2),(.4,2.5)),r=.004,T=T); kamera([(0,(A.x+1.5,A.y-3.6,2.3)),(2.6,(A.x+.7,A.y-3.0,2.0)),(T,(B.x+.5,B.y-2.5,1.6))],[(0,(A.x-.2,A.y+.1,0)),(2.6,(A.x-.3,A.y+.2,0)),(T,(B.x+.05,B.y-.05,.1))],40,2.8,T=T)
def h2():                                                       # elektrik ustasi: ampul yanar
    basla('empty_workshop',.10,60,arka=.35); masa('wood_table_worn',ton=(.8,.7,.6)); duvar('painted_plaster_wall',6,ton=(.36,.42,.38)); e=bos(yer=(-.1,-.3,0)); kf(e,'rotation_euler',[(0,rad(0,5,0)),(T*.25,rad(0,-4,0)),(T*.5,rad(0,3,0)),(T*.75,rad(0,-2,0)),(T,rad(0,1.5,0))]); e.location=(-.4,-.4,5.2); ampul(e,(0,0,-3.6),40,[(0,0),(5.15,0),(5.22,.9),(5.35,.05),(5.65,.05),(5.72,1.1),(5.85,.3),(6.0,1.),(T,1.)]); mesh('kablo',*boru([(0,0,-3.55),(0,0,5)],.03,8),[duz('kablo',(.03,.02,.02),.6)],par=e); model('wooden_bookshelf_worn',(3.0,4.4,-1),3.4,(0,0,-10)); bobin((-1.9,1.5,-1)); bobin((-1.86,1.54,-.76),.55,14,.030,5); k,i,l=kahve(); R=bos(yer=(1.55,1.0,0)); serit_top(R,k,i,ip=l); R.rotation_euler=rad(8,-22,-112); soldur(model('pliers',(-.9,-.9,-.93),G*1.1,(90,0,40))); model('metal_toolbox',(-3.4,1.6,-1),G*.75,(0,0,-22)); alan((-4,-3,3),(0,0,0),600,2,(.50,.66,1)); toz(140,kutu=((-2,2),(-2.4,1),(-.6,2.4)),r=.003,T=T); kamera([(0,(-1.7,-4.4,1.7)),(T,(.5,-4.9,.9))],[(0,(-.3,-.2,1.0)),(T,(.45,.3,.35))],38,2.4,T=T,odak=[(0,4.3),(T*.5,4.4),(T,4.7)])
def c4():                                                       # eski top mengenede, lamba
    basla('carpentry_shop_02',.32,150,arka=.5); masa('wood_table_worn',ton=(.8,.7,.6)); k,i,l=kahve(); R=bos(yer=(.15,.1,.62)); serit_top(R,k,i,ip=l); R.rotation_euler=rad(14,-20,-70); R.scale=(.96,.96,.96); model('bench_vice_01',(-1.9,1.5,-1.),G,(0,0,-34)); kutu('tk',(-.6,-.5,-1.),(.95,.75,-.36),pbr('tk','rough_wood',1.,(1,.85,.7)),pah=.03); model('cross_pein_hammer',(1.8,-.9,-.86),G*.95,(90,0,52)); model('pliers',(-1.6,-1.2,-.93),G,(90,0,-30)); model('industrial_pipe_lamp',(2.7,1.5,-1),G*.85,(0,0,210)); D=pbr('parca','brown_leather',.8,(1.1,.9,.7),nor=1.4); [kutu('d',(1.0+.1*a,-2.0+.05*a,-1+.05*a),(2.1+.07*a,-1.2+.1*a,-.96+.05*a),D,pah=.01) for a in range(3)]; spot((2.4,.3,3.0),(0,0,.4),900,60,(1,.72,.40),.15); alan((-3.5,-2,2.5),(0,0,0),150,1.4,(.5,.68,1)); toz(120,T=T,r=.0035); kamera([(0,(-2.7,-3.9,1.9)),(T,(1.5,-3.7,1.2))],[(0,(-.2,.2,.3)),(T,(.15,0,.45))],40,2.2,T=T)
def h4():                                                       # bagcik kaybolur: kapi yok
    masa_isik('old_room',200,.7,.5,ana=1000,tex='wood_table'); k,i,l=kahve(); A=bos('A'); B=bos('B'); serit_top(A,k,i,ip=l); serit_top(B,k,i,bagcik=False); h=T*.46
    for o,(a,b) in ((A,(1,0)),(B,(0,1))): kf(o,'rotation_euler',[(0,rad(4,-14,-92)),(T*.15,rad(4,-14,-92)),(T*.8,rad(4,-14,268)),(T,rad(4,-14,272))])
    for P,ilk in ((A,True),(B,False)):
        for o in P.children: 
            for t_,g in ((0,ilk),(h,not ilk)): o.hide_render=not g; o.keyframe_insert('hide_render',frame=round(t_*RF))
    kamera([(0,(-.4,-3.4,.9)),(T,(.2,-2.9,.55))],[(0,(0,0,.08)),(T,(0,0,.06))],50,2.4,T=T,odak=[(0,2.6),(T,2.1)])
def f4():                                                       # sibop kesiti
    basla('carpentry_shop_02',.45,140,arka=.9); X=6.; dr=pbr('dk','brown_leather',.5,(1.25,.95,.68),uv='obj',nor=1.6); kes=pbr('kes','scuba_suede',1.2,(1.4,1.05,.70),gri=True,uv='obj',nor=2.); bz=pbr('bez','fabric_leather_02',.9,(1.7,1.6,1.4),gri=True,uv='obj'); ka=duz('kau',(.26,.045,.025),.42,Subsurface_Weight=.1); kb=pbr('kau2','scuba_suede',2.4,(.40,.40,.45),gri=True,uv='obj',nor=.9); dl=.20
    def kat(z0,z1,m,mk,r=dl):
        for a,b in ((-X,-r),(r,X)): kutu('k',(a,0,z0),(b,4,z1),mk,pah=.012,uvo=.4); kutu('ku',(a,.01,z1-.03),(b,4,z1+.012),m,pah=0,uvo=.4)
    kat(.10,.62,dr,kes); kat(.02,.10,bz,bz); kat(-.16,.02,ka,ka,.52)
    prof=[(.52,-.02),(.52,-.17),(.40,-.22),(.36,-.95),(.26,-1.12)]; tu=t0,t1_,t2_,t3_=4.5,5.1,7.3,7.95
    ac=lambda t:sm((t-t0)/(t1_-t0))*(1-sm((t-t2_)/(t3_-t2_)))
    def gv(s,u):                                                # yarim kesit: sibop govdesi (sol/sag), ortadaki yarik igneyle acilir
        g=.062*ac(u*T); P=[(.0+g,.58),(.19,.58),(.19,.06),(.52,.0),(.52,-.17),(.40,-.22),(.36,-.95),(.26,-1.12),(.0+g*1.0,-1.12)]; return [(s*x,y,z) for y in (0,1.6) for x,z in P]
    n=9
    for s in (-1,1): fs=[tuple(range(n)) if s>0 else tuple(range(n))[::-1],tuple(range(n,2*n))[::-1] if s>0 else tuple(range(n,2*n))]+[((k,k+n,(k+1)%n+n,(k+1)%n) if s>0 else (k,(k+1)%n,(k+1)%n+n,k+n)) for k in range(n)]; o=mesh('sb',gv(s,0),fs,[kb],smooth=False); anahtar(o,lambda u,s=s:gv(s,u),60,T,0)
    cl=duz('celik',(.80,.80,.83),.16,Metallic=1.); ig=bos('igne'); mesh('i',*boru([(0,.02,0),(0,.02,3.2)],.058,20),[cl],par=ig); mesh('uc',*kure(.058,20,12),[cl],par=ig).location=(0,.02,0); mesh('b',*boru([(0,.02,3.0),(0,.02,3.7)],.24,24),[duz('prc',(.72,.46,.16),.22,Metallic=1.)],par=ig); mesh('dh',*kure(.030,12,8),[duz('kr',(0,0,0),1.)],par=ig).location=(0,-.03,.10); L=lambda t:2.6-3.95*sm((t-3.9)/1.4)+4.6*sm((t-7.05)/1.0); kf(ig,'location',[(T*k/80,(0,0,L(T*k/80))) for k in range(81)],'LINEAR'); hv=isikli('hava',(.60,.86,1),2.2); me=mesh('hv',*kure(.0085,8,6),[hv]).data; bpy.data.objects.remove(bpy.data.objects['hv']); Rn=random.Random(3)
    for k in range(520):
        o=bpy.data.objects.new('h',me); bpy.context.scene.collection.objects.link(o); s=5.3+1.85*k/520; a=Rn.uniform(-2.7,-.45); r=Rn.uniform(.6,3.4); y=Rn.uniform(-.7,.6); e=V((r*math.cos(a),y,-1.25+r*math.sin(a)*.8)); kf(o,'location',[(0,(0,-.02,-1.25)),(s,(0,-.02,-1.25)),(s+.5,(e*.45+V((0,0,-1.25))*.55)),(s+2.4,e),(max(T,s+2.5),e+V((Rn.uniform(-.3,.3),0,Rn.uniform(-.2,.2))))]); o.scale=(0,0,0); kf(o,'scale',[(0,(0,0,0)),(s,(0,0,0)),(s+.06,(1,1,1))],'LINEAR')
    spot((-3.4,-4.4,4.4),(0,0,-.2),1500,46,(1,.82,.60),.3); alan((3.4,-2.6,1.2),(0,0,-.3),260,1.4,(.55,.74,1)); alan((0,-1.5,-3.4),(0,0,-.8),160,1.5,(1,.5,.25)); toz(60,kutu=((-2,2),(-3,-.6),(-1.6,1.6)),r=.003,T=T); kamera([(0,(1.9,-6.2,2.0)),(3.6,(.9,-4.6,.8)),(5.2,(.6,-4.2,.3)),(6.6,(-.5,-3.7,-.5)),(8.2,(-.25,-3.0,-.05)),(T,(-1.5,-5.6,1.2))],[(0,(0,0,.3)),(3.6,(0,0,-.1)),(5.2,(0,0,-.3)),(6.6,(0,0,-.75)),(8.2,(0,0,-.25)),(T,(0,0,-.2))],42,3.2,T=T)
def a5():                                                       # son parca kapanir
    masa_isik(ana=1050); R=bos(); op=yon_yuz((0,-1,.42)); O,(B,S,I,IP)=siyahbeyaz(R,atla=[op]); P=YUZ[op]; C=merkez(P); o=panel(op,B,I,par=R); ed=[(P[i],P[(i+1)%6]) for i in range(6)]; up=max(range(6),key=lambda i:((ed[i][0]+ed[i][1])/2).z); a,b=ed[up]; ax=(b-a).normalized(); e=bos('m'); e.parent=R; e.rotation_mode='QUATERNION'; o.parent=e; sg=max((1,-1),key=lambda q:((M.Translation(a*.985)@M.Rotation(q*.5,4,ax)@M.Translation(-a*.985))@C).length); vs,fs=kure(.80,64,32); mesh('balon',vs,fs,[duz('kaucuk',(.10,.028,.018),.42)],par=R)
    for f in range(int(T*RF)+2): u=1-sm((f/RF-T*.10)/(T*.62)); m=M.Translation(a*.985)@M.Rotation(sg*math.radians(66)*u,4,ax)@M.Translation(-a*.985); e.location=m.translation; e.rotation_quaternion=m.to_quaternion(); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_quaternion',frame=f)
    kf(R,'rotation_euler',[(0,rad(0,0,22)),(T,rad(0,0,-8))],'LINEAR'); kamera([(0,(-.6,-3.9,1.4)),(T,(.2,-2.7,.6))],[(0,(0,-.4,.2)),(T,(0,-.4,.22))],50,2.2,T=T)
def a6():                                                       # ICERIDEN: son parca kapanir, isik biter
    basla('carpentry_shop_02',1.3,60,arka=1.); R=bos(); op=yon_yuz((.2,1,.25)); O,(B,S,I,IP)=siyahbeyaz(R,atla=[op]); dikisler(IP,I,R,-1,atla=[op]); P=YUZ[op]; C=merkez(P); o=panel(op,B,I,par=R); a,b=max(((P[i],P[(i+1)%6]) for i in range(6)),key=lambda q:(q[0]+q[1]).z); ax=(b-a).normalized(); e=bos('m'); e.rotation_mode='QUATERNION'; o.parent=e; sg=max((1,-1),key=lambda q:((M.Translation(a*.985)@M.Rotation(q*.5,4,ax)@M.Translation(-a*.985))@C).length)
    for f in range(int(T*RF)+2): u=1-sm((f/RF-T*.12)/(T*.60)); m=M.Translation(a*.985)@M.Rotation(sg*math.radians(74)*u,4,ax)@M.Translation(-a*.985); e.location=m.translation; e.rotation_quaternion=m.to_quaternion(); e.keyframe_insert('location',frame=f); e.keyframe_insert('rotation_quaternion',frame=f)
    spot(C*3.4+V((.5,0,-.6)),C*.2,3800,34,(1,.86,.66),.25); l=alan((-.05,-.72,.30),(0,.6,-.1),13,.35,(1,.66,.40)); 
    for t_,g in ((0,13),(T*.3,13),(T*.72,5.5),(T*.80,6.5),(T,14)): l.data.energy=g; l.data.keyframe_insert('energy',frame=t_*RF)
    toz(110,kutu=((-.6,.6),(-.5,.8),(-.5,.6)),r=.0016,sur=.06,T=T,guc=.9); kamera([(0,(.15,-.55,-.25)),(T,(-.05,-.30,-.08))],[(0,(C.x*.95,C.y*.95,C.z*.95)),(T,(C.x*.95,C.y*.95,C.z*.95))],22,5.6,T=T)
def h5b(): h5(1)                                                # yakindan: girisi olmayan top
def h5(yan=0):                                                  # Superball: yeni, bagciksiz
    basla('old_room',.55,200,arka=.7); masa('wood_table',ton=(.9,.8,.7)); k=pbr('yeni','leather_white',1.6,(1.02,.66,.34),gri=True,nor=1.4,kir=.18); i=pbr('kic','scuba_suede',2.,(.8,.6,.42),gri=True); mesh('stand',*boru([(0,0,-1.02),(0,0,-.86)],.62,40),[duz('prc',(.72,.46,.16),.24,Metallic=1.)]); R=bos(yer=(0,0,.10)); serit_top(R,k,i,bagcik=False); kf(R,'rotation_euler',[(0,rad(-6,10,128 if yan else 0)),(T,rad(-6,10,152))] if yan else [(0,rad(10,14,0)),(T,rad(10,14,70))],'LINEAR'); model('standing_picture_frame_01',(-2.6,1.4,-1),G*.8,(0,0,60)); spot((-2.6,-3.2,4.2),(0,0,0),1300,34,(1,.84,.62),.2); alan((3,1.8,2.4),(0,0,0),420,1.,(1,.70,.42)); alan((2.5,-3,1),(0,0,0),90,1.4,(.5,.68,1)); toz(130,T=T,r=.003); kamera([(0,(1.5,-2.7,.85)),(T,(-.6,-2.9,.40))] if yan else [(0,(-1.5,-4.7,1.2)),(T,(.6,-3.6,.55))],[(0,(.05,0,.12)),(T,(0,0,.14))] if yan else [(0,(0,0,0)),(T,(0,0,.08))],48,2.4 if yan else 2.,T=T)
def kale(y=12.,W=22.,H=9.,z=-1.):
    m=pbr('direk','old_planks_02',.4,(1.5,1.45,1.35),uv='obj'); [mesh('d',*boru(p,.26,16),[m]) for p in ([(-W/2,y,z),(-W/2,y,z+H)],[(W/2,y,z),(W/2,y,z+H)],[(-W/2,y,z+H),(W/2,y,z+H)])]; A=lambda i,j:V((-W/2+W*i/34,y+.4+3.0*math.sin(min(1,(1-j/14)*1.25)*1.5)+.25*math.sin(i*.8+j*.5),z+H*j/14)); topla('ag',[boru([A(i,j) for j in range(15)],.022,4) for i in range(35)]+[boru([A(i,j) for i in range(35)],.022,4) for j in range(15)],duz('ag',(.75,.72,.62),.8))
def h6(yan=0):                                                  # koy sahasi 1931
    saha(rot=30,guc=.75,arka=.95,doy=.35,yer=(-7,6,4),ot=(.12,.17,.035)); kale(); k=pbr('yeni','leather_white',1.6,(.98,.62,.32),gri=True,nor=1.4,kir=.35); i=pbr('kic','scuba_suede',2.,(.8,.6,.42),gri=True); R=bos(); serit_top(R,k,i,bagcik=False); toz(170,kutu=((-4,4),(-3,8),(-.6,3)),r=.005,T=T,guc=2.5,sur=.25)
    if not yan: kf(R,'rotation_euler',[(0,rad(8,20,10)),(T,rad(8,20,18))],'LINEAR'); kamera([(0,(-2.4,-5.2,.0)),(T,(1.0,-4.4,.7))],[(0,(.2,2,.5)),(T,(0,1,.35))],36,1.3,T=T,odak=[(0,5.0),(T,4.0)])
    else: kf(R,'location',[(0,(-7.5,4.6,0)),(T*.8,(0,0,0)),(T,(.25,-.1,0))]); kf(R,'rotation_euler',[(0,rad(0,-500,-30)),(T*.8,rad(0,0,-30)),(T,rad(0,14,-30))]); kamera([(0,(1.7,-4.4,-.35)),(T,(.9,-3.9,-.20))],[(0,(-3.4,2.6,.1)),(T*.8,(0,0,.1)),(T,(0,0,.1))],40,1.4,T=T)
def h6b(): h6(1)
def h8b():                                                      # bagciksiz top yuvarlanir, bagcikliyi kadrajdan iter
    saha('stadium_01',150,.8,.9,doy=.30,ot=(.07,.17,.03)); k,i,l=kahve(); A=bos(); serit_top(A,k,i,ip=l); k2=pbr('yeni','leather_white',1.6,(1.0,.70,.38),gri=True,nor=1.4,kir=.25); i2=pbr('kic','scuba_suede',2.,(.8,.6,.42),gri=True); R=bos(); serit_top(R,k2,i2,bagcik=False)
    tc=T*.52; X=lambda t:-9.5+7.6*(1-(1-min(1,t/tc))**1.25) if t<tc else -1.9+1.75*(1-math.exp(-(t-tc)*1.5)); Y=lambda t:0 if t<tc else 6.2*(1-math.exp(-(t-tc)*.75)); n=60
    kf(R,'location',[(T*q/n,(X(T*q/n),0,0)) for q in range(n+1)],'LINEAR'); kf(R,'rotation_euler',[(T*q/n,(math.radians(14),X(T*q/n)*1.0,.2)) for q in range(n+1)],'LINEAR'); kf(A,'location',[(T*q/n,(.1+Y(T*q/n),.05*Y(T*q/n),0)) for q in range(n+1)],'LINEAR'); kf(A,'rotation_euler',[(T*q/n,(math.radians(8),Y(T*q/n)*1.0+.25,math.radians(-100))) for q in range(n+1)],'LINEAR')
    toz(130,kutu=((-4,4),(-3,6),(-.6,3)),r=.004,T=T,guc=2.5); kamera([(0,(1.2,-5.6,.35)),(T,(-.7,-5.0,.15))],[(0,(-.3,0,.15)),(T,(.2,0,.1))],38,2.4,T=T,odak=[(0,5.0),(T,4.3)])
def t8():                                                       # makinenin birakti yer: elle dikilen son ilmek, deligin icinden bakis
    xs=[-2.6,-2.26,-1.92,-1.58,-1.24,-.90,-.56,-.22]; a=.14; m=Makro(lambda x,u:.80,lambda x,u:.08,n=0,rung=xs,uz=3.2); t1_=.25; d=T*.80
    m.igne(lambda u:((a,-.55+2.9*sm(u),-.44),(0,1,.02)),30,t1_,d); m.iplik(lambda u:(lambda yt:(lambda y2:(lambda h:[(-.22,-.50,-.5),(-.08,-.64,-.55),(.06,-.66,-.52),(a,-.403,-.45),(a,-.40+(y2+.40)*.3,-.45+h),(a+.02,-.40+(y2+.40)*.7,-.45+h),(a,y2,-.45),(a,max(y2+.001,yt),-.44)])(.03*(y2+.40)+.42*sm((yt-.15)/.85)))(max(-.40,min(.403,yt))))(-1.9+2.9*sm(u)),44,t1_,d,capa='son'); m.delik([(a,-.45)],yan=(-1,)); m.delik([(a,-.45)],yan=(1,),gor=t1_+d*.37)
    kamera([(0,(-1.9,-1.9,1.55)),(T,(1.7,-1.5,1.25))],[(0,(-.35,.1,-.35)),(T,(.1,.05,-.30))],40,4.,T=T)
def h7():                                                       # ahsap skor tabelasi 3-1
    basla('suburban_football_field',.75,30,arka=.9); m=pbr('th','old_planks_02',.5,(.55,.52,.45),uv='obj'); [kutu('t',(-6,.3,z),(6,.5,z+.96),m,pah=.03) for z in (-3,-2,-1,0,1,2)]; sy=pbr('lv','old_planks_02',.6,(.16,.16,.15),uv='obj'); bz=pbr('bz','painted_plaster_wall',.3,(1.5,1.46,1.35),uv='obj')
    for x,s,t0 in ((-2.1,'3',0),(2.1,'1',0)):
        e=bos('lv',(x,.05,1.5)); kutu('lv',(-1.25,-.06,-3.3),(1.25,.06,-.2),sy,par=e); [mesh('hl',*boru(egri([(q,0,-.25),(q,.02,.1),(q,.10,.22)],5),.025,8),[duz('dm',(.25,.2,.16),.5,Metallic=1.)],par=e) for q in (-.9,.9)]; c=bpy.data.curves.new('y','FONT'); c.body=s; c.size=3.3; c.extrude=.012; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load(FN); o=bpy.data.objects.new('y',c); bpy.context.scene.collection.objects.link(o); c.materials.append(bz); o.parent=e; o.location=(0,-.075,-1.75); o.rotation_euler=rad(90,0,0); t0=2.45 if s=='3' else 2.8; kf(e,'location',[(0,(x,.05,9)),(t0-.34,(x,.05,9)),(t0,(x,.05,1.5)),(t0+.09,(x,.05,1.68)),(t0+.18,(x,.05,1.5))],'LINEAR'); kf(e,'rotation_euler',[(0,rad(0,0,0)),(t0,rad(0,0,0)),(t0+.20,rad(-13,0,0)),(t0+.42,rad(-.5,0,0)),(t0+.58,rad(-5,0,0)),(t0+.74,rad(-.5,0,0)),(t0+2,rad(-.5,0,0))])
    spot((-6,-7,6),(0,0,0),4200,36,(1,.78,.50),.4); toz(110,kutu=((-4,4),(-5,-1),(-2,2)),r=.006,T=T,guc=2.); kamera([(0,(-1.7,-9.6,-1.3)),(T,(.6,-7.8,-.6))],[(0,(0,0,-.1)),(T,(0,0,-.1))],38,2.8,T=T)
FN='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def h8():                                                       # 1950: bagciksiz top buyuk statta
    saha('stadium_01',200,.9,.9,doy=.30,ot=(.07,.17,.03)); k=pbr('yeni','leather_white',1.6,(1.0,.70,.38),gri=True,nor=1.4,kir=.25); i=pbr('kic','scuba_suede',2.,(.8,.6,.42),gri=True); R=bos(); serit_top(R,k,i,bagcik=False); R.rotation_euler=rad(10,20,24); toz(130,kutu=((-4,4),(-3,6),(-.6,3)),r=.004,T=T,guc=2.5); kamera([(0,(1.3,-2.7,-.45)),(T,(-.6,-5.0,.9))],[(0,(0,0,.1)),(T,(0,.6,.5))],34,2.6,T=T,odak=[(0,2.1),(T,4.2)])
def h9():                                                       # makine isi biter, el tezgahi baslar
    basla('empty_workshop',.22,60,arka=.4); B,S,I,IP=deriler(); masa('wood_table_worn',z=-6,ton=(.5,.45,.4)); ba=duz('bant',(.035,.035,.04),.55); kutu('bant',(-14,-1.5,-1.25),(4.2,1.5,-1.02),ba,pah=.08); ml=duz('ml',(.45,.47,.5),.3,Metallic=1.); [kutu('kn',(-14,y,-1.35),(4.2,y+.14,-.80),ml) for y in (-1.66,1.52)]; mesh('ru',*boru([(4.2,-1.5,-1.14),(4.2,1.5,-1.14)],.14,20),[ml]); op=yon_yuz((.15,-1,.45)); A=bos('A'); ps=[panel(i,B if len(f)==6 else S,I,par=A) for i,f in enumerate(YUZ) if i!=op]; vs,fs=kure(.80,48,24); ps.append(mesh('bl',vs,fs,[duz('ka',(.10,.028,.018),.42)],par=A)); H=[bos('t%d'%k) for k in range(7)]
    for k,h in enumerate(H):
        if k==0: [o.__setattr__('parent',h) for o in ps]; 
        else:
            for o in ps: q=bpy.data.objects.new('kp',o.data); bpy.context.scene.collection.objects.link(q); q.parent=h; mo=q.modifiers.new('k','SOLIDIFY'); mo.thickness=.028; mo.offset=-1; mo.material_offset=1; mo.material_offset_rim=1
        x=1.6-2.9*k; kf(h,'location',[(0,(x-2.9,0,-.02)),(T,(x,0,-.02))],'LINEAR'); h.rotation_euler=rad(0,0,14*math.sin(k*2.1))
    spot((3.4,-3.4,4.6),(1.4,0,-.2),2400,30,(1,.72,.42),.2); alan((-7,-3,4),(-6,0,0),900,3,(.55,.74,1)); alan((-2,4,3),(-1,0,0),260,2,(.6,.78,1)); toz(120,kutu=((-2,4),(-3,1),(-.8,2.4)),r=.004,T=T); kamera([(0,(-1.6,-5.4,1.7)),(T,(3.2,-4.6,1.1))],[(0,(-1.6,0,0)),(T,(1.3,0,.0))],38,2.6,T=T)
def h10(yan=0):                                                 # sira sira toplar: gunde yalniz iki
    basla('empty_workshop',.10,60,arka=.25); B,S,I,IP=deriler(); A=bos('A'); ps=[panel(i,B if len(f)==6 else S,I,K=9,par=A) for i,f in enumerate(YUZ)]; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); vs=[];fs=[];mi=[];uv=[]
    for o in ps:
        me=o.data; b=len(vs); vs+=[v.co.copy() for v in me.vertices]; fs+=[tuple(b+x for x in p.vertices) for p in me.polygons]; mi+=[0 if len(YUZ[o['yuz']])==6 else 1]*len(me.polygons); u=[None]*len(me.vertices)
        for l in me.loops: u[l.vertex_index]=tuple(me.uv_layers[0].data[l.index].uv)
        uv+=u; bpy.data.objects.remove(o)
    ana=mesh('top',vs,fs,[B,S],uv,mi); masa('wood_table_worn',z=-1.,ton=(.35,.32,.30),boy=90,olcek=.08); R=random.Random(4)
    for a in range(-16,17):
        for b in range(0,34):
            if a==0 and b==0: ana.location=(0,0,0); ana.rotation_euler=rad(20,10,30); continue
            q=bpy.data.objects.new('t',ana.data); bpy.context.scene.collection.objects.link(q); q.location=(a*2.35+(b%2)*1.17,b*2.15,0); q.rotation_euler=[R.uniform(0,6.28) for _ in range(3)]
    for x in (0,2.35): spot((x-.4,-1.4,5.2),(x,0,0),1500,24,(1,.80,.52),.12)
    alan((0,30,16),(0,24,0),5200,14,(.35,.52,1)); toz(120,kutu=((-2,4),(-3,2),(-.6,3)),r=.004,T=T)
    if yan: kamera([(0,(4.4,-3.6,1.0)),(T,(2.2,-3.7,.5))],[(0,(1.2,0,.1)),(T,(1.15,0,.05))],42,2.2,T=T)
    else: kamera([(0,(-7,-3.6,6.6)),(T,(.2,-6.4,2.6))],[(0,(-3,14,-1)),(T,(1.2,2.2,.1))],34,3.4,T=T,odak=[(0,14.),(T,6.8)])
def h10b(): h10(1)
def kaynak(par,isi,ince=False):
    """isiyla yapistirilmis modern top: 6 dalgali panel, tek yiv, kendi baskimiz, mikro doku. isi: [(t,guc)]"""
    nA,nB=(1500,750) if ince else (1300,650); vs,fs=kure(1,nA,nB); D=np.array(vs); W=D+.15*np.stack([np.sin(4.1*D[:,1]+.6),np.sin(4.1*D[:,2]+.6),np.sin(4.1*D[:,0]+.6)],1); W/=np.linalg.norm(W,axis=1)[:,None]; A=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); C=W@A.T; q=np.argsort(-C,1); u=np.take_along_axis(C,q,1); Y=(u[:,0]-u[:,1])/1.30
    P=D*(1-.026*np.exp(-(Y/.013)**2)+.004*np.exp(-((Y-.034)/.018)**2))[:,None]; o=mesh('kyn',P.tolist(),fs,[],par=par); g=np.exp(-(Y/.010)**2)
    st=lambda x,a,b:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1)); bant=lambda a,b,k=.006:st(Y,a-k,a+k)*(1-st(Y,b-k,b+k)); RK=np.array([(.02,.09,.30),(.75,.16,.03),(.02,.26,.24)])[q[:,0]//2]; R2=np.array([(.75,.16,.03),(.02,.26,.24),(.02,.09,.30)])[q[:,0]//2]; ku=np.clip(.5+.5*np.sin(3*np.arctan2(C[np.arange(len(D)),q[:,1]],u[:,0])*6+q[:,0]),0,1); b1=bant(.085,.150)[:,None]; b2=bant(.172,.188,.004)[:,None]; K=np.full((len(D),3),1.)*(.47,.47,.46); K=K*(1-b1)+RK*b1; K=K*(1-b2)+R2*b2; K=K*(1-g[:,None])+np.array((.05,.05,.06))*g[:,None]
    for ad,v in (('y',np.stack([g,g,g,np.ones_like(g)],1)),('renk',np.concatenate([K,np.ones((len(K),1))],1))): c=o.data.color_attributes.new(ad,'FLOAT_COLOR','POINT'); c.data.foreach_set('color',v.astype(np.float32).ravel())
    m=duz('ky',(.6,.6,.62),.36,Coat_Weight=.12); nt=m.node_tree; N=nt.nodes.new; L=nt.links.new; a=N('ShaderNodeVertexColor'); a.layer_name='y'; mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; L(a.outputs[0],mu.inputs[0]); L(mu.outputs[0],bs(m).inputs['Emission Strength']); bs(m).inputs['Emission Color'].default_value=(1,.20,.025,1); rk=N('ShaderNodeVertexColor'); rk.layer_name='renk'
    for t_,g_ in isi: mu.inputs[1].default_value=g_*.8; mu.inputs[1].keyframe_insert('default_value',frame=t_*RF)
    tc=N('ShaderNodeTexCoord'); vo=N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=58; L(tc.outputs['Object'],vo.inputs['Vector']); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=3.2; no.inputs['Detail'].default_value=8; no.inputs['Roughness'].default_value=.68; L(tc.outputs['Object'],no.inputs['Vector']); kr=N('ShaderNodeMapRange'); kr.inputs['From Min'].default_value=.50; kr.inputs['From Max'].default_value=.74; kr.inputs['To Min'].default_value=0; kr.inputs['To Max'].default_value=.42; L(no.outputs[0],kr.inputs['Value']); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[7].default_value=(.20,.17,.13,1); L(rk.outputs[0],mx.inputs[6]); L(kr.outputs[0],mx.inputs[0]); L(mx.outputs[2],bs(m).inputs['Base Color'])
    pr=N('ShaderNodeMapRange'); pr.inputs['From Min'].default_value=.3; pr.inputs['From Max'].default_value=.7; pr.inputs['To Min'].default_value=.30; pr.inputs['To Max'].default_value=.58; L(no.outputs[0],pr.inputs['Value']); L(pr.outputs[0],bs(m).inputs['Roughness']); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.006; L(vo.outputs[0],bp.inputs['Height']); L(bp.outputs[0],bs(m).inputs['Normal']); o.data.materials.append(m); return o

def k1(yan=0):
    basla('empty_workshop',.20,60,arka=.6); me=duz('ml',(.30,.31,.34),.30,Metallic=1.); R=bos(); kaynak(R,[(0,4.5),(T*.35,4.5),(T,.7)] if not yan else [(0,3.),(T*.55,1.6),(T,0)],bool(yan)); mesh('kase',*boru([(0,0,-1.6),(0,0,-.90)],lambda t:.75-.18*t,48),[me]); masa('wood_table_worn',z=-1.6,ton=(.7,.62,.55)); kl=bos('kalip',(0,0,0)); vs,fs=kure(1.06,96,48); fs=[f for f in fs if all(vs[i][2]>.02 for i in f)]; kp=mesh('kp',vs,fs,[me],par=kl); so=kp.modifiers.new('k','SOLIDIFY'); so.thickness=.12; so.offset=1; mesh('kpb',*boru([(0,0,1.1),(0,0,8)],.22,24),[me],par=kl); kf(kl,'location',[(0,(0,0,.25 if not yan else 6)),(T*.55,(0,0,3.6 if not yan else 6)),(T,(0,0,4.4 if not yan else 6))]); kf(R,'rotation_euler',[(0,rad(12,0,0)),(T,rad(12,0,50))],'LINEAR'); spot((-4.2,-1.2,3.0),(0,0,0),430,44,(1,.82,.58),.25); alan((3.6,1.4,1.4),(0,0,0),230,1.2,(.42,.62,1)); alan((1.5,-4,.4),(0,0,0),7,2.,(.8,.88,1)); toz(140,T=T,r=.003,guc=2.)
    if yan: kamera([(0,(1.2,-2.3,1.1)),(T,(-.7,-2.1,.45))],[(0,(.12,-.85,.30)),(T,(-.05,-.9,.18))],46,3.,T=T)
    else: kamera([(0,(1.3,-4.6,.7)),(T,(-.7,-3.5,.8))],[(0,(0,0,.1)),(T,(0,0,.15))],44,2.4,T=T,odak=[(0,3.9),(T,2.7)])
def k1b(): k1(1)
def k2(yan=0):                                                  # garajdaki eski top
    basla('garage',1.0,150,arka=1.); masa('old_planks_02',z=-1.,ton=(.55,.52,.48),olcek=.07); R=bos(yer=(0,0,-1)); e=model('dirty_football',(0,0,0),G*1.0); e.parent=R; model('metal_toolbox',(2.9,1.9,-1),G*.9,(0,0,-30)); model('tire_pump',(-2.7,1.9,-1),G*.8,(0,0,40)); spot((-4.4,1.6,4.6),(0,0,-.2),2400,30,(1,.82,.56),.2); alan((3.5,-2.4,2),(0,0,0),110,1.4,(.5,.68,1)); toz(190,kutu=((-3,2.6),(-2.6,2.4),(-.9,2.4)),r=.0032,T=T,guc=2.2); kf(R,'rotation_euler',[(0,rad(0,0,-14)),(T,rad(0,0,16))],'LINEAR')
    if yan: kamera([(0,(.5,-2.5,.35)),(T,(-.2,-2.3,.2))],[(0,(0,0,.0)),(T,(0,0,.05))],46,2.2,T=T,odak=[(0,1.7),(T,1.5)])
    else: kamera([(0,(-3.0,-6.4,2.4)),(T,(.9,-4.0,.6))],[(0,(0,.3,-.2)),(T,(0,0,.02))],38,2.4,T=T,odak=[(0,7.),(T,3.3)])
def k2b(): k2(1)
def k3():                                                       # dikisin ustunden arkasina: dugum
    m=Makro(lambda x,u:.012,lambda x,u:1.,n=0,ana=240,arka=1.6,uz=1.5); m.arka(); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name=='alt']; ic_kubbe(); n=len(dugum((0,0,0),1,1)); m.iplik(lambda u:[(p[0]+.4*(p[2]+1.15)*.12*math.sin(u*7),p[1],p[2]) for p in dugum((.55,-.02,-1.18),.10,.24)],16,0,T,m=n,ad=3); m.iplik(lambda u:[(.55,0,-.30),(.56,0,-.5),(.55,-.01,-.75),(.55,-.02,-.95),(.55,-.02,-1.12)],2,0,T,m=5,r=.018); spot((3.6,-2.6,-2.6),(.6,0,-.9),700,40,(1,.78,.52),.2); alan((3.4,2.0,-1.4),(.6,0,-.8),60,.8,(.5,.72,1)); kamera([(0,(.5,-2.1,1.5)),(T*.35,(2.1,-1.7,1.0)),(T*.62,(2.75,-.95,-.50)),(T,(1.16,-.86,-1.30))],[(0,(0,0,.0)),(T*.35,(.7,0,-.1)),(T*.62,(.85,0,-.62)),(T,(.55,0,-1.10))],40,5.,T=T)
def t5c():                                                      # iki uc hala disarida
    m=Makro(lambda x,u:.012,lambda x,u:1.,n=0,rung=[]); 
    for s in (-1,1): m.iplik(lambda u,s=s:[(s*.03,0,-.4),(s*.03,0,-.1),(s*.05,s*-.02,.10),(s*(.20+.03*math.sin(u*6)),-.05,.42),(s*(.50+.05*math.sin(u*6+1)),-.12*s,.72),(s*(.95+.06*math.sin(u*5+2)),-.2*s,.80),(s*1.5,-.2*s,.62+.05*math.sin(u*6)),(s*2.2,-.1*s,.30),(s*3.2,.1*s,.12)],24,0,T,m=9)
    kamera([(0,(-1.9,-2.3,1.3)),(T*.5,(0,-2.4,.95)),(T,(1.3,-1.5,.75))],[(0,(0,0,.25)),(T,(0,0,.18))],46,3.6,T=T)
def t0():                                                       # el feneri dikislerde iz arar: dugum yok, ip ucu yok
    basla('carpentry_shop_02',.10,140,arka=.5); masa('wood_table_worn',z=-1.); R=bos(); siyahbeyaz(R,K=40); kf(R,'rotation_euler',[(0,rad(8,-14,30)),(T,rad(-10,10,-34))],'LINEAR'); alan((3.5,2,2),(0,0,0),70,1.5,(.45,.65,1))
    f=spot((.9,-4.6,1.5),(0,0,0),1500,13,(1,.90,.72),.35); Yl=[(0,(-1.5,-.7,-.5)),(T*.22,(-.45,-.85,.45)),(T*.45,(.35,-.9,.35)),(T*.62,(.45,-.9,-.35)),(T*.80,(-.25,-.95,-.30)),(T,(.05,-1,.12))]; f.rotation_mode='QUATERNION'; onc=None; n=int(T*RF)+2
    for q in range(n):
        t=min(T,q/RF); k=max(z for z in range(len(Yl)-1) if Yl[z][0]<=t+1e-6); a,b=Yl[k],Yl[k+1]; u=sm((t-a[0])/(b[0]-a[0])); h=V(a[1]).lerp(V(b[1]),u); z=(h-f.location).to_track_quat('-Z','Y')
        if onc: z.make_compatible(onc)
        onc=z; f.rotation_quaternion=z; f.keyframe_insert('rotation_quaternion',frame=q)
    kamera([(0,(-.7,-3.5,.7)),(T,(.45,-2.55,.35))],[(0,(-.10,0,.02)),(T,(.05,-.2,.0))],46,2.,T=T)
def t2b():                                                      # ust uste gevsek ilmekler (yukaridan)
    xs=[-1.9,-1.56,-1.22,-.88,-.54,-.2]; a,b,c=.14,.48,.82; ks=[a,b,c]; m=Makro(lambda x,u:.72,lambda x,u:.05,n=0,rung=xs,uz=2.6)
    for k,x in enumerate(ks):
        s=1 if k%2==0 else -1; t0=T*(.04+.30*k); d=T*.27; m.igne(lambda u,x=x,s=s:((x,s*(-.55+2.9*sm(u)),-.44),(0,s,.02)),14,t0,d) if k<3 else None
        o=m.iplik(lambda u,x=x,s=s:[(x,-s*.46,-.47),(x,-s*(.385-.022*sm(u*5)),-.45),(x+.02,-s*(.385-.165*sm(u*1.6)),-.45+.50*sm(u*1.3)),(x+.03,s*(-.385+.385*sm(u*1.6)),-.45+.66*sm(u*1.3)),(x+.02,s*(-.385+.605*sm(u*1.6)),-.45+.50*sm(u*1.3)),(x,s*(-.385+.745*sm(u*1.6)),-.45),(x,s*(-.385+.875*sm(u*1.6)),-.47)],24,t0+d*.25,d*.8,capa='son'); m.delik([(x,-.45)],yan=(-s,)); m.delik([(x,-.45)],yan=(s,),gor=t0+d*.36); kf(o,'scale',[(0,(1,1,0)),(t0+d*.24,(1,1,0)),(t0+d*.25,(1,1,1))],'CONSTANT') if 0 else None
        for q in [z for z in bpy.data.objects if z.name.startswith('igne')][-1:]:
            q.location=(0,0,0); kf(q,'location',[(0,(0,0,40 if k else 0)),(max(.01,t0-.02),(0,0,40 if k else 0)),(t0,(0,0,0)),(t0+d,(0,0,0)),(t0+d+.02,(0,0,40))],'CONSTANT')
    kamera([(0,(-2.4,-1.5,2.0)),(T,(1.9,-1.9,1.6))],[(0,(-.5,0,-.3)),(T,(.2,0,-.3))],38,4.,T=T)
def e2():                                                       # ters top ustunde alcak ucus
    masa_isik(ana=1100); R=bos(); B,S,I,IP=deriler(); [panel(i,I,B,par=R,derin=.02) for i in range(32)]; dikisler(IP,I,R,1); kf(R,'rotation_euler',[(0,rad(0,0,0)),(T,rad(40,10,20))],'LINEAR'); kamera([(0,(-1.5,-1.45,.95)),(T,(.75,-1.75,.75))],[(0,(-.05,-.70,.55)),(T,(.05,-.80,.35))],36,3.6,T=T)
def e3(dol=0):                                                  # temiz yuz disarida, delik var; kamera icine
    masa_isik(ana=1050); R=bos(); op=yon_yuz((0,-1,.42)); O,(B,S,I,IP)=siyahbeyaz(R,atla=[op]); dikisler(IP,I,R,-1,atla=[op]); C=merkez(YUZ[op]); alan(C*.2,-C,10,.4,(1,.55,.28))
    if dol: vs,fs=kure(.86,64,32); mesh('balon',vs,fs,[duz('kaucuk',(.16,.036,.02),.38,Coat_Weight=.2)],par=R)
    kf(R,'rotation_euler',[(0,rad(0,0,-24 if not dol else 16)),(T,rad(0,0,4))],'LINEAR'); e=C*1.62 if not dol else C*1.9; kamera([(0,(1.0,-4.4,1.5) if not dol else (-.8,-3.2,1.6)),(T,tuple(e))],[(0,(0,0,.05)),(T,tuple(C*.4))],42,2.6,T=T,odak=[(0,3.7 if not dol else 2.5),(T,.9 if not dol else 1.0)])
def e4(): e3(1)
def e5():                                                       # makine ignesi: iki tarafa da ulasmali
    masa_isik(ana=1000,guc=.8); R=bos(); acik_top(R,ip_gevsek=False,aci=70,igne=False); R.rotation_euler=rad(-52,0,0); cl=duz('cl',(.80,.80,.83),.16,Metallic=1.); e=bos('mk'); mesh('i',*boru([(0,-.22,1.35+.9*k/12) for k in range(13)],lambda t:.03*min(1,.08+t*2.4),14),[cl],par=e); mesh('m',*boru([(0,-.22,2.2),(0,-.22,5)],.12,20),[cl],par=e); kutu('ay',(-.20,-.42,1.62),(-.07,-.02,1.68),cl,par=e); kutu('ay',(.07,-.42,1.62),(.20,-.02,1.68),cl,par=e); mesh('mb',*boru([(.0,.05,1.65),(.0,.1,5)],.05,12),[cl],par=e); kf(e,'location',[(T*k/12,(0,0,(-.85 if k%2 else -.22) if k<8 else .10)) for k in range(13)]); kamera([(0,(2.3,-4.0,2.3)),(T,(.8,-3.3,2.5))],[(0,(0,-.1,1.0)),(T,(0,-.1,.95))],44,2.8,T=T)
def f1():                                                       # ic lastik girer ve siser
    masa_isik(ana=1050); R=bos(); op=yon_yuz((0,-1,.42)); O,(B,S,I,IP)=siyahbeyaz(R,atla=[op]); dikisler(IP,I,R,-1,atla=[op]); C=merkez(YUZ[op]); alan(C*.3,-C,7,.4,(1,.55,.28)); vs,fs=kure(1,96,48); D=[V(v) for v in vs]; q=V((0,0,1)).rotation_difference(C)
    def F(u):
        a=sm(u/.45); g=sm((u-.42)/.55); o=[]; k=1-g; r=.27+.55*g; c=2.3-2.05*a-.25*g; uz=(.62-.14*a)*k+.82*g
        for d in D: f=math.atan2(d.y,d.x); w=1+k*(.20*math.sin(5*f+2*d.z)+.10*math.sin(9*f-3*d.z)); o.append(q@V((d.x*r*w,d.y*r*w*(1-.35*k),d.z*uz+c)))
        return o
    o=mesh('balon',F(0),fs,[duz('kaucuk',(.30,.06,.03),.36,Coat_Weight=.25)],par=R); anahtar(o,F,34,T*.9,T*.03); kf(R,'rotation_euler',[(0,rad(0,0,24)),(T,rad(0,0,2))],'LINEAR'); kamera([(0,(-1.3,-5.0,1.9)),(T,(.3,-3.1,1.2))],[(0,(0,-.7,.4)),(T,(0,-.3,.18))],44,2.6,T=T)
def a4b():                                                      # "sen olsan nasil kapatirdin?"
    masa_isik(ana=1050); R=bos(); acik_top(R,aci=64); kf(R,'rotation_euler',[(0,rad(-14,0,26)),(T,rad(-14,0,-10))],'LINEAR'); kamera([(0,(-.9,-3.3,2.3)),(T,(.1,-2.5,1.7))],[(0,(0,-.3,.25)),(T,(0,-.4,.28))],46,2.4,T=T)
def a4c():
    masa_isik(ana=1050); R=bos(); acik_top(R); kf(R,'rotation_euler',[(0,rad(0,0,14)),(T,rad(0,0,-14))],'LINEAR'); kamera([(0,(1.6,-2.2,.9)),(T,(-.7,-2.1,.45))],[(0,(.05,-.7,.30)),(T,(0,-.75,.28))],44,2.6,T=T)
def d4(yan=0):                                                  # Ingiliz yol tabelasi
    basla('suburban_football_field',.95,200,arka=1.); e=bos('tb',(0,0,2.2)); m=resim('tb',DK+'/tabela.png',.35,Coat_Weight=.3); mesh('tb',[(-2.4,0,-1.5),(2.4,0,-1.5),(2.4,0,1.5),(-2.4,0,1.5)],[(0,1,2,3)],[m],[(0,0),(1,0),(1,1),(0,1)],par=e); g=duz('gl',(.45,.46,.47),.4,Metallic=1.); kutu('ar',(-2.42,.01,-1.52),(2.42,.08,1.52),g,par=e); [mesh('dr',*boru([(x,.16,-8),(x,.16,1.4)],.09,16),[g],par=e) for x in (-1.5,1.5)]; zemin(z=-5,ton=(.4,.5,.3)); cim(60000,(-14,14),(-6,26),-5,1.7,bosluk=None); spot((-7,-8,8),(0,0,2),4200,30,(1,.80,.54),.4); kf(e,'rotation_euler',[(0,rad(0,0,-1)),(T*.3,rad(.5,0,.6)),(T*.6,rad(-.4,0,-.5)),(T,rad(.3,0,.4))]); toz(90,kutu=((-4,4),(-6,-1),(-1,4)),r=.006,T=T,guc=2.)
    if yan==2: kamera([(0,(-2.55,-1.75,1.45)),(T,(-.35,-1.55,2.35))],[(0,(-1.25,0,2.05)),(T,(-.98,0,2.2))],30,4.,T=T)      # levhadaki topa cok yakin (kisa 1: 'look at the ball')
    elif yan: kamera([(0,(-3.4,-3.0,1.2)),(T,(-1.6,-2.4,2.3))],[(0,(-1.0,0,2.2)),(T,(-1.0,0,2.15))],40,3.,T=T)
    else: kamera([(0,(2.5,-7.9,-.7) if os.environ.get('DIK') else (3.6,-10.5,-1.8)),(T,(-.6,-6.4,1.6))],[(0,(0,0,1.6)),(T,(-.2,0,2.1))],38,3.2,T=T)
def d4b(): d4(1)
def d4c(): d4(2)
def kirlicam(g=1.2):                                            # arkadan isikli, tozlu atolye cami: yukarisi parlak, asagisi koyu, lekeli
    m=bpy.data.materials.new('cam'); m.use_nodes=True; t=m.node_tree; N=t.nodes; N.clear(); L=t.links; o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); L.new(e.outputs[0],o.inputs[0]); k=N.new('ShaderNodeTexCoord'); a=N.new('ShaderNodeSeparateXYZ'); L.new(k.outputs['Object'],a.inputs[0])
    h=N.new('ShaderNodeMapRange'); h.inputs['From Min'].default_value=-1.5; h.inputs['From Max'].default_value=10; h.inputs['To Min'].default_value=.10; h.inputs['To Max'].default_value=1.; L.new(a.outputs['Z'],h.inputs['Value'])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.33; n.inputs['Detail'].default_value=7; n.inputs['Roughness'].default_value=.62; L.new(k.outputs['Object'],n.inputs['Vector']); q=N.new('ShaderNodeMapRange'); q.inputs['From Min'].default_value=.36; q.inputs['From Max'].default_value=.66; q.inputs['To Min'].default_value=.38; q.inputs['To Max'].default_value=1.; L.new(n.outputs[0],q.inputs['Value'])
    c=N.new('ShaderNodeMath'); c.operation='MULTIPLY'; L.new(h.outputs[0],c.inputs[0]); L.new(q.outputs[0],c.inputs[1]); d=N.new('ShaderNodeMath'); d.operation='MULTIPLY'; d.inputs[1].default_value=g; L.new(c.outputs[0],d.inputs[0]); L.new(d.outputs[0],e.inputs['Strength']); e.inputs['Color'].default_value=(1,.66,.36,1); return m
def h3():                                                       # uc ortak: pencere onunde siluetler, masada top (insan.py / MPFB2 mankenleri + ceket + kasket)
    from insan import insan
    basla('old_room',.10,200,arka=.02); masa('wood_table_worn',ton=(.8,.7,.6),boy=5.); duvar('painted_plaster_wall',13,z=-8,ton=(.30,.27,.23),yuk=26); cm=kirlicam(1.25); ck=duz('cer',(.05,.035,.025),.7); [mesh('cam',[(x,12.8,-3),(x+3.9,12.8,-3),(x+3.9,12.8,11),(x,12.8,11)],[(0,1,2,3)],[cm]) for x in (-14.2,-10.1,-6,-1.95,2.1,6.2,10.3)]; [kutu('ce',(-15,12.5,z),(15,12.75,z+.16),ck,pah=0) for z in (-3.1,.4,3.9,7.4,10.9)]; k,i,l=kahve(); R=bos(); serit_top(R,k,i,ip=l); kf(R,'rotation_euler',[(0,rad(4,-16,-110)),(T,rad(4,-16,-88))],'LINEAR'); ku=duz('kumas',(.035,.03,.028),.95); kk=duz('kasket',(.05,.045,.04),.95)
    for n,(x,y,a,bz,ys) in enumerate(((-8.6,9.4,34,8.9,.55),(-.6,10.4,-14,9.3,.62),(7.8,9.4,-36,9.0,.5))):
        h,ar=insan(1.,ys,.55,.55,(0,0,0),(.05,.045,.04)); bpy.context.view_layer.update()
        for pb in ar.pose.bones:
            if pb.name in('upperarm01.L','upperarm01.R','lowerarm01.L','lowerarm01.R'): sg=1 if pb.name.endswith('L') else -1; q=V(pb.head); pb.matrix=M.Translation(q)@M.Rotation(math.radians(sg*(42 if 'upper' in pb.name else -4)),4,'Y')@M.Translation(-q)@pb.matrix; bpy.context.view_layer.update()
        ze=max((h.matrix_world@V(c)).z for c in h.bound_box); s_=9.1*1.02*(bz/9.1)*1.72/ze; e=bos('a%d'%n,(x,y,-8.)); ar.parent=e; ar.scale=(s_,)*3; H=ze*s_; kf(e,'rotation_euler',[(0,rad(0,0,a)),(T*.5,rad(0,1.2*(1-n),a+3)),(T,rad(0,-.6*(1-n),a-2))])
        P=[(H*.36,.128),(H*.50,.120),(H*.62,.114),(H*.72,.126),(H*.785,.136),(H*.825,.098),(H*.85,.050)]; vs=[];fs=[]; m=40
        for z,w in P:
            for q in range(m): t=2*math.pi*q/m; vs.append((H*w*math.cos(t)*(1+.03*math.sin(5*t+z)),H*w*.66*math.sin(t),z))
        for r_ in range(len(P)-1):
            for q in range(m): fs.append((r_*m+q,r_*m+(q+1)%m,(r_+1)*m+(q+1)%m,(r_+1)*m+q))
        c=mesh('ceket',vs,fs,[ku],par=e); u=c.modifiers.new('s','SUBSURF'); u.levels=u.render_levels=2; ks=mesh('kasket',[(H*.066*x,-H*.010+H*.082*y,H*(.974+.034*z*(1 if z>0 else .55))+.12*H*.082*y) for x,y,z in kure(1,32,16)[0]],kure(1,32,16)[1],[kk],par=e); bpy.context.view_layer.update()
        for sd in 'LR':                                         # ceket kollari: kemik uclarindan tup
            B=ar.pose.bones; W=lambda v:e.matrix_world.inverted()@(ar.matrix_world@v); a0,a1,a2=W(B['upperarm01.'+sd].head),W(B['lowerarm01.'+sd].head),W(B['wrist.'+sd].head); mesh('kol',*boru(egri([a0+(a0-a1)*.10,a0,a0.lerp(a1,.55),a1,a1.lerp(a2,.55),a2+(a2-a1)*.06],6),lambda t:H*(.046-.014*t),20),[ku],par=e)
        mesh('siper',[(H*.052*math.cos(t),-H*.025-H*.045*math.sin(t),H*.957-.01*math.sin(t)) for t in [math.pi*q/16 for q in range(17)]]+[(H*.052*math.cos(t),-H*.015,H*.965) for t in [math.pi*q/16 for q in range(17)]],[(q,q+1,q+18,q+17) for q in range(16)],[kk],par=e)
    lm=duz('sap',(.06,.10,.08),.4,Metallic=.6); mesh('abj',*boru([(0,-1.2,11.2),(0,-1.2,10.4),(0,-1.2,9.9)],lambda t:.12+1.1*t**1.6,40,False),[lm]); mesh('kb',*boru([(0,-1.2,11.2),(0,-1.2,20)],.04,8),[ck]); spot((0,-1.2,6.4),(0,0,-1),1500,80,(1,.74,.44),.15); alan((0,11.5,6),(0,0,0),300,5,(1,.70,.42)); toz(180,kutu=((-3,3),(-2.4,5),(-.6,4)),r=.0045,T=T); kamera([(0,(-2.2,-7.8,.9)),(T,(1.2,-6.8,.5))],[(0,(0,3,3.0)),(T,(0,3,2.7))],24,.062,T=T,odak=[(0,6.9),(T,5.8)])
def k4():                                                       # son: evdeki esyalar + top; sag taraf son ekran icin sakin
    basla('garage',.7,150,arka=.4); masa('old_planks_02',z=-1.,ton=(.6,.52,.45),olcek=.09); duvar('painted_plaster_wall',6.5,ton=(.33,.33,.32)); model('metal_toolbox',(-5.3,1.4,-1),G*.85,(0,0,20)); model('vintage_oil_lamp',(-2.9,1.8,-1),G*.55); model('standing_picture_frame_01',(2.6,1.6,-1),G*.9,(0,0,-70)); model('tire_pump',(4.9,1.7,-1),G*.75,(0,0,-30)); R=bos(yer=(0,.2,0)); siyahbeyaz(R); kf(R,'rotation_euler',[(0,rad(12,8,-20)),(T,rad(20,2,70))],'LINEAR'); e=bos('a',(-1.6,1.4,0)); spot((-2.6,-3,5),(0,0,0),3200,40,(1,.80,.55),.2); alan((4,-1,3),(1,1,0),500,2,(.45,.62,1)); toz(150,kutu=((-5,5),(-2.6,2),(-.8,2.6)),r=.0035,T=T); kamera([(0,(-3.8,-5.2,1.5)),(T,(1.2,-6.0,1.1))],[(0,(-1.6,.5,-.1)),(T,(.9,.5,.2))],38,2.4,T=T,odak=[(0,5.2),(T,5.9)])

def b3b():                                                      # bagcik cozuk, delik hala acik
    masa_isik('old_room',200,.7,.5,ana=1000,tex='wood_table'); R=bos(); k,i,l=kahve(); serit_top(R,k,i,ip=l); R.rotation_euler=rad(10,-4,-100); kamera([(0,(1.7,-2.0,1.05)),(T,(.5,-1.65,.60))],[(0,(.1,-.85,.18)),(T,(-.1,-.95,.14))],50,3.,T=T)
def e1b():                                                      # acik deligin kenari: iplerin girdigi yer
    masa_isik(ana=1150); R=bos(); acik_top(R,aci=58); kf(R,'rotation_euler',[(0,rad(0,0,-10)),(T,rad(0,0,12))],'LINEAR'); kamera([(0,(-1.4,-2.0,1.25)),(T,(.9,-1.95,.95))],[(0,(-.05,-.78,.35)),(T,(.05,-.80,.32))],46,3.,T=T)
def kapA():                                                     # KAPAK 1: duz parcalar -> ters top -> delikli top (sag taraf ??? kutusuna bos)
    s=basla('carpentry_shop_02',.55,140,arka=.45); masa('wood_table_worn'); spot((-5,-6,7),(-.8,0,-.3),6200,50,(1,.84,.64),.5); alan((5,3,3),(0,0,0),620,2.,(.45,.68,1)); alan((-6,3,2.5),(-3,0,-.5),300,2.,(.5,.72,1))
    B,S,I,IP=deriler(); H=[i for i,f in enumerate(YUZ) if len(f)==6][:5]; P5=[i for i,f in enumerate(YUZ) if len(f)==5][:3]
    for i,x,y,z,a,m,eg in ((H[0],-3.75,.50,.00,10,B,0),(H[1],-2.95,.62,.00,40,B,0),(P5[0],-3.30,-.02,.05,5,S,3),(H[2],-3.95,-.42,.03,25,B,-3),(H[3],-2.80,-.35,.04,52,B,4),(P5[1],-3.80,-1.05,.0,30,S,0),(H[4],-3.22,-.62,.09,20,B,-6),(P5[2],-2.55,.95,.0,60,S,0)):
        o=panel(i,m,I,K=18,duzluk=1.,derin=.02); C=merkez(YUZ[i]); o.matrix_basis=M.Translation((x,y,-.96+z))@M.Rotation(math.radians(eg),4,'X')@M.Rotation(math.radians(a),4,'Z')@C.rotation_difference(V((0,0,1))).to_matrix().to_4x4()@M.Translation(-C*.97)
    R=bos('ters',(-1.12,0,0)); [panel(i,I,B,par=R,derin=.02) for i in range(32)]; dikisler(IP,I,R,1); R.rotation_euler=rad(24,8,40)
    Q=bos('delik',(1.12,0,0)); acik_top(Q,aci=66,balon=False); Q.rotation_euler=rad(-8,0,16)
    kamera([(0,(0,-11.9,3.0)),(T,(0,-11.9,3.0))],[(0,(0,0,.62)),(T,(0,0,.62))],50,9.,T=T,sars=0,odak=[(0,11.7),(T,11.7)])
def kapB():                                                     # KAPAK 2: kocaman delik, icinden turuncu isik
    masa_isik(ana=1250); R=bos(yer=(.0,0,0)); op=yon_yuz((0,-1,.42)); O,(B,S,I,IP)=siyahbeyaz(R,atla=[op],K=40); dikisler(IP,I,R,-1,atla=[op]); C=merkez(YUZ[op]); alan(C*-.35+V((.25,0,.2)),-C,7,.35,(1,.40,.10)); R.rotation_mode='QUATERNION'; R.rotation_quaternion=C.rotation_difference(V((-.10,-1,.30)).normalized())
    kamera([(0,(.0,-3.7,1.0)),(T,(.0,-3.7,1.0))],[(0,(.0,0,.32)),(T,(.0,0,.32))],44,6.,T=T,sars=0,odak=[(0,2.75),(T,2.75)])
# ---- d2d/d2c/d2b: yalniz altigen deriler kubbe olamaz -> dikisler ayrilir, sonra duz duser
from mathutils import Quaternion as QU
class AltiYama:
    """37 altigen parca + aralarindaki dikis ipleri. D(t) 0..1: zorlama (0 duz, 1 = 72 derece kubbe; cevre korunur, halkalar arasi acilir)"""
    def __init__(s,D,h=.46,z=-1.,N=3):
        s.D,s.h,s.z=D,h,z; ap=h*math.sqrt(3)/2; s.C=[V((math.sqrt(3)*h*(q+r/2),1.5*h*r,0)) for q in range(-N,N+1) for r in range(-N,N+1) if abs(q+r)<=N]; s.rm=max(c.length for c in s.C)+h*.8
        B,S,I,IP=deriler(); A,K=60,12; per=lambda a:ap/math.cos(((a+math.pi/6)%(math.pi/3))-math.pi/6); R=random.Random(4); s.o=[]
        ang=[2*math.pi*a/A for a in range(A)]; pr=[min(per(a),h*.965)*.975 for a in ang]
        P=[(k/K,.060*(1-(k/K)**7)) for k in range(1,K+1)]+[(.992,-.022),(.955,-.030)]; F=[]; L=len(P)
        for j in range(L-1): F+=[(1+j*A+a,1+(j+1)*A+a,1+(j+1)*A+(a+1)%A,1+j*A+(a+1)%A) for a in range(A)]
        F=[(0,1+a,1+(a+1)%A) for a in range(A)]+F+[tuple(1+(L-1)*A+a for a in range(A))[::-1]]; mi=[0]*(A+(K-1)*A)+[1]*(2*A+1)
        for i,c in enumerate(s.C):
            r0,u0,v0=R.uniform(0,6.28),R.random(),R.random(); vs=[(0,0,.060)]+[(math.cos(a)*q*k,math.sin(a)*q*k,z_) for k,z_ in P for a,q in zip(ang,pr)]
            o=mesh(f'alti{i}',vs,F,[B,I],[((x*math.cos(r0)-y*math.sin(r0))*.9+u0,(x*math.sin(r0)+y*math.cos(r0))*.9+v0) for x,y,_ in vs],mi); o.rotation_mode='QUATERNION'; s.o.append(o)
            n=int(T*RF)+2
            for f in range(-1,n+1): p,q=s.yer(c,D(f/RF),i,f/RF); o.location=p; o.rotation_quaternion=q; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
            for la in o.animation_data.action.layers:
                for st in la.strips:
                    for cb in st.channelbags:
                        for fc in cb.fcurves:
                            for k in fc.keyframe_points: k.interpolation='LINEAR'
        E=[(i,j) for i in range(len(s.C)) for j in range(i+1,len(s.C)) if (s.C[i]-s.C[j]).length<math.sqrt(3)*h*1.01]; s.tel=[]
        for i,j in E:
            d=(s.C[j]-s.C[i]).normalized(); e=V((-d.y,d.x,0))
            for k in range(6): u=(k-2.5)/2.5*.37*h; s.tel.append((i,j,d*(ap*.86)+e*u,-d*(ap*.86)+e*u,R.random()))
        def G(t):
            Q=[s.yer(c,D(t),i,t) for i,c in enumerate(s.C)]; vs=[]
            for i,j,a,b,w in s.tel:
                g=[Q[i][0]+Q[i][1]@(a+V((0,0,.018))),Q[i][0]+Q[i][1]@(a+V((0,0,.056))),None,Q[j][0]+Q[j][1]@(b+V((0,0,.056))),Q[j][0]+Q[j][1]@(b+V((0,0,.018)))]; g[2]=(g[1]+g[3])/2; vs+=boru(g,.0085,6)[0]
            return vs
        m=ip_mal(); v0=G(0); bf=boru([(0,0,0),(0,0,.01),(.01,0,.02),(.02,0,.01),(.02,0,0)],.0085,6); nv=len(bf[0]); fs=[tuple(x+q*nv for x in f) for q in range(len(s.tel)) for f in bf[1]]
        o=mesh('teller',v0,fs,[m],[(k%nv/6*.02,k%6/6) for k in range(len(v0))]); n=max(2,int(T*12)); anahtar(o,lambda u:G(u*T),n,T)
    def yer(s,c,D,i,t):
        r=c.length; tm=math.radians(72)*max(D,1e-4); ro=s.rm/math.sin(tm); th=math.asin(min(1,r/ro)); ph=math.atan2(c.y,c.x); k=V((-math.sin(ph),math.cos(ph),0)); tit=.012*D*math.sin(t*31+i*2.4); return V((r*math.cos(ph),r*math.sin(ph),s.z+.032+ro*(math.cos(th)-math.cos(tm))*(1 if D>1e-3 else 0))),QU(k,th+tit)
def alti_isik(ic_=0.):
    masa_isik(ana=1300,kenar=260,arka=.55)
    if ic_: alan((0,0,-.94),(0,0,3),ic_,1.6,(1,.62,.28))
def d2d():                                                      # "no. you can't just use hexagons": yama zorlanir, geri kacar
    D=lambda t:.20*sm((t-.9)/.55)-.11*sm((t-1.55)/.35)+.31*sm((t-2.1)/1.25); alti_isik(160); AltiYama(D)
    kamera([(0,(1.5,-4.5,2.5)),(T,(.2,-3.9,.95))],[(0,(.1,.1,-1)),(T,(.05,0,-.72))],38,3.2,T=T)
def d2c():                                                      # "because it's impossible": dikisler acilir, icerden isik sizar
    D=lambda t:.40+.60*sm(t/2.25)-.05*sm((t-2.3)/.25)+.05*sm((t-2.6)/.5); alti_isik(700); AltiYama(D)
    kamera([(0,(-3.3,-4.6,-.10)),(T,(-1.5,-4.5,.95))],[(0,(-.1,-.3,-.45)),(T,(.1,-.2,-.02))],40,3.4,T=T)
def d2b():                                                      # "lie perfectly flat": bir anda duz duser
    D=lambda t:1. if t<.95 else (1-((t-.95)/.62)**2.2 if t<1.57 else .085*abs(math.sin((t-1.57)/.42*math.pi))*math.exp(-(t-1.57)*5.2)); alti_isik(500); AltiYama(D)
    kamera([(0,(2.9,-3.2,1.5)),(1.5,(2.0,-3.0,1.9)),(T,(1.2,-2.6,2.5))],[(0,(0,0,-.2)),(1.6,(0,0,-.95)),(T,(0,.1,-1))],36,3.6,T=T)
