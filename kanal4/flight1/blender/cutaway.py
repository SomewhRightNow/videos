# Airliner cutaway (signature shot for the extreme-machines channel).
# Run: blender -b -P cutaway.py -- --out ../build/cut/ --still 1|0 --res 1280x720 --engine EEVEE|WORKBENCH
# Look: dark navy void, white "studio model" aircraft, the hidden crew-rest room glowing amber.
import bpy, math, sys, os
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
def arg(k, d):
    return argv[argv.index(k) + 1] if k in argv else d
OUT = arg('--out', '/tmp/cut/'); STILL = arg('--still', '1') == '1'
RW, RH = [int(v) for v in arg('--res', '1280x720').split('x')]
ENGINE = arg('--engine', 'EEVEE'); FRAMES = int(arg('--frames', '150'))
STILL_FRAME = int(arg('--frame', '120'))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def mat(name, col, emit=0.0, rough=0.45, metal=0.0, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha
    m.diffuse_color = (*col, alpha)   # workbench uses this
    return m

WHITE = mat('white', (0.86, 0.88, 0.92), rough=0.35)
GREY = mat('grey', (0.35, 0.38, 0.44), rough=0.5)
DARK = mat('dark', (0.06, 0.07, 0.10), rough=0.6)
SEAT = mat('seat', (0.10, 0.16, 0.32), rough=0.7)
AMBER = mat('amber', (1.0, 0.62, 0.10), emit=4.0, rough=0.4)
AMBERSOFT = mat('ambersoft', (1.0, 0.70, 0.30), emit=0.8, rough=0.6)
CUTEDGE = mat('cutedge', (0.95, 0.45, 0.10), emit=1.5)

def obj_add(o, m):
    o.data.materials.append(m); return o

def cyl(r, depth, loc, rot=(0, 0, 0), m=WHITE, verts=64, name='cyl'):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; return obj_add(o, m)

def box(size, loc, m=WHITE, rot=(0, 0, 0), name='box'):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = size; o.name = name
    bpy.ops.object.transform_apply(scale=True); return obj_add(o, m)

def smooth(o):
    for p in o.data.polygons: p.use_smooth = True

# ---------------- aircraft (x = nose direction, z up), fuselage radius 3, length ~62 m -------------
R = 3.0
fus = cyl(R, 44, (0, 0, 0), (0, math.pi / 2, 0), name='fuselage'); smooth(fus)
bpy.ops.mesh.primitive_uv_sphere_add(radius=R, location=(22, 0, 0), segments=64, ring_count=32)
nose = bpy.context.object; nose.scale = (2.2, 1, 1); obj_add(nose, WHITE); smooth(nose); nose.name = 'nose'
bpy.ops.mesh.primitive_cone_add(radius1=R, radius2=0.5, depth=16, location=(-30, 0, 0.9), rotation=(0, -math.pi / 2 - 0.11, 0), vertices=64)
tail = bpy.context.object; obj_add(tail, WHITE); smooth(tail); tail.name = 'tailcone'
# wings (swept), engines, fin, stabilisers
for s in (1, -1):
    w = box((7, 30, 0.5), (-2, s * 16, -1.9), rot=(0, 0, s * 0.5), name='wing'); w.rotation_euler[0] = s * 0.06
    box((2.6, 0.4, 1.4), (1.6, s * 10.5, -2.4), name='pylon')
    e = cyl(1.4, 5.5, (1.5, s * 10.5, -3.4), (0, math.pi / 2, 0), m=WHITE, name='engine'); smooth(e)
    ei = cyl(1.05, 0.3, (4.3, s * 10.5, -3.4), (0, math.pi / 2, 0), m=DARK, name='intake')
    st = box((4, 11, 0.3), (-33, s * 6, 1.3), rot=(0, 0, s * 0.55), name='stab')
fin = box((9, 0.4, 10), (-33, 0, 6.5), rot=(0, -0.55, 0), name='fin')

# ---------------- interior: cabin floor, seats, cockpit, crew rest above the cabin ----------------
floor = box((60, 5.4, 0.15), (-2, 0, -1.0), m=GREY, name='floor')
for i in range(26):
    x = 14 - i * 1.6
    for y in (-2.0, -1.4, -0.4, 0.2, 0.8, 1.8):
        box((0.7, 0.5, 0.9), (x, y, -0.5), m=SEAT, name='seat')
# cockpit bulkhead + two pilot seats + glare shield
box((0.2, 5.0, 4.0), (17.5, 0, 0.6), m=GREY, name='bulkhead')
for y in (-0.8, 0.8): box((0.8, 0.6, 1.0), (20.5, y, -0.4), m=DARK, name='pilotseat')
box((1.0, 3.0, 0.4), (22.5, 0, 0.4), m=DARK, name='panel')
# crew rest compartment: a low room ABOVE the ceiling, just behind the cockpit
CR = (14.0, 0, 2.05)   # centre
box((6.0, 3.6, 0.1), (CR[0], 0, CR[2] - 0.55), m=GREY, name='crewrest_floor')
box((6.0, 0.1, 1.15), (CR[0], -1.8, CR[2]), m=AMBERSOFT, name='crewrest_backwall')
box((6.0, 3.6, 0.1), (CR[0], 0, CR[2] + 0.6), m=GREY, name='crewrest_roof')
for y in (-0.9, 0.9):
    box((2.2, 1.0, 0.35), (CR[0] - 1.2, y, CR[2] - 0.32), m=AMBER, name='bunk')
    box((0.5, 0.8, 0.18), (CR[0] - 2.1, y, CR[2] - 0.08), m=WHITE, name='pillow')
box((0.8, 0.8, 0.7), (CR[0] + 1.8, 0.9, CR[2] - 0.2), m=AMBER, name='restseat')
box((0.6, 0.8, 1.9), (CR[0] + 2.6, -1.2, CR[2] - 1.3), m=GREY, name='stairs')   # the 'secret door' stair
# cabin ceiling line (so the room reads as ABOVE the cabin)
box((40, 4.8, 0.08), (-2, 0, 1.45), m=GREY, name='ceiling')

# ---------------- the cut: boolean away the near (+y) side of the upper front fuselage ---------------
cutter = box((34, 8, 7.4), (4, 4.0, 0.9), m=CUTEDGE, name='cutter'); cutter.display_type = 'WIRE'; cutter.hide_render = True
for o in (fus, nose):
    md = o.modifiers.new('cut', 'BOOLEAN'); md.object = cutter; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'
# the fuselage needs thickness so the cut edge reads as a skin
for o in (fus, nose):
    so = o.modifiers.new('skin', 'SOLIDIFY'); so.thickness = 0.12; so.offset = 0
    o.modifiers.move(1, 0) if False else None

# ---------------- world, lights, camera ----------------
world = bpy.data.worlds.new('w'); sc.world = world; world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.012, 0.02, 0.05, 1); world.color = (0.012, 0.02, 0.05)
world.node_tree.nodes['Background'].inputs['Strength'].default_value = 1.0
def light(kind, loc, energy, col=(1, 1, 1), size=5, rot=None):
    ld = bpy.data.lights.new(kind, kind); ld.energy = energy; ld.color = col
    if hasattr(ld, 'size'): ld.size = size
    o = bpy.data.objects.new(kind, ld); sc.collection.objects.link(o); o.location = loc
    if rot: o.rotation_euler = rot
    return o
