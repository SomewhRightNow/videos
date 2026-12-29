# blender -b --python sahne.py -- <cekim> <sure> [tek t1,t2]      cekimler: sahne.py (dis/kaya/harita) + sahne2.py + sahne3.py
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); from motor import *
A=sys.argv[sys.argv.index('--')+1:]; ad,T=A[0],float(A[1]); TEK=[float(x) for x in A[2].split(',')] if len(A)>2 else None
KES=(12.75,23.); Y0=lambda n='ayakta',**k:kisi(n,(0.,-4.35,9.03),0,**k)
def bitir(poz=0.,S=6,**k): ciz(ad,T,S=S,poz=poz,tek=TEK,**k)
def cam(yol,bak,mm=34,f=None,sars=.6,**k): return kamera(yol,bak,mm=mm,f=f,sars=sars,T=T,tohum=sum(map(ord,ad))%7,**k)
# --- KANCA
def a1(): firtina(kesik=KES); Y0(); cam([(0,(.9,-10.6,11.1)),(.8,(.95,-11.2,11.2)),(T,(2.,-30.,16.4))],[(0,(-.1,-4.4,10.7)),(.8,(-.1,-4.4,10.8)),(T,(-2.,0,15.))]); bitir(.35)
def a2():                                                       # adamin arkasindan: helikopter ve gunisigi
    firtina(oda=False,dalga=False); kisi('ayakta',(.05,-3.7,9.03),0); h=helikopter((-7.4,-47,14.5),122,T,1.12); h.keyframe_insert('location',frame=0); h.location=(-5.2,-42,13.9); h.keyframe_insert('location',frame=T*RF); alan((1.5,-.9,11.7),(-1.4,-3.2,10.6),13,.5,(1,.66,.36)); alan((-1.6,-1.,11.6),(1.2,-3.2,10.4),7,.5,(1,.66,.36)); alan((0,-60,40),(0,-4,10),60000,20,(.8,.9,1.)); cam([(0,(.55,-.6,10.9)),(T,(.3,-1.5,10.85))],[(0,(-.6,-20,11.8)),(T,(-.9,-20,12.))],mm=30); bitir(.9)
def a3(): firtina(H=21,dy=10.); cam([(0,(15.5,-5.,8.5)),(T,(17.,4.,11.))],[(0,(1.,5,13)),(T,(-3.,11,17))],mm=22); bitir(.5)
def a4(): firtina(kesik=None); Y0(); cam([(0,(2.,-13.,20.)),(T,(1.5,-13.5,58.))],[(0,(0.,-3.5,10.)),(T,(0,.5,12.))],mm=30); bitir(.35)
def a8(): firtina(kesik=None,H=17); Y0(); cam([(0,(-21,-24,8.)),(T,(-7,-31,9.5))],[(0,(0,0,17.)),(T,(0,0,19.))],mm=27); bitir(.35)
def oda_duvar(n,m,dx=2.6,dy=2.3):                               # posterli sayisiz duvar
    pm=duz('pst',(1,1,1),.35); nt=pm.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load('/dev/shm/door/k/poster.png'); nt.links.new(t.outputs[0],bs(pm).inputs['Base Color']); ce=duz('cer',(.03,.025,.02),.35)
    P=mesh('poster',[(-.38,0,-.5),(.38,0,-.5),(.38,0,.5),(-.38,0,.5)],[(0,1,2,3)],[pm],[(0,0),(1,0),(1,1),(0,1)],smooth=False); C=[kutu(0,.0,z,.84,.05,.045,ce) for z in (-.52,.52)]+[kutu(x,0,0,.045,.05,1.08,ce) for x in (-.4,.4)]
    for o in C: o.parent=P
    return P,C
