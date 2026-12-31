# esya.py : taiga1 esyalari (hus kabugu, ayakkabi, cavdar, patates, soba, dokuma, kutu, hac, kayak, korkuluk...)
from canli import *; from canli import _S
def isikli(ad,renk,guc,taban=(.02,.02,.02)): return parla(ad,renk,guc,taban)
def hus(ad='hus',ic=False,sc=1.):
    """hus kabugu: krem-gri, yatay koyu cizikler; ic yuz sicak bal rengi"""
    m=duz(ad,(.62,.55,.46) if not ic else (.52,.30,.15),.62); b=bs(m); N,L=nodlar(m); tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9*sc,9*sc,70*sc); L(tc.outputs['Object'],mp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.; n.inputs['Detail'].default_value=3; L(mp.outputs[0],n.inputs['Vector'])
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.30; e[1].position=.40; e[0].color=((.06,.045,.035,1) if not ic else (.22,.11,.05,1)); e[1].color=((.66,.59,.50,1) if not ic else (.55,.32,.16,1)); x=e.new(.72); x.color=((.78,.70,.60,1) if not ic else (.66,.42,.23,1)); L(n.outputs[0],r.inputs[0])
    n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=6*sc; n2.inputs['Detail'].default_value=5; L(tc.outputs['Object'],n2.inputs['Vector']); r2=N('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position=.35; r2.color_ramp.elements[0].color=(.45,.38,.32,1); r2.color_ramp.elements[1].position=.62; L(n2.outputs[0],r2.inputs[0]); mu=N('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1.; L(r.outputs[0],mu.inputs[6]); L(r2.outputs[0],mu.inputs[7]); L(mu.outputs[2],b.inputs['Base Color'])
    bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.0015; bu.inputs['Strength'].default_value=.8; L(n.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); return m
_M={}
def mm(ad,f): 
    if ad not in _M: _M[ad]=f()
    return _M[ad]
HUS=lambda:mm('hus',hus); HUSI=lambda:mm('husi',lambda:hus('husi',True)); TAHTA=lambda:mm('tahta',lambda:pbr('tahta','weathered_brown_planks',.9,(.62,.52,.44),kir=.4,uv='obj')); KTAHTA=lambda:mm('ktahta',lambda:pbr('ktahta','weathered_brown_planks',1.3,(.30,.22,.16),kir=.6,uv='obj'))
TAS=lambda:mm('tas',lambda:pbr('tas','rock_boulder_dry',.9,(.62,.58,.55),kir=.5,uv='obj')); BEZ=lambda:mm('bez',lambda:pbr('bez','hessian_230',5.,(.40,.33,.25),kir=.55,uv='obj',puruz=.95)); IP=lambda:mm('ip',lambda:duz('ip',(.32,.24,.15),.9)); KETEN=lambda:mm('keten',lambda:pbr('keten','rough_linen',5.,(.55,.47,.38),kir=.35,uv='obj',puruz=.95))
def silindir(x,y,z,r,h,mat,n=40,ust=None,ad='sil',don=0.,ince=.004,kapak=True,yama=False):
    """hus kabugu kap: ince cidarli, dikis bindirmeli"""
    vs=[];fs=[]; ks=7
    for j in range(ks+1):
        for i in range(n+3): a=2*math.pi*i/n+don; rr=r*(1+.012*math.sin(a*3+j))+ince*1.6*(i>n); vs.append((rr*math.cos(a),rr*math.sin(a),h*j/ks))
    for j in range(ks):
        for i in range(n+2): k=j*(n+3)+i; fs.append((k,k+1,k+n+4,k+n+3))
    o=mesh(ad,vs,fs,[mat]); m=o.modifiers.new('k','SOLIDIFY'); m.thickness=ince; o.location=(x,y,z)
    for zz in (h*.06,h*.94):                                     # cember
        P,F=boru([((r+ince*1.5)*math.cos(2*math.pi*i/36),(r+ince*1.5)*math.sin(2*math.pi*i/36),zz) for i in range(37)],ince*1.1,8); q=mesh('cem',P,F,[HUSI()]); q.parent=o
    if kapak: q=mesh('dip',[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),.006) for i in range(n)],[tuple(range(n))],[ust or HUSI()]); q.parent=o
    for i in range(6): P,F=boru([(r*1.02*math.cos(don+.10),r*1.02*math.sin(don+.10),h*(.15+.13*i)),(r*1.035*math.cos(don+.04),r*1.035*math.sin(don+.04),h*(.19+.13*i))],ince*.7,6); q=mesh('dikis',P,F,[IP()]); q.parent=o
    return o
