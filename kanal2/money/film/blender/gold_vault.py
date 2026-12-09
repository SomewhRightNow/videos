import os
# Gold vault: stacks of ingots in a dark vault, slow arc + push-in (animation-direction: arc+push 4.5 s, 50 mm, hold at end).
# blender -b -P blender/gold_vault.py -- <out_dir> [w h samples]
import bpy, bmesh, math, sys, random
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = argv[0] if argv else '/tmp/gold'
RW, RH = (int(argv[1]), int(argv[2])) if len(argv) > 2 else (1600, 900)
SPP = int(argv[3]) if len(argv) > 3 else 48
FPS, SECS = 24, 4.8

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
if os.environ.get('SRN_GPU'):   # PC GPU worker (AMD RX 9070 XT): HIP, else any GPU backend Blender finds
    pr = bpy.context.preferences.addons['cycles'].preferences
    for be in ('HIP', 'OPTIX', 'CUDA', 'ONEAPI', 'METAL'):
        try:
            pr.compute_device_type = be; pr.get_devices()
            if any(d.type == be for d in pr.devices): break
        except TypeError: pass
    for d in pr.devices: d.use = d.type != 'CPU'
    sc.cycles.device = 'GPU'; print('GPU backend', pr.compute_device_type, [d.name for d in pr.devices if d.use])
sc.cycles.samples = SPP
sc.cycles.use_denoising = True
sc.render.use_persistent_data = True
sc.cycles.max_bounces = 6
sc.cycles.glossy_bounces = 4
sc.render.resolution_x, sc.render.resolution_y = RW, RH
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, int(FPS * SECS)
sc.render.image_settings.file_format = 'JPEG'
sc.render.image_settings.quality = 92
sc.render.filepath = OUT + '/f_'
sc.view_settings.view_transform = 'AgX'
sc.view_settings.look = 'AgX - Punchy'
sc.world = bpy.data.worlds.new('W'); sc.world.use_nodes = True
sc.world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.004, 0.005, 0.008, 1)


def mat(name, base, metal, rough, noise=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = base + (1,)
    b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    if noise:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 40
        r = nt.nodes.new('ShaderNodeMapRange')
        r.inputs['To Min'].default_value = rough - noise; r.inputs['To Max'].default_value = rough + noise
        nt.links.new(n.outputs['Fac'], r.inputs['Value']); nt.links.new(r.outputs['Result'], b.inputs['Roughness'])
    return m


GOLD = mat('gold', (1.0, 0.66, 0.22), 1.0, 0.2, noise=0.08)
FLOOR = mat('floor', (0.012, 0.012, 0.014), 0.0, 0.32, noise=0.12)
STEEL = mat('steel', (0.30, 0.31, 0.33), 1.0, 0.38, noise=0.1)

# one ingot (tapered, bevelled): 0.255 x 0.082 base, 0.23 x 0.06 top, 0.045 high
bm = bmesh.new()
bw, bd, tw, td, hh = 0.255, 0.082, 0.228, 0.060, 0.045
vs = [bm.verts.new(v) for v in [(-bw/2, -bd/2, 0), (bw/2, -bd/2, 0), (bw/2, bd/2, 0), (-bw/2, bd/2, 0),
                                 (-tw/2, -td/2, hh), (tw/2, -td/2, hh), (tw/2, td/2, hh), (-tw/2, td/2, hh)]]
for f in [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]:
    bm.faces.new([vs[i] for i in f])
me = bpy.data.meshes.new('ingot'); bm.to_mesh(me); bm.free()
proto = bpy.data.objects.new('ingot', me)
bpy.context.collection.objects.link(proto)
bev = proto.modifiers.new('bev', 'BEVEL'); bev.width = 0.006; bev.segments = 3
proto.data.materials.append(GOLD)
for p in me.polygons: p.use_smooth = True
proto.hide_render = True; proto.hide_viewport = True

rnd = random.Random(4)


def ingot(x, y, z, rz):
    o = proto.copy(); o.hide_render = False; o.hide_viewport = False
    o.location = (x, y, z); o.rotation_euler = (0, 0, rz)
    bpy.context.collection.objects.link(o)


def stack(cx, cy, cols=6, rows=3, layers=5, rot=0.0):
    """Brick-laid pyramid stack like a real vault pallet."""
    for L in range(layers):
        n = cols - L // 2
        alt = L % 2
        for r in range(rows):
            for c in range(n):
                if alt:   # cross layer
                    x = (c - (n - 1) / 2) * 0.27
                    y = (r - (rows - 1) / 2) * 0.095
                else:
                    x = (c - (n - 1) / 2) * 0.27 + 0.06
                    y = (r - (rows - 1) / 2) * 0.095
                j = rnd.uniform(-0.004, 0.004)
                ca, sa = math.cos(rot), math.sin(rot)
                ingot(cx + x * ca - y * sa + j, cy + x * sa + y * ca + j, L * hh, rot + rnd.uniform(-0.02, 0.02))


# pallets receding into the vault
stack(0, 0, 6, 4, 6, 0.0)
stack(-1.9, 1.5, 6, 4, 5, 0.05)
stack(1.8, 1.7, 6, 4, 6, -0.04)
stack(-0.2, 3.4, 6, 4, 5, 0.0)
stack(-2.6, 4.4, 5, 4, 4, 0.1)
stack(2.4, 4.6, 6, 4, 6, 0.0)

bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, 0)); bpy.context.object.data.materials.append(FLOOR)
# back wall cage: vertical steel bars
for i in range(-14, 15):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.025, depth=4, location=(i * 0.32, 6.6, 2))
    bpy.context.object.data.materials.append(STEEL)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 6.6, 0.25)); o = bpy.context.object; o.scale = (10, 0.06, 0.08); o.data.materials.append(STEEL)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 6.6, 3.0)); o = bpy.context.object; o.scale = (10, 0.06, 0.08); o.data.materials.append(STEEL)


