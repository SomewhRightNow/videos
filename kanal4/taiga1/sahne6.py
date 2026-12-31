# sahne6.py : 1978-1988 ve bugun: ic mekanlar devami
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from set_ import *; from canli import _S
_s3=open('/home/user/Filmler/kanal4/taiga1/sahne3.py').read(); exec(compile(_s3[:_s3.index('# ------------------------------------------------ 1978 ici')],'s3','exec'))
_s5=open('/home/user/Filmler/kanal4/taiga1/sahne5.py').read(); _a=_s5.index('def pencereonu('); _b=_s5.index('def l1('); exec(compile(_s5[_a:_b],'s5','exec'))
def posetm():
    """seffaf naylon: ince parlak film"""
    m=duz('poset',(.92,.95,.98),.10); b=bs(m); b.inputs['Specular IOR Level'].default_value=1.; b.inputs['Coat Weight'].default_value=1.; b.inputs['Coat Roughness'].default_value=.04; N,L=nodlar(m); lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.30; mr=N('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.12; mr.inputs['To Max'].default_value=.75; L(lw.outputs['Facing'],mr.inputs[0]); L(mr.outputs[0],b.inputs['Alpha']); return m
def poset(T,sik=1.,olcek=1.,t0=.3):
    """naylon torba: burusma sekil anahtarlari"""
    n=110;k=80
    def S(u):
        q=ease(u*T,t0,T*.8)*sik; o=np.empty(((k+1)*n,3),np.float32); a=np.arange(n)*2*np.pi/n
        for j in range(k+1):
            v=j/k; r=.115*(1-.10*v)*(min(1,v/.10)**.5 if v<.10 else 1.); kir=np.array([NZ.noise(V((math.cos(x)*2.6,math.sin(x)*2.6,v*4.2)))+.38*NZ.noise(V((math.cos(x)*5,math.sin(x)*5,v*7+3)))+.12*NZ.noise(V((math.cos(x)*11,math.sin(x)*11,v*15+7))) for x in a]); ez=1-.50*q*(.5+.5*math.sin(v*3.1)); R=r*(1+.16*kir*(.5+1.6*q))*ez; o[j*n:(j+1)*n,0]=R*np.cos(a)*1.05; o[j*n:(j+1)*n,1]=R*np.sin(a)*(.62-.12*q); o[j*n:(j+1)*n,2]=.30*v*(1-.42*q)+.016*kir*(1+q)
        return o*olcek
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k) for i in range(n)]; o=mesh('ps',S(0),F,[mm('poset',posetm)]); anahtar(o,S,max(5,int(T*2.5)),T); return o
def torbali(T,sik):
    basla(None,1.,zemin=(.020,.022,.028)); oda(T,'eski',yag=420.,disg=8.,dolgu=30.); masa(.75,1.15,1.35,.85,mat=mm('ymasa',lambda:pbr('ymasa','weathered_brown_planks',1.3,(.52,.40,.30),kir=.5,uv='obj'))); o=poset(T,sik); o.location=(.72,1.08,.768); o.rotation_euler=(0,0,.4); return o
def c2(T):
    torbali(T,.75); alan((.95,1.75,1.45),(.72,1.08,.9),22,.30,(1,.95,.85)); alan((-.3,.4,1.5),(.72,1.08,.9),12,.3,(1,.78,.55)); alan((1.7,.5,1.3),(.72,1.08,.9),8,.2,(.6,.78,1.)); g=adam('karp',.62,2.05,0,-.30) if 0 else None
    kamera([(0,(.36,.30,1.05)),(T,(.62,.38,.98))],[(0,(.72,1.08,.90)),(T,(.72,1.08,.87))],mm=48,f=2.8,T=T); return .7
