# sahne7.py : NEHIR + HARITA (gercek uydu ve yukseklik) + eski kulube disi kis + yolculuk
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from set_ import *; from canli import _S
_s2=open('/home/user/Filmler/kanal4/taiga1/sahne2.py').read(); exec(compile(_s2[:_s2.index('PAT=[')],'s2','exec'))
_s3=open('/home/user/Filmler/kanal4/taiga1/sahne3.py').read(); exec(compile(_s3[:_s3.index('# ------------------------------------------------ 1978 ici')],'s3','exec'))
# ------------------------------------------------ HARITA
HR='/dev/shm/taiga/hr/'; HB=dict(genis=(9,378,165,.19035),yakin=(12,3051,1358,.02383))     # zoom,x0,y0,km/piksel
def ll(ad,lo,la):
    z,x0,y0,k=HB[ad]; return (((lo+180)/360*2**z-x0)*256,((1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*2**z-y0)*256)
EV_=(88.4286,51.4617)
def harita(ad,adim=4,abart=1.6,gece=0.,kar=0.,kes=None,birim=10.):
    """1 birim=birim km ; merkez (0,0)=Erinat agzi. gece 0..1: mavi-koyu ay isigi tonu"""
    d=np.load(HR+ad+'.npz')['E']; z,x0,y0,k=HB[ad]; cx,cy=ll(ad,*EV_); H,W=d.shape; a,b,c,e=kes or (0,W,0,H); ys=np.arange(c,e,adim); xs=np.arange(a,b,adim); Z=d[np.ix_(ys,xs)]; s=k/birim; h0=d[int(cy),int(cx)]
    for _ in range(1): Z=(Z+np.roll(Z,1,0)+np.roll(Z,1,1)+np.roll(Z,-1,0)+np.roll(Z,-1,1))/5 if adim>1 else Z
    X,Y=np.meshgrid((xs-cx)*s,-(ys-cy)*s); P=np.stack([X,Y,(Z-h0)/1000/birim*abart],2).reshape(-1,3).astype(np.float32); h,w=Z.shape; q=np.arange(h*w).reshape(h,w); F=np.stack([q[1:,:-1],q[1:,1:],q[:-1,1:],q[:-1,:-1]],2).reshape(-1,4)[...]
    me=bpy.data.meshes.new('har'); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4)); me.update(); me.validate(); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); u=me.uv_layers.new(name='uv'); U=np.stack([np.tile(xs,h)/W,1-np.repeat(ys,w)/H],1); u.data.foreach_set('uv',U[F.ravel()].astype(np.float32).ravel()); o=bpy.data.objects.new('har',me); bpy.context.scene.collection.objects.link(o)
    m=duz('harm',(.1,.1,.1),.85,Specular_IOR_Level=.15); B=bs(m); N,L=nodlar(m); t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(HR+ad+'.jpg'); hs=N('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.66-.40*gece; hs.inputs['Value'].default_value=.86-.26*gece; L(t.outputs[0],hs.inputs['Color']); son=hs.outputs[0]
    g0=N('ShaderNodeNewGeometry'); n0=N('ShaderNodeTexNoise'); n0.inputs['Scale'].default_value=22. if ad=='genis' else 68/birim/ .1*.1; n0.inputs['Detail'].default_value=5; n0.inputs['Roughness'].default_value=.72; L(g0.outputs['Position'],n0.inputs['Vector']); r0=N('ShaderNodeMapRange'); r0.inputs['From Min'].default_value=.34; r0.inputs['From Max'].default_value=.66; r0.inputs['To Min'].default_value=.42; r0.inputs['To Max'].default_value=1.30; L(n0.outputs[0],r0.inputs[0]); m0=N('ShaderNodeVectorMath'); m0.operation='SCALE'; L(son,m0.inputs[0]); L(r0.outputs[0],m0.inputs['Scale']); son=m0.outputs[0]; bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.55; bu.inputs['Distance'].default_value=.02; L(n0.outputs[0],bu.inputs['Height']); L(bu.outputs[0],B.inputs['Normal'])
    if gece: mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.8*gece; mx.inputs[7].default_value=(.45,.62,1.,1); L(son,mx.inputs[6]); son=mx.outputs[2]
    if kar:
        g=N('ShaderNodeNewGeometry'); sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'],sp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.4; n.inputs['Detail'].default_value=4; L(g.outputs['Position'],n.inputs['Vector']); r=N('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.30; r.inputs['From Max'].default_value=.75; r.inputs['To Min'].default_value=kar*.35; r.inputs['To Max'].default_value=kar; L(n.outputs[0],r.inputs[0]); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[7].default_value=(.62,.70,.82,1); L(r.outputs[0],mx.inputs[0]); L(son,mx.inputs[6]); son=mx.outputs[2]
    L(son,B.inputs['Base Color']); o.data.materials.append(m)
    def yuk(x,y):
        px,py=x/s+cx,-y/s+cy; return (d[min(H-1,max(0,int(py))),min(W-1,max(0,int(px)))]-h0)/1000/birim*abart
    return o,yuk
def rota(P,yuk,r,renk,T,t0,t1,guc=14.,ust=.02,ad='rota'):
    """arazi ustunde buyuyen isikli yol"""
    Q=egri([(x,y,0) for x,y in P],26); Q=[(x,y,yuk(x,y)+ust) for x,y,_ in Q]; Q=[tuple(np.mean(Q[max(0,i-2):i+3],0)) for i in range(len(Q))]; c=bpy.data.curves.new(ad,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=2; sp=c.splines.new('POLY'); sp.points.add(len(Q)-1)
    for p,q in zip(sp.points,Q): p.co=(*q,1)
    o=bpy.data.objects.new(ad,c); bpy.context.scene.collection.objects.link(o); c.materials.append(parla(ad+'m',renk,guc)); c.bevel_factor_end=0; c.keyframe_insert('bevel_factor_end',frame=round(t0*RF)); c.bevel_factor_end=1; c.keyframe_insert('bevel_factor_end',frame=round(t1*RF)); return o,Q
def isaret(x,y,z,r,renk=(1,.55,.20),guc=30.,T=None,nab=.18):
    v,f=kure(r,20,14); o=mesh('isr',v,f,[parla('isr%d'%id(renk),renk,guc)]); o.location=(x,y,z)
    if T: 
        for fr in range(int(T*RF)+3): q=1+nab*_S(5.5*fr/RF); o.scale=(q,)*3; o.keyframe_insert('scale',frame=fr)
    return o
def palli(e,T,R=5.3,kanat=True):
    """donen pervane: saydam disk + bulanik kanat dilimleri"""
    m=duz('pld',(.03,.03,.035),.6); bs(m).inputs['Alpha'].default_value=.20 if kanat else .07; k=duz('plk',(.02,.02,.022),.6); bs(k).inputs['Alpha'].default_value=.50; h=bpy.data.objects.new('ph',None); bpy.context.scene.collection.objects.link(h); h.parent=e; h.location=(0,0,1.74)
    def dilim(a0,a1,mm_,z): n=28; q=mesh('dl',[(0,0,z)]+[(R*math.cos(a0+(a1-a0)*i/n),R*math.sin(a0+(a1-a0)*i/n),z) for i in range(n+1)],[(0,1+i,2+i) for i in range(n)],[mm_]); q.parent=h; q.visible_shadow=False
    dilim(0,6.2832,m,0)
    if not kanat: return h                                      # kanatlar film.py pervane() ile her 24 fps kareye ayri cizilir
    for i in range(3): dilim(i*2.0944,i*2.0944+.17,k,.01+.004*i)
    for fr in range(int(T*RF)+3): h.rotation_euler=(0,0,1.31*fr); h.keyframe_insert('rotation_euler',frame=fr)
    dogrusal(h)
def rotoryaz(h,T,ad,R=5.3):
    """pervane duzleminin 4 noktasi + gobek, 24 fps ekran konumu -> json (cizmeden cikar)"""
    from bpy_extras.object_utils import world_to_camera_view as wc
    import json; s=bpy.context.scene; O=[]; s.render.resolution_x,s.render.resolution_y=(720,1280) if os.environ.get('DIK') else (1280,720)   # kadraj orani cizimle ayni olmali
    for i in range(int(T*24)+3):
        f=i/24*RF; s.frame_set(int(f),subframe=f-int(f)); bpy.context.view_layer.update(); M=h.matrix_world; O.append([(lambda q:(q.x,1-q.y))(wc(s,s.camera,M@V((R*a,R*b,0)))) for a,b in ((1,0),(0,1),(-1,0),(0,-1),(0,0))])
    json.dump(O,open(f'/dev/shm/taiga/{ad}_rotor.json','w')); print('ROTOR',len(O),flush=True); os._exit(0)
def haritaisik(gece):
    if gece: s=basla(None,1.,zemin=(.010,.017,.036)); gunes(1.25,(.70,.35,-.42),(.50,.66,1.),2.); return .9
    s=basla(None,1.,zemin=(.42,.52,.66)); gunes(4.6,(-.62,.45,-.42),(1.,.88,.70),1.); return .35
def t1(T):
    p=haritaisik(1); o,yk=harita('genis',1,1.7,.75,.20); z=yk(0,0); isaret(0,0,z+.05,.030,guc=70.,T=T); nokta2(0,0,z+.16,3.2,(1,.55,.20),.03); kamera([(0,(-.9,-3.6,z+1.7)),(T,(-3.4,-15.5,z+11.5))],[(0,(0,.15,z)),(T,(.6,2.,z-.2))],mm=34,f=None,T=T,sars=.5); return p+.3
def t2(T):
    p=haritaisik(0); o,yk=harita('yakin',2,1.05,0.,0.,birim=1.); bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.50,.60,.72,1); Y=lambda t:-13.+t*1.35; X=lambda t:-6.+t*.95; h=2.35; e=helikopter((0,0,0),0,T,.0135); h_=palli(e,T,kanat=False)     # kanatlar film.py/kisa.py pervane() ile
    L=[]
    for fr in range(int(T*RF)+3): t=fr/RF; x,y=X(t),Y(t); e.location=(x,y,h+.035*_S(.9*t)); e.rotation_euler=(math.radians(5),math.radians(5+3*_S(.8*t)),math.radians(180-35+3*_S(.5*t))); e.keyframe_insert('location',frame=fr); e.keyframe_insert('rotation_euler',frame=fr); L.append((t,(x-.27-.03*t,y-.44+.02*t,h+.115+.012*t)))
    dogrusal(e); kamera(L,[(t,(X(t)+.10,Y(t)+.26,h-.045)) for t,_ in L],mm=30,f=None,T=T,sars=.6,yumusak=False)
    if os.environ.get('ROTOR'): rotoryaz(h_,T,'t2'+('d' if os.environ.get('DIK') else ''))
    return p
def t3(T):
    p=haritaisik(0); o,yk=harita('yakin',2,1.05,.0,0.,birim=1.); Z=yk(0,0); P=[(0,0),(-.9,-1.0),(-2.0,-1.7),(-3.1,-2.9),(-4.4,-3.6),(-5.4,-4.9),(-6.8,-5.7)]; rota(P,yk,.030,(1,.46,.12),T,.15,T-.5,7.,.05); isaret(0,0,Z+.07,.08,guc=12.,T=T); x,y=P[-1]; q=isaret(x,y,yk(x,y)+.08,.09,guc=16.,T=T); gos(q,T-.6); kamera([(0,(3.0,-6.2,Z+3.6)),(T,(-1.0,-13.2,Z+5.6))],[(0,(-.6,-.4,Z+.1)),(T,(-4.6,-3.6,Z+.5))],mm=32,f=None,T=T,sars=.5); return p
def t4(T):
    """15 mil / 8 saat: donmus nehir boyunca"""
    p=haritaisik(1); gunes(.9,(.55,.45,-.35),(1.,.62,.42),3.); o,yk=harita('yakin',2,1.05,.55,.75,birim=1.); Z=yk(0,0); P=[(0,0),(1.2,1.6),(1.9,3.6),(3.4,5.0),(3.8,7.2),(5.6,8.8),(6.3,11.2),(8.4,12.6),(9.4,15.0)]; rota(P,yk,.034,(1,.50,.15),T,.2,T-.4,7.,.06); isaret(0,0,Z+.07,.08,guc=14.,T=T); x,y=P[-1]; isaret(x,y,yk(x,y)+.08,.10,(.55,.80,1.),18.,T); kamera([(0,(-3.4,-4.2,Z+2.8)),(T,(-2.2,-2.6,Z+7.8))],[(0,(1.2,2.2,Z)),(T,(4.6,7.6,Z-.2))],mm=30,f=None,T=T,sars=.5); return p+.2
def t5(T):
    p=haritaisik(0); o,yk=harita('yakin',2,1.05,.10,0.,birim=1.); Z=yk(0,0); P=[(-6.8,-5.7),(-5.4,-4.9),(-4.4,-3.6),(-3.1,-2.9),(-2.0,-1.7),(-.9,-1.0),(0,0)]; x,y=P[0]; isaret(x,y,yk(x,y)+.08,.08,(.75,.80,.88),6.,T); rota(P,yk,.030,(1,.46,.12),T,.3,T-1.3,7.,.05); q=isaret(0,0,Z+.08,.11,guc=20.,T=T,nab=.30); gos(q,T-1.4); kamera([(0,(-8.2,-13.2,Z+5.2)),(T,(1.6,-4.6,Z+2.5))],[(0,(-5.4,-4.4,Z+.5)),(T,(-.35,.25,Z+.05))],mm=32,f=None,T=T,sars=.5); return p
def s2(T):
    """uydu: karanlik Sibirya ustunde"""
    p=haritaisik(1); o,yk=harita('genis',2,1.6,.70,.15); m=duz('uy',(.86,.88,.92),.10,Metallic=1.); bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.004,.007,.018,1); e=bpy.data.objects.new('u',None); bpy.context.scene.collection.objects.link(e); v,f=kure(.29,64,40); q=mesh('uy',v,f,[m]); q.parent=e; h=halka([(.291,-.012),(.302,-.012),(.302,.012),(.291,.012)],64,0,m,'hl'); h.parent=e
    for a in (-1,1):
        for b in (-1,1): P,F=boru([(a*.10,.22,b*.10),(a*.62,1.75,b*.62)],lambda q:.011-.006*q,8); q=mesh('ant',P,F,[m]); q.parent=e
    for fr in range(int(T*RF)+3): t=fr/RF; e.location=(-1.35+.52*t,.0+.10*t,6.0); e.rotation_euler=(math.radians(66)+.10*t,.35+.07*t,math.radians(118)); e.keyframe_insert('location',frame=fr); e.keyframe_insert('rotation_euler',frame=fr)
    dogrusal(e); alan((-4,-4.5,9.5),(0,0,6),900,3.2,(1,.93,.82)); alan((3.5,-3,7.),(0,0,6),420,2.6,(.40,.60,1.)); alan((0,1.5,10.),(0,0,6),420,3.,(.75,.85,1.)); isaret(0,2.4,yk(0,2.4)+.05,.030,guc=60.); kamera([(0,(-.9,-2.9,8.0)),(T,(.45,-3.1,8.0))],[(0,(-.85,.25,5.75)),(T,(.75,.45,5.72))],mm=32,f=None,T=T,sars=.6); return p+.25
