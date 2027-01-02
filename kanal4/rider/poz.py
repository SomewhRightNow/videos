# blender -b sahne.blend --python poz.py -- <klasör> <saniye> ; KAM='x,y,z;hx,hy,hz;açı' (koltuk ekseninde) EN BOY ORN
import sys,os; s=open('/home/user/Filmler/kanal4/swing2/cek.py').read(); E0=os.environ; E0['BUL']='0'; E0['IKIZ']='0'; E0['FPS']='24'; E0['CEK']='ozel'
s=s.replace("else: yer=P0+Y*5","elif CEK=='ozel': a_,b_,c_=E('KAM').split(';'); yer=m@V(eval('('+a_+')')); hed=m@V(eval('('+b_+')')); fov=float(c_)\n    else: yer=P0+Y*5"); bas,son=s.split("for j,k in enumerate(kare):"); exec(bas)
sys.path.insert(0,'/home/user/Filmler/kanal4/rider'); import karakter as KR
KR.kask(K,eval(E('KASK','(0,-.135,.80)')),float(E('EGIM','0')))
for o in bpy.data.objects:
    if o.name.startswith(('dis','uzk')): o.hide_render=True
if E('ORD'): x_,d_,b_,y_=E('ORD').split(';'); KR.ordek(K,eval(x_),float(b_),float(d_),float(y_))
if E('GUN'):   # güneş yönünü kareye göre çevir
    g=next(o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SUN'); az,el,gu=map(float,E('GUN').split(',')); g.rotation_euler=(math.radians(90-el),0,math.radians(180-az)); g.data.energy=gu
S.render.resolution_x=EN; S.render.resolution_y=int(E('BOY',EN)); exec("for j,k in enumerate(kare):"+son)