def koyugiysi(g,renk=(.20,.155,.11)):
    """acik havada keten gomlek ten gibi parliyordu: kumasi koyu cuval rengine cek"""
    H=[o for o in bpy.data.objects if o.type=='MESH' and (o.parent==g or any(m.type=='ARMATURE' and m.object==g for m in o.modifiers))]
    print('GIYSI',[(o.name,[m.name for m in o.data.materials if m]) for o in H],flush=True)
    for o in H:
        for i,m in enumerate(o.data.materials):
            if m and not any(k in (o.name+m.name).lower() for k in ('skin','ten','goz','eye','hair','sac','sakal','kil','dis','teeth','kas','brow')):
                m=o.data.materials[i]=m.copy(); b=bs(m); q=b.inputs['Base Color']
                if q.is_linked: N,L=nodlar(m); src=q.links[0].from_socket; h=N('ShaderNodeMix'); h.data_type='RGBA'; h.blend_type='MULTIPLY'; h.inputs[0].default_value=1.; L(src,h.inputs[6]); h.inputs[7].default_value=(*renk,1); L(h.outputs[2],q)
                else: q.default_value=(*renk,1)
def c3(T):
    """kameranin giremeyecegi yer: torbanin ICINDEN disari (kapali dip onda: her sey burusuk naylonun arkasinda)"""
    basla('forest_slope',.55,200,arka=1.); o=poset(T,.42,1.62); o.rotation_euler=(math.radians(-90),0,0); o.location=(.02,-.28,-.075); gunes(2.2,(.45,.75,-.6),(1,.86,.66),3.); alan((-.5,-.05,.5),(.05,-.7,.1),4.5,.5,(1,.90,.78)); g=adam('karp',.03,-.74,176,-1.43); koyugiysi(g); oynat(g,T,nefes(1)+[('head','Z',lambda t:9*_S(1.3*t)),('head','X',lambda t:9+4*_S(.9*t)),('spine03','X',lambda t:7*ease(t,.2,T*.8))]); agaclar(0); [dik((x,y,-1.5),h,i) for i,(x,y,h) in enumerate(((-2.2,-4,8),(1.6,-5,10),(3.4,-4.4,9),(-4,-6,12),(.2,-7.5,12)))]
    kamera([(0,(.01,.145,-.02)),(T,(.0,.085,-.03))],[(0,(.02,-1,.05)),(T,(.03,-1,.06))],mm=22,f=9.,odak=[(0,.62)],T=T); return .7
def c4(T):
    """kampta ranza + lamba: hasta adam"""
    oda(T,'yeni',pen=((-.45,.35,1.0,1.55),),dis=(.06,.10,.22),disg=.8,yag=14.,dolgu=9.); kutu(-1.35,1.25,.45,1.95,.85,.08,TAHTA(),'y'); kisa_kumas(-1.35,1.22,.50,1.9,.80,BEZ(),3,kir=.02); g=adam('yatan',-.62,1.24,90,.62,1.,-90); oynat(g,T,[('spine03','X',lambda t:-2.2*_S(3.1*t)),('head','Z',lambda t:3*_S(1.1*t))]); [g.pose.bones[b].__setattr__('scale',(.01,.01,.01)) for b in ('lowerarm01.L','lowerarm01.R')]; bt=battaniye(-1.12,1.24,.56,1.42,.90,T); bt.rotation_euler=(0,0,math.pi); v,f=kure(1,28,18); q=mesh('yst',[(a*.17,b*.28,c*.07) for a,b,c in v],f,[BEZ()]); q.location=(-2.17,1.24,.55); alan((-1.2,-.6,1.85),(-1.4,1.2,.6),16,.8,(1,.72,.45)); masa(.55,1.35,.6,.5); model('vintage_oil_lamp',(.45,1.35,.765),.42); l=nokta2(.45,1.33,1.02,34,(1,.52,.20),.05); titre(l,T,34,.10,2); g=adam('ag_otur',-.35,.42,128,0); oynat(g,T,nefes(1)); model('wooden_stool_01',(-.35,.42,0),1.)
    kamera([(0,(1.35,-1.15,1.52)),(T,(1.0,-.95,1.42))],[(0,(-.75,1.05,.76)),(T,(-.80,1.05,.76))],mm=30,f=2.6,T=T); return .8
