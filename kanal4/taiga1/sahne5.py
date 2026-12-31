# sahne5.py : YAKIN CEKIM + KULUBE ICI devam (yokluk, 1961 kisi, 1981, 1988)
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from set_ import *; from canli import _S
_s3=open('/home/user/Filmler/kanal4/taiga1/sahne3.py').read(); exec(compile(_s3[:_s3.index('# ------------------------------------------------ 1978 ici')],'s3','exec'))
_a=_s3.index('def ekmek('); _b=_s3.index('def i3('); exec(compile(_s3[_a:_b],'s3','exec'))
def pencereonu(T,**k):                                            # yakin cekim sahnesi: karanlik kulube, pencere onunde masa
    a=dict(yag=420.,disg=8.,dolgu=34.); a.update(k); oda(T,'eski',**a); masa(.75,1.15,1.35,.85,mat=mm('ymasa',lambda:pbr('ymasa','weathered_brown_planks',1.3,(.52,.40,.30),kir=.5,uv='obj'))); alan((-.45,.25,1.75),(.72,1.05,.78),17,.45,(1,.84,.64)); alan((1.9,.2,1.5),(.72,1.05,.78),5,.5,(.65,.78,1.)); return .765
def l1(T):
    z=pencereonu(T); a=corap_ayakkabi(); a.location=(.62,1.18,z); a.rotation_euler=(0,0,math.radians(28)); b=corap_ayakkabi(); b.location=(.80,1.10,z); b.rotation_euler=(0,0,math.radians(8)); [mesh('bg',*boru(egri([(.62+.02*i,1.16,z+.09),(.60+.05*i,1.02-.02*i,z+.02),(.45+.1*i,.93,z+.006),(.36+.13*i,.98,z+.006)],8),.0035,6),[IP()]) for i in range(3)]
    [mesh('srt',[(x,y,h) for x,y,h in ((-.13,-.014,0),(.13,-.012,0),(.13,.014,.003),(-.13,.012,.004))],[(0,1,2,3)],[HUSI()]).__setattr__('location',(1.02+.02*i,1.02+.035*i,z+.003+.004*i)) for i in range(5)]
    kamera([(0,(.25,.42,z+.42)),(T,(.50,.50,z+.30))],[(0,(.70,1.02,z+.04)),(T,(.72,1.03,z+.05))],mm=46,f=2.,T=T); return .7
def l3(T):
    """pasli tencerenin ICINDEN, delikten yukari bakis"""
    basla('forest_slope',.9,30,arka=1.); m=pbr('pas','rusty_metal_02',3.2,(.80,.62,.50),uv='uv',nor=1.6); n=260;k=150; vs=[];uv=[];fs=[]; R=R_(4); D=[(.55,.34,.15),(1.9,.55,.075),(3.4,.28,.11),(4.6,.62,.06),(5.5,.40,.085),(2.7,.80,.05)]
    for j in range(k+1):
        q=j/k; r=.155*(min(1,q/.14)**.5) if q<.14 else .155+.012*(q-.14); h=0 if q<.10 else (q-.10)*.27
        for i in range(n): a=6.2832*i/n; vs.append((r*math.cos(a),r*math.sin(a),h)); uv.append((a/6.2832*2.,q*1.2))
    for j in range(k):
        for i in range(n):
            a=6.2832*(i+.5)/n; h=((j+.5)/k-.10)*.27; hh=h/.243
            if any(math.hypot((a-A)*.155,(hh-B)*.243)<C*.30*(1+.35*NZ.noise(V((a*9,hh*9,A)))) for A,B,C in D): continue
            if j<21 and math.hypot(vs[j*n+i][0]-.03,vs[j*n+i][1]+.02)<.045*(1+.5*NZ.noise(V((a*4,j*.22,2.)))): continue
            fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    o=mesh('tencere',vs,fs,[m],uv); o.modifiers.new('k','SOLIDIFY').thickness=.0025; gunes(7.,(-.75,.30,-.30),(1,.85,.62),1.); huzme((-.158,.045,.118),(.10,-.05,.015),.018,.030,.9); agaclar(0); [dik((2.6*math.cos(a),2.6*math.sin(a),-1.),R.uniform(6,9),i) for i,a in enumerate((.3,1.3,2.5,3.6,4.7,5.6))]
    kamera([(0,(.085,-.075,.022)),(T,(.055,-.085,.060))],[(0,(-.10,.10,.150)),(T,(-.06,.14,.200))],mm=17,f=11.,odak=[(0,.24)],T=T); return .55