def patates(x,y,z,r=.035,tohum=0,mat=None):
    R=R_(tohum); v,f=kure(1,20,14); s=(R.uniform(.95,1.5),R.uniform(.8,1.05),R.uniform(.75,.95)); g=R.uniform(0,40); vs=[(a*s[0]*r*(1+.10*NZ.noise(V((a*1.4+g,b*1.4,c*1.4)))),b*s[1]*r*(1+.10*NZ.noise(V((a*1.4,b*1.4+g,c*1.4)))),c*s[2]*r) for a,b,c in v]
    o=mesh('pat',vs,f,[mat or mm('patm',patm)]); o.location=(x,y,z); o.rotation_euler=(R.uniform(-.5,.5),R.uniform(-.5,.5),R.uniform(0,6)); return o
def patm():
    m=duz('patm',(.36,.24,.14),.72); b=bs(m); N,L=nodlar(m); tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=60; n.inputs['Detail'].default_value=5; L(tc.outputs['Object'],n.inputs['Vector']); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.36; e[0].color=(.09,.055,.03,1); e[1].position=.62; e[1].color=(.44,.30,.17,1); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.0012; L(n.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); return m
def yaprak_mal(ad,renk,damar=.5,kar=0.,yari=.35):
    m=duz(ad,renk,.55); b=bs(m); N,L=nodlar(m); tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=28; n.inputs['Detail'].default_value=3; L(tc.outputs['Object'],n.inputs['Vector']); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.3; e[1].position=.7; e[0].color=(*[c*.6 for c in renk],1); e[1].color=(*[min(1,c*1.35) for c in renk],1); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color'])
    tr=N('ShaderNodeBsdfTranslucent'); L(r.outputs[0],tr.inputs[0]); mx=N('ShaderNodeMixShader'); mx.inputs[0].default_value=yari; out=next(x for x in m.node_tree.nodes if x.type=='OUTPUT_MATERIAL'); L(b.outputs[0],mx.inputs[1]); L(tr.outputs[0],mx.inputs[2]); L(mx.outputs[0],out.inputs[0])
    if kar: kar_ort(m,.55-kar*.5,.8-kar*.5,18.)
    return m
def yaprak(P,yon,en,boy,kiv,vs,fs,n=6,yukari=V((0,0,1)),dal=.25):
    """oval, damarli kivrik yaprak (3 sutun)"""
    yon=V(yon).normalized(); yan=yon.cross(yukari); yan=yan.normalized() if yan.length>1e-3 else V((1,0,0)); up=yan.cross(yon); k=len(vs)
    for i in range(n+1):
        u=i/n; w=en*math.sin(math.pi*min(1,u**.75*.98+.02))**.8; c=V(P)+yon*boy*u*(1-.15*kiv*u)-up*0+up*boy*(dal*u-kiv*u*u)
        for s in (-1,-.5,0,.5,1): vs.append(c+yan*w*s+up*abs(s)*w*.38*(1 if abs(s)<1 else .9))
    for i in range(n):
        for j in range(4): a=k+i*5+j; fs.append((a,a+1,a+6,a+5))