def battaniye(x,y,z,L,w,T,mat=None,dolu=True,nef=1.):
    """altinda biri yatan battaniye (nefesle kalkar)"""
    nx,ny=90,50; F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    def S(u):
        t=u*T; o=[]
        for j in range(ny+1):
            v=j/ny*2-1
            for i in range(nx+1):
                q=i/nx; b=(.185+.018*nef*_S(2.6*t)*math.exp(-((q-.75)/.2)**2))*(1-.45*(1-q)) if dolu else .03; h=b*max(0,1-abs(v)**2.2)**.6+.016*NZ.noise(V((q*9,v*5,1)))+.008*NZ.noise(V((q*22,v*13,4))); o.append(((q-.5)*L,v*w*.56*(1+.03*NZ.noise(V((q*5,0,0)))),h-(max(0,abs(v)-.80)*.9)))
        return np.array(o,np.float32)
    o=mesh('bt',S(0),F,[mat or mm('batt',lambda:pbr('batt','knitted_fleece',3.,(.34,.28,.24),uv='obj',kir=.4))]); o.modifiers.new('k','SOLIDIFY').thickness=.012; o.location=(x,y,z); anahtar(o,S,max(4,int(T*2)),T); return o
def c5(T):
    z=pencereonu(T); model('medical_box',(.74,1.10,z+.018),.62,(0,0,-16));  si=halka([(0.001,0),(.019,0),(.020,.004),(.020,.052),(.011,.062),(.011,.070),(.013,.070),(.013,.080),(.001,.081)],28,0,duz('sise',(.22,.10,.03),.08,Specular_IOR_Level=.8),'sise'); si.location=(1.17,1.05,z); si2=halka([(0.001,0),(.017,0),(.018,.003),(.018,.045),(.010,.053),(.010,.066),(.001,.067)],28,0,duz('sise2',(.60,.62,.60),.10),'sise'); si2.location=(.42,1.00,z)
    kamera([(0,(.30,.32,z+.40)),(T,(.52,.38,z+.31))],[(0,(.76,1.08,z+.06)),(T,(.78,1.08,z+.06))],mm=45,f=2.4,T=T); return .7
def c6(T):
    """uc mum sirayla soner: 6 Ekim, 20 Aralik, 30 Aralik"""
    oda(T,'eski',pen=(),ort=(.0035,.003,.003),dolgu=5.); kutu(0,1.72,1.12,1.5,.42,.035,KTAHTA(),'raf',pah=.008); 
    for x,h,s,t in ((-.24,.150,.35,1),(.02,.118,3.95,4),(.27,.095,6.9,7)): mum(x,1.62,1.138,h,.012,g=4.2,T=T,tohum=t,sondur=s)
    ikona(.02,1.84,1.40,0,.26); 
    km=parla('kz',(1,.16,.02),30.)
    for x,h,s in ((-.24,.150,.35),(.02,.118,3.95),(.27,.095,6.9)):
        v,f=kure(.0016,8,6); q=mesh('kz',v,f,[km]); q.location=(x+.001,1.62,1.138+h+.009); gos(q,s,min(T,s+1.6)) if s+1.6<T else gos(q,s)
    kamera([(0,(-.42,.78,1.34)),(T,(.30,.90,1.30))],[(0,(-.06,1.62,1.29)),(T,(.10,1.62,1.28))],mm=44,f=2.2,T=T,sars=.7); return .75
