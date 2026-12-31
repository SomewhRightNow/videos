import sys,bpy; sys.path.insert(0,'/home/user/Filmler/kanal4/nhfilm'); bpy.ops.wm.read_factory_settings(use_empty=True); import ucak; d,R=ucak.kur()
for i in bpy.data.images:
    if i.size[0]>2048: i.scale(2048,2048)
d.scale=[1/9]*3; bpy.ops.export_scene.gltf(filepath='/dev/shm/uf/ucak.glb',export_apply=True,export_image_format='JPEG',export_yup=True)
