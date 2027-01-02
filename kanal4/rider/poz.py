# blender -b sahne.blend --python poz.py -- <klasör> <saniye> ; KAM='x,y,z;hx,hy,hz;açı' (koltuk ekseninde) EN BOY ORN
import sys,os; s=open('/home/user/Filmler/kanal4/swing2/cek.py').read(); E0=os.environ; E0['BUL']='0'; E0['IKIZ']='0'; E0['FPS']='24'; E0['CEK']='ozel'
s=s.replace("else: yer=P0+Y*5","elif CEK=='ozel': a_,b_,c_=E('KAM').split(';'); yer=m@V(eval('('+a_+')')); hed=m@V(eval('('+b_+')')); fov=float(c_)\n    else: yer=P0+Y*5"); bas,son=s.split("for j,k in enumerate(kare):"); exec(bas)
with bpy.data.libraries.load('/dev/shm/swing2/bas.blend') as (a,b): b.objects=[o for o in a.objects if o.startswith('rd_')]   # yüz: yuz.py
for o in b.objects: S.collection.objects.link(o)
BS=next(o for o in b.objects if o.name.startswith('rd_bas')); BS.parent=K; BS.location=eval(E('BASYER','(0,-.135,.715)')); BS.rotation_euler=tuple(math.radians(float(q)) for q in E('BAK','0,0,0').split(','))   # öne/yana/dönüş
# balıkçı yaka: kazağın kumaşıyla, katlanmış ve fitilli
import numpy as np
KZ=next((m for m in bpy.data.materials if any(q in m.name.lower() for q in ('kazak','tisort','gomlek','ust'))),None); print('YAKA',KZ and KZ.name)
pr=[(-.112,.112),(-.095,.094),(-.078,.080),(-.060,.073),(-.042,.071),(-.030,.0725),(-.023,.076),(-.020,.0805),(-.024,.0845),(-.040,.0865),(-.056,.0865),(-.066,.084),(-.068,.078)]; n_=240; v=[]; f=[]
for z,r in pr:
    for q in range(n_): a=2*math.pi*q/n_; rr=r*(1+.016*math.cos(a*60)); v.append((rr*.97*math.cos(a),-.012+rr*1.02*math.sin(a)+.10*max(0,z+.10)*.5,z-.010*math.sin(a)))
for i_ in range(len(pr)-1):
    for q in range(n_): f.append((i_*n_+q,i_*n_+(q+1)%n_,(i_+1)*n_+(q+1)%n_,(i_+1)*n_+q))
me=bpy.data.meshes.new('yaka'); me.from_pydata(v,[],f); me.materials.append(KZ); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new('rd_yaka',me); S.collection.objects.link(o); o.parent=K; o.location=BS.location
for o in bpy.data.objects:
    if o.name.startswith(('dis','uzk')): o.hide_render=True
if E('GUN'):   # güneş yönünü kareye göre çevir
    g=next(o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN'); az,el,gu=map(float,E('GUN').split(',')); g.rotation_euler=(math.radians(90-el),0,math.radians(180-az)); g.data.energy=gu
S.render.resolution_x=EN; S.render.resolution_y=int(E('BOY',EN)); exec("for j,k in enumerate(kare):"+son)