def fide_mesh(tohum=0,boy=.42,dal=9,mat=None,yp=1.):
    """patates fidesi: birlesik yaprakli dallar -> tek mesh"""
    R=R_(tohum); vs=[];fs=[];mi=[]
    for d in range(dal):
        a=d*2.4+R.uniform(-.3,.3); eg=R.uniform(.25,.75); L_=boy*R.uniform(.7,1.1); Pn=[V((0,0,0))]; yo=V((math.cos(a)*eg,math.sin(a)*eg,1)).normalized()
        for i in range(8): yo=(yo+V((math.cos(a)*.10,math.sin(a)*.10,-.05*i*eg))).normalized(); Pn.append(Pn[-1]+yo*L_/8)
        b,f=boru([tuple(p) for p in Pn],.0045,6); k=len(vs); vs+=[V(q) for q in b]; fs+=[tuple(k+i for i in t) for t in f]
        for i in range(2,9):
            y=(Pn[i]-Pn[i-1]).normalized(); sd=y.cross(V((0,0,1))); sd=sd.normalized() if sd.length>.01 else V((1,0,0)); sz=(.050+.035*R.random())*yp*(1.15-.06*i)
            for s in ((-1,1) if i<8 else ()): yaprak(Pn[i],sd*s*.9+y*.45,sz*.42,sz*1.25,R.uniform(.25,.6),vs,fs)
            if i==8: yaprak(Pn[i],y,sz*.5,sz*1.5,.4,vs,fs)
    o=mesh('fide',vs,fs,[mat or mm('fidem',lambda:yaprak_mal('fidem',(.085,.17,.040)))]); me=o.data; bpy.data.objects.remove(o); return me
def ornek(me,x,y,z,s=1.,rz=0.,egik=(0,0)): o=bpy.data.objects.new(me.name,me); bpy.context.scene.collection.objects.link(o); o.location=(x,y,z); o.scale=(s,)*3; o.rotation_euler=(egik[0],egik[1],rz); return o
def salla(o,T,g=2.,f=.35,t0=0.):
    r0=tuple(o.rotation_euler)
    for fr in range(0,int(T*RF)+3): t=fr/RF; o.rotation_euler=(r0[0]+math.radians(g)*(_S(6.28*f*t+t0)+.4*_S(6.28*f*2.3*t+t0*2)),r0[1]+math.radians(g*.7)*_S(6.28*f*.8*t+t0+1),r0[2]); o.keyframe_insert('rotation_euler',frame=fr)
    dogrusal(o)
def cavdar_mal(ad='cavm',renk=(.52,.38,.15)): return yaprak_mal(ad,renk,yari=.25)
def tane_mesh(L=.0085,r=.0017,mat=None):
    v,f=kure(1,14,12); vs=[]
    for x,y,z in v: oyuk=1-.28*max(0,1-abs(x)*3.2)*(y>0); vs.append((x*r*(1-.25*z*z),y*r*oyuk*(1-.25*z*z),z*L/2))
    o=mesh('tane',vs,f,[mat or mm('tanem',lambda:duz('tanem',(.46,.29,.12),.42,Subsurface_Weight=.1))]); me=o.data; bpy.data.objects.remove(o); return me
