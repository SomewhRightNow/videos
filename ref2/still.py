# ILLUSTRATED MATCH STILL test (user 29.11 ref: X @emrahc_ 'Fenerbahçe fişi çekti' card): stylised 3D render with flat kit
# colours (shirt/shorts/socks by height), outline (Freestyle), broadcast-high camera, glowing ball trail. Our own scene, no footage.
import bpy, math, os, sys
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[-1] if sys.argv[-1].endswith('.png') else '/tmp/still.png'
src = open(os.path.join(HERE, 'scene.py')).read().split('# ------------------------------------------------------------------ players')[0]
sys.argv = ['x', 'ref', '/tmp/none', '1']; exec(compile(src, 'scene_base', 'exec'))
# crowd in home colours (yellow / navy specks)
E = cr.color_ramp.elements
for e, c in zip(E, [(0.004, 0.005, 0.02, 1), (0.02, 0.03, 0.12, 1), (0.85, 0.62, 0.02, 1), (0.04, 0.06, 0.25, 1), (0.9, 0.85, 0.7, 1)]): e.color = c
def kit_mat(name, shirt, shorts, socks, skin=(0.42, 0.25, 0.16), hair=(0.03, 0.02, 0.02), stripes=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.75
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sp.inputs[0])
    rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.interpolation = 'CONSTANT'; E = rp.color_ramp.elements
    E[0].color = (*socks, 1); E[1].position = 0.955; E[1].color = (*hair, 1)
    for pos, c in ((0.27, shorts), (0.47, shirt), (0.83, skin)): e = E.new(pos); e.color = (*c, 1)
    nt.links.new(sp.outputs['Z'], rp.inputs[0])
    if stripes:  # vertical stripes on the shirt band
        wv = nt.nodes.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'X'; wv.inputs['Scale'].default_value = 6
        st = nt.nodes.new('ShaderNodeMath'); st.operation = 'GREATER_THAN'; st.inputs[1].default_value = 0.5; nt.links.new(wv.outputs['Fac'], st.inputs[0])
        band = nt.nodes.new('ShaderNodeMapRange'); band.interpolation_type = 'STEPPED'; nt.links.new(sp.outputs['Z'], band.inputs['Value'])
        lo = nt.nodes.new('ShaderNodeMath'); lo.operation = 'GREATER_THAN'; lo.inputs[1].default_value = 0.47; nt.links.new(sp.outputs['Z'], lo.inputs[0])
        hi = nt.nodes.new('ShaderNodeMath'); hi.operation = 'LESS_THAN'; hi.inputs[1].default_value = 0.83; nt.links.new(sp.outputs['Z'], hi.inputs[0])
        a1 = nt.nodes.new('ShaderNodeMath'); a1.operation = 'MULTIPLY'; nt.links.new(lo.outputs[0], a1.inputs[0]); nt.links.new(hi.outputs[0], a1.inputs[1])
        a2 = nt.nodes.new('ShaderNodeMath'); a2.operation = 'MULTIPLY'; nt.links.new(a1.outputs[0], a2.inputs[0]); nt.links.new(st.outputs[0], a2.inputs[1])
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(a2.outputs[0], mx.inputs['Factor']); nt.links.new(rp.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*stripes, 1)
        nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    else: nt.links.new(rp.outputs[0], b.inputs['Base Color'])
    return m