def area(name, loc, rot, size, energy, color):
    d = bpy.data.lights.new(name, 'AREA'); d.size = size; d.energy = energy; d.color = color
    o = bpy.data.objects.new(name, d); o.location = loc; o.rotation_euler = rot
    bpy.context.collection.objects.link(o); return o


def aim(o, target):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat('-Z', 'Y').to_euler()


k = area('key', (-2.4, -2.0, 3.2), (0, 0, 0), 1.6, 420, (1.0, 0.78, 0.52)); aim(k, (0, 0.6, 0.1))
r = area('rim', (3.0, 5.0, 2.2), (0, 0, 0), 2.0, 520, (0.55, 0.7, 1.0)); aim(r, (0, 1.0, 0.2))
f = area('fill', (2.5, -3.0, 1.0), (0, 0, 0), 3.0, 50, (0.7, 0.8, 1.0)); aim(f, (0, 0, 0.2))
top = area('top', (0, 2.0, 4.0), (0, 0, 0), 4.0, 140, (1.0, 0.85, 0.6)); aim(top, (0, 2.0, 0))

# camera rig: position on keys, aim at a separate target, focus on a third
tgt = bpy.data.objects.new('aim', None); bpy.context.collection.objects.link(tgt); tgt.location = (0.0, 0.6, 0.12)
foc = bpy.data.objects.new('focus', None); bpy.context.collection.objects.link(foc); foc.location = (0.0, 0.0, 0.2)
cd = bpy.data.cameras.new('cam'); cd.sensor_width = 36; cd.lens = 50
cd.dof.use_dof = True; cd.dof.focus_object = foc; cd.dof.aperture_fstop = 2.8
cam = bpy.data.objects.new('cam', cd); bpy.context.collection.objects.link(cam); sc.camera = cam
c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'

# arc + push-in: 28 deg around the front pallet, 25% closer, hold the last 1.0 s
R0, R1, A0, A1 = 3.0, 2.5, math.radians(-38), math.radians(-16)
H0, H1 = 0.55, 0.42
nf = sc.frame_end
for fr in range(1, nf + 1):
    u = min(1.0, (fr - 1) / (nf - 24))
    e = 1 - (1 - u) ** 3 if u > 0 else 0           # ease-out: arrives and settles
    e = 0.5 - 0.5 * math.cos(math.pi * e) if False else e
    a = A0 + (A1 - A0) * e; R = R0 + (R1 - R0) * e
    cam.location = (R * math.sin(a), -R * math.cos(a), H0 + (H1 - H0) * e)
    cam.keyframe_insert('location', frame=fr)
# focus racks from the front edge onto the stack face (offset 6 frames)
foc.location = (0.0, -0.3, 0.12); foc.keyframe_insert('location', frame=1)
foc.location = (0.0, 0.0, 0.2); foc.keyframe_insert('location', frame=40)

bpy.ops.render.render(animation=True)