def cavdar(boy=1.25,basak=.11,yesil=0.,egik=.10,tohum=0,buyu=1.):
    """tek cavdar sapi: sap + 3 yaprak + basak (tane sirasi + kilcik). z=0 kok. buyu 0..1"""
    R=R_(tohum); c=(.16*yesil+.55*(1-yesil),.24*yesil+.42*(1-yesil),.05*yesil+.17*(1-yesil)); m=yaprak_mal(f'cs{tohum}{yesil:.1f}',c,yari=.2); e=bpy.data.objects.new('cavdar',None); bpy.context.scene.collection.objects.link(e); N_=26; Pn=[V((egik*boy*.55*(i/N_)**2.6+.006*math.sin(i*.7),.004*math.sin(i*1.1),boy*i/N_*(1-.03*(i/N_)**3))) for i in range(N_+1)]
    P,F=boru([tuple(p) for p in Pn],.0021,10); o=mesh('sap',P,F,[m]); o.parent=e
    for i in (6,12,18): v,f=kure(.0036,12,8); q=mesh('bogum',v,f,[m]); q.location=Pn[i]; q.scale=(1,1,1.5); q.parent=e
    vs=[];fs=[]
    for i,s,l in ((6,1,.24),(12,-1,.26),(18,1,.20)): yaprak(Pn[i],V((s*.6,.25*s,1)),.0062,l,.85,vs,fs,14,V((0,1,.2)),.0)
    q=mesh('yp',vs,fs,[m]); q.parent=e; tm=tane_mesh(.0098,.0023,m); d=(Pn[-1]-Pn[-2]).normalized(); yan=d.cross(V((0,1,0))).normalized(); n=int(basak/.0043); kl=[];kf_=[]
    for i in range(n):
        u=i/n; s=1 if i%2 else -1; w=math.sin(math.pi*(.12+.84*u))**.5; dd=(d+V((egik*1.4*u,0,-.25*egik*u))).normalized(); p=Pn[-1]+d*basak*u+V((egik*.06*u*u,0,0))
        for q_ in (-1,0,1):
            o=bpy.data.objects.new('t',tm); bpy.context.scene.collection.objects.link(o); y=(dd*1.6+yan*s*.62+V((0,1,0))*q_*.42).normalized(); o.rotation_mode='QUATERNION'; o.rotation_quaternion=y.to_track_quat('Z','Y'); o.location=p+(yan*s*.0030+V((0,1,0))*q_*.0024)*w; o.scale=(w,)*3; o.parent=e
            if q_: b,f=boru([tuple(p+y*.006),tuple(p+y*.026+dd*.012),tuple(p+y*.036+dd*(.030+.010*R.random()))],.00028,4); k=len(kl); kl+=b; kf_+=[tuple(k+a for a in t) for t in f]
    q=mesh('kilcik',kl,kf_,[m]); q.parent=e; return e
def cit(x,y,z,r=.42,boy=.62,n=15,tohum=2):
    """ince dallardan orme yuvarlak cit"""
    R=R_(tohum); d=mm('dal',lambda:pbr('dal','bark_willow',4.,(.75,.62,.5),uv='uv')); K=[(x+r*math.cos(6.2832*i/n),y+r*math.sin(6.2832*i/n)) for i in range(n)]
    for i,(a,b) in enumerate(K): kutuk((a,b,z-.05),(a+R.uniform(-.03,.03),b+R.uniform(-.03,.03),z+boy*R.uniform(.9,1.12)),.011,d,None,i+tohum*50,8)
    for j in range(7):
        P=[(x+(r+.014*(-1)**(i+j))*math.cos(6.2832*i/n),y+(r+.014*(-1)**(i+j))*math.sin(6.2832*i/n),z+boy*(.10+.115*j)+R.uniform(-.008,.008)) for i in range(n+1)]; p,f=boru(P,.0065,7); mesh('orgu',p,f,[d])
def mum(x,y,z,h=.12,r=.011,g=6.,T=6,tohum=0,sondur=None,renk=(1,.52,.18)):
    """balmumu mum + alev (titrek) + isik; sondur = sn"""
    m=mm('balm',lambda:duz('balm',(.62,.44,.20),.45,Subsurface_Weight=.4,Subsurface_Scale=.02)); o=halka([(r*1.15,0),(r,.01),(r*.98,h*.6),(r*.96,h),(r*.6,h+.001)],20,0,m,'mum'); o.location=(x,y,z)
    P,F=boru([(x,y,z+h),(x+.001,y,z+h+.008)],.0012,6); mesh('fitil',P,F,[mm('fitilm',lambda:duz('fitilm',(.01,.01,.01),.9))])
    v,f=kure(1,18,16); al=mesh('alev',[(a*.0062*(1-max(0,c)*.75),b*.0062*(1-max(0,c)*.75),c*.019+.012) for a,b,c in v],f,[mm('alevm',lambda:isikli('alevm',(1,.55,.16),26.))]); al.location=(x,y,z+h+.004); l=nokta2(x,y,z+h+.03,g,renk,.02); titre(l,T,g,.16,tohum); al.visible_shadow=False
    for fr in range(int(T*RF)+3): t=fr/RF; al.scale=(1+.06*_S(9*t+tohum),1+.06*_S(8*t+tohum),1+.12*_S(6.1*t+tohum)+.05*_S(13*t)); al.rotation_euler=(.05*_S(3*t+tohum),.06*_S(2.3*t+tohum),0); al.keyframe_insert('scale',frame=fr); al.keyframe_insert('rotation_euler',frame=fr)
    if sondur: 
        for q,v0 in ((al,None),): gos(al,0,sondur)
        for fr in range(int(sondur*RF),int(T*RF)+3): l.data.energy=0; l.data.keyframe_insert('energy',frame=fr)
    return al,l
