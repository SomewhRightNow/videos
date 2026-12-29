"""3D FUTBOLCU + GERÇEK GÖVDELİ SEYİRCİ (MPFB2, CC0) — 29.12. Kumaş, gövdenin kendisinden üretilir (yumuşatılmış kabuk + kırışık), iki poz arasında şekil anahtarıyla canlanır.
Kütüphane yaz: DIK=1 BLENDER_USER_RESOURCES=/dev/shm/film12/bl blender -b --addons bl_ext.user_default.mpfb --python futbolcu.py -- <cikti.blend> <sirt.png>
İçinde: oyuncu (ayakta, sırtında numara), yatan (yerde yatan kaleci), sey0..sey9 (seyirci; gömlek/ten rengi nesneye göre rastgele). Yüz gösterilmez: arkadan/uzak plan. Gerçek kişiye benzetme yok."""
import bpy,math,sys,os,numpy as np,random
from mathutils import Matrix as M,Vector as V,noise
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from insan import insan
def mat(ad,renk,p=.85,ek=None):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=p; ek and ek(m.node_tree,b); return m
def rast(renkler,carp):                                         # nesneye gore rastgele renk
    def f(nt,b):
        o=nt.nodes.new('ShaderNodeObjectInfo'); q=nt.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=carp; r=nt.nodes.new('ShaderNodeMath'); r.operation='FRACT'; c=nt.nodes.new('ShaderNodeValToRGB'); c.color_ramp.interpolation='CONSTANT'; e=c.color_ramp.elements
        while len(e)<len(renkler): e.new(.5)
        for k,x in enumerate(renkler): e[k].position=k/len(renkler); e[k].color=(*x,1)
        nt.links.new(o.outputs['Random'],q.inputs[0]); nt.links.new(q.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],c.inputs[0]); nt.links.new(c.outputs[0],b.inputs['Base Color'])
    return f
def karma(ten,gom,pan):                                         # tek malzeme: ten/pantolon/gomlek, 'gf' alani puruzsuz sinir verir
    def f(nt,b):
        def ramp(R): rast(*R)(nt,b); return b.inputs['Base Color'].links[0].from_socket
        def oz(ad): n=nt.nodes.new('ShaderNodeAttribute'); n.attribute_name=ad; return n.outputs['Fac']
        def kar(k,x,y): n=nt.nodes.new('ShaderNodeMix'); n.data_type='RGBA'; nt.links.new(k,n.inputs[0]); nt.links.new(x,n.inputs[6]); nt.links.new(y,n.inputs[7]); return n.outputs[2]
        def esik(k,a,c): n=nt.nodes.new('ShaderNodeMapRange'); n.inputs['From Min'].default_value=a; n.inputs['From Max'].default_value=c; nt.links.new(k,n.inputs[0]); return n.outputs[0]
        t,g,p=ramp(ten),ramp(gom),ramp(pan); kumas()(nt,b); nt.links.new(kar(esik(oz('gf'),-.0008,.0008),kar(esik(oz('alt'),.4,.6),t,p),g),b.inputs['Base Color'])
    return f
def kumas(sc=90.,g=.10):
    def f(nt,b): n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=g; u.inputs['Distance'].default_value=.02; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],u.inputs['Height']); nt.links.new(u.outputs[0],b.inputs['Normal']); b.inputs['Sheen Weight'].default_value=.25
    return f