def c7(T):
    """kameranin giremeyecegi yer: mikrop dunyasi"""
    basla(None,1.,zemin=(.010,.022,.030)); R=R_(6); m=duz('mik',(.42,.16,.10),.38,Subsurface_Weight=.6,Subsurface_Scale=.2); b=bs(m); b.inputs['Subsurface Radius'].default_value=(1.,.35,.2); m2=duz('mik2',(.20,.38,.22),.35,Subsurface_Weight=.6,Subsurface_Scale=.2); v,f=kure(1,56,36); K=[]
    for q in range(140):
        a=math.acos(1-2*(q+.5)/140); p=q*2.39996; K.append((math.sin(a)*math.cos(p),math.sin(a)*math.sin(p),math.cos(a)))
    P=[tuple(x*(1+.035*NZ.noise(V(x)*3.2)) for x in map(float,p)) if 0 else tuple(V(p)*(1+.05*NZ.noise(V(p)*3.)+.02*NZ.noise(V(p)*9))) for p in v]; vs=list(P);fs=list(f)
    for k in K:
        d=V(k); pp,ff=boru([tuple(d*.98),tuple(d*1.13),tuple(d*1.20)],lambda q:.018+.040*max(0,q-.55)/.45,8); o=len(vs); vs+=pp; fs+=[tuple(o+i for i in t) for t in ff]
    vir=mesh('vir',vs,fs,[m]).data; bpy.data.objects.remove(bpy.data.objects['vir']); pp=[];ff=[]
    C=[(1.25*(i/10-.5)*2*.9,0,0) for i in range(11)]; bp,bf=boru(C,lambda q:.42*math.sin(math.pi*(.06+.88*q))**.35,24); bas=mesh('bas',bp,bf,[m2]); bas.modifiers.new('s','SUBSURF').render_levels=1; bk=len(bp); kl=[];kf_=[]
    for i in range(90): a=R.uniform(0,6.28); x=R.uniform(-1.1,1.1); n=V((0,math.cos(a),math.sin(a))); p0=V((x,0,0))+n*.40; q,w=boru([tuple(p0),tuple(p0+n*.25+V((R.uniform(-.1,.1),0,0))),tuple(p0+n*.5+V((R.uniform(-.2,.2),R.uniform(-.1,.1),R.uniform(-.1,.1))))],.012,5); o=len(kl); kl+=q; kf_+=[tuple(o+i for i in t) for t in w]
    kb=mesh('kl',kl,kf_,[m2]); bme=bas.data; kme=kb.data; bpy.data.objects.remove(bas); bpy.data.objects.remove(kb)
    for i in range(46):
        o=ornek(vir,0,0,0) if i%4 else ornek(bme,0,0,0); a=R.uniform(0,6.28); r=R.uniform(2.2,11); y=R.uniform(-3,30); s=R.uniform(.45,1.25); x,z=r*math.cos(a),r*.62*math.sin(a); o.scale=(s,)*3
        if i==1: x,y,z,s=.9,1.6,.15,1.15; o.scale=(s,)*3
        d=(R.uniform(-.5,.5),R.uniform(-1.3,-.2),R.uniform(-.4,.4)); e=(R.uniform(0,6),R.uniform(0,6),R.uniform(0,6)); kf(o,'location',[(0,(x,y,z)),(T,(x+d[0],y+d[1],z+d[2]))],'LINEAR'); kf(o,'rotation_euler',[(0,e),(T,(e[0]+R.uniform(-.5,.5),e[1]+.5,e[2]+R.uniform(-.7,.7)))],'LINEAR')
        if i%4==0: k=ornek(kme,0,0,0); k.parent=o
    alan((6,-3,7),(0,4,0),1500,4,(1,.72,.50)); alan((-8,9,3),(0,5,0),1700,4,(.25,.62,1.)); alan((0,34,5),(0,5,0),2600,8,(.2,.55,.8))
    kamera([(0,(-.9,-8.5,.9)),(T,(.5,-3.2,.2))],[(0,(.4,3,0)),(T,(.9,2.4,.1))],mm=32,f=.30,odak=[(0,10.),(T,5.2)],T=T,sars=.8); return .5
