# sahne3.py : KULUBE ICLERI (1978 karanlik kulube 'eski', bugunku ev 'yeni')
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from set_ import *; from canli import _S
def oda(T,tur='eski',W=5.,D=4.2,H=2.05,pen=((.9,1.32,1.02,1.32),),kapi=None,dis=(1.,.92,.80),disg=9.,ort=(.030,.025,.022),on=True,sag=True,sol=True,arka=True,tavan=True,yag=26.,dolgu=60.,zem=True):
    """x: -W/2..W/2, y: -D/2 (on, kamera tarafi) .. D/2 (arka duvar, pencereli). pen: arka duvarda (x0,x1,z0,z1)"""
    basla(None,1.,zemin=ort); es=tur=='eski'; wd=odun_mal('icd',(.20,.155,.125) if es else (.66,.50,.36)); uc=odun_mal('icu',(.35,.28,.2)); r=.13; S=int(H/(2*r*.93))+1; B=list(pen)
    if arka: duvar('x',D/2,-W/2-.1,W/2+.1,r,S,wd,uc,B,0,1)
    if on: duvar('x',-D/2,-W/2-.1,W/2+.1,r,S,wd,uc,[kapi] if kapi else (),0,2)
    if sol: duvar('y',-W/2,-D/2-.1,D/2+.1,r,S,wd,uc,(),0,3,.5)
    if sag: duvar('y',W/2,-D/2-.1,D/2+.1,r,S,wd,uc,(),0,4,.5)
    if zem:
        z=odun_mal('zem',(.36,.29,.23) if es else (.62,.50,.38),'weathered_brown_planks',.8); n=int(W/.22)
        for i in range(n): q=kutu(-W/2+(i+.5)*W/n,0,-.02,W/n*.985,D,.05,z,'zt',pah=.006); q.location.z+=R_(i).uniform(-.004,.004)
    if tavan:
        t=odun_mal('tav',(.17,.13,.11) if es else (.5,.38,.28),'weathered_brown_planks',.7); kutu(0,0,H+.06,W+.2,D+.2,.05,t); [kutuk((-W/2+W*(i+.5)/4,-D/2,H-.02),(-W/2+W*(i+.5)/4,D/2,H-.02),.075,wd,None,40+i) for i in range(4)]
    fr=odun_mal('cer',(.30,.24,.19) if es else (.7,.55,.4),'weathered_brown_planks',1.)
    for a,b,c,d in pen:
        for zz in (c-.02,d+.02): kutu((a+b)/2,D/2-.10,zz,b-a+.12,.10,.045,fr)
        for x in (a-.02,b+.02): kutu(x,D/2-.10,(c+d)/2,.045,.10,d-c+.1,fr)
        if b-a>.5: kutu((a+b)/2,D/2-.05,(c+d)/2,.03,.05,d-c,fr); kutu((a+b)/2,D/2-.05,c+(d-c)*.6,b-a,.05,.026,fr)
        if dis:
            m=parla('gok',dis,disg); q=kutu((a+b)/2,D/2+.55,(c+d)/2+.15,(b-a)*3.2,.02,(d-c)*3.2,m,'gok'); m.cycles.emission_sampling='FRONT_BACK' if hasattr(m,'cycles') else None
            alan(((a+b)/2+.25,D/2+.50,(c+d)/2+.42),((a+b)/2-.35,-D/2,.2),yag,max(.35,(b-a)*1.1),dis)
    kr=mm('krk',lambda:duz('krk',(.02,.016,.013),1.))          # duvarlarin arkasi kapali (kutuk aralarindan isik sizmasin)
    for x in ((-W/2-.13,) if sol else ())+((W/2+.13,) if sag else ()): kutu(x,0,H/2,.05,D+.4,H+.5,kr)
    if on and not kapi: kutu(0,-D/2-.13,H/2,W+.4,.05,H+.5,kr)
    if arka:
        X=[-W/2-.2]+[v for a,b,c,d in sorted(pen) for v in (a,b)]+[W/2+.2]
        for i in range(0,len(X),2): kutu((X[i]+X[i+1])/2,D/2+.13,H/2,X[i+1]-X[i],.05,H+.5,kr)
        for a,b,c,d in pen: kutu((a+b)/2,D/2+.13,(c-.25)/2,b-a+.02,.05,c+.25,kr); kutu((a+b)/2,D/2+.13,(d+H+.25)/2,b-a+.02,.05,H+.25-d,kr)
    if kapi:                                                     # kapi duvarinin arkasi kapali (kutuk aralarindan isik sizmasin)
        a,b,c,d=kapi; kr=mm('krk',lambda:duz('krk',(.02,.016,.013),1.)); [kutu(*q,kr) for q in ((0,-D/2-.12,(d+H+.3)/2,W+.4,.05,H+.3-d),((-W/2-.2+a)/2,-D/2-.12,d/2,a+W/2+.2,.05,d),((W/2+.2+b)/2,-D/2-.12,d/2,W/2+.2-b,.05,d))]
        [kutu(x,-D/2,d/2,.09,.26,d+.08,fr) for x in (a-.03,b+.03)]; kutu((a+b)/2,-D/2,d+.03,b-a+.2,.26,.09,fr)
    if dolgu: alan((-.6,-D/2+.3,H-.12),(.1,.9,.5),dolgu,1.7,(.80,.84,1.)); alan((W/2-.3,-D/2+.4,H-.2),(-.6,1.,.6),dolgu*.35,.8,(1,.72,.5))
    return dict(wd=wd,fr=fr)
