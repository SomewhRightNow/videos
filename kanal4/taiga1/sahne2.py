# sahne2.py : YAZ ORMANI + ESKI KULUBE DISI + BAHCE (1978, 1945, 1961)
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from set_ import *; from canli import _S
def zorman(x,y): return .5*nz(x,y,.07,5)+.12*nz(x,y,.5,2)
def yermal(yos=.62):
    m=pbr('yerm','forest_ground_04',.45,(.95,.92,.78),uv='obj',nor=1.4); b=bs(m); N,L=nodlar(m); c=b.inputs['Base Color'].links[0].from_socket; tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.7; n.inputs['Detail'].default_value=7; L(tc.outputs['Object'],n.inputs['Vector']); r=N('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.62-yos*.35; r.inputs['From Max'].default_value=.78-yos*.35; r.inputs['To Max'].default_value=.88; L(n.outputs[0],r.inputs[0]); n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=55; n2.inputs['Detail'].default_value=4; L(tc.outputs['Object'],n2.inputs['Vector']); q=N('ShaderNodeValToRGB'); e=q.color_ramp.elements; e[0].position=.3; e[0].color=(.022,.034,.008,1); e[1].position=.72; e[1].color=(.13,.17,.035,1); L(n2.outputs[0],q.inputs[0]); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(r.outputs[0],mx.inputs[0]); L(c,mx.inputs[6]); L(q.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs['Base Color'])
    bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.02; bu.inputs['Strength'].default_value=.7; L(n2.outputs[0],bu.inputs['Height']); L(b.inputs['Normal'].links[0].from_socket,bu.inputs['Normal']) if b.inputs['Normal'].links else None; L(bu.outputs[0],b.inputs['Normal']); return m
def parcala(ad):                                                 # Poly Haven cok parcali model -> mesh listesi (tabani 0)
    model(ad); bpy.context.view_layer.update(); L=[]
    for o in [x for x in bpy.data.objects if x.type=='MESH' and x.name.startswith(ad)]:
        o.data.transform(o.matrix_world); a=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',a); a=a.reshape(-1,3); a-=[*a[:,:2].mean(0),a[:,2].min()]; o.data.vertices.foreach_set('co',a.ravel()); o.data.update(); L.append(o.data)
    for o in [x for x in bpy.data.objects if x.name.startswith(ad)]: bpy.data.objects.remove(o)
    return L
def ot(zf,kutu,n,bos=lambda x,y:False,tohum=2,egrelti=.25,ton=(1,1,1),tur=('fern_02','grass_medium_01','weed_plant_02','nettle_plant','shrub_02')):
    R=R_(tohum); G={a:parcala(a) for a in tur}
    for L in G.values():
        for me in L:
            for m in me.materials: bs(m).inputs['Transmission Weight'].default_value=0
    for i in range(n):
        x,y=R.uniform(*kutu[:2]),R.uniform(*kutu[2:])
        if bos(x,y): continue
        a='shrub_02' if 'shrub_02' in G and i%23==0 else 'fern_02' if R.random()<egrelti and 'fern_02' in G else R.choice([t for t in tur if t not in('fern_02','shrub_02')] or ['fern_02']); s=dict(fern_02=1.15,grass_medium_01=1.35,weed_plant_02=1.5,nettle_plant=2.2,shrub_02=.8)[a]*R.uniform(.6,1.25); ornek(R.choice(G[a]),x,y,zf(x,y)-.01,s,R.uniform(0,6.28))
def dallar(zf,kutu,n,tohum=5,bos=lambda x,y:False):
    R=R_(tohum); m=mm('dalk',lambda:odun_mal('dalk',(.6,.52,.45),'pine_bark',1.5))
    for i in range(n):
        x,y=R.uniform(*kutu[:2]),R.uniform(*kutu[2:]); a=R.uniform(0,6.28); L=R.uniform(.5,2.2)
        if bos(x,y): continue
        X,Y=x+L*math.cos(a),y+L*math.sin(a); r=R.uniform(.012,.05); kutuk((x,y,zf(x,y)+r*.6),(X,Y,zf(X,Y)+r*.8+R.uniform(0,.12)),r,m,None,i,8)
def yazset(T,tur='yaz',yol=None,n=170,boy=(12,24),zf=zorman,kutu=KOR,otk=(-9,9,-16,12),otn=2600,bosr=1.3,tohum=1,mat=None,ara=2.,aln=lambda x,y:False,dal=26,eg=.05):
    """patikali yaz/guz ormani. yol: [(x,y)] patika"""
    p=isikk(tur); d=(lambda x,y:min(_mes(x,y,a,b) for a,b in zip(yol,yol[1:]))) if yol else (lambda x,y:9.); z=lambda x,y:zf(x,y)-.14*math.exp(-(d(x,y)/.38)**2); yer(z,mat or yermal(),ince=otk if yol else None,ia=.12); agaclar(0); orman(z,(kutu[0]+3,kutu[1]-3,kutu[2]+3,kutu[3]-6),n,lambda x,y:d(x,y)<bosr or aln(x,y),boy=boy,tohum=tohum,ara=ara)
    if otn: ot(z,otk,otn,lambda x,y:d(x,y)<.34 or aln(x,y),egrelti=eg)
    if dal: dallar(z,otk,dal,bos=lambda x,y:d(x,y)<.8 or aln(x,y))
    return p,z
def _mes(x,y,a,b): dx,dy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy+1e-9))); return math.hypot(x-a[0]-t*dx,y-a[1]-t*dy)
PAT=[(-.6,-40),(.5,-18),(-.4,-8),(.6,0),(-.2,8),(-1.6,18),(1.,34)]
def baston(x,y,z,yat=11.,rot=0.):
    P=[(0,0,0),(.01,0,.45),(-.01,.0,.9),(.012,0,1.18),(.05,0,1.30),(.11,0,1.335),(.16,0,1.30)]; p,f=boru(egri(P,6),lambda q:.0145-.003*q,12); o=mesh('baston',p,f,[mm('bast',lambda:pbr('bast','bark_willow',2.,(1.,.78,.55),uv='obj',puruz=.6))]); o.location=(x,y,z); o.rotation_euler=(0,math.radians(yat),math.radians(rot)); return o