def yap(ad,pozlar,mats,boy=5.9,kas=.62,kilo=.46,seyirci=False,tohum=0,sirt=None):
    """mats: ten,forma,sort,corap,krampon,sac[,sirt]. pozlar: d(kemik,aci,eksen) cagiran fonksiyonlar"""
    h,ar=insan(1.,.55,kas,kilo); vl=bpy.context.view_layer; vl.update(); arm=[m for m in h.modifiers if m.type=='ARMATURE']
    def al(): dg=bpy.context.evaluated_depsgraph_get(); dg.update(); e=h.evaluated_get(dg); me=e.to_mesh(); n=len(me.vertices); a=np.empty(n*3,np.float32); me.vertices.foreach_get('co',a); f=[tuple(p.vertices) for p in me.polygons]; gr=[max(((g.weight,g.group) for g in v.groups),default=(0,-1))[1] for v in me.vertices]; e.to_mesh_clear(); W=np.asarray(h.matrix_world); return a.reshape(-1,3)@W[:3,:3].T+W[:3,3],f,gr
    for m in arm: m.show_viewport=False
    R,F,G=al()
    for m in arm: m.show_viewport=True
    isim={g.index:g.name for g in h.vertex_groups}; defk={b.name for b in ar.data.bones}
    if any(isim.get(g,'') not in defk for g in G[:500]):        # baskin grup kemik degilse yalniz kemik gruplari
        dg=bpy.context.evaluated_depsgraph_get(); e=h.evaluated_get(dg); me=e.to_mesh(); G=[max(((g.weight,g.group) for g in v.groups if isim.get(g.group,'') in defk),default=(0,-1))[1] for v in me.vertices]; e.to_mesh_clear()
    N=[isim.get(g,'') for g in G]; z0,z1=R[:,2].min(),R[:,2].max(); H=z1-z0; f=(R[:,2]-z0)/H; WM=ar.matrix_world; ek=lambda b,u:np.asarray(WM@(ar.data.bones[b].head_local if u==0 else ar.data.bones[b].tail_local))
    def boyunca(a,b): p,q=ek(a,0),ek(b,0); d=q-p; return ((R-p)@d)/(d@d)
    ua=np.maximum(np.where(R[:,0]>0,boyunca('upperarm01.L','lowerarm01.L'),boyunca('upperarm01.R','lowerarm01.R')),0); ul=np.where(R[:,0]>0,boyunca('upperleg01.L','lowerleg01.L'),boyunca('upperleg01.R','lowerleg01.R')); ll=np.where(R[:,0]>0,boyunca('lowerleg01.L','foot.L'),boyunca('lowerleg01.R','foot.R'))
    kol=np.array([n.startswith(('upperarm','lowerarm','wrist','finger','metacarpal')) for n in N]); el=np.array([n.startswith(('wrist','finger','metacarpal')) for n in N]); bas=np.array([n.startswith(('head','neck','jaw','eye','tongue','levator','oculi','orbicularis','temporalis','risorius','oris','special')) for n in N])
    boyun=np.array([n.startswith('neck01') for n in N])&(f<.852); govde=(~bas|boyun)&~el&(f>(.455 if seyirci else .497))&(~kol|(ua<(.62 if not seyirci else 1.5 if tohum%3 else .7))); sort=~kol&(f<.56)&(ul<(.66 if not seyirci else 9))&((ll<.0) if not seyirci else (ll<.93)); corap=~kol&(ll>.16)&~seyirci; ayak=~kol&(ll>.93); sac=bas&(f>.905)&((R[:,1]>-.02*H)|(f>.965)); Pz=[]; BN=[]; KM=[a+'.'+s for a in ('upperarm01','lowerarm01','upperleg01','lowerleg01','foot') for s in 'LR']
    for pz in pozlar:
        for pb in ar.pose.bones: pb.matrix_basis=M.Identity(4)
        vl.update()
        def d(b,a,e):
            pb=ar.pose.bones[b]; q=pb.head.copy(); pb.matrix=M.Translation(q)@M.Rotation(math.radians(a),4,e)@M.Translation(-q)@pb.matrix; vl.update()
        pz(d); P,_,_=al(); Pz.append(P); BN.append({b:(np.asarray(WM@ar.pose.bones[b].head),np.asarray(WM@ar.pose.bones[b].tail)) for b in KM})
    s=boy/H; o0=np.array([0,0,z0]); Pz=[(P-o0)*s for P in Pz]; BN=[{b:((p-o0)*s,(q-o0)*s) for b,(p,q) in D.items()} for D in BN]; Rs=(R-o0)*s
    FA=np.array([(*q,q[2]) if len(q)==3 else q[:4] for q in F]); komsu=np.concatenate([FA[:,[a,(a+1)%4]] for a in range(4)]); nv=len(R)
    def nor(P): a=P[FA]; n=np.cross(a[:,2]-a[:,0],a[:,3]-a[:,1]); o=np.zeros_like(P); [np.add.at(o,FA[:,k],n) for k in range(4)]; return o/(np.linalg.norm(o,axis=1,keepdims=True)+1e-9)
    def yum(P,sec,it):
        E=komsu[sec[komsu[:,0]]&sec[komsu[:,1]]]; Q=P.copy(); q_=sec[FA]; ke=np.zeros(nv,bool); ke[np.unique(FA[q_.any(1)&~q_.all(1)])]=1
        for _ in range(it): t=np.zeros_like(P); c=np.zeros(nv); np.add.at(t,E[:,0],Q[E[:,1]]); np.add.at(t,E[:,1],Q[E[:,0]]); np.add.at(c,E[:,0],1); np.add.at(c,E[:,1],1); k=(c>0)&~ke; Q[k]=.4*Q[k]+.6*t[k]/c[k,None]
        return Q
    def bol(P,sec,kal,tur):
        n=nor(P); Q=P+n*kal[:,None]
        for _ in range(tur): Q=yum(Q,sec,3); e=((Q-P)*n).sum(1); Q=Q+n*np.maximum(0,kal*.8-e)[:,None]
        return yum(Q,sec,2)
    def sark(S,sec):                                            # kumas gogusten asagi duz sarkar (bel cukuru yok) + dikey kivrim
        m=sec&~kol; k=np.where(m)[0]; c=S[k][:,:2].mean(0); X=S[k][:,0]-c[0]; Y=S[k][:,1]-c[1]; a=np.arctan2(Y,X); r=np.hypot(X,Y); B=72; q=((a+np.pi)/(2*np.pi)*B).astype(int)%B; ch=(f[k]>.64)&(f[k]<.76); rc=np.array([r[ch&(q==b)].max() if (ch&(q==b)).any() else np.nan for b in range(B)]); i=np.arange(B); g=~np.isnan(rc); rc=np.interp(i,i[g],rc[g],period=B)
        for _ in range(4): rc=.5*rc+.25*(np.roll(rc,1)+np.roll(rc,-1))
        rt=np.interp((a+np.pi)/(2*np.pi)*B-.5,i,rc,period=B); w=np.clip((.72-f[k])/.09,0,1); w=w*w*(3-2*w); as_=np.clip((.70-f[k])/.24,0,1); b2=np.clip(((f[k]-.44)/.20*8).astype(int),0,8); G=np.zeros((9,B)); np.maximum.at(G,(b2,q),np.maximum(r,(rt*.96+.02*boy*as_)*w)); G=np.max([np.roll(G,j,1) for j in range(-7,8)],0)      # etek: iki yanin ustunden duz geer, orta cukur kalmaz
        for _ in range(8): G=.5*G+.25*(np.roll(G,1,1)+np.roll(G,-1,1)); G[1:-1]=.5*G[1:-1]+.25*(G[2:]+G[:-2])
        aq=(a+np.pi)/(2*np.pi)*B-.5; a0=np.floor(aq).astype(int); u=aq-a0; ge=G[b2,a0%B]*(1-u)+G[b2,(a0+1)%B]*u; wg=np.clip((.60-f[k])/.06,0,1); kv=.013*boy*as_*np.sin(a*9+1.7*np.sin(a*4+tohum)+f[k]*9)
        rn=np.maximum(r,(rt*.96+.02*boy*as_)*w+r*(1-w)); rn=rn*(1-wg)+np.maximum(rn,ge)*wg; th=(np.arange(B)+.5)/B*2*np.pi-np.pi; al_=(f[k]<.62); hs=(np.stack([X,Y],1)[al_]@np.stack([np.cos(th),np.sin(th)])).max(0); D_=np.cos(th[:,None]-th[None]); tp=np.where(D_>.05,hs[None]/np.maximum(D_,.05),1e9).min(1)      # disbukey boru: kumas kalcaya yapismaz, omuzdan etege duz iner
        for _ in range(3): tp=np.maximum(tp,.5*tp+.25*(np.roll(tp,1)+np.roll(tp,-1)))
        te=np.interp((a+np.pi)/(2*np.pi)*B-.5,i,tp,period=B)+.004*boy; wt=np.clip((.72-f[k])/.17,0,1); rn=np.maximum(rn*(1-wt)+te*wt,r*(1-wt)+te*wt)+kv*(1.6 if seyirci else 1.25)*w; S=S.copy(); S[k,0]=c[0]+X*rn/r; S[k,1]=c[1]+Y*rn/r; S[k,2]-=np.clip((.62-f[k])/.123,0,1)*(0 if seyirci else .050)*boy; return S      # etek: catal ustunden kesilir, asagi uzatilir -> ucu duz
    def hizala(S,fa,B,par,thr,a,b):                              # kenar noktalarini kemik boyunca ayni hizaya cek
        E=np.sort(np.concatenate([fa[:,[i,(i+1)%4]] for i in range(4)]),1); E=E[E[:,0]!=E[:,1]]; u,c=np.unique(E,axis=0,return_counts=True); k=np.unique(u[c==1]); k=k[np.abs(par[k]-thr)<.30]
        for sd,m in (('L',Rs[k,0]>0),('R',Rs[k,0]<=0)): d=B[b+'.'+sd][0]-B[a+'.'+sd][0]; S[k[m]]+=(thr-par[k[m]])[:,None]*d
        return S
    kir=np.array([noise.noise(V((x*1.5+tohum,y*1.5,z*.9)))*.6+.4*noise.noise(V((x*4.2,y*4.2+tohum,z*2.0))) for x,y,z in Rs]); NR=nor(Rs)
    def kenar_yum(S,fa,it=10):                                   # yaka/etek kenarini yumusat
        E=np.sort(np.concatenate([fa[:,[i,(i+1)%4]] for i in range(4)]),1); E=E[E[:,0]!=E[:,1]]; u,c=np.unique(E,axis=0,return_counts=True); B=u[c==1]; k=np.unique(B); S=S.copy()
        for _ in range(it): t=np.zeros_like(S); c=np.zeros(nv); np.add.at(t,B[:,0],S[B[:,1]]); np.add.at(t,B[:,1],S[B[:,0]]); np.add.at(c,B.ravel(),1); S[k]=.5*S[k]+.5*t[k]/c[k,None]
        return S
    def nesne(ad,sec,kal,mi,it=0,uv=False,kalin=0.,hz=None):
        q=sec[FA].all(1); fa=FA[q]; k=np.unique(fa); ye=-np.ones(nv,int); ye[k]=np.arange(len(k)); K=[]
        kl=np.asarray(kal*np.ones(nv))
        for P,B in zip(Pz,BN):
            S=bol(P,sec,kl,it)+nor(P)*(kir*.010*boy)[:,None] if it else P+nor(P)*kl[:,None]
            if ad.endswith('_forma'): S=sark(S,sec)
            if seyirci: S=sark(S,govde&(f>.505))                   # seyirci gomlegi de bol iner (kalca/bel hatti gorunmez)
            S=hizala(S,fa,B,*hz) if hz else S; K.append((kenar_yum(S,fa) if it else S)[k])
        me=bpy.data.meshes.new(ad); me.from_pydata([tuple(v) for v in K[0]],[],[tuple(dict.fromkeys(ye[list(t)])) for t in fa]); [me.materials.append(m) for m in (mats if mi is None else [mats[i] for i in mi])]; ob=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(ob); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
        if uv:
            u=me.uv_layers.new(name='uv'); w=.235*boy
            for p,t in zip(me.polygons,fa):
                b_=NR[t].mean(0)[1]>-.05; p.material_index=1 if b_ and not kol[t].any() else 0
                for l,v in zip(p.loop_indices,p.vertices): i=k[v]; u.data[l].uv=(.5+Rs[i,0]/w*.5*-1,(Rs[i,2]/boy-.525)/.38)
        if len(K)>1: ob.shape_key_add(name='b'); kb=ob.shape_key_add(name='a'); kb.data.foreach_set('co',K[1].astype(np.float32).ravel())
        if kalin: m=ob.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=1; m=ob.modifiers.new('k','SOLIDIFY'); m.thickness=kalin; m.offset=1
        return ob,fa,k
    L=[]; ince=.004*boy
    if seyirci:                                                 # tek mesh: bolgeye gore malzeme + sisirme
        kal=np.where(govde,.010+.010*kir,np.where(sort,.008+.007*kir,np.where(sac,.010,np.where(ayak,.006,0))))*boy; ob,fa,k=nesne(ad,np.ones(nv,bool),kal,None); mi=[4 if ayak[t].mean()>.5 else 5 if sac[t].mean()>.5 else 1 for t in fa]; ob.data.polygons.foreach_set('material_index',mi); L=[ob]
        gf=np.minimum(f-.522-.006*np.sin(R[:,0]*40+tohum),.846-f-.012*(R[:,1]<0)); gf=np.where(bas&~boyun,-.05,gf); gf=np.where(kol,np.minimum(((1.55 if tohum%3 else .7)-ua)*.12,.05),gf); gf=np.where(el,-.05,gf)   # gomlek siniri: surekli alan -> puruzsuz yaka/kol/etek
        for ad_,v_ in (('gf',gf),('alt',(~kol&(f<.62)).astype(float))): q=ob.data.attributes.new(ad_,'FLOAT','POINT'); q.data.foreach_set('value',v_[k].astype(np.float32))
    else:
        ob,fa,k=nesne(ad+'_govde',np.ones(nv,bool),np.where(sac,.011+.006*kir,np.where(ayak,.007,0))*boy,None); ob.data.polygons.foreach_set('material_index',[4 if ayak[t].mean()>.5 else 5 if sac[t].mean()>.5 else 0 for t in fa]); m=ob.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=1; L.append(ob)
        L.append(nesne(ad+'_corap',~kol&(ll>.10)&(ll<1.02),.0055*boy,[3],3,kalin=ince*.8,hz=(ll,.14,'lowerleg01','foot'))[0])
        L.append(nesne(ad+'_forma',govde,(.013+.008*np.clip((.60-f)/.14,0,1)+.012*np.clip(ua,0,.7)*kol)*boy,[1,6] if sirt else [1],12,uv=bool(sirt),kalin=ince,hz=(np.where(kol,ua,9),.60,'upperarm01','lowerarm01'))[0]); L.append(nesne(ad+'_sort',~kol&(f<.56)&(ul<.62)&(ll<0),(.007+.028*np.clip(ul,0,.7))*boy,[2],10,kalin=ince,hz=(ul,.60,'upperleg01','lowerleg01'))[0])
    bpy.data.objects.remove(h); bpy.data.objects.remove(ar); print('FUTBOLCU',ad,nv,'nokta',flush=True); return L