def hac(x,y,z,boy=1.7,rot=0.,mat=None):
    """sekiz uclu Ortodoks haci"""
    m=mat or mm('hacm',lambda:kar_ort(pbr('hacm','weathered_brown_planks',1.2,(.42,.36,.31),kir=.5,uv='obj'),.75,.95,4.)); e=bpy.data.objects.new('hac',None); bpy.context.scene.collection.objects.link(e)
    for a in ((0,0,boy/2,.10,.07,boy),(0,-.01,boy*.93,.34,.06,.075),(0,-.01,boy*.74,.86,.06,.085)): q=kutu(*a,m,'h',pah=.008); q.parent=e
    q=kutu(0,-.01,boy*.42,.46,.06,.075,m,'h',pah=.008); q.rotation_euler=(0,math.radians(22),0); q.parent=e; e.location=(x,y,z); e.rotation_euler=(math.radians(R_(int(x*9)).uniform(-3,3)),math.radians(R_(int(y*7)+3).uniform(-3,3)),math.radians(rot)); return e
def kayak(L=1.9,en=.10,mat=None):
    vs=[];fs=[]; n=40
    for i in range(n+1):
        u=i/n; y=-L/2+L*u; w=en/2*min(1,(1-u)*9+.05)**.5 if u>.86 else en/2; q=max(0,(.16-u)/.16); w=en/2*(1-q**2.2*.95) if u<.16 else en/2; z=.26*max(0,(.20-u)/.20)**2; vs+=[(-w,y,z),(w,y,z),(w,y,z+.018),(-w,y,z+.018)]
    for i in range(n): k=i*4; fs+=[(k+j,k+(j+1)%4,k+4+(j+1)%4,k+4+j) for j in range(4)]
    fs+=[(0,3,2,1),(n*4,n*4+1,n*4+2,n*4+3)]; o=mesh('kayak',vs,fs,[mat or TAHTA()],smooth=False); P,F=boru([(-.055,.02,.02),(-.045,.02,.075),(.045,.02,.075),(.055,.02,.02)],.009,8); q=mesh('bag',P,F,[mm('deri',lambda:pbr('deri','brown_leather',3.,(.5,.4,.32),uv='obj'))]); q.parent=o; return o