def a6():                                                       # tek poster -> geri cekil: sonsuz oda
    basla(None); gok(guc=.05); P,C=oda_duvar(0,0); s=bpy.context.scene.collection.objects; R=random.Random(4); du=[pbr(f'dv{i}','concrete_floor_worn_001',.25,t,nor=.3,uv='obj',puruz=.9) for i,t in enumerate(((1.9,1.5,1.1),(1.0,1.35,1.5),(1.7,1.1,.95),(1.15,1.4,1.0)))]; ks=pbr('ks','dark_paneled_wood',.5,(1.5,1.1,.8),uv='obj')
    for i in range(-11,12):
        for j in range(-6,9):
            x,z=i*2.7,j*2.5; q=kutu(x,.12,z,2.6,.1,2.4,R.choice(du)); kutu(x,-.45,z-1.22,2.7,1.2,.09,ks); kutu(x+1.35,-.45,z,.09,1.2,2.5,ks)
            if (i,j)!=(0,0):
                p=P.copy(); s.link(p); p.location=(x+R.uniform(-.25,.25),0.03,z+.1)
                for c in C: c2=c.copy(); s.link(c2); c2.parent=p
            if abs(i)<7 and -4<j<6 : l=nokta(x+R.uniform(-.6,.6),-.75,z+.95,R.uniform(16,40),R.choice([(1,.62,.32),(1,.72,.45),(.75,.85,1.)]),.12)
    P.location=(0,.03,.1); cam([(0,(.05,-1.7,.1)),(1.6,(.1,-2.2,.15)),(T,(1.5,-21.,3.2))],[(0,(0,0,.1)),(1.6,(0,0,.1)),(T,(.4,0,1.2))],mm=35); bitir(1.25)
