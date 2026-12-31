# sahne8.py : kapak sahneleri (film disi)
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1'); from set_ import *
def ortu(g,renk=(.60,.035,.03),boy=.60,en=.235):
    """arkadan omuza dokulen ucgen basortusu: vucudun ustune isinla oturtulur, gergin kumas gibi yumusatilir"""
    from mathutils.bvhtree import BVHTree
    bpy.context.scene.frame_set(0); dg=bpy.context.evaluated_depsgraph_get(); o=[q for q in g.children_recursive if q.type=='MESH'][0]; e=o.evaluated_get(dg); me=e.to_mesh(); M_=e.matrix_world; P=[M_@v.co for v in me.vertices]; b=BVHTree.FromPolygons(P,[tuple(p.vertices) for p in me.polygons]); X0,Y0,_=g.matrix_world.translation; zt=max(p.z for p in P if abs(p.x-X0)<.16)
    nu,nv=44,70; D=np.full((nv+1,nu+1),np.nan); XX=np.zeros_like(D); ZZ=np.zeros_like(D)
    for j in range(nv+1):
        v=j/nv; zz=zt-.045-v*boy; h=np.interp(v,[0,.10,.30,.42,1.],[.035,.080,.115,en,.004])
        for i in range(nu+1):
            x=X0+(2*i/nu-1)*h; XX[j,i]=x; ZZ[j,i]=zz; q=b.ray_cast(V((x,Y0-1.2,zz)),V((0,1,0))); D[j,i]=q[0].y if q[0] else np.nan
    m0=np.nanmin(D); D=np.where(np.isnan(D),np.nanmax(D),D); D0=D.copy()
    for _ in range(26):                                            # gergin kumas: komsularin ortalamasi, ama vucudun disinda kal
        A=np.pad(D,1,'edge'); D=np.minimum(D0,(A[:-2,1:-1]+A[2:,1:-1]+A[1:-1,:-2]+A[1:-1,2:])/4+.0008)
    j,i=np.mgrid[0:nv+1,0:nu+1]; D=D-.016-.010*np.sin(i*.55+j*.05)*np.clip(j/nv*1.6-.35,0,1)*np.abs(2*i/nu-1)**.4-.02*np.clip(j/nv-.75,0,1)
    m=pbr('ortuK','rough_linen',5.,renk,puruz=.9); n=m.node_tree.nodes; l=m.node_tree.links; bs_=[k for k in n if k.type=='BSDF_PRINCIPLED'][0]; tc=n.new('ShaderNodeTexCoord'); vo=n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=34; l.new(tc.outputs['Object'],vo.inputs['Vector']); r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.16; r.color_ramp.elements[1].position=.21; r.color_ramp.elements[0].color=(1,1,1,1); r.color_ramp.elements[1].color=(0,0,0,1); l.new(vo.outputs['Distance'],r.inputs[0]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; k=bs_.inputs['Base Color']
    if k.links: l.new(k.links[0].from_socket,mx.inputs['A'])
    else: mx.inputs['A'].default_value=k.default_value
    mx.inputs['B'].default_value=(.85,.72,.45,1); l.new(r.outputs[0],mx.inputs['Factor']); l.new(mx.outputs['Result'],k)
    q=mesh('ortu',[(XX[j,i],D[j,i],ZZ[j,i]) for j in range(nv+1) for i in range(nu+1)],[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)],[m]); q.modifiers.new('k','SOLIDIFY').thickness=.004; [setattr(p,'use_smooth',True) for p in q.data.polygons]
    for sl in o.material_slots:
        if sl.material.name.startswith('basort'): sl.material=m
    return q
def kapakA(T):
    """arkadan: basortulu kadin, uzakta tek isikli kulube"""
    iz=izler([(-1.15,-15.4),(-.6,-11.5),(-.3,-7.),(-.2,-3.2)],.62,.15,.13,.16); p,z,e=kisset(T,ev_=dict(isik=1.6),iz=iz,ince=(-4,4,-17,-3),n=260,bos=lambda x,y:math.hypot(x*.9,y+2)<8.5 or abs(x-.3)<4.6 and y<0)
    x,y=-.86,-16.75; g=adam('ag_kayak',x,y,180,z(x,y));  oynat(g,T,nefes(1.)); ortu(g); odunyigini(3.6,-1.4,z(3.6,-1.4),7,5,rot=90,kar=True)
    alan((x-2.2,y+2.6,3.4),(x,y,1.3),95,1.0,(.55,.72,1.)); alan((x+1.6,y+3.,2.2),(x,y,1.3),60,.7,(1.,.62,.30)); alan((x+.6,y-3.5,2.6),(x,y,1.3),16,1.6,(.55,.70,1.))
    kamera([(0,(-.20,-18.6,1.18)),(T,(-.20,-18.5,1.18))],[(0,(.45,0,2.35)),(T,(.45,0,2.35))],mm=33,f=5.6,odak=[(0,9.)],T=T,sars=0); return p+.45
NS2={'__name__':'s'}
def _kis(T,kisi,z,o=False):
    for k,(ad,x,y,rot,ol) in enumerate(kisi): g=adam(ad,x,y,rot,z(x,y),ol); oynat(g,T,nefes(1.+k)); o and ortu(g)
def _kam(T,yy=-8.8): kamera([(0,(-.35,-15.2,1.75)),(T,(-.35,-15.15,1.75))],[(0,(-.35,0,2.35)),(T,(-.35,0,2.35))],mm=46,f=7.,odak=[(0,7.5)],T=T,sars=0)
def kapakB1(T):
    """1978: bes kisi arkadan, eski kulubeye bakiyor"""
    exec(compile(open('/home/user/Filmler/kanal4/taiga1/sahne2.py').read(),'sahne2','exec'),NS2)
    p,z,z0,e=NS2['meydan'](T,otn=1400,n=150,ic=True,isik=0,ac=0.,ek=lambda x,y:abs(x+.35)<2.4 and y<0); _kis(T,(('ogul',-1.42,-9.3,172,1.),('akulina2',-.92,-8.9,180,1.),('karp',-.38,-9.45,180,1.),('ag_bak',.16,-8.9,185,.96),('ogul',.66,-9.35,192,.96)),z)
    alan((-3.,-14.,3.6),(-.4,-9,1.2),160,2.,(1,.93,.82)); _kam(T); return p+.25
def kapakB2(T):
    """1988: kis, tek kisi"""
    iz=izler([(-.4,-15),(-.4,-11.),(-.4,-9.2)],.62,.15,.13,.16); p,z,e=kisset(T,'kis',iz=iz,ince=(-3,3,-15,-2.3),ev_=dict(ESKI,isik=.3)); _kis(T,(('ag_kayak',-.38,-9.6,180,1.),),z,True); alan((-3.,-14.,3.6),(-.4,-9,1.2),60,2.,(.9,.95,1.)); _kam(T); return p
def kapakB3(T):
    """bu gece: ayni yer, kimse yok, tek isik"""
    p,z,e=kisset(T,ev_=dict(isik=2.6,W=4.6),n=230,bos=lambda x,y:math.hypot(x*.9,y+2)<7. or abs(x+.35)<2.3 and y<0); _kam(T); return p+.35