# ------------------------------------------------ NEHIR (kis)
def nehirx(y): return 1.6*math.sin(y*.085)+2.6*math.sin(y*.031+1.)
def znehir(x,y):
    d=abs(x-nehirx(y)); w=5.2+1.2*math.sin(y*.12); k=max(0,min(1,(d-w)/3.2)); k=k*k*(3-2*k); return -.95+k*(1.15+.35*nz(x,y,.09)+.18*nz(x,y,.4,3))+max(0,d-13)*.16+(1-k)*.035*nz(x,y,.7,4)
def nehirset(T,tur='kis',n=420,kut=(-46,46,-36,120),iz=None,ince=None,bos=None,kar=.55,pus=None):
    p=isikk(tur); z=(lambda x,y:znehir(x,y)+iz(x,y)) if iz else znehir; m=karbuz(); yer(z,m,ince,kutu=(kut[0]-4,kut[1]+4,kut[2]-4,kut[3]+6),adim=.8); agaclar(kar); orman(znehir,kut,n,lambda x,y:abs(x-nehirx(y))<9.2 or (bos(x,y) if bos else False),boy=(9,20),tohum=6)
    return p,z
def buzum():
    m=duz('buz',(.16,.24,.30),.16,Specular_IOR_Level=.7); b=bs(m); N,L=nodlar(m); tc=N('ShaderNodeTexCoord'); vo=N('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=1.7; n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.; n.inputs['Detail'].default_value=7; L(tc.outputs['Object'],n.inputs['Vector']); L(n.outputs[1],vo.inputs['Vector']); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.0; e[0].color=(.70,.80,.88,1); e[1].position=.045; e[1].color=(.11,.18,.24,1); L(vo.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); return m
def karbuz():
    """karli zemin + nehir yataginda ruzgarin actigi cilali buz (z esigi + gurultu)"""
    m=kar_mal('karbuz'); N,L=nodlar(m); out=next(n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL'); eski=out.inputs[0].links[0].from_socket; b=N('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value=.13; b.inputs['Specular IOR Level'].default_value=.75; g=N('ShaderNodeNewGeometry'); sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],sp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.34; n.inputs['Detail'].default_value=7; n.inputs['Roughness'].default_value=.55; L(g.outputs['Position'],n.inputs['Vector']); r=N('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.535; r.inputs['From Max'].default_value=.60; L(n.outputs[0],r.inputs[0]); z=N('ShaderNodeMapRange'); z.inputs['From Min'].default_value=-.80; z.inputs['From Max'].default_value=-.90; L(sp.outputs[2],z.inputs[0]); k=N('ShaderNodeMath'); k.operation='MULTIPLY'; L(r.outputs[0],k.inputs[0]); L(z.outputs[0],k.inputs[1])
    vo=N('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=1.1; n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1.3; n2.inputs['Detail'].default_value=6; L(g.outputs['Position'],n2.inputs['Vector']); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[0].default_value=.35; L(g.outputs['Position'],mx.inputs[6]); L(n2.outputs[1],mx.inputs[7]); L(mx.outputs[2],vo.inputs['Vector']); cr=N('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(.34,.44,.52,1); e[1].position=.022; e[1].color=(.10,.165,.22,1); L(vo.outputs[0],cr.inputs[0]); L(cr.outputs[0],b.inputs['Base Color']); s_=N('ShaderNodeMixShader'); L(k.outputs[0],s_.inputs[0]); L(eski,s_.inputs[1]); L(b.outputs[0],s_.inputs[2]); L(s_.outputs[0],out.inputs[0]); return m
def c13(T):
    iz=izler([(nehirx(y)+.2,y) for y in range(-34,24,3)],.34,.12,.07,.13); p,z=nehirset(T,'kis',ince=(-6,7,-22,26),iz=iz,n=560); g=adam('ag_kayak',0,0,180,0); ks=[bagla(k,g) for k in ()]
    for fr in range(int(T*RF)+3):
        t=fr/RF; y=1.5+1.25*t; x=nehirx(y)+.2; g.location=(x,y,znehir(x,y)+.02); g.rotation_euler=(math.radians(3+2*_S(4.2*t)),0,math.radians(180)-math.atan2(nehirx(y+.5)-nehirx(y-.5),1.)); g.keyframe_insert('location',frame=fr); g.keyframe_insert('rotation_euler',frame=fr)
    dogrusal(g); m=mm('kym',lambda:pbr('kym','weathered_brown_planks',1.4,(.85,.62,.42),uv='obj',puruz=.5))
    for s in (-1,1): k=kayak(1.75,.10,m); k.parent=g; k.location=(s*.12,-.10,.0); k.rotation_euler=(0,0,0)
    oynat(g,T,nefes(1)+[('upperarm01.L','X',lambda t:24*_S(4.2*t)),('upperarm01.R','X',lambda t:-24*_S(4.2*t)),('spine03','Z',lambda t:6*_S(4.2*t))]); kamera([(0,(nehirx(-9)+3.2,-9.5,4.2)),(T,(nehirx(-12)+4.,-13.5,8.6))],[(0,(nehirx(5),6.,.3)),(T,(nehirx(12),13.,.0))],mm=36,f=None,T=T); return p+.05
def c14(T):
    """tepeden kamp isiklari, onde o"""
    zf=lambda x,y:(.12*nz(x,y,.2)+.0) if y<3 else -.45*(y-3)**1.02*.55+.5*nz(x,y,.12); z=lambda x,y:max(-9.,zf(x,y)) if y>3 else zf(x,y); p=isikk('gece'); yer(z,kar_mal(),(-3,3,-6,3),kutu=(-60,60,-8,120),adim=1.); agaclar(.5); orman(z,(-55,55,8,110),420,lambda x,y:(abs(x-4)<13 and 40<y<66) or abs(x)<2.4 and y<22,boy=(8,17),tohum=4); g=adam('ag_ayak',-.5,.5,184,z(-.5,.5)); oynat(g,T,nefes(1,1.3)); wd=odun_mal('tomruk',(.45,.36,.28)); km=kar_mal('kr2')
    cm=parla('cami',(1,.56,.20),9.)
    for i,(x,y,r) in enumerate(((-3.5,45,12),(3.5,43,-8),(10.5,47,20),(1.5,56,4),(9.5,58,-15))):
        def f():
            kutu(0,0,1.3,6,4.4,2.6,wd); q=mesh('ct',[(a*3.3,b*2.6,2.55+(1.5 if b==0 else 0)) for a in (-1,1) for b in (-1,0,1)],[(0,3,4,1),(1,4,5,2),(0,1,2),(3,5,4)],[km]); [kutu(a,-2.22,1.5,.9,.04,.8,cm) for a in (-1.7,1.5)]
        grup(f,(x,y,z(x,y)-.1),r); nokta2(x,y-4.,z(x,y)+1.8,160,(1,.52,.20),.5)
    P,F=boru([(4.5,50,z(4,50)),(4.5,50,z(4,50)+7)],.09,8); mesh('dr',P,F,[wd]); isaret(4.5,50,z(4,50)+7,.20,(1,.85,.62),90.); nokta2(4.5,49.6,z(4,50)+6.6,900,(1,.82,.58),.3); alan((-3.4,-2.,3.),(-.5,.5,1.),26,1.4,(.55,.72,1.)); kamera([(0,(.75,-2.9,1.75)),(T,(.35,-2.3,1.66))],[(0,(.8,12,-1.2)),(T,(1.2,14,-1.8))],mm=30,f=4.,odak=[(0,3.6),(1.4,3.6),(T,30.)],T=T); return p+.35
def w1(T):
    p,z=nehirset(T,'kis',n=380,ince=(-4,8,-10,2)); e=helikopter((0,0,0),-32,T,1.); ph_=palli(e,T,kanat=False); x0,y0=nehirx(17),17.
    for fr in range(int(T*RF)+3): t=fr/RF; u=ease(t,0,T*.95); e.location=(x0+1.2*(1-u),y0+3*(1-u),znehir(x0,y0)+1.45+4.2*(1-u)); e.rotation_euler=(math.radians(-5*(1-u)),math.radians(2*_S(1.7*t)),math.radians(-32-10*(1-u))); e.keyframe_insert('location',frame=fr); e.keyframe_insert('rotation_euler',frame=fr)
    dogrusal(e); gx,gy=2.0,-1.0; g=adam('ag_ayak',gx,gy,172,z(gx,gy)); oynat(g,T,nefes(1)+[('spine03','X',lambda t:3+2*_S(5*t))]); q=cuval_(gx+.75,gy+.1,z(gx+.75,gy+.1)-.03,.21,.42); kamera([(0,(gx+1.4,gy-5.2,z(gx,gy)+1.35)),(T,(gx+1.0,gy-4.3,z(gx,gy)+1.40))],[(0,(x0*.6,10,2.2)),(T,(x0*.7,10,1.15))],mm=30,f=4.,odak=[(0,5.)],T=T); os.environ.get('ROTOR') and rotoryaz(ph_,T,'w1'); return p
def w7(T):
    """buzdaki delik, kova"""
    x,y=nehirx(0)+.4,0.; h=znehir(x,y); cuk=lambda a,b:-.55*max(0,1-(math.hypot(a-x,b-y)/.40)**6) if math.hypot(a-x,b-y)<.40 else .05*math.exp(-((math.hypot(a-x,b-y)-.48)/.10)**2); p,z=nehirset(T,'kis',ince=(x-1.8,x+1.8,-1.8,1.8),iz=cuk,n=330); su=duz('su',(.010,.022,.028),.04,Specular_IOR_Level=.8); q=kutu(x,y,h-.20,.95,.95,.02,su,'su')
    k=grup(lambda:model('wooden_bucket_01'),(x+.05,y+.02,h),0)[1]; P,F=boru(egri([(-.14,0,.30),(-.10,0,.44),(0,0,.50),(.10,0,.44),(.14,0,.30)],8),.008,8); hl=mesh('kl',P,F,[IP()]); P,F=boru([(0,0,.50),(0,0,2.2)],.007,8); ip=mesh('ip',P,F,[IP()]); [o.__setattr__('parent',k) for o in (hl,ip)]
    for fr in range(int(T*RF)+3): t=fr/RF; u=ease(t,.2,T*.75); k.location=(x+.05+.012*_S(3*t),y+.02,h-.42+.72*u); k.rotation_euler=(.05*_S(2.6*t),.06*_S(2.1*t),.4*u); k.keyframe_insert('location',frame=fr); k.keyframe_insert('rotation_euler',frame=fr)
    dogrusal(k); g=adam('ag_ayak',x+.12,y+.78,2,h); oynat(g,T,nefes(1)+[('spine03','X',lambda t:9-7*ease(t,.2,T*.75)),('upperarm01.L','X',lambda t:-9*ease(t,.2,T*.75)),('upperarm01.R','X',lambda t:-9*ease(t,.2,T*.75))]); kamera([(0,(x-1.15,y-1.75,h+.75)),(T,(x-.85,y-1.75,h+.62))],[(0,(x,y+.1,h+.14)),(T,(x,y+.15,h+.34))],mm=34,f=2.8,T=T); return p
def w11b(T):
    """1987: eski temel, yasli baba oturur, genc kadin bakar"""
    zf=lambda x,y:.30*nz(x,y,.1)+.06*nz(x,y,.8,2)+max(0,y-9)*.05; p=isikk('yaz'); yer(zf,yermal(.8),(-6,6,-7,7)); agaclar(0); orman(zf,(-32,32,-8,40),190,lambda x,y:math.hypot(x,y+2)<7.5 or abs(x)<4 and y<2,boy=(9,20),tohum=8); ot(zf,(-9,9,-7,10),4200,lambda x,y:False,egrelti=.08); mo=mm('yosunk',lambda:kar_ort(odun_mal('yosunk',(.34,.28,.23),'medieval_wood'),.35,.9,6.,(.10,.15,.03)))
    for i,(a,b,h) in enumerate((((-2.4,1.8),(2.2,1.8),.13),((-2.4,1.8),(1.1,1.8),.38),((-2.4,-1.6),(1.6,-1.6),.12),((-2.4,-1.8),(-2.4,2.),.25),((2.2,-.9),(2.2,2.),.25))): kutuk((*a,zf(*a)+h),(*b,zf(*b)+h),.14,mo,None,i)
    [dik((x,y,zf(x,y)-.05),h,i) for i,(x,y,h) in enumerate(((-.9,.5,2.2),(1.2,.9,1.6),(-4.4,2.2,5.),(4.6,2.8,6.)))]; g=adam('karp_otur',.55,-1.52,12,zf(.5,-1.5)-.16); oynat(g,T,nefes(1)); g=adam('ag_ayak',-.75,-.55,-158,zf(-.75,-.55)); oynat(g,T,nefes(2)+[('head','Z',lambda t:18*ease(t,.8,3.))]); kamera([(0,(2.6,-6.4,1.35)),(T,(1.4,-5.4,1.30))],[(0,(-.1,-.6,.80)),(T,(-.1,-.5,.82))],mm=34,f=3.2,T=T); return p
# ------------------------------------------------ ESKI KULUBE, KIS
def d3(T):
    iz=izler([(-1.0,-9),(-.7,-5.5),(-.2,-2.6),(.1,-1.3)]); p,z,e=kisset(T,'kapali' if 0 else 'kis',iz=iz,ince=(-3.5,3.5,-7,2),n=190,bos=lambda x,y:math.hypot(x,y+1)<5. or abs(x)<2.6 and y<0,kar=.6); w=mm('hacm',lambda:kar_ort(odun_mal('hacm',(.42,.35,.30)),.85,1.05,6.)); hac(0,0,z(0,0)-.12,1.75,8,w); me=lambda x,y:0; v,f=kure(1,36,20); q=mesh('tum',[(a*.46,b*1.0,max(0,c)*.26) for a,b,c in v],f,[kar_mal('kb2',sc=1.)]); q.location=(.02,-1.05,z(0,-1)-.03); g=adam('kiz1',-1.05,-1.35,-120,z(-1.05,-1.35)); oynat(g,T,nefes(1)); kamera([(0,(2.0,-5.2,1.15)),(T,(1.2,-4.3,1.12))],[(0,(-.25,-.4,.85)),(T,(-.18,-.4,.90))],mm=38,f=2.8,T=T); return p
def eskikis(T,isik,tur='gece',**k): return kisset(T,tur,ev_=dict(ESKI,isik=isik,kar=.55),kar=.6,**k)
def d4(T):
    p,z,e=eskikis(T,1.6,n=190,tohum=9); m=bpy.data.materials['cam']; L=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT']
    for i in range(int(T*RF)+3):
        t=i/RF; q=(1-ease(t,2.6,3.5))*(1+.12*_S(9*t)); s=bs(m).inputs['Emission Strength']; s.default_value=11*q; s.keyframe_insert('default_value',frame=i)
        for l in L: l.data.energy=26*q; l.data.keyframe_insert('energy',frame=i)
    kamera([(0,(3.6,-9.6,1.65)),(T,(2.5,-7.2,1.55))],[(0,(.4,-1.6,1.2)),(T,(.6,-1.6,1.22))],mm=36,f=3.5,T=T); return p+.25
def w10(T):
    p,z,e=eskikis(T,0,ac=0 if 0 else 0,n=200,tohum=9) if 0 else kisset(T,'gece',ev_=dict(ESKI,isik=0,kar=.75,ac=62.),kar=.65,n=200,tohum=9); kamera([(0,(-4.6,-10.8,1.75)),(T,(-3.2,-8.0,1.55))],[(0,(-.2,-1.4,1.15)),(T,(-.5,-1.6,1.10))],mm=34,f=3.5,T=T); return p+.45
def w6(T):
    p,z,e=kisset(T,'kis',ev_=dict(ESKI,isik=0,kar=.55,ac=95.),kar=.6,n=170,tohum=9,ince=(-4,4,-8,-1.5)); z0=z(0,0)-.1; K=e['kapi']; kf(K,'rotation_euler',[(0,(0,0,-math.radians(95))),(T*.52,(0,0,-math.radians(95))),(T*.92,(0,0,-math.radians(3)))]); g=adam('ag_ayak',-.86,-2.35,0,z0+.10)
    for fr in range(int(T*RF)+3): t=fr/RF; u=ease(t,.3,1.5); v=ease(t,1.2,T*.55); g.rotation_euler=(0,0,math.radians(8+172*u)); g.location=(-.86,-2.45+1.5*v,z0+.12+.03*abs(_S(6*t))*(0<v<1)); g.keyframe_insert('rotation_euler',frame=fr); g.keyframe_insert('location',frame=fr)
    dogrusal(g); oynat(g,T,nefes(1)); r1=adam('jeo2',1.35,-5.6,195,z(1.35,-5.6)); oynat(r1,T,nefes(2)); r2=adam('jeo4',.35,-5.9,176,z(.35,-5.9)); oynat(r2,T,nefes(3)); kamera([(0,(2.2,-8.9,1.65)),(T,(1.7,-8.2,1.6))],[(0,(-.55,-2.4,1.05)),(T,(-.6,-2.3,1.05))],mm=38,f=3.2,odak=[(0,7.)],T=T); return p
# ------------------------------------------------ TABANCA + YOLCULUK
def g4(T):
    yol=lambda x,y:.03*nz(x,y,.8)+.0*x; p=isikk('yaz'); yer(yol,yermal(1.),(-3,3,-6,12)); agaclar(0); orman(yol,(-24,24,-14,44),260,lambda x,y:abs(x)<1.7,boy=(9,19),tohum=5); ot(yol,(-7,7,-7,14),4200,lambda x,y:abs(x)<.55,egrelti=.10); g=adam('jeo1',0,0,180,0); oynat(g,T,nefes(1.)+[('spine05','Z',lambda t:3.5*_S(.9*t)),('spine03','Z',lambda t:-5*ease(t,.8,2.4))]); d=mm('deri',lambda:pbr('deri','brown_leather',3.,(.42,.28,.18),uv='obj'))
    def f():
        V_=[];n=36
        for j in range(20):
            v=j/19; w=.052*(1-.28*v)*(min(1,(1-v)/.10+.2)**.5); t=.026*(1-.2*v)*(min(1,(1-v)/.10+.2)**.5); V_+=[(w*math.copysign(abs(math.cos(a))**.7,math.cos(a)),t*math.copysign(abs(math.sin(a))**.7,math.sin(a)),-.20*v) for a in np.linspace(0,6.2832,n,endpoint=False)]
        mesh('kilif',V_,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(19) for i in range(n)],[d]); kutu(0,.018,.04,.055,.012,.12,d,'ky',pah=.004); kutu(.0,-.027,-.055,.030,.008,.10,d,'dil',pah=.003); model('service_pistol',(0,0,.0),1.)
        for o in bpy.data.objects:
            if o.name.startswith('service_pistol') and o.type=='MESH' and (o.name.split('.')[0].endswith('_b') or 'magazine' in o.name or 'bullet' in o.name): o.hide_render=True
    r=grup(f,(0,0,0),0)[1]
    tp=bpy.data.objects.new('tp',None); bpy.context.scene.collection.objects.link(tp); tp.parent=r; tp.rotation_euler=(0,math.radians(90),0); tp.location=(-.045,0,.018)
    for o in list(bpy.data.objects):
        if o.name.startswith('service_pistol') and o.parent==r: m_=o.matrix_local.copy(); o.parent=tp; o.matrix_local=m_
    for o in r.children_recursive: o.hide_viewport=o.hide_viewport
    sc=bpy.context.scene; sc.frame_set(0); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); en=set(r.children_recursive); XS=[]
    for zz in np.linspace(.74,1.00,14):
        for yy_ in (-.045,-.02,0,.02,.045):
            h=sc.ray_cast(dg,V((.9,yy_,float(zz))),V((-1,0,0)))
            if h[0] and h[4].name not in {q.name for q in en}: XS.append((h[1].x,round(float(zz),2),yy_,h[4].name))
    if os.environ.get('INCE'): print('KARE isin',sorted(XS)[-6:],'...',sorted(XS)[:2])
    x0=float(np.percentile([a[0] for a in XS],80)) if XS else .21
    r.location=(x0+.032,.0,.925); r.rotation_euler=(math.radians(0),math.radians(6),math.radians(90)); bagla(r,g,'spine05')
    alan((1.7,-1.2,1.9),(.2,0,.95),46,.7,(1,.90,.74)); alan((.9,1.8,1.3),(.2,0,.95),14,.5,(.7,.85,1.)); kamera([(0,(1.10,-.66,1.13)),(T,(.92,-.42,1.08))],[(0,(x0-.02,.03,.935)),(T,(x0,.02,.93))],mm=44,f=2.2,T=T); return p+.35
def vagon(T,tren=True):
    """pencere kenari: icerisi los, disarida manzara akar"""
    basla(None,1.,zemin=(.045,.040,.040)); ic=duz('ic',(.34,.30,.25) if tren else (.62,.63,.64),.55); cr=duz('cr',(.42,.40,.38),.3,Metallic=.7) if tren else duz('cr',(.72,.72,.72),.5); W,H=(1.15,.78) if tren else (.30,.42); z0=1.28
    n=64; hol=[(W/2*math.copysign(abs(math.cos(a))**(.35 if tren else .75),math.cos(a)),H/2*math.copysign(abs(math.sin(a))**(.35 if tren else .75),math.sin(a))) for a in np.linspace(0,6.2832,n,endpoint=False)]; dis=[(6*x/max(abs(x),abs(y)+1e-6) if abs(x)>abs(y) else 6*x/max(abs(y),1e-6),6*y/max(abs(x),abs(y),1e-6)) for x,y in hol]; vs=[(x,0,z0+y) for x,y in hol]+[(x,0,z0+y) for x,y in dis]; mesh('dv',vs,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[ic]); L=[(1.0,.0),(1.0,.10),(1.05,.11),(1.05,-.015),(1.0,-.02),(1.0,.0)]; V_=[(x*s,-d+.0,z0+y*s) for s,d in ((1.,-.10),(1.,.0),(1.05,.02),(1.09,.0)) for x,y in hol]; mesh('cer',V_,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(3) for i in range(n)],[cr]); return z0
