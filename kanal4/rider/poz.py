import numpy as np
# blender -b sahne.blend --python poz.py -- <klasör> <saniye> ; KAM='x,y,z;hx,hy,hz;açı' (koltuk ekseninde) EN BOY ORN
import sys,os; s=open('/home/user/Filmler/kanal4/swing2/cek.py').read(); E0=os.environ; E0['BUL']='0'; E0['IKIZ']='0'; E0['FPS']='24'; E0['CEK']='ozel'
s=s.replace("else: yer=P0+Y*5","elif CEK=='ozel': a_,b_,c_=E('KAM').split(';'); yer=m@V(eval('('+a_+')')); hed=m@V(eval('('+b_+')')); fov=float(c_)\n    else: yer=P0+Y*5"); bas,son=s.split("for j,k in enumerate(kare):"); exec(bas)
with bpy.data.libraries.load('/dev/shm/swing2/bas3.blend') as (a,b): b.objects=[o for o in a.objects if o.startswith('rd_')]   # yüz: yuz.py
for o in b.objects: S.collection.objects.link(o)
BS=next(o for o in b.objects if o.name.startswith('rd_bas')); BS.parent=K; BS.scale=(1.27,)*3; BS.location=eval(E('BASYER','(0,-.112,.818)')); BS.rotation_euler=tuple(math.radians(float(q)) for q in E('BAK','0,0,0').split(','))   # öne/yana/dönüş
def giysi():
    global dn
    # balıkçı yaka: kazağın kumaşıyla, katlanmış ve fitilli
    import numpy as np
    KZ=next((m for m in bpy.data.materials if any(q in m.name.lower() for q in ('kazak','tisort','gomlek','ust'))),None); print('YAKA',KZ and KZ.name)
    pr=[(-.125,.100),(-.095,.086),(-.078,.070),(-.060,.060),(-.042,.056),(-.030,.056),(-.023,.059),(-.020,.063),(-.024,.067),(-.040,.070),(-.056,.072),(-.066,.071),(-.068,.066)]; n_=240; v=[]; f=[]
    for z,r in pr:
        for q in range(n_): a=2*math.pi*q/n_; rr=r*(1+.016*math.cos(a*60)); v.append((rr*.97*math.cos(a),-.012+rr*1.02*math.sin(a)+.10*max(0,z+.10)*.5,z-.010*math.sin(a)))
    for i_ in range(len(pr)-1):
        for q in range(n_): f.append((i_*n_+q,i_*n_+(q+1)%n_,(i_+1)*n_+(q+1)%n_,(i_+1)*n_+q))
    me=bpy.data.meshes.new('yaka'); me.from_pydata(v,[],f); me.materials.append(KZ); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new('rd_yaka',me); S.collection.objects.link(o); o.parent=K; o.location=(0,-.135,.715)
    def dn(ad,renk,r,**k):
        m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=r; [b.inputs[a.replace('_',' ')].__setattr__('default_value',q) for a,q in k.items()]; return m
giysi()
def sisir(Q):   # tombul gövde: eksenden dışa pürüzsüz genişleme (kollar hariç)
    w=np.exp(-((Q[:,2]-.24)/.19)**2)*np.clip((.27-np.abs(Q[:,0]))/.09,0,1); w=w*w*(3-2*w); k=float(E('GOBEK','.40')); Q[:,0]*=1+k*.75*w; Q[:,1]=-.16+(Q[:,1]+.16)*(1+k*w)+.02*w