FB = kit_mat('fb', srgb((250, 205, 20)), srgb((18, 28, 72)), srgb((250, 205, 20)), stripes=srgb((18, 28, 72)))
AW = kit_mat('aw', srgb((140, 195, 235)), srgb((245, 245, 245)), srgb((140, 195, 235)))
GKM = kit_mat('gk', srgb((220, 40, 150)), srgb((220, 40, 150)), srgb((220, 40, 150)))
REF = kit_mat('ref', srgb((220, 30, 30)), srgb((15, 15, 15)), srgb((15, 15, 15)))
def man(x, y, face, m, anim='run', frame=1):
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(HERE, 'assets/Xbot.glb'))
    new = [o for o in bpy.data.objects if o not in before]; arm = [o for o in new if o.type == 'ARMATURE'][0]
    for o in new:
        if o.type == 'MESH' and o.name.startswith('Icosphere'): bpy.data.objects.remove(o, do_unlink=True)
    for o in [o for o in bpy.data.objects if o.parent == arm and o.type == 'MESH']: o.data.materials.clear(); o.data.materials.append(m)
    act = bpy.data.actions.get(anim) or [a for a in bpy.data.actions if a.name.startswith(anim)][0]
    arm.animation_data_create(); arm.animation_data.action = None; tr = arm.animation_data.nla_tracks.new(); s = tr.strips.new(anim, 1 - frame, act)
    try: s.action_slot = act.slots[0]
    except Exception: pass
    s.repeat = 40; arm.rotation_mode = 'XYZ'; arm.location = (x, y, 0); arm.rotation_euler = (0, 0, math.radians(face) + math.pi / 2); return arm
# attack towards the goal at x=0. shooter at the box corner (like the reference), defenders and runners around
SH = man(-15.5, -12.5, 25, FB, frame=9)
for (x, y, f, m, fr) in [(-12.0, -14.0, 150, AW, 3), (-8.5, -18.5, 40, FB, 13), (-14.5, -4.5, -20, AW, 5), (-11.5, -2.0, -30, AW, 11), (-9.0, 1.5, -45, AW, 7),
                         (-20.0, 3.0, 10, FB, 2), (-24.0, 9.0, 0, FB, 15), (-18.5, 11.5, 20, AW, 4), (-27.0, 15.0, 5, AW, 10), (-31.0, -4.0, 0, AW, 6),
                         (-36.0, 18.0, -10, FB, 12), (-22.0, -22.0, 60, AW, 8)]: man(x, y, f, m, fr=fr) if False else man(x, y, f, m, frame=fr)
man(-31.0, 8.5, 20, REF, frame=3); man(-1.2, 1.0, 180, GKM, anim='idle', frame=10)
# ball + glowing trail from the shooter's foot towards goal
bp = [Vector((-14.7, -11.9, 0.15)), Vector((-9.5, -7.5, 1.6)), Vector((-5.5, -3.8, 2.0))]
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.17, location=bp[-1]); bpy.context.object.data.materials.append(mat('ball', (0.95, 0.95, 0.95), 0.3))
cu = bpy.data.curves.new('trail', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.05; sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(bp) - 1)
for p, v in zip(sp.bezier_points, bp): p.co = v; p.handle_left_type = p.handle_right_type = 'AUTO'
tro = bpy.data.objects.new('trail', cu); bpy.context.collection.objects.link(tro); tro.data.materials.append(mat('glow', (1.0, 0.8, 0.1), 0.2, 25))
# camera: broadcast-high, from the side, like the reference
bpy.ops.object.camera_add(location=(-30, -42, 17)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 34
cam.rotation_euler = (Vector((-10, -4, 0)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
sc.frame_set(1)
r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SPP', '24')); sc.cycles.use_denoising = True
r.resolution_x, r.resolution_y = int(os.environ.get('RX', '1672')), int(os.environ.get('RY', '941')); r.resolution_percentage = int(os.environ.get('PCT', '100'))
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
r.use_freestyle = True; r.line_thickness_mode = 'ABSOLUTE'; r.line_thickness = 1.4
ls = sc.view_layers[0].freestyle_settings.linesets[0] if sc.view_layers[0].freestyle_settings.linesets else sc.view_layers[0].freestyle_settings.linesets.new('l')
ls.linestyle = ls.linestyle or bpy.data.linestyles.new('ls'); ls.linestyle.color = (0.05, 0.05, 0.06)
r.filepath = OUT; r.image_settings.file_format = 'PNG'; bpy.ops.render.render(write_still=True); print('OK', OUT)