def huzme(a,b,r0,r1,guc=.05,renk=(1,.92,.78)):
    """gorunen isik huzmesi: tek yumusak kenarli saydam isiyan koni (hacim yok: hizli, gurultusuz); boyunca soner"""
    vs=[];uv=[];n=64;K_=16; A,B_=V(a),V(b); d=(B_-A).normalized(); u=d.orthogonal().normalized(); w=d.cross(u)
    for j in range(K_+1):
        q=j/K_; c=A.lerp(B_,q); rr=r0+(r1-r0)*q
        for i in range(n): vs.append(tuple(c+u*rr*math.cos(6.2832*i/n)+w*rr*math.sin(6.2832*i/n))); uv.append((i/n,q))
    fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(K_) for i in range(n)]; m=duz('hz',(0,0,0),1.); N,L=nodlar(m); out=next(x for x in m.node_tree.nodes if x.type=='OUTPUT_MATERIAL'); e=N('ShaderNodeEmission'); e.inputs[0].default_value=(*renk,1); t=N('ShaderNodeBsdfTransparent'); ad=N('ShaderNodeAddShader')
    def f(op,x,y=None):
        q=N('ShaderNodeMath'); q.operation=op
        for i,v_ in enumerate((x,y)):
            if v_ is None: continue
            if isinstance(v_,(int,float)): q.inputs[i].default_value=v_
            else: L(v_,q.inputs[i])
        return q.outputs[0]
    g=N('ShaderNodeNewGeometry'); dt=N('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L(g.outputs['Normal'],dt.inputs[0]); L(g.outputs['Incoming'],dt.inputs[1]); fc=f('POWER',f('ABSOLUTE',dt.outputs['Value']),2.6); uvn=N('ShaderNodeUVMap'); uvn.uv_map='uv'; sp=N('ShaderNodeSeparateXYZ'); L(uvn.outputs[0],sp.inputs[0]); so=f('POWER',f('SUBTRACT',1.,sp.outputs[1]),.8)
    tc=N('ShaderNodeTexCoord'); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.6; no.inputs['Detail'].default_value=3; L(tc.outputs['Object'],no.inputs['Vector']); L(f('MULTIPLY',f('MULTIPLY',fc,so),f('MULTIPLY',f('ADD',.35,no.outputs[0]),guc*.42)),e.inputs[1]); L(e.outputs[0],ad.inputs[0]); L(t.outputs[0],ad.inputs[1]); L(ad.outputs[0],out.inputs[0]); o=mesh('hz',vs,fs,[m],uv); o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; m.cycles.emission_sampling='NONE'
def masa(x,y,w=1.05,d=.66,h=.74,mat=None,rot=0):
    m=mat or KTAHTA()
    def f():
        for i in range(4): kutu(0,-d/2+d*(i+.5)/4,h,w,d/4*.985,.045,m,'mt',pah=.008)
        for a in (-1,1):
            for b in (-1,1): kutu(a*(w/2-.09),b*(d/2-.08),h/2-.02,.07,.07,h-.03,m,'ma')
        for a in (-1,1): kutu(a*(w/2-.09),0,h-.08,.05,d-.12,.08,m,'mk')
    return grup(f,(x,y,0),rot)
def sedir(x,y,w,d=.55,h=.44,mat=None):
    m=mat or KTAHTA(); kutu(x,y,h,w,d,.05,m,'sd',pah=.01); [kutu(x+a*(w/2-.1),y,h/2,.09,d*.9,h,m) for a in (-1,1)]
def ikona(x,y,z,rot=0.,en=.20):
    """kose ikonu: karartilmis ahsap levha + sicak altin zemin, koyu figur lekesi (gercek ikon kopyasi yok)"""
    def f():
        kutu(0,0,0,en,.022,en*1.28,mm('ik0',lambda:pbr('ik0','weathered_brown_planks',2.5,(.30,.20,.14),uv='obj',kir=.6)),'ik',pah=.004); kutu(0,-.012,0,en*.80,.004,en*1.06,mm('ik1',lambda:eskialtin()),'ik1'); v,g=kure(1,28,18); k=mm('ik2',lambda:duz('ik2',(.030,.012,.009),.75)); V_=[]
        for a,b,c in v: w=1.-.45*max(0,c)**1.5; V_.append((a*en*.27*w,-.0145+b*.0014,-en*.33+c*en*.40))
        mesh('fg',[(p[0],p[1],max(p[2],-en*.52)) for p in V_],g,[k]); mesh('fg',[(a*en*.095,-.0150+b*.0016,en*.155+c*en*.125) for a,b,c in v],g,[k]); mesh('yz',[(a*en*.050,-.0165+b*.001,en*.15+c*en*.075) for a,b,c in v],g,[mm('ik3',lambda:duz('ik3',(.10,.050,.025),.7))]); P,F=boru([(en*.19*math.cos(t),-.0145,en*.16+en*.19*math.sin(t)) for t in np.linspace(0,6.2832,40)],.0011,6); mesh('hl',P,F,[mm('ik4',lambda:duz('ik4',(.40,.22,.06),.4,Metallic=1.))])
    return grup(f,(x,y,z),rot)
def eskialtin():
    m=duz('ik1',(.26,.14,.045),.55,Metallic=.55); b=bs(m); N,L=nodlar(m); tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=22; n.inputs['Detail'].default_value=8; L(tc.outputs['Object'],n.inputs['Vector']); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.36; e[0].color=(.022,.012,.007,1); e[1].position=.66; e[1].color=(.30,.165,.05,1); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); return m