def corap_ayakkabi(tohum=0):
    """hus kabugundan orme ayakkabi (lapti benzeri): serit orgu kabartmasi"""
    n=40; K=30; vs=[];uv=[];fs=[]; A_=np.array([(0,.030,.055,.075),(.04,.040,.060,.090),(.10,.040,.056,.092),(.15,.043,.052,.078),(.20,.048,.046,.060),(.25,.044,.038,.050),(.285,.026,.028,.036),(.30,.006,.018,.024)]); y=np.linspace(0,.30,K); W_=[np.interp(y,A_[:,0],A_[:,i]) for i in (1,2,3)]
    for i in range(K):
        for j in range(n+1): a=2*math.pi*j/n; w,o_,h=W_[0][i],W_[1][i],W_[2][i]; cx=math.copysign(abs(math.cos(a))**.75,math.cos(a)); sz=math.sin(a); z=(h*.5+h*.5*math.copysign(abs(sz)**.7,sz)); vs.append((w*cx,-y[i],max(0,z))); uv.append((y[i]*30+j/n*9,y[i]*30-j/n*9))
    for i in range(K-1):
        for j in range(n):
            t=2*math.pi*(j+.5)/n
            if math.sin(t)>.55 and y[i]<.115: continue            # agiz acikligi
            a=i*(n+1)+j; fs.append((a,a+1,a+n+2,a+n+1))
    m=duz('lapti',(.55,.34,.18),.6); b=bs(m); N,L=nodlar(m); u=N('ShaderNodeUVMap'); u.uv_map='uv'; s=N('ShaderNodeSeparateXYZ'); L(u.outputs[0],s.inputs[0])
    def f(op,a,b_=None):
        q=N('ShaderNodeMath'); q.operation=op; (L(a,q.inputs[0]) if not isinstance(a,(int,float)) else q.inputs[0].__setattr__('default_value',a)); 
        if b_ is not None: (L(b_,q.inputs[1]) if not isinstance(b_,(int,float)) else q.inputs[1].__setattr__('default_value',b_))
        return q.outputs[0]
    X,Y=s.outputs[0],s.outputs[1]; fx,fy=f('FRACT',X),f('FRACT',Y); par=f('MODULO',f('ADD',f('FLOOR',X),f('FLOOR',Y)),2.); pa=f('ABSOLUTE',par); ex=f('SUBTRACT',1.,f('POWER',f('ABSOLUTE',f('SUBTRACT',f('MULTIPLY',fx,2.),1.)),4.)); ey=f('SUBTRACT',1.,f('POWER',f('ABSOLUTE',f('SUBTRACT',f('MULTIPLY',fy,2.),1.)),4.)); hx=f('MULTIPLY',ex,f('ADD',.6,f('MULTIPLY',.4,f('SINE',f('MULTIPLY',fy,3.1416))))); hy=f('MULTIPLY',ey,f('ADD',.6,f('MULTIPLY',.4,f('SINE',f('MULTIPLY',fx,3.1416)))))
    h=f('ADD',f('MULTIPLY',hx,pa),f('MULTIPLY',hy,f('SUBTRACT',1.,pa))); bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.006; bu.inputs['Strength'].default_value=1.; L(h,bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); w=N('ShaderNodeTexWhiteNoise'); w.noise_dimensions='3D'; cb=N('ShaderNodeCombineXYZ'); L(f('FLOOR',X),cb.inputs[0]); L(f('FLOOR',Y),cb.inputs[1]); L(cb.outputs[0],w.inputs[0]); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=(.24,.13,.06,1); e[1].color=(.62,.42,.24,1); L(w.outputs[0],r.inputs[0]); dk=N('ShaderNodeMix'); dk.data_type='RGBA'; dk.blend_type='MULTIPLY'; dk.inputs[0].default_value=.85; L(r.outputs[0],dk.inputs[6]); L(h,dk.inputs[7]); L(dk.outputs[2],b.inputs['Base Color'])
    o=mesh('lapti',vs,fs,[m],uv); q=o.modifiers.new('k','SOLIDIFY'); q.thickness=.007; q.offset=1; return o
def kurum():
    m=duz('is',(.0006,.0005,.0004),1.); b=bs(m); b.inputs['Specular IOR Level'].default_value=0.; return m