def w2(T):
    """ucak penceresi: bas ortulu siluet, disarida bulut ustu (gercek bulut goruntusu film.py'de)"""
    z0=vagon(T,False); m=parla('gokd',(0,1.,0),1.); q=kutu(0,.30,z0,1.4,.01,1.4,m,'gok'); q.visible_diffuse=q.visible_glossy=q.visible_shadow=False; m.cycles.emission_sampling='NONE'
    for x in (-1.02,1.02): kutu(x,-.004,z0,.012,.012,4.,duz('drz',(.40,.41,.42),.6),'drz')
    kutu(0,-.02,z0-.42,8,.05,.05,duz('drz2',(.50,.51,.52),.5),'pro',pah=.015); kutu(0,-.10,z0+.62,8,.22,.10,duz('drz3',(.66,.67,.68),.6),'raf',pah=.04)
    alan((-.10,.28,1.45),(-.25,-.7,1.2),60,.33,(.85,.93,1.)); alan((1.2,-1.9,2.3),(-.3,-.3,1.2),4,.8,(1,.86,.70)); g=adam('ag_otur',-.42,-.46,150,z0-1.14); oynat(g,T,nefes(1)+[('head','Z',lambda t:-14+10*ease(t,.6,2.6))]); kutu(-.42,-.95,z0-.35,.52,.12,.95,mm('kol',lambda:pbr('kol','knitted_fleece',3.,(.16,.22,.36),uv='obj')),'kl',pah=.05); kamera([(0,(.55,-1.75,z0+.16)),(T,(.38,-1.45,z0+.12))],[(0,(-.14,.0,z0+.02)),(T,(-.12,0,z0+.01))],mm=46,f=2.8,T=T); return .75