def kitap(x,y,z,rot=0.,acik=True,s=1.):
    """kalin eski el yazmasi"""
    def f():
        kg=mm('kagit',kagitm); d=mm('derik',lambda:pbr('derik','brown_leather',4.,(.42,.30,.22),uv='obj',kir=.4)); n=26
        if acik:
            for sg in (-1,1):
                vs=[];fs=[];uv=[]
                for j in range(2):
                    for i in range(n+1): u=i/n; X=sg*(.004+.165*u); Z=.030*math.sin(min(1,u*2.4)*1.57)*(1-u*.55)+.006; vs.append((X,-.12+.24*j,Z)); uv.append((u if sg>0 else 1-u,j))
                fs=[(i,i+1,n+2+i,n+1+i)[::sg] for i in range(n)]; mesh('syf',vs,fs,[mm('yazim',yazim)],uv)
                P=[(X,Y,Z) for (X,Y,Z) in vs[:n+1]]; mesh('knr',P+[(a,b,.004) for a,b,_ in P],[(i,i+1,n+2+i,n+1+i) for i in range(n)],[kg]); kutu(sg*.088,0,.002,.182,.262,.006,d,'kap',pah=.002)
        else: kutu(0,0,.035,.19,.25,.056,kg,'blok'); [kutu(0,0,z_,.20,.262,.007,d,'kap',pah=.002) for z_ in (.004,.066)]; kutu(-.099,0,.035,.008,.262,.066,d,'sirt')
    return grup(f,(x,y,z),rot,s)
def kagitm():
    m=duz('kagit',(.50,.38,.23),.85); b=bs(m); N,L=nodlar(m); tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=6; L(tc.outputs['Object'],n.inputs['Vector']); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.3; e[0].color=(.30,.20,.10,1); e[1].position=.68; e[1].color=(.58,.46,.29,1); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); return m
def yazim(ad='yazim',satir=17,mektup=False):
    """okunmayan el yazisi satirlari (gorsel doku; gercek metin degil)"""
    f=f'/dev/shm/taiga/k/{ad}.png'; m=duz(ad,(1,1,1),.85); N,L=nodlar(m); t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(f,check_existing=True); u=N('ShaderNodeUVMap'); u.uv_map='uv'; L(u.outputs[0],t.inputs[0]); L(t.outputs[0],bs(m).inputs['Base Color']); return m
def dekor(tohum=1,kose=True):
    """eski kulube esyasi: hus kaplar, sicimler, asili otlar"""
    for x,y,r,h in ((2.05,1.55,.15,.36),(2.15,1.2,.11,.25),(1.8,1.75,.10,.20),(-2.1,-.2,.13,.30)): silindir(x,y,0,r,h,HUS(),don=x*4)
    R=R_(tohum); o=mm('kuruot',lambda:duz('kuruot',(.13,.11,.05),.9))
    for x,y in ((-1.2,1.2),(-.7,1.35),(.3,1.3),(1.5,.5)):
        for k in range(14): a=R.uniform(0,6.28); q=R.uniform(.02,.07); P,F=boru([(x,y,1.96),(x+q*.4*math.cos(a),y+q*.4*math.sin(a),1.84),(x+q*math.cos(a),y+q*math.sin(a),1.66-R.uniform(0,.1))],.004,5); mesh('ot',P,F,[o])
    if kose: ikona(-1.95,1.88,1.52,0); ikona(-1.66,1.90,1.45,0,.16)