def g5(T):
    p,z=yazset(T,yol=PAT,otk=(-6,6,-13,10),otn=2400); r=.24; kutuk((1.35,-3.,z(1.35,-3)-.2),(1.30,-2.95,9),r,odun_mal('govde',(.75,.66,.58),'pine_bark',.9),None,4,22); baston(.78,-3.16,z(.78,-3.16),13.)
    kamera([(0,(-.5,-10.8,1.15)),(T,(.05,-6.1,1.0))],[(0,(.35,-3,.75)),(T,(.90,-3,.80))],mm=33,f=2.2,T=T,sars=1.3); return p
def eskiev(z0,**k): a=dict(ESKI,karust=False,kar=.10); a.update(k); return ev(z=z0,**a)
def huskap(z,L):                                                 # kulubenin onundeki hus kabugu kaplari
    for x,y,r,h in L: silindir(x,y,z(x,y)-.02,r,h,HUS(),don=x*3)
def meydan(T,tur='yaz',otn=2200,n=190,yol=((-.8,-2.2),(-.3,-9),(.6,-16),(0,-38)),otk=(-9,9,-15,4),ek=None,esya_=True,**k):
    A=lambda x,y:abs(x)<2.9 and -2.6<y<2.5 or (ek(x,y) if ek else False)
    p,z=yazset(T,tur,yol=list(yol),otk=otk,otn=otn,n=n,aln=lambda x,y:A(x,y) or math.hypot(x,y+3)<4.2 and False,bosr=2.1,dal=18,tohum=6,zf=lambda x,y:zorman(x,y)*min(1,max(0,(math.hypot(x,y)-3)/8))-(.25 if abs(x)<2.2 and abs(y)<1.8 else 0)); z0=-.12; e=eskiev(z0,T=T,**dict(dict(isik=0),**k))
    if esya_: huskap(z,[(1.75,-2.35,.15,.34),(2.1,-2.55,.11,.24),(1.45,-2.62,.09,.18),(-1.9,-2.3,.13,.30)]); odunyigini(-3.05,-.6,z(-3,-.6),8,7,rot=90,tohum=3); [kutuk((2.75+.1*i,-1.9,z(2.75,-1.9)),(2.62+.1*i,-1.95,2.1),.025,mm('dalk',lambda:odun_mal('dalk',(.6,.52,.45),'pine_bark',1.5)),None,i,8) for i in range(4)]
    return p,z,z0,e