def w3(T):
    """tren penceresi: agaclar akar"""
    z0=vagon(T,True); basla_w=bpy.context.scene.world.node_tree.nodes['Background']; m=parla('gokd',(.74,.70,.66),1.0); kutu(0,60,8,160,.05,40,m,'gok'); agaclar(.35); R=R_(2); V_=[]; e=bpy.data.objects.new('dis',None); bpy.context.scene.collection.objects.link(e); a=set(bpy.data.objects); arazi(lambda x,y:-1.4+.3*nz(x,y,.1),(-24,60,1.5,52),1.4,kar_mal()); [dik((R.uniform(-22,58),R.uniform(9,44),-1.4),R.uniform(8,15),i) for i in range(230)]; wd=odun_mal('tomruk',(.45,.36,.28))
    for i in range(6): kutuk((-14+i*11,5.2,-1.4),(-14+i*11,5.2,6.),.11,wd,None,i)
    for o in set(bpy.data.objects)-a: o.parent=e
    kf(e,'location',[(0,(0,0,0)),(T,(-7.2*T,0,0))],'LINEAR'); gunes(5.5,(-.45,.60,-.35),(1.,.80,.60),2.); alan((-.2,.5,1.7),(-.2,-.6,1.2),34,.8,(1.,.90,.80)); alan((1.4,-2.,2.4),(-.3,-.3,1.2),5,.8,(1,.80,.58)); g=adam('ag_otur',-.62,-.52,128,z0-1.16); oynat(g,T,nefes(1)+[('head','Z',lambda t:-10+16*ease(t,.4,1.8))]); kutu(.35,-.18,z0-.50,.62,.36,.03,TAHTA(),'ms',pah=.01); pk=mm('perde',lambda:pbr('perde','rough_linen',3.,(.62,.16,.10),uv='obj',puruz=.9))
    for s_ in (-1,1):
        nx,ny=60,24; vs=[(s_*(.50+.24*i/nx)+.012*math.sin(j*.3),-.075+.030*math.sin(i*.62+s_)+.006*math.sin(j*.5+i*.2),z0+.50-1.02*j/ny) for j in range(ny+1) for i in range(nx+1)]; q=mesh('prd',vs,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],[pk]); q.modifiers.new('k','SOLIDIFY').thickness=.003
    kutuk((-.95,-.075,z0+.50),(.95,-.075,z0+.50),.011,mm('pir',lambda:duz('pir',(.45,.36,.20),.3,Metallic=1.)),None,1,10); kutu(0,-.01,z0-.62,6,.03,.9,mm('lamb',lambda:odun_mal('lamb',(.55,.36,.22),'weathered_brown_planks',.9)),'lm'); kamera([(0,(.80,-1.95,z0+.12)),(T,(.60,-1.80,z0+.10))],[(0,(-.08,.0,z0+.02)),(T,(-.10,0,z0+.0))],mm=32,f=2.8,T=T); return .3