# ------------------------------------------------ 1978 ici
def g11(T):
    oda(T,'eski',pen=(),kapi=(-.55,.55,.02,1.72),ort=(.004,.003,.003),dolgu=10.); m=parla('gok',(.86,.93,.82),5.2); kutu(0,-6.5,1.4,9,.05,5,m,'gok'); alan((.2,-4.6,2.7),(0,.5,.2),420,1.6,(1,.94,.82)); z=mm('zy',lambda:pbr('zy','forest_ground_04',.5,(.5,.6,.35),uv='obj')); kutu(0,-4.6,-.10,9,4.6,.05,z)
    for ad,x,y,r,s in (('jeo1',-.34,-3.0,176,1.),('jeo2',.38,-3.25,186,1.),('jeo3',-.05,-3.9,180,1.),('jeo4',.80,-4.1,190,1.)): g=adam(ad,x,y,r,-.06,s); oynat(g,T,nefes(x*3,1.2))
    g=adam('karp',.78,-1.55,118,0.); oynat(g,T,nefes(1.)); huzme((0,-2.4,1.5),(-.1,1.9,.2),.55,1.05,.20)
    kamera([(0,(-.25,1.85,1.18)),(T,(-.10,1.25,1.22))],[(0,(.05,-3,1.02)),(T,(.05,-3,1.05))],mm=26,f=3.5,T=T); return .5
def i1(T):
    oda(T,'eski',yag=420.,disg=9.); dekor(); masa(.95,1.25,.95,.6); sedir(-1.4,1.55,2.0); kitap(.8,1.2,.765,12,False); mum(1.2,1.28,.765,.10,g=1.2,T=T); huzme((1.12,2.0,1.22),(.35,-.9,.05),.17,.46,.32); silindir(.55,.2,0,.12,.28,HUS()); [patates(.25+.09*i,.02+.05*(i%3),.03,.032,i) for i in range(9)]
    kamera([(0,(-1.7,-1.75,1.45)),(T,(-.95,-1.2,1.25))],[(0,(.75,1.4,.95)),(T,(.85,1.4,.92))],mm=27,f=2.8,T=T); return .9
def i2(T):
    oda(T,'eski',yag=380.,disg=9.); dekor(); g=adam('kiz1',.05,.55,150,0); oynat(g,T,nefes(0.)+[('spine03','X',lambda t:5*_S(2.3*t)),('head','X',lambda t:4*_S(2.3*t+.4))]); h=adam('kiz2',-.85,.95,128,0); oynat(h,T,nefes(2.)+[('spine03','X',lambda t:3.5*_S(3.1*t)),('head','X',lambda t:4*_S(3.1*t))]); huzme((1.12,2.0,1.22),(1.35,-1.0,.05),.17,.44,.24); alan((1.0,1.75,1.25),(-.2,.7,.8),30,.35,(1,.92,.78)); mum(-1.9,1.70,1.17,.09,g=2.,T=T); kutu(-1.8,1.80,1.15,.6,.28,.03,KTAHTA(),'raf')
    kamera([(0,(1.55,-1.75,1.22)),(T,(1.15,-1.45,1.12))],[(0,(-.35,.7,.92)),(T,(-.32,.7,.90))],mm=33,f=2.6,T=T); return .8