def c8(T):
    z=pencereonu(T); kase(.70,1.04,z); [patates(.70+a,1.04+b,z+.045+c,.026,i) for i,(a,b,c) in enumerate(((-.03,-.01,0),(.03,.0,0),(0,.03,.005),(.0,-.005,.028)))]; k=mm('kabekm',lambda:pbr('kabekm','bark_brown_02',3.,(.75,.62,.50),uv='obj')); 
    for i,(x,y,r) in enumerate(((1.0,1.00,.3),(1.03,1.03,-.4),(.44,1.02,.9))): v,f=kure(1,30,18); q=mesh('yufka',[(a*.066*(1+.12*nz(a*2,b*2,1.,i)),b*.052*(1+.1*nz(a,b,2.,i)),c*.0085+.004*nz(a*3,b*3,1.5,i)) for a,b,c in v],f,[k]); q.location=(x,y,z+.010+.014*(i==1)); q.rotation_euler=(0,.05*(i==1),r)
    model('wooden_spoon',(.84,.86,z+.012),.9,(0,0,-62)); mum(.42,1.25,z,.10,g=1.6,T=T); kamera([(0,(.36,.42,z+.36)),(T,(.62,.50,z+.27))],[(0,(.74,1.03,z+.03)),(T,(.75,1.03,z+.03))],mm=46,f=2.2,T=T); return .7
def c9(T):
    oda(T,'eski',yag=420.,disg=6.,dolgu=95.,dis=(.72,.84,1.)); sedir(-.55,1.45,2.0,.8,.44); kisa_kumas(-.55,1.45,.475,1.95,.78,BEZ(),3,kir=.02); battaniye(-.35,1.45,.50,1.55,.80,T); v,f=kure(1,28,18); q=mesh('yst',[(a*.19,b*.26,c*.075) for a,b,c in v],f,[BEZ()]); q.location=(-1.32,1.45,.55); q=mesh('bs',[(a*.105,b*.095,c*.12) for a,b,c in v],f,[mm('basb',lambda:pbr('basb','rough_linen',6.,(.22,.17,.15),uv='obj'))]); q.location=(-1.24,1.45,.665); g=adam('ag_otur',-.75,.62,166,0); oynat(g,T,nefes(1)+[('spine03','X',lambda t:6*ease(t,2.5,5))]); model('wooden_stool_01',(-.75,.62,0),1.); mum(.72,1.62,.80,.11,g=3.4,T=T); kutu(.72,1.66,.78,.4,.3,.03,KTAHTA())
    kamera([(0,(1.45,-1.25,1.25)),(T,(1.0,-.85,1.12))],[(0,(-.55,1.0,.82)),(T,(-.6,1.0,.82))],mm=36,f=2.6,T=T); return .75
def c10(T):
    """soguk karanlik kulube: soba sonuk, biri dogrulur"""
    oda(T,'eski',yag=300.,disg=4.,dolgu=60.,dis=(.42,.58,1.),ort=(.010,.013,.022)); soba(-1.55,1.35,0,0,T,1.1,1.,1.,kapali=True); sedir(.75,1.50,1.95,.75,.44); battaniye(.75,1.50,.48,1.75,.78,T,nef=0.); g=adam('ag_uyan',-.45,.35,128,0); oynat(g,T,nefes(1,.8)+[('spine04','X',lambda t:16*(1-ease(t,.4,2.4))),('head','Z',lambda t:-20*ease(t,2.4,3.8))]); sedir(-.45,.35,.7,.6,.43)
    kamera([(0,(-1.5,-1.55,1.35)),(T,(-1.05,-1.25,1.22))],[(0,(.15,1.0,.78)),(T,(.25,1.0,.78))],mm=30,f=3.,T=T); return .95
def c11(T):
    """iki 16 Subat: buzlu pencere (yazi HyperFrames)"""
    oda(T,'eski',yag=230.,disg=4.2,dolgu=20.,dis=(.45,.62,1.),pen=((.5,1.5,.95,1.6),)); m=mm('bzc',buzm); kutu(1.0,2.06,1.275,1.0,.004,.65,m,'bz'); kutu(1.0,1.92,.90,1.3,.24,.04,KTAHTA(),'pv'); mum(1.36,1.90,.92,.085,g=2.4,T=T,tohum=2); 
    kamera([(0,(.35,.55,1.30)),(T,(.62,.80,1.28))],[(0,(.92,2.0,1.26)),(T,(.95,2.0,1.26))],mm=36,f=2.6,T=T); return .8