def g6(T):
    p,z,z0,e=meydan(T,n=240,otn=2400,ek=lambda x,y:abs(x-1.2)<1.6 and y<-6); kutuk((-2.75,-13.,z(-2.7,-13.)-.2),(-2.65,-13.1,8),.22,odun_mal('govde',(.75,.66,.58),'pine_bark',.9),None,4,22); kamera([(0,(-2.5,-14.9,1.45)),(T,(-.9,-12.6,1.45))],[(0,(.2,-2,1.25)),(T,(.2,-2,1.2))],mm=36,f=2.6,T=T,sars=1.3); return p
def g7(T):
    p,z,z0,e=meydan(T,otn=0,n=60); w=(.86,-2.,z0+1.11); kutu(.86,-1.75,z0+1.11,.5,.1,.5,duz('kara',(.002,.002,.002),1.)); kamera([(0,(1.9,-4.4,1.35)),(T,(1.02,-2.75,1.06))],[(0,(.75,-1.95,z0+1.12)),(T,(.86,-1.95,z0+1.11))],mm=48,f=2.6,T=T,sars=1.1); return p+.2
def kapiac(e,T,t0,t1,a=95.): kf(e['kapi'],'rotation_euler',[(0,(0,0,math.radians(-2))),(t0,(0,0,math.radians(-2))),(t1,(0,0,math.radians(-a)))])
def g8(T):
    p,z,z0,e=meydan(T,otn=260,n=90,ic=True,isik=0); kutu(-.3,1.2,z0+.9,4.2,.05,1.9,duz('kara',(.004,.003,.003),1.)); kapiac(e,T,.10,1.7); kamera([(0,(-.2,-5.4,1.35)),(T,(-.45,-4.3,1.28))],[(0,(-.80,-1.9,z0+.95)),(T,(-.85,-1.9,z0+.92))],mm=40,f=2.8,T=T,sars=1.2); return p+.15
def karpkapi(T,z0,y=-2.5,rot=0,**k): g=adam('karp',-.85,y,rot,z0+.12); oynat(g,T,nefes(.7)); return g
def esik(z0): kutu(-.85,-2.28,z0+.06,1.2,.55,.10,odun_mal('esik',(.42,.36,.30),'weathered_brown_planks',.8),pah=.02)
def g9(T):
    p,z,z0,e=meydan(T,otn=1200,n=70,ic=True,isik=0,ac=100.); esik(z0); kutu(-.3,1.2,z0+.9,4.2,.05,1.9,duz('kara',(.004,.003,.003),1.)); g=adam('karp',-.85,-2.36,4,z0+.11); oynat(g,T,nefes(.7)); alan((-2.4,-5,2.6),(-.85,-2.4,.6),60,1.6,(1,.92,.8)); kamera([(0,(-1.30,-3.55,.22)),(T*.4,(-1.25,-3.65,.34)),(T,(-1.10,-3.95,1.05))],[(0,(-.86,-2.40,z0+.13)),(T*.4,(-.86,-2.40,z0+.20)),(T,(-.85,-2.36,z0+1.18))],mm=42,f=2.4,T=T,sars=1.); return p+.1
def g10(T):
    p,z,z0,e=meydan(T,otn=1700,n=140,ic=True,isik=0,ac=100.); esik(z0); kutu(-.3,1.2,z0+.9,4.2,.05,1.9,duz('kara',(.004,.003,.003),1.)); g=adam('karp',-.85,-2.38,0,z0+.11); oynat(g,T,nefes(.7)+[('head','X',lambda t:-3*ease(t,2.4,3.4))]); a=adam('jeo1',-.30,-5.7,180,z(-.3,-5.7)); b=adam('jeo3',-1.75,-5.4,172,z(-1.7,-5.4)); oynat(a,T,nefes(2.)); oynat(b,T,nefes(3.))
    alan((-3.4,-5,3.),(-.85,-2.4,1.1),150,1.6,(1,.92,.8)); kamera([(0,(-1.35,-7.4,1.60)),(T,(-.95,-6.7,1.52))],[(0,(-.95,-2.3,.98)),(T,(-.85,-2.3,.98))],mm=42,f=2.2,odak=[(0,5.0),(T,4.4)],T=T); return p