def alevperde(x,y,z,w,h,T,tohum=0,rot=0.):
    """gercek gorunuslu alev: dik levha, yukari akan gurultu, saydam uclar (golge atmaz)"""
    m=bpy.data.materials.new(f'alevp{tohum}'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
    def mt(op,a,b=None,kis=False):
        q=N('ShaderNodeMath'); q.operation=op; q.use_clamp=kis
        for k,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[k].default_value=v
            else: L(v,q.inputs[k])
        return q.outputs[0]
    tc=N('ShaderNodeTexCoord'); sx=N('ShaderNodeSeparateXYZ'); L(tc.outputs['UV'],sx.inputs[0]); u=mt('SUBTRACT',mt('MULTIPLY',sx.outputs[0],2.),1.); v=sx.outputs[1]
    def gur(sc,hiz,k):
        mp=N('ShaderNodeMapping'); L(tc.outputs['UV'],mp.inputs[0]); mp.inputs['Scale'].default_value=sc; lo=mp.inputs['Location']
        for fr,t in ((0,0.),(int(T*RF)+4,(int(T*RF)+4)/RF)): lo.default_value=(tohum*3.7+k,tohum*1.9-hiz*t,k*2.+.7*t); lo.keyframe_insert('default_value',frame=fr)
        n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.; n.inputs['Detail'].default_value=2.2; L(mp.outputs[0],n.inputs['Vector']); return mt('SUBTRACT',n.outputs[0],.5)
    a=gur((1.5,1.7,1),1.9,0.); b=gur((4.2,2.6,1),3.1,5.); uu=mt('ADD',u,mt('MULTIPLY',a,mt('MULTIPLY',v,2.6))); en=mt('MULTIPLY',mt('POWER',mt('SUBTRACT',1.,v,True),.62),mt('ADD',.42,mt('MULTIPLY',mt('POWER',mt('ADD',v,.02),.35),.62)))
    I=mt('SUBTRACT',1.,mt('DIVIDE',mt('ABSOLUTE',uu),mt('ADD',en,.02))); I=mt('ADD',I,mt('MULTIPLY',b,mt('ADD',.35,mt('MULTIPLY',v,1.5)))); I=mt('MULTIPLY',I,mt('MULTIPLY',mt('SUBTRACT',1.,v,True),mt('MULTIPLY',v,9.,True),True)); I=mt('MULTIPLY',I,1.9,True)
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=0.; e[0].color=(.55,.05,.004,1); e[1].position=.95; e[1].color=(1.,.72,.30,1); q=e.new(.35); q.color=(1.,.20,.022,1); q=e.new(.65); q.color=(1.,.42,.075,1); L(I,r.inputs[0])
    em=N('ShaderNodeEmission'); L(r.outputs[0],em.inputs[0]); L(mt('MULTIPLY',mt('POWER',I,1.3),4.2),em.inputs[1]); tr=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); L(mt('POWER',I,.8),mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(em.outputs[0],mx.inputs[2]); o=N('ShaderNodeOutputMaterial'); L(mx.outputs[0],o.inputs[0])
    act=nt.animation_data.action if nt.animation_data else None
    if act:
        for la in act.layers:
            for st in la.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
    me=bpy.data.meshes.new('alevp'); me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[],[(0,1,2,3)]); uv=me.uv_layers.new(name='UVMap')
    for k,c in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[k].uv=c
    me.materials.append(m); g=bpy.data.objects.new('alevp',me); bpy.context.scene.collection.objects.link(g); g.location=(x,y,z); g.rotation_euler=(0,0,math.radians(rot)); g.visible_shadow=False; return g
def soba(x,y,z,guc=70.,T=6,w=1.15,d=1.0,h=.95,tohum=4,kapali=False):
    """tas soba: agzi -Y'ye bakar; ates isigi + kor"""
    R=R_(tohum); t=TAS()
    for i in range(150):
        yuz=R.randrange(4); u=R.random(); zz=R.uniform(0,h)
        if yuz<2: px,py=(R.uniform(-w/2,w/2),-d/2 if yuz==0 else d/2)
        else: px,py=(-w/2 if yuz==2 else w/2,R.uniform(-d/2,d/2))
        if yuz==0 and abs(px)<.27 and zz<.56 and zz>.10: continue
        v,f=kure(1,12,9); g=R.uniform(0,90); s=R.uniform(.09,.16); q=mesh('st',[(a*s*(1+.25*NZ.noise(V((a+g,b,c)))),b*s*.8*(1+.25*NZ.noise(V((a,b+g,c)))),c*s*.72) for a,b,c in v],f,[t]); q.location=(x+px,y+py,z+zz)
    kutu(x,y+.1,z+h/2,w*.96,d*.74,h,mm('kil',lambda:pbr('kil','brown_mud_leaves_01',.7,(.34,.28,.24),uv='obj')),'sg'); kutu(x,y,z+h+.03,w*1.08,d*1.06,.09,t,'ut',pah=.03)
    if kapali: return None
    kutu(x,y-d/2+.06,z+.32,.52,.06,.46,mm('is',lambda:kurum()),'agz')
    km=duz('kor',(.02,.01,.008),.9); b=bs(km); N,L=nodlar(km); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=4; tc=N('ShaderNodeTexCoord'); L(tc.outputs['Object'],n.inputs['Vector']); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.42; e[0].color=(0,0,0,1); e[1].position=.66; e[1].color=(1,.20,.025,1); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=16.
    for i in range(4): kutuk((x-.20+.04*i,y-d/2-.06+.03*i,z+.12+.045*i),(x+.19-.05*i,y-d/2+.0+.02*(i%2),z+.13+.05*i),.036,km,None,60+i,10)
    for i,(fx,fy,gw,gh) in enumerate(((-.11,-.005,.21,.25),(.02,-.035,.25,.33),(.13,-.01,.19,.23),(-.03,-.06,.16,.18))): alevperde(x+fx,y-d/2-.02+fy,z+.13,gw,gh,T,tohum+i,12*(-1)**i)
    l=nokta2(x,y-d/2-.24,z+.36,guc,(1,.42,.13),.12); titre(l,T,guc,.25,tohum); return l