def buzm():
    m=duz('bzc',(.70,.80,.95),.35); b=bs(m); N,L=nodlar(m); tc=N('ShaderNodeTexCoord'); vo=N('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=16; n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=7; n.inputs['Detail'].default_value=9; L(tc.outputs['Object'],n.inputs['Vector']); L(tc.outputs['Object'],vo.inputs['Vector']); g=N('ShaderNodeTexNoise'); g.inputs['Scale'].default_value=2.2; L(tc.outputs['Object'],g.inputs['Vector']); r=N('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.38; r.inputs['From Max'].default_value=.62; r.inputs['To Min'].default_value=.10; r.inputs['To Max'].default_value=.85; L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Alpha']); tr=b.inputs['Transmission Weight']; return m
def c12(T):
    oda(T,'eski',yag=300.,disg=5.,dolgu=130.,dis=(.72,.84,1.)); m=mm('kym',lambda:pbr('kym','weathered_brown_planks',1.4,(.85,.62,.42),uv='obj',puruz=.5)); [kutuk((x,2.0,1.62),(x,1.86,1.66),.013,TAHTA(),None,i,10) for i,x in enumerate((-.42,-.20,-.02,.20))]
    for i,x in enumerate((-.31,.09)):
        k=kayak(1.75,.10,m); k.rotation_euler=(math.radians(88),0,0); y0=1.87; kf(k,'location',[(0,(x,y0,.98)),(.9+i*.9,(x,y0,.98)),(1.6+i*.9,(x+.10,y0-.35,1.14)),(2.6+i*.9,(x+.75,y0-1.25,1.25))]) if i else kf(k,'location',[(0,(x,y0,.98)),(.7,(x,y0,.98)),(1.3,(x+.06,y0-.30,1.12)),(2.2,(x+.8,y0-1.2,1.22))])
    g=adam('ag_ayak',.80,1.05,150,0); oynat(g,T,nefes(1)+[('upperarm01.R','X',lambda t:-34*ease(t,.2,1.)),('upperarm01.L','X',lambda t:-30*ease(t,.4,1.2)),('spine03','Z',lambda t:10*ease(t,1.2,2.4))]); silindir(-1.0,1.7,0,.15,.36,HUS())
    kamera([(0,(-1.0,-1.1,1.30)),(T,(-.65,-.85,1.28))],[(0,(.05,1.8,1.12)),(T,(.20,1.7,1.12))],mm=32,f=2.8,T=T); return .8
def yeniic(T,**k):
    a=dict(pen=((.25,1.15,.98,1.62),),dis=(.035,.065,.16),disg=.8,yag=9.,dolgu=9.,ort=(.012,.011,.012)); a.update(k); oda(T,'yeni',**a)
def n4(T):
    yeniic(T,dolgu=20.); agac_dis(); masa(.70,1.45,1.05,.75,mat=TAHTA()); model('vintage_oil_lamp',(.98,1.55,.765),.42); l=nokta2(.98,1.52,1.02,30,(1,.52,.20),.05); titre(l,T,30,.10,2); g=adam('ag_otur',.10,1.05,140,0); oynat(g,T,nefes(1)); model('wooden_stool_01',(1.42,1.12,0),1.,(0,0,20)); kase(.55,1.35,.765); mum(-1.9,1.75,1.3,.08,g=.8,T=T); ikona(-1.7,1.90,1.55)
    kamera([(0,(-.95,-1.55,1.48)),(T,(-.75,-1.25,1.45))],[(0,(.55,1.4,1.0)),(T,(.62,1.4,1.0))],mm=32,f=2.8,T=T); return .8
def agac_dis(n=26):
    agaclar(.55); R=R_(5); yer(lambda x,y:-.8 if y>2.6 else -3,kar_mal(),kutu=(-16,16,2.4,30)); [dik((R.uniform(-10,11),R.uniform(8,20),-.8),R.uniform(8,15),i) for i in range(n)]; gunes(.8,(.5,-.5,-.62),(.45,.62,1.),1.5)
def w12(T):
    """omzunun ustunden pencereden karanlik ormana"""
    yeniic(T,disg=0,dis=None,dolgu=5.); bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.020,.031,.062,1); agac_dis(34); masa(.70,1.50,1.05,.6,mat=TAHTA()); l=nokta2(-1.0,.6,1.5,18,(1,.52,.20),.08); titre(l,T,18,.10,2); g=adam('ag_ayak',.42,.95,176,0); oynat(g,T,nefes(1)); kutu(.70,2.05,1.30,.9,.003,.64,mm('camm',camm),'cam')
    kamera([(0,(-.10,-.05,1.52)),(T,(.10,.25,1.48))],[(0,(.70,2.1,1.34)),(T,(.72,2.1,1.36))],mm=38,f=3.2,odak=[(0,1.4),(2.2,2.2),(3.4,9.),(T,9.)],T=T); return 1.35