def ekmek(x,y,z,s=1.,rot=0.):
    v,f=kure(1,48,28); vs=[(a*.155*s*(1+.05*nz(a,b,2.2,1)),b*.098*s*(1+.05*nz(b,c,2.2,4)),max(-.42,c)*.078*s*(1+.06*nz(a,c,3.,7))) for a,b,c in v]; m=duz('ekmek',(.36,.17,.06),.62); b=bs(m); N,L=nodlar(m); g=N('ShaderNodeNewGeometry'); sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'],sp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=16; n.inputs['Detail'].default_value=7; tc=N('ShaderNodeTexCoord'); L(tc.outputs['Object'],n.inputs['Vector']); ma=N('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=.75; L(n.outputs[0],ma.inputs[0]); L(sp.outputs[2],ma.inputs[2]); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.35; e[0].color=(.50,.30,.13,1); e[1].position=1.0; e[1].color=(.16,.055,.018,1); x_=e.new(.62); x_.color=(.36,.15,.045,1); L(ma.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.005; L(n.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
    o=mesh('ekmek',vs,f,[m]); 
    for k in (-1,0,1): P,F=boru([(k*.060*s+.018*s*q,(-.055+.022*i)*s,.0785*s*math.sqrt(max(0,1-(k*.06/.155)**2-((-.055+.022*i)/.098)**2))) for i,q in enumerate((-1,-.6,0,.4,.8,1))],.0055*s,8); w=mesh('kes',P,F,[mm('kesm',lambda:duz('kesm',(.62,.42,.22),.9))]); w.parent=o
    o.location=(x,y,z+.033*s); o.rotation_euler=(0,0,math.radians(rot)); return o
def ekmek2(x,y,z,s=1.,rot=0.):
    """yakin plan somun: yarilmis bicak izleri (gercek oyuk + kalkik dudak), catlak kabuk, un serpintisi"""
    v,f=kure(1,320,190); vs=[]; kes=[]
    for a,b,c in v:
        X=a*.155*s*(1+.05*nz(a,b,2.2,1)); Y=b*.098*s*(1+.05*nz(b,c,2.2,4)); Z=max(-.42,c)*.078*s*(1+.06*nz(a,c,3.,7)); k_=0.; h=0.
        if c>.15:
            for k in (-1,0,1):
                q=Y/(.075*s); cx=k*.066*s+.020*s*q+.004*s*nz(q,k,2.,5); d=(X-cx)/s; et=max(0,1-abs(q)**4); ic=math.exp(-(d/.0125)**2)*et; h+=-.0135*ic+.0060*math.exp(-((d-.0215)/.0055)**2)*et+.0030*math.exp(-((d+.020)/.006)**2)*et; k_=max(k_,min(1,1.5*math.exp(-(d/.0115)**2)*et))
        p=.0016*nz(a*3,b*3,4.,2)+.0010*nz(a*3,c*3+b*2,11.,3)+k_*.0030*nz(a*9,b*9,9.,8); n=V((a/.155,b/.098,c/.078)).normalized(); r=(h+p)*s; vs.append((X+n.x*r,Y+n.y*r,Z+n.z*r)); kes.append(k_)
    m=duz('ekmek2',(.36,.17,.06),.78); b=bs(m); N,L=nodlar(m); at=N('ShaderNodeAttribute'); at.attribute_name='kes'; g=N('ShaderNodeNewGeometry'); sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Normal'],sp.inputs[0]); tc=N('ShaderNodeTexCoord')
    def gur(sc,det=8,ro=.62): n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=ro; L(tc.outputs['Object'],n.inputs['Vector']); return n.outputs[0]
    def mat_(op,a,b_,c=None):
        q=N('ShaderNodeMath'); q.operation=op
        for i,w in enumerate((a,b_,c)):
            if w is None: continue
            if isinstance(w,(int,float)): q.inputs[i].default_value=w
            else: L(w,q.inputs[i])
        return q.outputs[0]
    def rampa(gir,*E):
        r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position,e[0].color=E[0][0],(*E[0][1],1); e[1].position,e[1].color=E[-1][0],(*E[-1][1],1)
        for p,c in E[1:-1]: x_=e.new(p); x_.color=(*c,1)
        L(gir,r.inputs[0]); return r.outputs[0]
    def kar_(o,a,b_): q=N('ShaderNodeMix'); q.data_type='RGBA'; L(o,q.inputs[0]) ; L(a,q.inputs[6]); (L(b_,q.inputs[7]) if not isinstance(b_,tuple) else setattr(q.inputs[7],'default_value',(*b_,1))); return q.outputs[2]
    n1,n2,n3=gur(14),gur(70,6),gur(260,4); u=mat_('MULTIPLY_ADD',n1,.85,mat_('MULTIPLY_ADD',sp.outputs[2],.55,mat_('MULTIPLY',n2,.30))); kab=rampa(u,(.42,(.56,.34,.15)),(.74,(.40,.17,.052)),(1.02,(.22,.075,.022)),(1.30,(.11,.034,.012)))
    ic=rampa(n2,(.30,(.52,.32,.15)),(.70,(.78,.58,.34))); r1=kar_(at.outputs['Fac'],kab,ic); un=mat_('MULTIPLY',mat_('MULTIPLY',mat_('GREATER_THAN',mat_('MULTIPLY_ADD',n3,.55,mat_('MULTIPLY',gur(9,3),.75)),.70),.62),mat_('SMOOTH_MIN',sp.outputs[2],1.,.1)); un=mat_('MAXIMUM',un,0.); L(kar_(un,r1,(.80,.74,.64)),b.inputs['Base Color'])
    vo=N('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=30; L(tc.outputs['Object'],vo.inputs['Vector']); cat=mat_('MULTIPLY',mat_('SMOOTH_MIN',vo.outputs[0],.06,.02),6.); bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.0022; bu.inputs['Strength'].default_value=.8; L(mat_('ADD',mat_('MULTIPLY',cat,.45),mat_('MULTIPLY_ADD',n2,.8,mat_('MULTIPLY',n3,.35))),bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
    o=mesh('ekmek',vs,f,[m]); A=o.data.attributes.new('kes','FLOAT','POINT'); A.data.foreach_set('value',kes); o.location=(x,y,z+.033*s); o.rotation_euler=(0,0,math.radians(rot)); return o
def i3(T):
    oda(T,'eski',pen=(),ort=(.006,.005,.005),dolgu=26.); soba(-1.35,1.2,0,300.,T,1.2,1.,1.); masa(.35,.15,1.1,.62); kisa_kumas(.35,.12,.768,.55,.40,KETEN(),2,rot=8); e=ekmek2(.35,.12,.785,1.,20); kf(e,'location',[(0,(-.02,-.02,.822)),(T*.55,(.52,.18,.822)),(T,(.55,.20,.822))]); g=adam('karp_otur',1.30,.45,-62,0); oynat(g,T,nefes(.5)+[('head','X',lambda t:-6*ease(t,2.6,3.8))]); h=adam('jeo1',-.62,-.62,120,0); oynat(h,T,nefes(2.)); sedir(1.35,.55,.62,.62,.43); nokta2(-.75,-.9,1.35,42,(1,.45,.16),.3)
    kamera([(0,(-.55,-1.85,1.32)),(T,(.05,-1.65,1.22))],[(0,(.45,.2,.86)),(T,(.62,.25,.90))],mm=34,f=2.4,T=T); return .9
def i4(T):
    oda(T,'eski',pen=(),ort=(.004,.0035,.004)); masa(0,0,1.2,.7); kisa_kumas(0,-.02,.768,.60,.44,KETEN(),4,rot=-6); ekmek2(-.04,-.05,.785,1.,-14); l=nokta2(-1.25,-.15,1.15,55,(1,.45,.15),.12); titre(l,T,55,.2,2); nokta2(1.2,1.0,1.6,9,(1,.5,.2),.4)
    for ad,x,y,r in (('ag_ayak',.62,1.05,8),('kiz1',-.42,1.10,-10)): g=adam(ad,x,y,r,0); oynat(g,T,nefes(x*4)+[('spine03','X',lambda t:-7*ease(t,.4,1.5))])
    kamera([(0,(-.38,-1.05,1.02)),(T,(-.22,-.95,1.0))],[(0,(0,.05,.86))],mm=42,f=2.,odak=[(0,1.05)],T=T); return .75
def r1(T):
    oda(T,'eski',pen=(),ort=(.0035,.003,.003)); kutu(-1.75,1.72,1.12,1.0,.42,.035,KTAHTA(),'raf',pah=.008); ikona(-1.95,1.83,1.33,6,.24); ikona(-1.62,1.85,1.27,-4,.18); kitap(-1.72,1.60,1.14,8,True,1.); mum(-2.05,1.60,1.138,.13,g=3.2,T=T,tohum=1); mum(-1.40,1.64,1.138,.09,g=2.2,T=T,tohum=5)
    kamera([(0,(-1.05,.75,1.50)),(T,(-1.28,.98,1.40))],[(0,(-1.76,1.70,1.20)),(T,(-1.78,1.70,1.21))],mm=40,f=2.2,T=T); return .75
def r5(T):
    """kapi araligindan: giden cizmeler"""
    basla(None,1.,zemin=(.42,.47,.50)); wd=KTAHTA(); kr=mm('krk',lambda:duz('krk',(.02,.016,.013),1.)); [kutu(*q,kr) for q in ((0,1.2,2.3,4,2.6,.05),(-1.7,1.2,1.1,.05,2.6,2.5),(1.7,1.2,1.1,.05,2.6,2.5),(0,2.5,1.1,4,.05,2.5),(0,1.25,-.03,4,2.6,.05))]
    
    for i,(a,b) in enumerate(((-1.6,-.62),(-.62,-.085),(.085,.62),(.62,1.6))): kutu((a+b)/2,0,1.05,(b-a)*.985,.055,2.3,wd,'t',pah=.01)
    kutu(0,.05,1.95,3.,.08,.16,wd); kutu(0,.05,.0,3.,.3,.10,wd); z=mm('zy',lambda:pbr('zy','forest_ground_04',.5,(.85,.85,.62),uv='obj')); kutu(0,-9,-.06,24,18,.08,z); m=parla('gok',(.74,.80,.84),1.1); kutu(0,-17,3,30,.05,9,m,'gok'); gunes(1.6,(.3,.6,-.6),(.9,.95,1.),20.); agaclar(0); R=R_(3)
    for i in range(26): dik((R.uniform(-9,9),R.uniform(-16,-8.5),-.05),R.uniform(9,16),i)
    for x,y,t0,f in ((-.10,-1.9,0,.86),(.42,-2.9,1.6,.82),(-.48,-3.7,3.,.88)): g=adam('asker',x,y,0,0); tufekle(g); yurut(g,T,18,f,None,t0,None,kol=7.)
    kamera([(0,(.08,.62,.62)),(T,(.02,.50,.70))],[(0,(-.02,-3,.55)),(T,(-.02,-6,.85))],mm=30,f=4.,odak=[(0,2.6),(T,5.)],T=T); return .6
def kundak(e):
    """besikte bebek: kirisik yun ortu (govdeye oturur, kenari iceri kivrik), boyunda acik renk kivrim, basta kukuleta; bas -x ucunda (anneden yana), yuz yukari ve kukuletanin icinde"""
    ort=mm('besort',lambda:pbr('besort','rough_linen',5.,(.50,.37,.26),uv='obj')); ak=mm('besak',lambda:pbr('besak','rough_linen',7.,(.78,.70,.58),uv='obj')); ten=mm('besten',lambda:duz('besten',(.72,.42,.31),.55)); nu,nv=110,64; vs=[];fs=[]
    for a in range(nu+1):
        u=a/nu; x=-.155+.47*u; g=(.62+.38*math.sin(math.pi*min(1,u*1.25+.08)))*(1-.55*max(0,u-.55)/.45)
        for b in range(nv+1):
            v=b/nv*2-1; y=v*.150; h=.115*g*max(0,1-abs(v)**2.3)**.62; k=NZ.noise(V((x*9+y*13,y*6-x*5,1.7))); k2=NZ.noise(V((x*26-y*17,y*21,4.1))); kir=.016*(1-abs(k))**5*(.5+.5*u)+.0045*k2; diz=.028*math.exp(-((x-.10)/.05)**2-((y-.035)/.04)**2)+.022*math.exp(-((x-.13)/.05)**2-((y+.045)/.04)**2); vs.append((x,y,.098+h+kir+diz*(1-abs(v)**3)))
    for a in range(nu):
        for b in range(nv): q0=a*(nv+1)+b; fs.append((q0,q0+nv+1,q0+nv+2,q0+1))
    q=mesh('ortu',vs,fs,[ort]); q.modifiers.new('k','SOLIDIFY').thickness=.006; q.parent=e
    P,F=boru([(-.150+.006*math.sin(b*1.7),(b/14*2-1)*.128,.108+.098*max(0,1-abs(b/14*2-1)**2.3)**.62+.004*math.sin(b*2.3)) for b in range(15)],.0135,10); q=mesh('kivrim',P,F,[ak]); q.parent=e
    vs=[];fs=[];nu,nv=40,44                                      # kukuleta: +z'ye acik kure, agiz kenari kalin, tepesi sivri
    for a in range(nu+1):
        w=.62+(math.pi-.62)*a/nu
        for b in range(nv):
            p=2*math.pi*b/nv; r=.070*(1+.05*NZ.noise(V((math.cos(p)*2.2,math.sin(p)*2.2,w*3)))+.022*math.sin(p*9+w*4)*math.sin(w)); ax=r*math.sin(w)*math.cos(p); vs.append((ax*1.10-(.020*max(0,-math.cos(p))*math.sin(w)**2),r*math.sin(w)*math.sin(p)*.96,r*math.cos(w)))
    for a in range(nu):
        for b in range(nv): fs.append((a*nv+b,(a+1)*nv+b,(a+1)*nv+(b+1)%nv,a*nv+(b+1)%nv))
    q=mesh('kuku',vs,fs,[ak]); m=q.modifiers.new('k','SOLIDIFY'); m.thickness=.007; m.offset=1; q.location=(-.215,0,.172); q.rotation_euler=(0,.42,0); q.parent=e
    v,f=kure(1,28,20); q=mesh('yuz',[(a*.056,b*.053,c*.056) for a,b,c in v],f,[ten]); q.location=(-.210,0,.176); q.parent=e; v,f=kure(.0085,12,8); q=mesh('burun',v,f,[ten]); q.location=(-.200,0,.2325); q.parent=e
def besik(x,y,z,T,mat=None,sall=7.,ip=True,H_=2.0):
    e=bpy.data.objects.new('besik',None); bpy.context.scene.collection.objects.link(e); n=30;k=24; vs=[]
    for i in range(k+1):
        u=i/k*2-1; w=.20*(1-abs(u)**3.2*.35); d=.17*(1-abs(u)**4*.55); vs+=[(u*.40,w*math.cos(math.pi+math.pi*j/n),d*math.sin(math.pi+math.pi*j/n)*1.0+.17) for j in range(n+1)]
    fs=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k) for j in range(n)]; o=mesh('bsk',vs,fs,[mat or HUS()]); o.modifiers.new('k','SOLIDIFY').thickness=.008; o.parent=e
    P,F=boru([vs[i*(n+1)] for i in range(k+1)]+[vs[i*(n+1)+n] for i in range(k,-1,-1)]+[vs[0]],.010,8); q=mesh('kn',P,F,[HUSI()]); q.parent=e
    kundak(e)
    if ip:
        for a in (-1,1):
            for b in (-1,1): P,F=boru([(a*.36,b*.17,.17),(a*.10,b*.02,H_-.55)],.0055,6); q=mesh('ip',P,F,[IP()]); q.parent=e
        P,F=boru([(0,0,H_-.60),(0,0,H_)],.008,6); q=mesh('ip',P,F,[IP()]); q.parent=e
    e.location=(x,y,z)
    for fr in range(int(T*RF)+3): t=fr/RF; a=math.radians(sall)*_S(1.9*t); e.location=(x,y+.55*math.sin(a),z+.30*(1-math.cos(a))); e.rotation_euler=(a*.9,0,.05*_S(.6*t)); e.keyframe_insert('location',frame=fr); e.keyframe_insert('rotation_euler',frame=fr)
    dogrusal(e); return e
def r8(T):
    oda(T,'eski',yag=360.,disg=8.); dekor(3); besik(.25,.55,.72,T,H_=1.35); huzme((1.12,2.0,1.22),(.25,-.6,.15),.17,.46,.26); g=adam('akulina2',-.72,.98,64,0); oynat(g,T,nefes(1.)); nokta2(-.9,-1.2,1.5,5,(1,.6,.3),.5)
    kamera([(0,(1.15,-1.35,1.25)),(T,(.75,-.85,1.18))],[(0,(.18,.6,.92)),(T,(.22,.6,.90))],mm=34,f=2.2,T=T); return .9
def l2(T):
    """el tezgahi: gergin kenevir ipler, tarak ileri geri, mekik"""
    oda(T,'eski',yag=380.,disg=8.,pen=((-.2,.22,1.02,1.32),)); w=KTAHTA(); x0,y0=0.,.35; [kutu(a*.52,y0+b*.45,.62,.07,.07,1.24,w) for a in (-1,1) for b in (-1,1)]; [kutu(a*.52,y0,z_,.06,.98,.07,w) for a in (-1,1) for z_ in (.70,1.20)]; [kutuk((-.56,y0+b,.74),(.56,y0+b,.74),.045,w,None,int(b*9),12) for b in (-.42,.45)]
    ip=mm('kenevir',lambda:duz('kenevir',(.42,.34,.22),.9)); 
    for i in range(84): x=-.42+.84*i/83; P,F=boru([(x,y0-.42,.785),(x,y0+.05,.785+.010*(-1)**i),(x,y0+.45,.785)],.0021,4); mesh('cz',P,F,[ip])
    b=kisa_kumas(0,y0-.24,.778,.86,.36,KETEN(),7,kir=.003); e=bpy.data.objects.new('tarak',None); bpy.context.scene.collection.objects.link(e)
    for zz in (.70,.90): q=kutu(0,0,zz,.98,.035,.05,w,'tr'); q.parent=e
    for i in range(43): q=kutu(-.42+.02*i,0,.80,.003,.02,.17,w,'ds'); q.parent=e
    for fr in range(int(T*RF)+3): t=fr/RF; e.location=(0,y0+.04-.13*max(0,_S(3.6*t))**2,0); e.keyframe_insert('location',frame=fr)
    dogrusal(e); m_=mesh('mekik',[(.09*math.cos(a)*(1 if j else .98),.018*math.sin(a),.79+.022*j) for j in range(2) for a in np.linspace(0,6.2832,24,endpoint=False)],[(i,(i+1)%24,24+(i+1)%24,24+i) for i in range(24)]+[tuple(range(24)),tuple(range(47,23,-1))],[TAHTA()]); 
    for fr in range(int(T*RF)+3): t=fr/RF; m_.location=(.62*math.cos(1.8*t),y0+.16,.012); m_.keyframe_insert('location',frame=fr)
    dogrusal(m_); g=adam('kiz1',.02,-.52,180,-.02); oynat(g,T,nefes(0)+[('spine03','X',lambda t:4*_S(3.6*t))]); huzme((0,2.,1.22),(0,-.7,.1),.17,.42,.26)
    kamera([(0,(1.75,.62,1.38)),(T,(1.45,.45,1.28))],[(0,(-.05,.22,.86)),(T,(-.05,.20,.86))],mm=32,f=2.4,T=T); return .9