def kisa_kumas(x,y,z,w,d,mat,tohum=0,sark=.0,kir=.012,rot=0.,bol=60):
    """serilmis bez/battaniye: gurultulu kirisik"""
    vs=[];fs=[]
    for j in range(bol+1):
        for i in range(bol+1): u,v=i/bol-.5,j/bol-.5; h=kir*(NZ.noise(V((u*w*7,v*d*7,tohum)))+.6*NZ.noise(V((u*w*17,v*d*15,tohum+3))))+kir; e=max(0,abs(u)-.5+sark)/max(1e-6,sark) if sark else 0; vs.append((u*w*(1-.03*math.sin(v*9+tohum)),v*d,h-(e*e*.25*w if sark else 0)))
    for j in range(bol):
        for i in range(bol): a=j*(bol+1)+i; fs.append((a,a+1,a+bol+2,a+bol+1))
    o=mesh('bezs',vs,fs,[mat]); m=o.modifiers.new('k','SOLIDIFY'); m.thickness=.004; o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(rot)); return o
def bayrak(x,y,z,mat,en=.62,boy=.72,T=6,ruz=1.):
    """asili gomlek kumasi (korkuluk): omuzlardan asili, ruzgarda dalgalanir (sekil anahtari)"""
    nx,ny=36,40; F_=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    def P(t,arka):
        o=[]
        for j in range(ny+1):
            v=j/ny
            for i in range(nx+1):
                u=i/nx-.5; w=en*(1+.16*v); k=v**1.4*ruz; dy=arka*(.075*math.cos(u*math.pi)+.03*v)+.10*k*_S(4.2*t-3.4*v+u*2.)+.05*k*_S(7.1*t+u*7-v*5)-.10*k; o.append((u*w+.05*k*_S(3.1*t+v*3),dy+.018*_S(u*30+v*3)*v,-v*boy+.02*k*_S(3*t+u*4)-.10*abs(u)**2*(1-v)))
        return np.array(o,np.float32)
    L=[]
    for a in (-1,1):
        o=mesh('gomlek',P(0,a),F_,[mat]); m=o.modifiers.new('k','SOLIDIFY'); m.thickness=.005; o.location=(x,y,z); n=max(2,int(T*max(6,RF)))
        anahtar(o,lambda u,a=a:P(u*T,a),n,T); L.append(o)
    return L

def kase(x,y,z,r=.085,h=.052,mat=None):
    """oyma ahsap kase"""
    m=mat or mm('kasem',lambda:pbr('kasem','weathered_brown_planks',2.2,(.85,.62,.42),uv='obj',puruz=.55)); o=halka([(0.001,.010),(r*.45,.012),(r*.75,.024),(r*.93,h*.92),(r*.97,h),(r*1.0,h*.97),(r*.90,h*.55),(r*.62,.010),(r*.45,.002),(r*.42,0),(.001,0)],56,0,m,'kase'); o.location=(x,y,z); return o