def l4(T):
    z=pencereonu(T); [silindir(x,y,z,r,h,HUS(),don=x*6) for x,y,r,h in ((.45,1.30,.085,.22),(.68,1.36,.06,.14),(.92,1.28,.10,.26),(.60,1.05,.055,.10),(1.18,1.18,.075,.17))]; silindir(.98,.98,z,.060,.085,HUS(),don=2.); kutuk((.60,1.05,z+.02),(.66,1.08,z+.21),.008,TAHTA(),None,3,8)
    kamera([(0,(.10,.35,z+.34)),(T,(.62,.28,z+.26))],[(0,(.70,1.15,z+.08)),(T,(.76,1.15,z+.09))],mm=42,f=2.2,T=T); return .7
def l5(T):
    z=pencereonu(T); kase(.70,1.02,z); patates(1.02,1.10,z+.026,.032,3); patates(1.10,1.00,z+.024,.028,8); model('wooden_spoon',(.42,.92,z+.012),.9,(0,0,40)); [kutu(.98+dx,1.28+dy,z+.04,w,d,.08,TAHTA(),'k',pah=.003) for dx,dy,w,d in ((0,-.06,.18,.010),(0,.06,.18,.010),(-.085,0,.010,.12),(.085,0,.010,.12))]; kutu(.98,1.28,z+.005,.18,.12,.010,TAHTA())
    kamera([(0,(.42,.38,z+.42)),(T,(.62,.55,z+.34))],[(0,(.72,1.02,z+.03)),(T,(.72,1.03,z+.03))],mm=45,f=2.2,T=T); return .7
def l6(T):
    """tuz kristalleri: makro -> kristalin yaninda ucus"""
    basla(None,1.,zemin=(.012,.014,.020)); m=duz('tuz',(.90,.93,.97),.12,Transmission_Weight=.0,Subsurface_Weight=.55,Subsurface_Scale=.004,Specular_IOR_Level=.8); R=R_(2); bpy.ops.mesh.primitive_cube_add(size=1); c=bpy.context.object; bm=c.modifiers.new('b','BEVEL'); bm.width=.045; bm.segments=2; bpy.ops.object.modifier_apply(modifier='b'); c.data.materials.append(m); me=c.data; bpy.data.objects.remove(c)
    for p in me.polygons: p.use_smooth=False
    P=[]; 
    for i in range(620):
        a=R.uniform(0,6.28); d=R.random()**.6*.040; s=R.uniform(.0011,.0026); x,y=d*math.cos(a),d*math.sin(a); h=max(0,.0135*(1-d/.034))*R.uniform(.55,1.); o=ornek(me,x,y,h+s*.5,1.,0); o.scale=(s*R.uniform(.85,1.2),s*R.uniform(.85,1.2),s*R.uniform(.8,1.15)); o.rotation_euler=(R.uniform(-.6,.6),R.uniform(-.6,.6),R.uniform(0,6.28))
    kutu(0,0,-.05,1.,1.,.10,KTAHTA(),'t'); alan((-.10,.13,.11),(0,0,0),.20,.05,(1,.88,.70)); alan((.14,-.02,.05),(0,0,.005),.05,.06,(.55,.72,1.)); alan((.02,.16,.03),(0,0,.006),.085,.04,(1,1,1))
    for i in range(16): o=ornek(me,0,0,0,1.,0); s=R.uniform(.0014,.0022); o.scale=(s,)*3; x,y=R.uniform(-.012,.012),R.uniform(-.010,.010); t0=R.uniform(0,T*.75); kf(o,'location',[(t0,(x,y,.075)),(t0+.5,(x*1.2,y*1.2,.0125))],'LINEAR'); o.rotation_euler=(R.random()*3,R.random()*3,0); kf(o,'rotation_euler',[(t0,(0,0,0)),(t0+.5,(5,4,2))],'LINEAR')
    kamera([(0,(-.055,-.085,.050)),(T*.55,(-.022,-.056,.029)),(T,(.012,-.043,.0225))],[(0,(0,0,.006)),(T,(.002,-.004,.0105))],mm=60,f=70.,T=T,sars=.6); return .6