def d12(T):
    p,z,z0,e=meydan(T,otn=1900,n=140,ac=40.,ic=True,isik=0,ek=lambda x,y:-1.<x<1.9 and -4.4<y<-2); model('old_military_crate',(.35,-3.6,z(.35,-3.6)+.02),1.,(0,0,18)); model('medical_box',(.25,-3.72,z(.25,-3.7)+.42),.62,(0,0,-14)); cuval_(1.15,-3.35,z(1.1,-3.3),.24,.46); model('barrel_stove',(-.45,-3.15,z(-.4,-3.1)),.55,(0,0,40)) if 0 else None; g=adam('ag_ayak',-.85,-2.65,16,z0+.05); oynat(g,T,nefes(.4,1.2)); k=adam('karp',-1.75,-2.75,24,z(-1.7,-2.7)); oynat(k,T,nefes(1.4))
    kamera([(0,(2.5,-7.6,1.35)),(T,(1.5,-6.9,1.25))],[(0,(-.1,-3.1,.72)),(T,(-.15,-3.1,.74))],mm=36,f=2.8,odak=[(0,4.4),(T,3.9)],T=T); return p
def d13(T):
    p,z=yazset(T,'kapali',yol=None,otn=0,n=150,aln=lambda x,y:math.hypot(x,y+2)<7 or abs(x)<3.5 and y<0,dal=8,tohum=9); ot(z,(-6,6,-9,4),420,lambda x,y:False,egrelti=.12)
    for x,y,h in ((-1.7,-1.6,1.75),(.0,-1.2,1.85),(1.75,-1.7,1.70)):
        hac(x,y,z(x,y)-.1,h,0,mm('hacy',lambda:pbr('hacy','weathered_brown_planks',1.2,(.60,.50,.42),kir=.5,uv='obj'))); v,f=kure(1,26,14); o=mesh('tumsek',[(a*.42*(1+.1*nz(a,b,3.,x)),b*.95,max(-.1,c)*.24) for a,b,c in v],f,[mm('toprak',topm)]); o.location=(x,y-1.05,z(x,y-1)-.03)
    kamera([(0,(-1.3,-8.2,1.2)),(T,(-.6,-7.3,1.12))],[(0,(0,-1.4,.92))],mm=34,f=3.2,T=T); return p-.25
# ------------------------------------------------ yuruyenler
def g3(T):
    zz=lambda x,y:zorman(x,y)+.20*(y+6); p,z=yazset(T,yol=PAT,zf=zz,otk=(-6,6,-11,12),otn=2600,n=230,aln=lambda x,y:abs(x-.8)<2.7 and y<2.5); 
    for ad,y,t0,f,ek in (('jeo1',-3.2,1.4,.88,.10),('jeo2',-1.5,0,.82,0),('jeo1',.6,3.8,.86,.1),('jeo2',2.6,2.6,.84,-.2)):
        x=float(np.interp(y,[a[1] for a in PAT],[a[0] for a in PAT])); g=adam(ad,x+ek,y,176,z(x,y)); yurut(g,T,17,f,None,t0,z)
        o=[q for q in bpy.data.objects if q.parent is g and q.type=='MESH'][0]
        if ek!=0: canta(g)
    kamera([(0,(2.7,-7.2,z(2.7,-7.2)+1.25)),(T,(2.3,-5.6,z(2.3,-5.6)+1.3))],[(0,(-.1,-1.2,z(0,-1.2)+.95)),(T,(.0,2.2,z(0,2.2)+.95))],mm=32,f=3.2,T=T,sars=1.6); return p
def canta(g,renk=(.20,.17,.09)):
    m=mm('cantam',lambda:pbr('cantam','rough_linen',4.,(.34,.30,.17),uv='obj',kir=.3)); b=g.pose.bones['spine03']; q=kutu(0,0,0,.34,.18,.44,m,'canta',pah=.05); q2=kutu(0,.11,-.08,.24,.08,.22,m,'cep',pah=.03); q2.parent=q; q.parent=g; q.parent_type='BONE'; q.parent_bone='spine03'; bpy.context.view_layer.update(); W=g.matrix_world@V((0,.21,1.18)); R=g.matrix_world.to_quaternion(); q.matrix_world=M.Translation(W)@R.to_matrix().to_4x4(); return q
