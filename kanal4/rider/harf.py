"""YUFFLO 3B harfleri: saydam zemin, arkadan gün batımı. blender -b -t 2 --python harf.py -- <png>"""
import bpy,sys,math; from mathutils import Vector as V; A=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
c=bpy.data.curves.new('y','FONT'); c.body='YUFFLO'; c.font=bpy.data.fonts.load('/home/user/Filmler/fonts/Anton-Regular.ttf'); c.extrude=.115; c.offset=-.006; c.bevel_depth=.012; c.bevel_resolution=3; c.space_character=1.13; c.align_x='CENTER'
m=bpy.data.materials.new('k'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.93,.88,.80,1); b.inputs['Roughness'].default_value=.38; b.inputs['Coat Weight'].default_value=.25
t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=60; bu=n.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.05; n.links.new(t.outputs[0],bu.inputs['Height']); n.links.new(bu.outputs[0],b.inputs['Normal'])
o=bpy.data.objects.new('y',c); S.collection.objects.link(o); o.rotation_euler=(math.radians(90),0,math.radians(-13)); c.materials.append(m)
def isik(k,h,g,r,b_): l=bpy.data.lights.new('a','AREA'); l.energy=g; l.color=r; l.size=b_; q=bpy.data.objects.new('a',l); q.location=k; q.rotation_euler=(V(h)-V(k)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q)
def gun(y,g,r): l=bpy.data.lights.new('g','SUN'); l.energy=g; l.color=r; l.angle=.06; q=bpy.data.objects.new('g',l); q.rotation_euler=V(y).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q)
gun((-1,-.12,-.42),9,(1,.42,.10)); isik((1.5,-4.5,2.2),(0,0,.45),210,(1,.86,.70),2.5); isik((-4,-3,1.2),(0,0,.4),60,(.50,.62,1),3)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; g=w.node_tree.nodes['Background']; g.inputs[0].default_value=(.60,.55,.66,1); g.inputs[1].default_value=.30
k=bpy.data.objects.new('k',bpy.data.cameras.new('k')); S.collection.objects.link(k); S.camera=k; k.data.lens=100; k.location=(0,-5.6,.95); k.rotation_euler=(V((0,0,.42))-k.location).to_track_quat('-Z','Y').to_euler()
S.render.resolution_x,S.render.resolution_y=1700,760; S.render.engine='CYCLES'; C=S.cycles; C.samples=24; C.use_denoising=True; S.render.film_transparent=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.render.image_settings.color_mode='RGBA'; S.render.filepath=A[0]; bpy.ops.render.render(write_still=True); print('HARF')