def l8(T):
    """kapi acilir: bahce bembeyaz (haziran kari)"""
    basla(None,1.,zemin=(.55,.62,.72)); wd=KTAHTA(); kr=mm('krk',lambda:duz('krk',(.02,.016,.013),1.)); [kutu(*q,kr) for q in ((0,-1.6,2.45,4,3.4,.05),(-1.9,-1.6,1.1,.05,3.4,2.8),(1.9,-1.6,1.1,.05,3.4,2.8),(0,-3.2,1.1,4,.05,2.8),(0,-1.6,-.03,4,3.4,.06))]; [kutu(x,0,1.2,1.35,.14,2.5,wd,'dv') for x in (-1.2,1.2)]; kutu(0,0,2.2,1.2,.14,.55,wd); [kutu(x,.0,.98,.09,.2,1.96,TAHTA()) for x in (-.55,.55)]
    e=bpy.data.objects.new('m',None); bpy.context.scene.collection.objects.link(e); e.location=(-.51,.03,0)
    for i in range(5): q=kutu(.10+.205*i,0,.97,.20,.045,1.92,wd,'kp',pah=.006); q.parent=e
    [kutu(.51,-.035,h,.98,.03,.10,wd,'kb').__setattr__('parent',e) for h in (.45,1.5)]; kf(e,'rotation_euler',[(0,(0,0,math.radians(3))),(1.1,(0,0,math.radians(3))),(3.3,(0,0,math.radians(102)))])
    zf=lambda x,y:-.12+.10*max(0,y-1)*.6+.08*nz(x,y,.5,1)+(.05*math.cos(6.28*y/.72) if y>1.6 and abs(x)<9 else 0); t=mm('toprak',topm); kar_ort(t,.10,.42,5.); arazi(zf,(-14,14,.12,34),.16,t); mk=yaprak_mal('buz',(.060,.085,.030),kar=.5,yari=.15); F=[fide_mesh(i,.30,8,mk) for i in range(4)]; R=R_(3)
    for r in range(3,26):
        for i in range(40): x=-8+.41*i+R.uniform(-.06,.06); y=.72*r+R.uniform(-.05,.05); ornek(R.choice(F),x,y,zf(x,y)-.02,R.uniform(.7,1.1),R.uniform(0,6.28))
    agaclar(.6); orman(zf,(-20,20,20,40),70,boy=(10,19),tohum=4); gunes(1.4,(.5,-.6,-.42),(.95,.95,1.),4.); g=adam('kiz1',.62,-.95,190,0); oynat(g,T,nefes(1))
    kamera([(0,(-.35,-2.7,1.42)),(T,(-.12,-1.75,1.38))],[(0,(.12,2,1.02)),(T,(.10,3,.86))],mm=30,f=3.5,odak=[(0,3.),(2.6,7.),(T,7.)],T=T); return .15
def d2(T):
    z=pencereonu(T,yag=300.,disg=5.); nokta2(-.4,.2,1.35,9,(1,.52,.2),.1); s=kase(0,0,0); p=patates(0,0,0,.034,4); p.parent=s; p.location=(.0,.0,.042); kf(s,'location',[(0,(.50,.94,z)),(.5,(.50,.94,z)),(2.6,(.86,1.10,z)),(T,(.86,1.10,z))]); g=adam('ogul2',1.35,1.75,-18,.05); oynat(g,T,nefes(1.)); g=adam('akulina',-.35,1.25,55,0); oynat(g,T,nefes(2.))
    kamera([(0,(.42,.12,z+.36)),(T,(.62,.22,z+.30))],[(0,(.62,1.05,z+.09)),(T,(.72,1.08,z+.10))],mm=36,f=2.,odak=[(0,.92)],T=T); return .7
