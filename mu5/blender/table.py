# Blender headless: 3D Premier League table, Man Utd row sinks to 19th (real ESPN table 05.12: 13 games, 8 pts).
# Camera rules from animation-direction skill: separate aim Empty, slow push-in, 3-8 frame offsets, hero hold at end.
# usage: blender -b -P table.py -- out_dir W H frames samples
import bpy, sys, math
a = sys.argv[sys.argv.index('--') + 1:]; OUT = a[0]; W, H, NF, SPP = int(a[1]), int(a[2]), int(a[3]), int(a[4])
import json
CM = json.load(open('/home/user/Filmler/mu5/crests/map.json')); PRE = json.load(open('/home/user/Filmler/mu5/table_pre.json'))
T = [(r['team'].upper(), int(r['pts']), CM[r['team']]['id']) for r in PRE]
_T_OLD = [('ARSENAL', 30), ('MAN CITY', 26), ('LIVERPOOL', 25), ('BRIGHTON', 23), ('BOURNEMOUTH', 22), ('BRENTFORD', 21), ('LEEDS', 20),
     ('SPURS', 19), ('CHELSEA', 19), ('NEWCASTLE', 19), ('HULL', 18), ('ASTON VILLA', 18), ('EVERTON', 17), ('COVENTRY', 15),
     ('NOTTM FOREST', 13), ('FULHAM', 12), ('IPSWICH', 12), ('SUNDERLAND', 9), ('MAN UTD', 8), ('CRYSTAL PALACE', 7)]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.use_adaptive_sampling = True
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.frame_start, sc.frame_end = 1, NF; sc.render.fps = 24; import os; sc.frame_step = int(os.environ.get('FSTEP', 1))
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
def mat(name, col, em=0.0, rough=0.35, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if em: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = em
    return m
M_ROW = mat('row', (0.035, 0.04, 0.06), rough=0.25, metal=0.3); M_TXT = mat('txt', (0.85, 0.87, 0.9), em=0.6)
M_RED = mat('red', (0.75, 0.02, 0.03), em=1.6, rough=0.2); M_REDT = mat('redt', (1, 0.95, 0.9), em=3.0)
M_ZONE = mat('zone', (0.9, 0.05, 0.05), em=4.0)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0.004, 0.005, 0.009, 1)
GAP = 0.62
def y_of(rank): return -(rank - 1) * GAP
def text(body, x, y, z, size, m, parent, align='LEFT'):
    bpy.ops.object.text_add(location=(x, y, z)); t = bpy.context.object; t.data.body = body; t.data.size = size
    t.data.extrude = 0.02; t.data.align_x = align; t.data.materials.append(m); t.parent = parent; return t
rows = {}
def crest_mat(tid):
    m = bpy.data.materials.new('c' + tid); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(f'/home/user/Filmler/mu5/crests/{tid}.png')
    nt.links.new(tx.outputs['Color'], b.inputs['Base Color']); nt.links.new(tx.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 0.8
    nt.links.new(tx.outputs['Alpha'], b.inputs['Alpha']); return m
for i, (n, p, tid) in enumerate(T):
    r = i + 1; red = n == 'MAN UTD'
    bpy.ops.object.empty_add(location=(0, y_of(r), 0)); e = bpy.context.object; rows[n] = e
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); b = bpy.context.object; b.scale = (7.4, 0.52, 0.12); b.parent = e
    bpy.ops.object.modifier_add(type='BEVEL'); b.modifiers[0].width = 0.04; b.modifiers[0].segments = 3
    b.data.materials.append(M_RED if red else M_ROW)
    bpy.ops.mesh.primitive_plane_add(size=0.46, location=(-2.75, 0, 0.13)); cp = bpy.context.object; cp.parent = e; cp.data.materials.append(crest_mat(tid))
    text(n, -2.35, -0.15, 0.07, 0.34, M_REDT if red else M_TXT, e)
    text(f'{p} PTS', 3.4, -0.15, 0.07, 0.34, M_REDT if red else M_TXT, e, 'RIGHT')
# static slot numbers (positions don't move, rows do)
bpy.ops.object.empty_add(location=(0,0,0)); SL = bpy.context.object
for r in range(1, 21): text(str(r), -4.25, y_of(r) - 0.15, 0.07, 0.34, M_ZONE if r >= 18 else M_TXT, SL, 'CENTER')
# relegation line under 17th
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, (y_of(17) + y_of(18)) / 2, 0.02)); z = bpy.context.object; z.scale = (7.8, 0.03, 0.03); z.data.materials.append(M_ZONE)
# Man Utd floats above the table, then drops into its REAL slot (19th); all other rows stay at their real positions.
# (was: starts at 10th (where they were before the run) and sinks to 19th; rows 11-19 rise one slot each, staggered (offset rule)
u = rows['MAN UTD']; S, E = 30, 120
u.location = (0, y_of(8), 3.2); u.keyframe_insert('location', frame=1); u.keyframe_insert('location', frame=S)
u.location = (0, y_of(19), 0.6); u.keyframe_insert('location', frame=E - 8); u.location.z = 0; u.keyframe_insert('location', frame=E)
# lights: warm key + cold rim (style_3d rule)
bpy.ops.object.light_add(type='AREA', location=(-6, 4, 9)); k = bpy.context.object; k.data.energy = 1800; k.data.color = (1, 0.82, 0.62); k.data.size = 6
bpy.ops.object.light_add(type='AREA', location=(7, -14, 4)); rl = bpy.context.object; rl.data.energy = 900; rl.data.color = (0.45, 0.6, 1); rl.data.size = 5
for l in (k, rl):
    c = l.constraints.new('TRACK_TO'); bpy.ops.object.empty_add(location=(0, -6, 0)); c.target = bpy.context.object
# camera: separate aim empty follows Man Utd; slow push-in with tilt, hero hold at the end
bpy.ops.object.empty_add(location=(0, y_of(10), 0)); aim = bpy.context.object
aim.keyframe_insert('location', frame=1); aim.location.y = y_of(10); aim.keyframe_insert('location', frame=S + 4)
aim.location.y = y_of(18.4); aim.keyframe_insert('location', frame=E - 4)
bpy.ops.object.camera_add(location=(0.8, y_of(14), 11)); cam = bpy.context.object; sc.camera = cam
cam.data.sensor_width = 36; cam.data.lens = 32; cam.data.dof.use_dof = True; cam.data.dof.focus_object = aim; cam.data.dof.aperture_fstop = 2.2
tc = cam.constraints.new('TRACK_TO'); tc.target = aim; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
cam.keyframe_insert('location', frame=1); cam.location = (0.6, y_of(17), 9.0); cam.keyframe_insert('location', frame=S + 10)
cam.location = (0.4, y_of(25), 5.2); cam.keyframe_insert('location', frame=E + 6)
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 95; sc.render.filepath = OUT + '/f_'
bpy.ops.render.render(animation=True)
