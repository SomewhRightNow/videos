"""Açılış: Yufflo'nun yüzü -> etrafından dolan -> arkası + Burj -> başının içinden geçip POV'un 0. karesi. Tek çekim.
blender -b -t 2 sahne.blend --python acilis.py -- <klasör> <kareler: 0,10,.. | a-b> ; EN=1440 ORN=4 N=72 ; GECIS karelerinde ek olarak p_*.jpg (başsız) çizer"""
import os,sys,math
os.environ.update(CEK='ozel',KAM='0,2,1;0,0,.7;50',DOL=os.environ.get('DOL','(-.75,1.3,1.3);13'),BUL='0',IKIZ='0',FPS='24'); AR=sys.argv[sys.argv.index('--')+1:]; ISTE=AR[1]; sys.argv[sys.argv.index('--')+2]='0'
s_=open('/home/user/Filmler/kanal4/rider/poz.py').read(); i_=s_.index("for o in bpy.data.objects:\n    if o.name.startswith(('dis','uzk'))"); exec(s_[:i_])
for o in bpy.data.objects:
    if o.name.startswith(('dis','uzk')): o.hide_render=True
NK=int(E('N','72')); HIZ=.55; EN=int(E('EN','360')); EH=EN*16//9
# (an 0-1, kamera yeri koltuk ekseninde, bakılan nokta, açı, başın dönüşü)
YOL=[(0,(-.42,1.50,1.02),(0,-.06,.74),46,(2,0,-14)),(.30,(-.80,1.20,1.06),(0,-.06,.74),48,(2,3,-30)),(.56,(-1.50,-.55,1.20),(0,.0,.72),58,(0,0,-8)),(.76,(-.62,-1.55,1.24),(.02,.3,.80),66,(-4,0,2)),(.90,(-.10,-.95,1.02),(.02,.9,.70),76,(-8,0,4)),(1.,(0,-.09,.79),(0,1,.5),88,(-10,0,4))]
if E('YOL'): YOL=eval(E('YOL'))
def kat(u):   # Catmull-Rom (zamanı düzensiz)
    T=[y[0] for y in YOL]; X=[np.array([*y[1],*y[2],y[3],*y[4]],float) for y in YOL]; j=max(0,min(len(T)-2,sum(t<=u for t in T)-1)); h=T[j+1]-T[j]; w=(u-T[j])/h
    eg=lambda q:(X[q+1]-X[q-1])/(T[q+1]-T[q-1]) if 0<q<len(T)-1 else (X[1]-X[0])/(T[1]-T[0])*.3 if q==0 else (X[-1]-X[-2])/(T[-1]-T[-2])
    return (2*w**3-3*w**2+1)*X[j]+(w**3-2*w**2+w)*h*eg(j)+(-2*w**3+3*w**2)*X[j+1]+(w**3-w**2)*h*eg(j+1)
GIZ=[o for o in bpy.data.objects if o.name.startswith('rd_')]+[UST,BNT]; TM=[(m,m.strength) for o in(UST,KT) for m in o.modifiers if m.name.startswith('tombul')]; LI=bpy.data.objects['dolgu'].data; LG=LI.energy; SM=lambda x:(lambda q:q*q*(3-2*q))(max(0,min(1,x)))
ESK=[o.hide_render for o in GIZ]
def kur(k,bas=True):
    global CEK
    t=(NK-k)/FPS*HIZ; u=k/NK; S.frame_set(k); bac(t); CEK='pov'; poz(t); M=K.matrix_world.copy(); R=M.inverted()@kam.matrix_world; a1=kam.data.angle; x=kat(u); y,h=V(x[:3]),V(x[3:6]); f=(h-y).normalized(); sg=f.cross(V((0,0,1))).normalized(); q=Matrix((sg,sg.cross(f),-f)).transposed().to_quaternion(); w=SM((u-.72)/.26)
    q=q.slerp(R.to_quaternion(),w); m=q.to_matrix().to_4x4(); m.translation=y.lerp(R.translation,SM((u-.9)/.1)); kam.matrix_world=M@m; kam.data.angle=math.radians(x[6])*(1-w)+a1*w; kam.data.clip_start=.01
    BS.rotation_euler=tuple(math.radians(v) for v in x[7:10]); z=1-SM((u-.80)/.12); LI.energy=LG*(1-SM((u-.35)/.25))
    for m_,g in TM: m_.strength=g*z
    for o,e in zip(GIZ,ESK): o.hide_render=e or not bas
S.render.resolution_x=EN; S.render.resolution_y=EH; out=AR[0]; os.makedirs(out,exist_ok=True); KR=range(*map(int,ISTE.split('-'))) if '-' in ISTE else [int(q) for q in ISTE.split(',')]
GEC=eval(E('GEC','(.915,.975)'))   # bu aralıkta iki sürüm de çizilir, kurguda karışır
for k in KR:
    u=k/NK
    for bas,ad in((True,'b'),(False,'p')):
        if bas and u>GEC[1] or not bas and u<GEC[0]: continue
        p=f'{out}/{ad}_{k:05d}.jpg'
        if '-' in ISTE and os.path.exists(p): continue
        t0=time.time(); kur(k,bas); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('KARE',ad,k,round(time.time()-t0,1),flush=True)
