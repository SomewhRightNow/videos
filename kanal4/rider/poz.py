# blender -b sahne.blend --python poz.py -- <klasör> <saniye> ; KAM='x,y,z;hx,hy,hz;açı' (koltuk ekseninde) EN BOY ORN
import sys,os; s=open('/home/user/Filmler/kanal4/swing2/cek.py').read(); E0=os.environ; E0['BUL']='0'; E0['IKIZ']='0'; E0['FPS']='24'; E0['CEK']='ozel'
s=s.replace("else: yer=P0+Y*5","elif CEK=='ozel': a_,b_,c_=E('KAM').split(';'); yer=m@V(eval('('+a_+')')); hed=m@V(eval('('+b_+')')); fov=float(c_)\n    else: yer=P0+Y*5"); bas,son=s.split("for j,k in enumerate(kare):"); exec(bas)
with bpy.data.libraries.load('/dev/shm/swing2/bas.blend') as (a,b): b.objects=[o for o in a.objects if o.startswith('rd_')]   # yüz: yuz.py
for o in b.objects: S.collection.objects.link(o)
BS=next(o for o in b.objects if o.name.startswith('rd_bas')); BS.parent=K; BS.scale=(1.06,)*3; BS.location=eval(E('BASYER','(0,-.118,.822)')); BS.rotation_euler=tuple(math.radians(float(q)) for q in E('BAK','0,0,0').split(','))   # öne/yana/dönüş
def giysi():
    # balıkçı yaka: kazağın kumaşıyla, katlanmış ve fitilli
    import numpy as np
    KZ=next((m for m in bpy.data.materials if any(q in m.name.lower() for q in ('kazak','tisort','gomlek','ust'))),None); print('YAKA',KZ and KZ.name)
    pr=[(-.112,.112),(-.095,.090),(-.078,.070),(-.060,.060),(-.042,.056),(-.030,.056),(-.023,.059),(-.020,.063),(-.024,.067),(-.040,.070),(-.056,.072),(-.066,.071),(-.068,.066)]; n_=240; v=[]; f=[]
    for z,r in pr:
        for q in range(n_): a=2*math.pi*q/n_; rr=r*(1+.016*math.cos(a*60)); v.append((rr*.97*math.cos(a),-.012+rr*1.02*math.sin(a)+.10*max(0,z+.10)*.5,z-.010*math.sin(a)))
    for i_ in range(len(pr)-1):
        for q in range(n_): f.append((i_*n_+q,i_*n_+(q+1)%n_,(i_+1)*n_+(q+1)%n_,(i_+1)*n_+q))
    me=bpy.data.meshes.new('yaka'); me.from_pydata(v,[],f); me.materials.append(KZ); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new('rd_yaka',me); S.collection.objects.link(o); o.parent=K; o.location=(0,-.135,.715)
    def dn(ad,renk,r,**k):
        m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=r; [b.inputs[a.replace('_',' ')].__setattr__('default_value',q) for a,q in k.items()]; return m
    # boyunda kırmızı kulaklık
    KM=dn('rd_kirmizi',(.62,.018,.014),.28,Coat_Weight=.6); SY=dn('rd_siyah',(.018,.018,.020),.55); GM=dn('rd_metal',(.75,.74,.72),.25,Metallic=1.); KL=bpy.data.objects.new('rd_kulaklik',None); S.collection.objects.link(KL); KL.parent=K; KL.location=eval(E('KUL','(0,-.135,.655)'))
    def halka(ad,yol,gen,kal,m,ns=20):
        v=[];f=[];n=len(yol)
        for i,p in enumerate(yol):
            tg=(yol[min(i+1,n-1)]-yol[max(0,i-1)]).normalized(); up=V((0,0,1)); up=(up-tg*up.dot(tg)).normalized(); d=tg.cross(up)
            for q in range(ns): a=2*math.pi*q/ns; c_,s_=math.cos(a),math.sin(a); v.append(p+up*math.copysign(abs(c_)**.6,c_)*gen+d*math.copysign(abs(s_)**.6,s_)*kal)
        for i in range(n-1):
            for q in range(ns): f.append((i*ns+q,i*ns+(q+1)%ns,(i+1)*ns+(q+1)%ns,(i+1)*ns+q))
        f+=[tuple(range(ns)),tuple(range((n-1)*ns,n*ns))[::-1]]; me=bpy.data.meshes.new(ad); me.from_pydata(v,[],f); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new(ad,me); S.collection.objects.link(o); o.parent=KL
    halka('rd_bant',[V((.102*math.cos(a),-.004+.098*math.sin(a),.012+.020*max(0,-math.sin(a)))) for a in np.linspace(math.radians(-188),math.radians(8),60)],.011,.0045,KM)
    for s_ in(1,-1):
        for r,h,x0,m in((.034,.016,.000,KM),(.0355,.012,-.014,SY),(.020,.003,.0095,GM)):
            me=bpy.data.meshes.new('kup'); import bmesh; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=64,radius1=r,radius2=r,depth=h); bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new('rd_kup',me); S.collection.objects.link(o); o.parent=KL; q=o.modifiers.new('b','BEVEL'); q.width=min(.0045,h*.45); q.segments=4; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
            yn=V((s_*.80,.60,.10)).normalized(); o.location=V((s_*.088,.046,-.006))+yn*x0; o.rotation_euler=yn.to_track_quat('Z','Y').to_euler()
giysi()
if E('DOL'):   # dolgu ışığı: kamera yanında yumuşak pano (gözde parıltı)
    y_,g_=E('DOL').split(';'); l=bpy.data.lights.new('dolgu','AREA'); l.energy=float(g_); l.size=.55; l.color=(1,.95,.88); o=bpy.data.objects.new('dolgu',l); S.collection.objects.link(o); o.parent=K; o.location=V(eval(y_)); o.rotation_euler=(V((0,-.1,.75))-o.location).to_track_quat('-Z','Y').to_euler()
for o in bpy.data.objects:
    if o.name.startswith(('dis','uzk')): o.hide_render=True
if E('GUN'):   # güneş yönünü kareye göre çevir
    g=next(o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN'); az,el,gu=map(float,E('GUN').split(',')); g.rotation_euler=(math.radians(90-el),0,math.radians(180-az)); g.data.energy=gu
S.render.resolution_x=EN; S.render.resolution_y=int(E('BOY',EN)); exec("for j,k in enumerate(kare):"+son)