def a7():                                                       # merdivenden kapiya inis: neden acsin?
    firtina(oda=True,dalga=False,kapi_ac=0.,merd=True); [setattr(o.data,'energy',o.data.energy*.32) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT' and o.location.z<12]; koy('Lantern_01',.95,-1.9,9.03,.42); mesh('tzem',[(2.78*math.cos(2*math.pi*k/48),2.78*math.sin(2*math.pi*k/48),9.036) for k in range(48)],[tuple(range(48))],[pbr('tzm','medieval_blocks_05',.42,(1.15,1.0,.82),nor=1.4,uv='obj',puruz=.45)]); koy('Barrel_01',-1.75,-1.55,9.03,.95); koy('Barrel_01',-1.15,-2.15,9.03,.70); nokta(.95,-1.9,9.35,28,(1,.5,.2),.06); mentese([(0,0),(T*.72,0),(T*.80,7),(T*.9,3),(T,9)]); cam([(0,(.30,.82,11.62)),(T*.6,(.1,.42,11.0)),(T,(0.,-.7,10.5))],[(0,(-.1,-2.2,9.4)),(T*.6,(0.,-4.5,10.)),(T,(0.,-6.,10.25))],mm=21); bitir(.7)
# --- HARITA (Natural Earth, kamu mali)
LO,LA=-5.1338,48.4225                                           # La Jument
def hx(lo,la): return ((lo-LO)*73.8/10,(la-LA)*111.2/10)
def kirp(P,b):
    for e,s,v in ((0,1,b[0]),(0,-1,b[2]),(1,1,b[1]),(1,-1,b[3])):
        o=[]; n=len(P)
        for i in range(n):
            a,c=P[i],P[(i+1)%n]; ia,ic=s*(a[e]-v)>=0,s*(c[e]-v)>=0
            if ia: o.append(a)
            if ia!=ic: t=(v-a[e])/(c[e]-a[e]); o.append((a[0]+t*(c[0]-a[0]),a[1]+t*(c[1]-a[1])))
        P=o
        if len(P)<3: return []
    return P
def harita(b=(-7.5,46.4,1.8,51.4)):
    cu=bpy.data.curves.new('kara','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=.10; cu.bevel_depth=.012; k=0
    for fn in ('land','isl'):
        for ft in json.load(open(f'/dev/shm/door/hr/{fn}.geojson'))['features']:
            g=ft['geometry']; 
            for po in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
                r=po[0]; xs=[p[0] for p in r]; ys=[p[1] for p in r]
                if max(xs)<b[0] or min(xs)>b[2] or max(ys)<b[1] or min(ys)>b[3]: continue
                q=kirp([tuple(p[:2]) for p in r],b)
                if len(q)<4: continue
                sp=cu.splines.new('POLY'); sp.points.add(len(q)-1); sp.use_cyclic_u=True
                for i,p in enumerate(q): sp.points[i].co=(*hx(*p),0,1)
                k+=1
    m=pbr('karam','seaside_rock',.05,(1.15,1.30,1.05),nor=.7,uv='obj',puruz=.85); cu.materials.append(m); o=bpy.data.objects.new('kara',cu); bpy.context.scene.collection.objects.link(o); o.location.z=.02
    q=bpy.data.materials.new('hsu'); q.use_nodes=True; nt=q.node_tree; b_=bs(q); N=nt.nodes.new; L=nt.links.new; n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3.; n.inputs['Detail'].default_value=10; n.inputs['Roughness'].default_value=.62; tc=N('ShaderNodeTexCoord'); L(tc.outputs['Object'],n.inputs['Vector']); bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.05; bu.inputs['Strength'].default_value=.55; L(n.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b_.inputs['Normal']); b_.inputs['Base Color'].default_value=(.006,.038,.052,1); b_.inputs['Roughness'].default_value=.30; mesh('hdeniz',[(-90,-90,0),(90,-90,0),(90,90,0),(-90,90,0)],[(0,1,2,3)],[q]); print('HARITA',k)
def harita_isik(): basla(None); gok((.004,.008,.014),(.05,.085,.12),.8); yansimasiz(alan((-30,30,30),(0,0,0),11000,14,(.62,.80,1.))); yansimasiz(alan((25,-18,9),(4,0,0),5200,8,(1,.66,.40)))
def fener_ig(x,y,h=.55,g=60.): o=mesh('ig',*kure(.035,12,8)[:2],[parla('igm',(1,.30,.16),g)]); o.location=(x,y,h); v,f=boru([(x,y,0),(x,y,h)],.008,6); mesh('igs',v,f,[parla('igs',(1,.45,.25),2.5)]); nokta(x,y,h+.1,3.,(1,.4,.2),.05); return o
def b1(): harita_isik(); harita(); fener_ig(0,0); cam([(0,(17.,-13.,11.5)),(T*.55,(3.2,-5.6,3.6)),(T,(.9,-2.6,1.15))],[(0,(9.,1.5,0)),(T*.55,(.6,.3,0)),(T,(0,0,.28))],mm=34); bitir(.7)
def yol(u,R,s=0): P=[(-14,-13),(-4.6,-4.),(-2.6,.8),(.5,5.4),(9,9.5),(24,15)]; n=len(P)-1; i=min(int(u*n),n-1); f=u*n-i; g=lambda j:np.array(P[max(0,min(n,j))],float); a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)+np.array(R)
def b3():                                                       # koseden gecen gemiler + 31 batik
    harita_isik(); harita(); R=random.Random(7); m=parla('gm',(1,.86,.62),16.); k=parla('bt',(1,.06,.03),26.); fener_ig(0,0,.4,20.); G=mesh('gemi0',*kure(.045,8,6)[:2],[m]); G.location=(0,0,-5); s=bpy.context.scene.collection.objects
    for i in range(150):
        o=G.copy(); s.link(o); u0=R.random(); of=(R.gauss(0,.75),R.gauss(0,.75)); yn=R.choice((-1,1))
        for f in range(0,int(T*RF)+3,2): p=yol((u0+yn*f/RF*.012)%1,of); o.location=(p[0],p[1],.05); o.keyframe_insert('location',frame=f)
        dogrusal(o)
    B=mesh('bt0',*kure(.075,10,8)[:2],[k]); B.location=(0,0,-5); t0=float(os.environ.get('T31','4.6'))
    for i in range(31):
        o=B.copy(); s.link(o); p=yol(R.uniform(.20,.62),(R.gauss(.8,.55),R.gauss(-.3,.6))); o.location=(p[0],p[1],.07); gos(o,t0+i*.07)
    cam([(0,(2.5,-10.5,9.5)),(T,(-1.8,-7.2,6.6))],[(0,(.2,.4,0)),(T,(-.5,.3,0))],mm=34); bitir(.8)
# --- KAYA
def kaya(z=0.,yar=8.,yuk=4.2,tohum=3):
    from mathutils import noise
    n,m=90,34; vs=[];
    for j in range(m+1):
        u=j/m
        for i in range(n): a=2*math.pi*i/n; r=yar*(1-u**2.6*.72)*(1+.24*noise.fractal(V((math.cos(a)*1.3+tohum,math.sin(a)*1.3,u*1.2)),1.,2.,5)); h=yuk*(u-.55)+.9*noise.fractal(V((math.cos(a)*r*.35,math.sin(a)*r*.35+tohum,u*3)),1.,2.1,5)*u; vs.append((r*math.cos(a),r*math.sin(a)*.8,z+h))
    fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m) for i in range(n)]+[tuple(m*n+i for i in range(n))]; q=pbr('kaya','seaside_rock',.22,(.62,.60,.56),nor=1.6,uv='obj',puruz=.42); o=mesh('kaya',vs,fs,[q]); return o