# ---- pozlar (yon: on -y, sol +x)
def kollar(l,r,dl=(0,0),dr=(0,0),one=(0,0)):
    """l,r: asagi(+)/yukari(-) derece; dl: dirsek (X, Y); one: omuz one"""
    def f(d): d('upperarm01.L',l,'Y'); d('upperarm01.R',-r,'Y'); one[0] and d('upperarm01.L',-one[0],'X'); one[1] and d('upperarm01.R',-one[1],'X'); dl[0] and d('lowerarm01.L',-dl[0],'X'); dr[0] and d('lowerarm01.R',-dr[0],'X'); dl[1] and d('lowerarm01.L',-dl[1],'Y'); dr[1] and d('lowerarm01.R',dr[1],'Y')
    return f
def bacak(ac=5,diz=0): return lambda d:[(d('upperleg01.'+s,-g*ac,'Y'),diz and d('upperleg01.'+s,-diz,'X'),diz and d('lowerleg01.'+s,2*diz,'X'),diz and d('foot.'+s,-diz,'X')) for s,g in (('L',1),('R',-1))]
def bir(*f): return lambda d:[g(d) for g in f]
def yatik(a=0):
    def f(d): d('upperleg01.L',-58-a,'X'); d('lowerleg01.L',82+a,'X'); d('upperleg01.R',-24,'X'); d('lowerleg01.R',44-a,'X'); d('upperarm01.L',-40,'X'); d('lowerarm01.L',-46-a,'X'); d('upperarm01.R',-60,'X'); d('lowerarm01.R',-30,'X'); d('spine03',-10-a*.4,'X'); d('neck01',-12-a,'X')
    return f