sisir(UP); sisir(BP)
for o_,g_ in((UST,.012),(KT,.020)): q_=o_.modifiers.new('tombul','DISPLACE'); q_.strength=g_; q_.mid_level=0
def canta():   # kırmızı sırt çantası: gövde + ön cep + kapak + fermuar + askılar (kazağa ışınla oturur)
    import bmesh; from mathutils.bvhtree import BVHTree
    KU=dn('rd_canta',(.50,.006,.005),.6); KO=dn('rd_canta2',(.28,.004,.004),.66); DR=dn('rd_deri',(.30,.13,.045),.5); MT=dn('rd_metal',(.80,.62,.30),.25,Metallic=1.)
    nt=KU.node_tree; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=900; d=nt.nodes.new('ShaderNodeBump'); d.inputs['Distance'].default_value=.0006; d.inputs['Strength'].default_value=.5; nt.links.new(n.outputs[0],d.inputs['Height']); nt.links.new(d.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
    def kutu(yer,b,r,m,us=.0):
        me=bpy.data.meshes.new('cn'); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
        for v in bm.verts: k=1-us*(v.co.z>0); v.co=V((v.co.x*b[0]*k,v.co.y*b[1]*k,v.co.z*b[2]))
        bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*6); o=bpy.data.objects.new('rd_canta',me); S.collection.objects.link(o); o.parent=K; o.location=yer; q=o.modifiers.new('b','BEVEL'); q.width=r; q.segments=8; q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=1; return o
    S.frame_set(int(kare[0])); bac(kare[0]/FPS); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); e=UST.evaluated_get(dg); me=e.to_mesh(); M_=K.matrix_world.inverted()@UST.matrix_world; vv=[M_@v.co for v in me.vertices]; bv=BVHTree.FromPolygons(vv,[tuple(p.vertices) for p in me.polygons]); ya=[v.y for v in vv if abs(v.x)<.10 and .30<v.z<.50]; arka=min(ya); print('CANTA arka',round(arka,3),'on',round(max(ya),3))
    Yc=arka-.075; kutu((0,Yc,.43),(.31,.17,.42),.055,KU,.12); kutu((0,Yc-.09,.345),(.23,.08,.20),.032,KU); kutu((0,Yc-.045,.60),(.27,.14,.10),.040,KO,.10); kutu((0,Yc-.118,.57),(.035,.012,.13),.005,DR); kutu((0,Yc-.126,.525),(.028,.008,.022),.003,MT)
    for s_ in(1,-1):
        yol=[]; no=[]
        for a in np.linspace(math.radians(205),math.radians(8),46):   # arkadan omuz üstünden göğse
            w=max(0,math.radians(45)-a)/math.radians(60); x=s_*(.090+.020*w); mer=V((x,-.13,.42)); d=V((0,math.cos(a),math.sin(a))); h=bv.ray_cast(mer+d*.7,-d)
            if h[0] is not None: yol.append(h[0]+d*.0085); no.append(d)
        zb=yol[-1].z; toka=len(yol)-1
        for q in range(1,41):                                             # göğüsten yana, koltuk altından çantanın altına
            t=q/40; fi=math.radians(34+128*t**.9); z=zb-(zb-.245)*(1-(1-t)**1.7); mer=V((0,-.17,z)); d=V((s_*math.sin(fi),math.cos(fi),0)); h=bv.ray_cast(mer,d); R_=h[3] or 9
            while h[0] is not None:                                        # kumaşın dış katı (iç kat + kalınlık)
                h2=bv.ray_cast(h[0]+d*.0008,d)
                if h2[0] is None or h2[3]>.045: break
                R_+=h2[3]; h=(h2[0],h2[1],h2[2],R_)
            if h[0] is not None and h[3]<.34: yol.append(h[0]+d*.0125); no.append(d)
        son_=V((s_*.11,Yc+.05,.255)); yol.append(son_); no.append(no[-1])
        for _ in range(7): yol=[yol[0]]+[(yol[i-1]+yol[i]*2+yol[i+1])/4 for i in range(1,len(yol)-1)]+[yol[-1]]
        v=[];f=[];ns=12
        for i,pp in enumerate(yol):
            tg=(yol[min(i+1,len(yol)-1)]-yol[max(0,i-1)]).normalized(); y_=tg.cross(no[i]).normalized(); d=y_.cross(tg)
            for q in range(ns): a=2*math.pi*q/ns; c_,s2=math.cos(a),math.sin(a); v.append(pp+y_*math.copysign(abs(c_)**.5,c_)*(.024-.008*min(1,max(0,i-toka)/6))+d*math.copysign(abs(s2)**.7,s2)*.0075)
        for i in range(len(yol)-1):
            for q in range(ns): f.append((i*ns+q,i*ns+(q+1)%ns,(i+1)*ns+(q+1)%ns,(i+1)*ns+q))
        me=bpy.data.meshes.new('aski'); me.from_pydata(v,[],f); me.materials.append(KU); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new('rd_aski',me); S.collection.objects.link(o); o.parent=K
        i=toka; o=kutu(yol[i]+no[i]*.007,(.056,.010,.026),.004,MT); o.rotation_euler=(-.1,0,0)
canta()
if E('DOL'):   # dolgu ışığı: kamera yanında yumuşak pano (gözde parıltı)
    y_,g_=E('DOL').split(';'); l=bpy.data.lights.new('dolgu','AREA'); l.energy=float(g_); l.size=.55; l.color=(1,.95,.88); o=bpy.data.objects.new('dolgu',l); S.collection.objects.link(o); o.parent=K; o.location=V(eval(y_)); o.rotation_euler=(V((0,-.1,.75))-o.location).to_track_quat('-Z','Y').to_euler()
for o in bpy.data.objects:
    if o.name.startswith(('dis','uzk')): o.hide_render=True
if E('GUN'):   # güneş yönünü kareye göre çevir
    g=next(o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN'); az,el,gu=map(float,E('GUN').split(',')); g.rotation_euler=(math.radians(90-el),0,math.radians(180-az)); g.data.energy=gu
S.render.resolution_x=EN; S.render.resolution_y=int(E('BOY',EN)); exec("for j,k in enumerate(kare):"+son)
