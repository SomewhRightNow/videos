"""Otto banner arkası: gerçek Paris sahnesi, akşam ışığı, salıncaksız. blender -b -t 2 /dev/shm/sal/sahne.blend --python arka.py -- cikti.png ; env KAM='yer;hedef;fov' EN BOY ORN GUN='yüks,yön,enerji'"""
import bpy,sys,os,math; from mathutils import Vector as V; E=os.environ.get; A=sys.argv[sys.argv.index('--')+1:]; S=bpy.context.scene
kl=bpy.data.objects['koltuk']
for o in bpy.data.objects:
    if o.parent==kl or o.name in('kol','Torus') or o.name.startswith('uzk'): o.hide_render=True
g=bpy.data.objects['gunes']; h,az,en=map(float,E('GUN','9,-38,4.5').split(',')); g.rotation_euler=(math.radians(90-h),0,math.radians(az)); g.data.energy=en; g.data.color=(1,.50,.22)
y,t,f=E('KAM','420,-420,110;0,0,120;60').split(';'); y=V(eval('('+y+')')); t=V(eval('('+t+')')); k=bpy.data.objects['kam']; k.parent=None; k.rotation_mode='XYZ'; k.location=y; k.rotation_euler=(t-y).to_track_quat('-Z','Y').to_euler(); k.data.angle=math.radians(float(f)); S.camera=k
for q in bpy.data.materials: q.cycles.emission_sampling='NONE'
S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=int(E('ORN','6')); c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=3; c.diffuse_bounces=1; c.caustics_reflective=False
S.render.use_motion_blur=False; S.render.resolution_x=int(E('EN','760')); S.render.resolution_y=int(E('BOY','428')); S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=float(E('POZ','0')); S.render.image_settings.file_format='PNG'; S.render.filepath=A[0]; bpy.ops.render.render(write_still=True); print('CIZILDI')