light('AREA', (10, 30, 25), 30000, (0.85, 0.9, 1.0), size=20, rot=(math.radians(-50), 0, math.radians(180)))   # key, cool moonlight
light('AREA', (-30, -25, 10), 9000, (0.4, 0.55, 1.0), size=25, rot=(math.radians(70), 0, math.radians(-40)))     # rim
light('POINT', (CR[0], 0.5, CR[2] + 0.2), 300, (1, 0.65, 0.25))                                                   # warm glow in the room

cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.lens = 35; cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 4.0
tgt = bpy.data.objects.new('tgt', None); sc.collection.objects.link(tgt)
tc = cam.constraints.new('TRACK_TO'); tc.target = tgt; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
cam_d.dof.focus_object = tgt
# move: wide 3/4 view of the whole aircraft -> push in to the crew rest
sc.frame_start = 1; sc.frame_end = FRAMES
keys = [(1, (40, 70, 22), (-2, 0, 0)), (int(FRAMES * 0.45), (28, 34, 10), (6, 0, 0.5)), (FRAMES, (16.5, 9.5, 4.2), (CR[0], 0, CR[2] - 0.2))]
for f, cl, tl in keys:
    cam.location = cl; cam.keyframe_insert('location', frame=f)
    tgt.location = tl; tgt.keyframe_insert('location', frame=f)
for o in (cam, tgt):
    for fc in o.animation_data.action.fcurves if hasattr(o.animation_data.action, 'fcurves') else []:
        for k in fc.keyframe_points: k.interpolation = 'BEZIER'; k.easing = 'EASE_IN_OUT'
# glow pulse on the room once the camera arrives
for f, v in ((1, 0.8), (int(FRAMES * 0.55), 0.8), (int(FRAMES * 0.7), 3.0), (int(FRAMES * 0.85), 1.6)):
    b = AMBERSOFT.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; b.default_value = v; b.keyframe_insert('default_value', frame=f)

# ---------------- render settings ----------------
r = sc.render; r.resolution_x = RW; r.resolution_y = RH; r.fps = 30
if ENGINE == 'WORKBENCH':
    r.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading
    sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_cavity = True; sh.show_shadows = True
    sc.display.shading.cavity_type = 'BOTH'
else:
    r.engine = 'BLENDER_EEVEE'
    try:
        sc.eevee.taa_render_samples = int(arg('--samples', '32'))
        sc.eevee.use_raytracing = True
    except Exception: pass
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy' if 'AgX - Punchy' in [i.identifier for i in sc.view_settings.bl_rna.properties['look'].enum_items] else 'None'
os.makedirs(OUT, exist_ok=True)
if STILL:
    sc.frame_set(STILL_FRAME); r.filepath = os.path.join(OUT, f'still_{STILL_FRAME:04d}.png'); bpy.ops.render.render(write_still=True)
else:
    r.image_settings.file_format = 'PNG'; r.filepath = os.path.join(OUT, 'f_'); bpy.ops.render.render(animation=True)
print('CUT_DONE')