def acik_deniz(z,olc=1.6,hiz=1.,isik=(16000.,20000.),gg=.9,koyu=(.03,.045,.06),acik=(.22,.30,.36)):
    basla(None); gok(koyu,acik,gg); d=deniz(0.,z=z,olcek=olc,boy=60); hiz and akit(d.modifiers['o'],'time',0.,hiz); yansimasiz(alan((-24,-22,30),(0,0,2),isik[0],12,(.72,.85,1.))); alan((18,30,24),(0,6,2),isik[1],12,(.60,.78,1.)); return d
def b2(): d=acik_deniz(-.6,1.5,1.); d.keyframe_insert('location',frame=0); d.location.z+=3.; d.keyframe_insert('location',frame=int(T*RF*.92)); kaya(0,8,4.); cam([(0,(-14,-18,3.6)),(T,(-7,-21,4.4))],[(0,(0,0,.8)),(T,(0,0,1.4))],mm=34); bitir(.5)
def b5(): acik_deniz(-.2,2.6,1.); kaya(0,8,4.4); cam([(0,(12,-19,2.9)),(T,(5,-20,3.6))],[(0,(0,0,2.)),(T,(0,0,2.6))],mm=30); bitir(.4)
def kucuk_fener(z=1.7):
    b=pbr('btn','concrete_floor_worn_001',.6,(1.1,1.08,1.),nor=.8,uv='obj',puruz=.8); L=[halka([(1.5,z-1),(1.35,z+1),(1.15,z+5.2),(1.4,z+5.3),(1.4,z+5.55)],20,0,b,'kf',smooth=False),halka([(.5,z+5.55),(.5,z+5.8)],12,0,duz('kfm',(.05,.05,.05),.4,Metallic=.8),'kf2')]; q=mesh('kfl',*kure(.32,14,10)[:2],[parla('kfl',(1,.75,.42),40.)]); q.location=(0,0,z+6.1); l=nokta(0,0,z+6.2,900,(1,.72,.40),.25); return L+[q,l]
def b6(): acik_deniz(-.2,1.7,1.,(9000.,12000.),.55); kaya(0,8,4.4); kucuk_fener(); cam([(0,(-13,-17,4.4)),(T,(-8.5,-14,5.))],[(0,(0,0,4.)),(T,(0,0,4.6))],mm=32); bitir(.5)
def b7():                                                       # kucuk kule yok olur, kaya kalir
    acik_deniz(-.2,1.9,1.,(9000.,12000.),.5); kaya(0,8,4.4); t0=float(os.environ.get('T0','2.4'))
    for o in kucuk_fener():
        for t,s in ((0,1.),(t0,1.),(t0+.7,.001)): o.scale=(1,1,s) if o.type=='MESH' else (1,1,1); o.keyframe_insert('scale',frame=round(t*RF)); 
        gos_=[(0,False),(t0+.62,True)]
        for t,v in gos_: o.hide_render=v; o.keyframe_insert('hide_render',frame=round(t*RF))
    cam([(0,(9,-16,5.)),(T,(13,-19,5.6))],[(0,(0,0,4.4)),(T,(0,0,2.4))],mm=32); bitir(.5)