def r3(T):
    p,z=yazset(T,'kapali',yol=PAT,otk=(-6,6,-9,12),otn=2200,n=260,tohum=4)
    for ad,x,y,t0,f,A in (('karp_yuru',-.1,-1.0,0,.80,19),('akulina',.25,-2.7,1.5,.84,18),('cocuk',-.55,-3.4,2.2,1.05,22)): g=adam(ad,x,y,178,z(x,y)); yukle(g,*((.23,.52,.27,.95) if ad!='cocuk' else (.13,.28,.17,.62))); yurut(g,T,A,f,None,t0,z,kol=2.)
    kamera([(0,(.35,-7.4,1.15)),(T,(.25,-5.9,1.2))],[(0,(-.1,-1.5,.95)),(T,(-.2,4.2,1.0))],mm=36,f=2.8,T=T,sars=1.2); return p-.2
def r4(T):
    p,z=yazset(T,'kapali',yol=None,otk=(-6,6,-9,10),otn=1700,n=260,tohum=12,aln=lambda x,y:abs(x)<1.3 and y<8 or abs(x)<3.4 and y<1)
    for ad_,x,y,t0,f,ol in (('asker',-1.15,-1.6,0,.80,1.),('asker2',.75,-.2,1.7,.84,1.03),('asker',-.25,2.6,3.,.78,.97),('asker2',1.9,3.6,4.4,.82,1.),('asker',-1.9,5.2,5.6,.80,1.02)): g=adam(ad_,x,y,180,z(x,y),ol); tufekle(g); yurut(g,T,17,f,None,t0,z,kol=7.)
    kamera([(0,(.10,-5.4,.72)),(T,(.05,-3.6,.95))],[(0,(-.1,3,1.30)),(T,(-.1,5,1.25))],mm=36,f=2.8,odak=[(0,4.2),(T,4.6)],T=T,sars=1.6); return p-.35
def r7(T):
    zz=lambda x,y:zorman(x,y)*.6+.30*x+max(0,y)*.05; p=isikk('alaca'); yer(zz,yermal()); agaclar(0); orman(zz,(-40,40,3.5,60),190,boy=(12,24),tohum=8); ot(zz,(-9,9,-5,4),500,lambda x,y:abs(y)<.4,egrelti=.2)
    for i,(ad,x,t0,f) in enumerate((('karp_yuru',1.5,0,.8),('ogul',-.0,1.3,.85),('akulina',-1.5,2.4,.82),('cocuk',-2.6,3.6,1.))): g=adam(ad,x,0,90,zz(x,0)); yukle(g,*((.24,.56,.28,.95) if ad!='cocuk' else (.13,.28,.17,.62))); yurut(g,T,18,f,None,t0,zz,kol=2.)
    kamera([(0,(-1.6,-7.4,.55)),(T,(-.6,-7.6,.6))],[(0,(-.1,0,1.0)),(T,(1.3,0,1.45))],mm=34,f=3.5,T=T); return p-.1
def r2(T):
    zz=lambda x,y:-.0045*x*x-.05*max(0,-y)**1.35+1.2*nz(x,y,.05,3)*.4-max(0,y)*.5; basla(None,1.,zemin=(.62,.68,.74)); p=0.; yer(zz,yermal(),kutu=(-60,60,-50,40)); agaclar(0); orman(zz,(-50,50,.5,22),60,lambda x,y:abs(x+1)<7,boy=(8,17),tohum=8); ot(zz,(-9,9,-4,2),420,egrelti=.0,tur=('grass_medium_01','weed_plant_02'))
    for i,(x,y,t0,r,o) in enumerate(((-2.7,.5,0,-24,1.),(-1.55,-.3,1.,8,.96),(1.6,.9,3.,38,1.03))): g=adam('asker2',x,y,r,zz(x,y),o); tufekle(g,'el'); oynat(g,T,nefes(t0,1.6))
    kamera([(0,(-2.4,-9.6,-.9)),(T,(-1.0,-9.0,-.8))],[(0,(-.5,0,.85))],mm=42,f=4.,T=T); return p-.55
def c1(T):
    p,z=yazset(T,yol=PAT,otk=(-6,6,-12,8),otn=2600,n=230,tohum=3); 
    for ad,x,y,t0,f in (('karp_yuru',.0,3.4,0,.78),('ag_yuru',-.25,5.2,1.6,.86)): g=adam(ad,x,y,0,z(x,y)); yurut(g,T,17,f,None,t0,z,kol=6.)
    kamera([(0,(1.1,-6.4,1.1)),(T,(.7,-6.9,1.15))],[(0,(.0,3,1.0)),(T,(.0,0,.98))],mm=44,f=2.8,odak=[(0,10.),(T,7.)],T=T); return p
