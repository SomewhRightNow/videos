"""Objaverse (CC BY / CC0) araç + lamba modellerini temizler: +x ileri, yere basar, tek ağ -> /dev/shm/sal/arac.blend"""
import bpy,math,numpy as np; from mathutils import Matrix,Vector as V
D='/dev/shm/sal/oj/'; bpy.ops.wm.read_factory_settings(use_empty=True); C=bpy.context.scene.collection
IS=[('m186',4.55,0,1),('m67',4.6,0,1),('m194',4.9,0,1),('m190',5.1,0,0),('m193',4.7,0,1),('m129',4.35,0,1),('m1',11.5,0,0),('m133',0,0,0)]
for ad,boy,cev,boya in IS:
    once=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=D+ad+'.glb'); yn=[o for o in bpy.data.objects if o not in once]; me=[o for o in yn if o.type=='MESH']; bpy.context.view_layer.update()
    for o in me: o.data=o.data.copy(); o.data.transform(o.matrix_world); o.parent=None; o.matrix_world=Matrix()
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in me]; bpy.context.view_layer.objects.active=me[0]; bpy.ops.object.join(); o=bpy.context.object; [bpy.data.objects.remove(q) for q in list(bpy.data.objects) if q not in once and q!=o]
    c=np.empty(len(o.data.vertices)*3,'f4'); o.data.vertices.foreach_get('co',c); c=c.reshape(-1,3); lo,hi=np.percentile(c,.05,0),np.percentile(c,99.95,0); b=hi-lo
    if boy:
        R=Matrix.Rotation(math.pi/2,4,'Z') if b[1]>b[0] else Matrix(); s=boy/max(b[0],b[1])
    else: R=Matrix(); s=4.2/b[2]
    o.data.transform(R@Matrix.Scale(s,4)@Matrix.Translation(-V(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]))))
    if len(o.data.polygons)>30000: q=o.modifiers.new('d','DECIMATE'); q.ratio=30000/len(o.data.polygons); bpy.ops.object.modifier_apply(modifier='d')
    al=np.zeros(max(1,len(o.data.materials))); A=np.empty(len(o.data.polygons)); MI=np.empty(len(o.data.polygons),int); o.data.polygons.foreach_get('area',A); o.data.polygons.foreach_get('material_index',MI); np.add.at(al,MI,A); o.name=ad; o['boya']=int(al.argmax()) if boya else -1
    print('ARAC',ad,len(o.data.polygons),[round(x,2) for x in b*s],[(m.name[:14],round(a,1),[round(x,2) for x in next((n.inputs['Base Color'].default_value[:3] for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),(0,0,0))],any(n.type=='TEX_IMAGE' for n in m.node_tree.nodes)) for m,a in zip(o.data.materials,al) if a>.6])
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath='/dev/shm/sal/arac.blend')