def d5(T):
    """kabugu soyulmus hus govdesi, kabuk seridi kivrilir"""
    basla('snowy_forest',.55,40,arka=.8); m=hus('hus'); ic=mm('icag',lambda:hus('icag',True,.7)); n=200; k=260; vs=[(.16*math.cos(6.2832*i/n)*(1+.02*nz(i*.09,j*.03,1.)),.16*math.sin(6.2832*i/n),-.6+j*2./260) for j in range(k+1) for i in range(n)]; fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k) for i in range(n)]
    mesh('gv',vs,fs,[ic]); N,L=nodlar(m); at=N('ShaderNodeAttribute'); at.attribute_name='sinir'; tc=N('ShaderNodeTexCoord'); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=55.; no.inputs['Detail'].default_value=6.; L(tc.outputs['Object'],no.inputs['Vector']); m1=N('ShaderNodeMath'); m1.operation='MULTIPLY_ADD'; m1.inputs[1].default_value=.09; m1.inputs[2].default_value=-.045; L(no.outputs[0],m1.inputs[0]); ad=N('ShaderNodeMath'); L(at.outputs['Fac'],ad.inputs[0]); L(m1.outputs[0],ad.inputs[1]); gt=N('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=0.; L(ad.outputs[0],gt.inputs[0]); L(gt.outputs[0],bs(m).inputs['Alpha'])
    o=mesh('kbk',[(x*1.022,y*1.022,z) for x,y,z in vs],fs,[m]); w=[]
    for j in range(k+1):
        for i in range(n): a=6.2832*i/n; h=j/k; w.append(-min(.62+.20*math.sin(h*7+1)-abs(a-4.55+.12*math.sin(h*9)),(h-.22)*8,(.80+.05*math.sin(i*.3)*.4-h)*8))
    o.data.attributes.new('sinir','FLOAT','POINT').data.foreach_set('value',np.array(w,np.float32))
    def S(u):
        o=[]; ac=.25+.9*u
        for j in range(41):
            q=j/40; r=.055+.10*q; a=ac*7.*(1-q)**1.2
            for i in range(9): w=(i/8-.5)*.13; o.append((w+.03*q,-.168-.055*math.sin(a)*(1-q)-.02*(1-q)*ac,.62-.60*q*(1-.25*u)+.055*(1-math.cos(a))*(1-q)*0+.05*u*math.sin(a)*(1-q)))
        return np.array(o,np.float32)
    F=[(j*9+i,j*9+i+1,(j+1)*9+i+1,(j+1)*9+i) for j in range(40) for i in range(8)]; o=mesh('serit',S(0),F,[HUSI()]); o.modifiers.new('k','SOLIDIFY').thickness=.004; anahtar(o,S,6,T); agaclar(.5); yer(lambda x,y:-.7+.2*nz(x,y,.3),kar_mal()); orman(lambda x,y:-.7,(-14,14,3.5,30),60,boy=(9,16),tohum=3); gunes(1.4,(.6,.5,-.42),(1.,.88,.74),2.)
    kamera([(0,(-.42,-.86,.42)),(T,(-.24,-.72,.30))],[(0,(0,-.1,.30)),(T,(0,-.1,.22))],mm=42,f=2.4,T=T); return .5
def kutucuk(x,y,z,w=.20,d=.13,h=.09,mat=None,kapak=None):
    m=mat or TAHTA(); [kutu(x+dx,y+dy,z+h/2,a,b,h,m,'k',pah=.003) for dx,dy,a,b in ((0,-d/2,w,.011),(0,d/2,w,.011),(-w/2,0,.011,d),(w/2,0,.011,d))]; kutu(x,y,z+.005,w,d,.010,m)
    if kapak is not None: q=kutu(x,y+d*.5+.035,z+h*.55,w*1.04,.012,d*1.04,m,'kpk',pah=.003); q.rotation_euler=(math.radians(-14),0,0)
def d6(T):
    z=pencereonu(T,yag=330.,disg=6.); kutucuk(.70,1.05,z,.26,.17,.10,None,1); R=R_(4); tm=tane_mesh(); [ornek(tm,.70+R.uniform(-.1,.1),1.05+R.uniform(-.06,.06),z+.0125,R.uniform(.6,.9),R.uniform(0,6.28),(1.57,0)).__setattr__('hide_render',True) for i in range(0)]; toz_=mm('kepek',lambda:duz('kepek',(.38,.29,.18),.9)); v,f=kure(.0013,6,4); me=mesh('kp',v,f,[toz_]).data; bpy.data.objects.remove(bpy.data.objects['kp'])
    for i in range(90): ornek(me,.70+R.uniform(-.12,.12),1.05+R.uniform(-.075,.075),z+.0115,R.uniform(.3,1.1),0)
    kamera([(0,(.35,.55,z+.46)),(T*.6,(.55,.74,z+.36)),(T,(.62,.84,z+.30))],[(0,(.70,1.05,z+.03)),(T,(.70,1.05,z+.015))],mm=42,f=2.4,T=T); return .7
def d10(T):
    z=pencereonu(T); kisa_kumas(.70,1.02,z+.003,.34,.30,KETEN(),5,kir=.006,rot=12,bol=90); tm=tane_mesh(.0095,.0021); R=R_(18); P=[]
    while len(P)<18:
        a,b=R.uniform(-.060,.060),R.uniform(-.034,.034)
        if all(math.hypot(a-c,b-d)>.0125 for c,d in P): P.append((a,b))
    for i,(a,b) in enumerate(P):
        o=ornek(tm,.70+a,1.02+b,z+.020,1.,0); o.rotation_euler=(1.57,0,R.uniform(0,6.28)); t0=.1+i*.085; x,y=.70+a,1.02+b; r=tuple(o.rotation_euler); kf(o,'location',[(t0,(x,y,z+.16)),(t0+.22,(x,y,z+.0095)),(t0+.28,(x,y,z+.0125)),(t0+.34,(x,y,z+.0095))],'LINEAR'); kf(o,'rotation_euler',[(t0,(r[0]+3,2.,r[2]-2)),(t0+.22,r)],'LINEAR')
    kamera([(0,(.60,.80,z+.20)),(T,(.655,.865,z+.145))],[(0,(.70,1.02,z+.015)),(T,(.70,1.02,z+.015))],mm=58,f=3.2,T=T,sars=.7); return .75
def d11(T):
    """bohca + kutu, tavandan ipte asili"""
    oda(T,'eski',yag=420.,disg=8.,dolgu=95.); dekor(5); e=bpy.data.objects.new('as',None); bpy.context.scene.collection.objects.link(e); a=set(bpy.data.objects); kutucuk(0,0,-.10,.19,.13,.085,None,None); kutu(0,0,-.010,.205,.145,.011,TAHTA(),'kp',pah=.003)
    for s in (-1,1): P,F=boru([(s*.05,-.075,-.11),(s*.05,-.077,-.002),(s*.05,.077,-.002),(s*.05,.075,-.11),(s*.05,-.075,-.11)],.0035,6); mesh('ip',P,F,[IP()]); P,F=boru([(s*.05,0,-.002),(0,0,.16)],.0032,6); mesh('ip',P,F,[IP()])
    P,F=boru([(0,0,.16),(0,0,.95)],.0042,6); mesh('ip',P,F,[IP()])
    for o in set(bpy.data.objects)-a: 
        if o.parent is None: o.parent=e
    for fr in range(int(T*RF)+3): t=fr/RF; e.location=(.35+.02*_S(1.1*t),.75,1.30); e.rotation_euler=(.03*_S(1.3*t),.04*_S(1.1*t),.5*_S(.33*t)); e.keyframe_insert('location',frame=fr); e.keyframe_insert('rotation_euler',frame=fr)
    dogrusal(e); g=adam('ag_bak',-.55,1.05,58,0); oynat(g,T,nefes(1)); huzme((1.12,2.0,1.22),(.1,-.6,.55),.17,.46,.22)
    kamera([(0,(.95,-.75,1.02)),(T*.5,(.55,-.55,1.12)),(T,(.15,-.35,1.30))],[(0,(.30,.75,1.28)),(T,(.32,.75,1.26))],mm=38,f=2.2,odak=[(0,1.6),(T,1.12)],T=T); return .8