def gemi(isik=True):                                            # 1890'larin buharlisi (genel bicim, ~110 m) olcek 1/10
    s=bpy.context.scene.collection.objects; e=bpy.data.objects.new('gemi',None); s.link(e); n,m=60,14; vs=[]
    for i in range(n+1):
        u=i/n*2-1; w=.62*max(0,1-abs(u)**3.2)**.55*(1 if u<0 else 1); yk=.62+.16*u*u
        for j in range(m+1): a=math.pi*j/m; vs.append((u*5.55+(.15*(1-math.sin(a)) if u>.95 else 0),w*math.cos(a)*(1-.10*math.sin(a)),yk-(yk+.55)*math.sin(a)**.7))
    fs=[(i*(m+1)+j,i*(m+1)+j+1,(i+1)*(m+1)+j+1,(i+1)*(m+1)+j) for i in range(n) for j in range(m)]; g=duz('govdem',(.025,.028,.032),.45); L=[mesh('gv',vs,fs,[g])]; w=duz('ust',(.42,.38,.30),.6); k=duz('baca',(.10,.02,.015),.5); d=duz('gvt',(.16,.11,.07),.7); P=parla('pen',(1,.62,.26),9.)
    L+=[kutu(0,0,.60,9.6,1.10,.05,d),kutu(.2,0,.80,4.4,.86,.36,w),kutu(.2,0,1.04,3.6,.72,.12,w),kutu(1.5,0,1.24,.7,.66,.26,w),kutu(-4.2,0,.74,1.3,.7,.24,w),kutu(4.1,0,.76,1.1,.7,.26,w)]; o=halka([(.24,.9),(.23,2.35)],20,0,k,'bc'); L.append(o); L.append(halka([(.245,2.2),(.24,2.4)],20,0,duz('sy',(.01,.01,.01),.6),'bcs'))
    for x,h in ((3.4,3.7),(-1.9,3.6),(-3.6,3.2)): v,f=boru([(x,0,.6),(x-.12,0,h)],.03,8); L.append(mesh('dir',v,f,[d]))
    for x,y in ((3.4,3.6),(-1.9,-3.5)):
        for sx in (-.5,.5): v,f=boru([(x,sx,.62),(x-.1,0,3.3)],.006,4); L.append(mesh('hal',v,f,[g]))
    for i in range(44):
        for sy in (-1,1): u=-.86+i*.04; yw=.62*max(0,1-abs(u)**3.2)**.55*.985; q=mesh('p',*kure(.026,8,6)[:2],[P]); q.location=(u*5.55,sy*yw*1.0,.36); L.append(q)
    for i in range(18): q=kutu(-1.75+i*.23,-.435,.82,.07,.02,.09,P); L.append(q); q=kutu(-1.75+i*.23,.435,.82,.07,.02,.09,P); L.append(q)
    for o in L: o.parent=e
    return e
def b4():                                                       # sis, gece, haziran: gemi kayaya oturur ve batar
    basla(None); gok((.010,.016,.022),(.035,.050,.062),.8); d=deniz(0.,z=0.,olcek=.16,boy=40); akit(d.modifiers['o'],'time',0.,.7); e=gemi(); t1=float(os.environ.get('T1','4.2')); t2=float(os.environ.get('T2','8.6'))
    for t,x,z,ry,rx in ((0,-3.6,0,0,0),(t1,0,0,0,0),(t1+.35,.35,.05,-2.2,1.5),(t2-1.2,.5,-.12,3.,5.),(t2+.8,.9,-.9,9.,12.),(T,1.5,-3.4,20.,22.)): e.location=(x,0,z); e.rotation_euler=(math.radians(rx),math.radians(ry),0); e.keyframe_insert('location',frame=t*RF); e.keyframe_insert('rotation_euler',frame=t*RF)
    p=bpy.data.materials['pen']; b=bs(p); 
    for t,v in ((0,9.),(t2-.6,9.),(t2-.45,2.),(t2-.3,8.),(t2+1.3,7.),(t2+1.45,0.)): b.inputs['Emission Strength'].default_value=v; b.inputs['Emission Strength'].keyframe_insert('default_value',frame=t*RF)
    yansimasiz(alan((-14,16,12),(0,0,1),2600,9,(.55,.70,.85))); yansimasiz(nokta(1.8,-1.6,1.3,26,(1,.6,.3),.3)); cam([(0,(-3.2,-11.5,1.7)),(T,(2.2,-9.8,2.1))],[(0,(-1.6,0,1.2)),(T,(1.2,0,.7))],mm=32); bitir(1.1)
if __name__=='__main__':
    if ad not in globals():
        exec(open('/home/user/Filmler/kanal4/door1/sahne4.py').read())
        if ad not in globals(): exec(open('/home/user/Filmler/kanal4/door1/sahne4.py').read())
    if ad not in globals(): exec(open('/home/user/Filmler/kanal4/door1/sahne5.py').read())
    if ad in ('b1','b3'): exec(open('/home/user/Filmler/kanal4/door1/sahne6.py').read())
    globals()[ad]()