def e4(T):
    yeniic(T,dolgu=26.); agac_dis(12); soba(-.80,1.45,0,75.,T,1.05,.9,.90); g=adam('ag_uyan',-.05,.42,150,0); oynat(g,T,nefes(1)); model('wooden_stool_01',(-.05,.42,0),1.); odunyigini(-1.95,1.5,0,4,3,.40); battaniye_(.0,.60)
    kamera([(0,(1.10,-1.15,1.32)),(T,(.92,-.98,1.26))],[(0,(-.35,.95,.74)),(T,(-.38,.95,.74))],mm=34,f=2.6,T=T); return .8
def battaniye_(x,y): pass
def w5(T):
    """mum isiginda mektup"""
    oda(T,'eski',pen=(),ort=(.006,.005,.005),dolgu=9.); masa(.30,.78,1.25,.80); mum(.68,.98,.765,.13,g=5.5,T=T,tohum=2); m=mm('mektup',lambda:yazim('mektup')); vs=[(x*.105,y*.148,.0035+.004*math.sin(x*2+y)) for y in (-1,-.5,0,.5,1) for x in (-1,-.5,0,.5,1)]; f=[(j*5+i,j*5+i+1,(j+1)*5+i+1,(j+1)*5+i) for j in range(4) for i in range(4)]; o=mesh('mk',vs,f,[m],[((i%5)/4,(i//5)/4) for i in range(25)]); o.location=(.28,.68,.768); o.rotation_euler=(0,0,.16)
    kutuk((.36,.60,.773),(.45,.735,.776),.0042,duz('klm',(.45,.12,.05),.4),duz('uc',(.03,.03,.03),.5),2,10); g=adam('ag_otur',.10,1.52,8,0); oynat(g,T,nefes(1)+[('spine03','X',lambda t:13),('head','X',lambda t:16)]); kitap(-.02,.92,.768,-20,False)
    kamera([(0,(.86,.02,1.26)),(T,(.62,.14,1.14))],[(0,(.27,.74,.83)),(T,(.28,.74,.82))],mm=38,f=2.2,T=T); return .8
def w8(T):
    oda(T,'eski',yag=420.,disg=8.,dolgu=34.); dekor(4); sedir(1.05,1.62,1.35,.48,.44); P=[(0,0,0),(.01,0,.45),(-.01,.0,.9),(.012,0,1.18),(.05,0,1.30),(.11,0,1.335),(.16,0,1.30)]; p,f=boru(egri(P,6),.0135,12); o=mesh('bst',p,f,[mm('bast',lambda:pbr('bast','bark_willow',2.,(1.,.78,.55),uv='obj',puruz=.6))]); o.location=(.62,1.42,0); o.rotation_euler=(math.radians(-14),math.radians(5),0); kisa_kumas(1.30,1.60,.468,.42,.36,BEZ(),6,kir=.02,rot=12); huzme((1.12,2.0,1.22),(.45,-.6,.1),.17,.46,.24); alan((-.6,.2,1.7),(1.,1.6,.5),16,.4,(1,.84,.64))
    kamera([(0,(-.55,-1.05,1.25)),(T,(-.15,-.75,1.15))],[(0,(.95,1.6,.72)),(T,(.98,1.6,.70))],mm=34,f=2.8,T=T); return .85