def kutuphane(out,sirt):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); ten=mat('ten',(.050,.024,.014),.62); beyaz=mat('beyaz',(.715,.695,.632),.92,kumas()); 
    def numara(nt,b): i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(sirt); nt.links.new(i.outputs[0],b.inputs['Base Color']); kumas()(nt,b)
    sr=mat('sirt',(1,1,1),.92,numara); kr=mat('krampon',(.012,.012,.014),.35); sc=mat('sac',(.007,.006,.006),.95,kumas(26.,1.)); siy=mat('siyah',(.030,.032,.030),.9,kumas()); yes=mat('kaleci',(.05,.062,.052),.92,kumas())
    A=bir(kollar(26,22,(24,0),(20,0),(8,6)),bacak(9,9)); B=bir(kollar(34,32,(34,0),(30,0),(12,12)),bacak(9,14)); yap('oyuncu',[A,B],[ten,beyaz,beyaz,beyaz,kr,sc,sr],sirt=sirt); yap('yatan',[bir(kollar(18,14),yatik(0)),bir(kollar(14,10),yatik(9))],[ten,yes,siy,siy,kr,sc],tohum=4)
    G=[(.60,.62,.64),(.30,.40,.30),(.66,.67,.69),(.22,.34,.52),(.62,.44,.06),(.16,.17,.19),(.56,.58,.62),(.42,.045,.035),(.46,.50,.56),(.08,.14,.28)]; TN=([(.33,.19,.12),(.11,.055,.030),(.24,.13,.08),(.06,.030,.018),(.40,.25,.17)],7.13); PN=([(.05,.05,.06),(.12,.10,.08),(.20,.18,.15),(.04,.05,.08),(.09,.08,.07)],3.7); g=mat('sgom',(.6,.6,.6),.88,karma(TN,(G,1.),PN)); S=[g,g,g,g,kr,sc]
    # 29.12: tek kolu DÜZ ve çapraz uzatan poz YOK (yanlış bir selamı andırır); kalkan her kol dirsekten bükülü
    PZ=[(kollar(-112,-116,(0,34),(0,34)),kollar(-88,-94,(0,56),(0,56))),(kollar(30,-62,(0,0),(0,72)),kollar(34,-42,(10,0),(0,94))),(kollar(36,34,(96,0),(96,0),(38,38)),kollar(30,28,(78,0),(78,0),(30,30))),(kollar(-70,-74,(0,52),(0,52)),kollar(-100,-96,(0,36),(0,36))),(kollar(40,40),kollar(38,36,(12,0),(8,0))),(kollar(10,8,(118,0),(118,0),(64,64)),kollar(6,4,(108,0),(108,0),(58,58))),(kollar(-64,34,(0,74)),kollar(-44,36,(0,96))),(kollar(42,40,(70,0),(74,0),(20,20)),kollar(40,38,(60,0),(66,0),(14,14))),(kollar(-84,-88,(0,46),(0,46)),kollar(-92,-96,(0,34),(0,34))),(kollar(38,-24,(20,0),(0,104)),kollar(36,-54,(20,0),(0,76)))]
    for k,(a,b) in enumerate(PZ): yap(f'sey{k}',[bir(a,bacak(-5)),bir(b,bacak(-3,4))],S,boy=5.7,kas=.45+.04*(k%3),kilo=.40+.07*(k%4),seyirci=True,tohum=k)
    bpy.data.orphans_purge(do_recursive=True) if hasattr(bpy.data,'orphans_purge') else None; bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=out,compress=False)
if __name__=='__main__': a=sys.argv[sys.argv.index('--')+1:]; kutuphane(a[0],a[1])
