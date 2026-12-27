# Blender 5.x (Cycles CPU) water scenes (water1). usage: blender -b -P water.py -- SHOT outdir W H spp f0 f1 step
import bpy, sys, math, random, os
from mathutils import Vector, noise as N
a = sys.argv[sys.argv.index('--')+1:]
SHOT, OUT, W, H, SPP, F0, F1, ST = a[0], a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5]), int(a[6]), int(a[7])
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; C = S.collection
S.render.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.12
cy.use_denoising = True; cy.denoising_prefilter = os.environ.get('DP', 'ACCURATE'); cy.denoising_quality = os.environ.get('DQ', 'BALANCED'); cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = int(os.environ.get("MB", 7)); cy.diffuse_bounces = 2; cy.glossy_bounces = 3; cy.transmission_bounces = int(os.environ.get("MB", 7))
cy.caustics_reflective = False; cy.caustics_refractive = False; cy.sample_clamp_indirect = 4
S.render.use_persistent_data = True; S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ.get('TH', 4))
S.render.resolution_x, S.render.resolution_y, S.render.fps = W, H, 30
S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 96
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'
S.render.use_motion_blur = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.010, .013, .018, 1); bg.inputs[1].default_value = 1
ss = lambda x: max(0, min(1, x))**2*(3-2*max(0, min(1, x)))
def lerp(a, b, t): return a+(b-a)*t
def bb(T):  # visible glow colour + strength for camera exposure, T in C
    if T < 480: return (1, .1, .0), 0.
    k = ss((T-480)/1150); r = 1.; g = lerp(.035, .52, k**1.1); b = lerp(.0, .16, k**2.4)
    return (r, g, b), lerp(.0, 1., ss((T-480)/260))*lerp(.9, 9., k**1.4)
def mat(name, base, rough, metal, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (*base, 1); p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal
    for k, v in kw.items(): p.inputs[k.replace('_', ' ')].default_value = v
    return m, p
def obj(me, name, m=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, me); C.objects.link(o); o.location = loc
    if m: me.materials.append(m)
    return o
def area(loc, tgt, size, e, col=(1, 1, 1), sy=None):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.color = col; l.size = size
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = bpy.data.objects.new('a', l); C.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return l
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); C.objects.link(cam); S.camera = cam; cd.lens = 60; cd.dof.use_dof = True; cd.dof.aperture_fstop = 2.8
def look(p, t, focus=None):
    cam.location = p; cam.rotation_euler = (Vector(t)-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); cd.dof.focus_distance = (Vector(focus or t)-Vector(p)).length
import bmesh
ez = lambda f, a, b: ss((f-a)/(b-a))
def node(nt, t, **kw):
    n = nt.nodes.new(t)
    for k, v in kw.items(): n.inputs[k.replace('_', ' ')].default_value = v
    return n
def bump(m, p, scale, strength, detail=4, dist=.02):
    nt = m.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); n = node(nt, 'ShaderNodeTexNoise', Scale=scale, Detail=detail); b = node(nt, 'ShaderNodeBump', Strength=strength, Distance=dist)
    nt.links.new(tc.outputs['Object'], n.inputs['Vector']); nt.links.new(n.outputs[0], b.inputs['Height']); nt.links.new(b.outputs[0], p.inputs['Normal']); return n
def glassmat(name, col, ior, rough=0., **kw): return mat(name, col, rough, 0., IOR=ior, Transmission_Weight=1., **kw)
def lathe(prof, name, m, seg=96, smooth=True, close=True):
    vs, fs = [], []; n = len(prof)
    for s in range(seg):
        a_ = 2*math.pi*s/seg; vs += [(r*math.cos(a_), r*math.sin(a_), z) for r, z in prof]
    for s in range(seg):
        for i in range(n-1 if not close else n):
            j = (i+1) % n; t = (s+1) % seg; fs.append((s*n+i, t*n+i, t*n+j, s*n+j))
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.validate(); o = obj(me, name, m)
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free()
    if smooth:
        for q in me.polygons: q.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(40))
    return o
def box(size, name, m, loc=(0, 0, 0), bev=.02):
    b = bmesh.new(); bmesh.ops.create_cube(b, size=1); [setattr(v, 'co', Vector((v.co.x*size[0], v.co.y*size[1], v.co.z*size[2]))) for v in b.verts]
    if bev: bmesh.ops.bevel(b, geom=b.edges[:]+b.verts[:], offset=bev, segments=4, profile=.5, affect='EDGES', clamp_overlap=False)
    me = bpy.data.meshes.new(name); b.to_mesh(me); b.free(); return obj(me, name, m, loc)
def ball(r, m, sub=3):
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=r); me = bpy.data.meshes.new('b'); b.to_mesh(me); b.free(); me.materials.append(m); [setattr(q, 'use_smooth', True) for q in me.polygons]; return me
def inst(me, loc=(0, 0, 0)): o = bpy.data.objects.new('i', me); C.objects.link(o); o.location = loc; return o
def table(col=(.035, .035, .04), rough=.32):
    m, p = mat('table', col, rough, 0.); bump(m, p, 60, .08); return box((60, 60, .2), 'table', m, (0, 0, -.1), 0)
def studio(k=1.):   # dark-field light: two strips behind the glass, one soft key
    area((-3.2, 2.6, 2.2), (0, 0, 1), .5, 260*k, (.72, .86, 1), 4); area((3.4, 2.2, 2.2), (0, 0, 1), .5, 220*k, (1, .93, .84), 4); area((-1.5, -4, 5), (0, 0, .8), 2.2, 130*k, (1, .97, .93)); area((0, 7, 2.5), (0, 0, 1), 6, 200*k, (.10, .24, .52), 2.4)
WAT = (.86, .955, 1.)
def backdrop(c0=(.012, .05, .13), c1=(.16, .46, .80), k=1., z=1.6, y=9, rad=5.2):   # glowing gradient wall: makes glass and water readable
    m = bpy.data.materials.new('bd'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = k; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1/rad, 1, 1.35/rad); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'QUADRATIC_SPHERE'; cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*c0, 1); cr.color_ramp.elements[1].color = (*c1, 1)
    nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], gr.inputs[0]); nt.links.new(gr.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], o.inputs[0])
    b = box((44, .1, 26), 'bd', m, (0, y, z), 0); return b
def cup(level=1.9, R=.72, H=2.35, wall=.055, base=.16):
    gm, _ = glassmat('glass', (1, 1, 1), 1.45); pr = [(0, 0), (R-.06, 0), (R, .05), (R+.06, H), (R+.06-wall/2, H+.02), (R+.06-wall, H), (R-wall, base+.06), (R-wall-.08, base), (0, base)]
    g = lathe(pr, 'glass', gm, close=False); wm, wp = glassmat('water', WAT, 1.33)
    if os.environ.get('GLOW'): wp.inputs['Emission Color'].default_value = (.03, .26, .62, 1); wp.inputs['Emission Strength'].default_value = float(os.environ['GLOW'])
    ri = lambda z: R-wall+.06*(z/H)+.004
    w_ = lathe([(0, base-.002), (R-wall-.08, base-.002), (ri(base+.06), base+.06), (ri(level), level), (ri(level)-.03, level-.012), (0, level-.012)], 'water', wm, close=False); return g, w_, wp
CAM = ''
if SHOT[-1] == '2': CAM = '2'; SHOT = SHOT[:-1]
if SHOT in ('glass', 'sink', 'shrink'):
    table(); studio(.55); backdrop(); g, wt, wp = cup(); base = [v.co.copy() for v in wt.data.vertices]; cd.lens = 58; cd.dof.aperture_fstop = 4
    def icecube(sz, cloud):
        if cloud < .5: m, p = glassmat('ice', (.93, .975, 1), 1.31, .06); bump(m, p, 5, .5, 6, .05)
        else:
            m, p = mat('ice6', (.86, .94, 1), .42, 0., IOR=1.4, Transmission_Weight=.45, Subsurface_Weight=.35); nt = m.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); n = node(nt, 'ShaderNodeTexNoise', Scale=2.6, Detail=9.); nt.links.new(tc.outputs['Object'], n.inputs['Vector']); r = nt.nodes.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .38; r.inputs['From Max'].default_value = .62; r.inputs['To Min'].default_value = .02; r.inputs['To Max'].default_value = .34; nt.links.new(n.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], p.inputs['Emission Strength']); p.inputs['Emission Color'].default_value = (.62, .84, 1, 1); bump(m, p, 6, .7, 7, .05)
        return box((sz,)*3, 'ice', m, bev=.045)
    if SHOT == 'sink': i1, i2 = icecube(.46, .35), icecube(.46, .75)
    if SHOT == 'shrink':
        sm = [mat('sand%d' % i, c, .55, 0., Transmission_Weight=.25)[0] for i, c in enumerate(((.62, .43, .22), (.74, .58, .36), (.45, .28, .13)))]; random.seed(4); gs = []
        for i in range(260):
            b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=2, radius=.018*random.uniform(.6, 1.25)); o_ = Vector((random.random()*50, 0, 0))
            for v in b.verts: v.co *= 1+.55*N.noise(v.co*60+o_)
            me = bpy.data.meshes.new('s'); b.to_mesh(me); b.free(); me.materials.append(random.choice(sm)); o = inst(me); an, r = random.random()*6.28, .035+abs(random.gauss(0, .16)); o.location = (r*math.cos(an), r*math.sin(an), .010); o.rotation_euler = (random.random()*6,)*3
        em, ep = mat('core', (.4, .8, 1), .1, 0., Emission_Strength=1.2); ep.inputs['Emission Color'].default_value = (.25, .7, 1, 1); core = box((.030,)*3, 'core', em, (0, 0, .015), .004)
        pl = bpy.data.lights.new('p', 'POINT'); pl.energy = 0; pl.color = (.4, .8, 1); pl.shadow_soft_size = .02; po = bpy.data.objects.new('p', pl); C.objects.link(po); po.visible_camera = False; po.visible_glossy = False; po.location = (0, 0, .05)
    def upd(f):
        for v, b in zip(wt.data.vertices, base):
            if b.z > 1.85: r = math.hypot(b.x, b.y); v.co.z = b.z+.006*math.sin(r*16-f*.35)*(1-ss(f/90) if SHOT != 'glass' else .35)
        if SHOT == 'glass': an = math.radians(lerp(-100, -72, f/200)); r = lerp(9.2, 7.0, ss(f/200)); look((r*math.cos(an), r*math.sin(an), 2.1), (0, 0, 1.12))
        if SHOT == 'glass' and CAM: an = math.radians(lerp(-60, -98, f/150)); r = lerp(3.6, 4.6, ss(f/150)); look((r*math.cos(an), r*math.sin(an), lerp(2.75, 2.35, f/150)), (0, 0, 1.62)); cd.dof.aperture_fstop = 2
        if SHOT == 'sink':
            i1.location = (-.26, .05, 1.80+.035*math.sin(f*.11)); i1.rotation_euler = (.12*math.sin(f*.07), .25, .3+f*.004)
            t = max(0, f-24)/30; z = max(.43, 2.9-4.5*t*t) if t < .5 else 0
            zi = 1.775; vt = .62; t1 = .5; z = 2.9-4.5*t*t if t < t1 else max(.405, zi-vt*(t-t1)-(.0)); i2.location = (.27, -.05, z); i2.rotation_euler = (.35*ss(t)*(1-ss((1.2-z)*1.6+.2)) if z > .41 else 0, .5*(z-.405)*.35, .9)
            an = math.radians(lerp(-96, -80, f/150)); r = lerp(8.0, 6.6, f/150); look((r*math.cos(an), r*math.sin(an), 1.75), (0, 0, 1.08))
            if CAM: an = math.radians(lerp(-84, -62, f/150)); r = lerp(4.0, 3.3, f/150); look((r*math.cos(an), r*math.sin(an), .95), (.05, 0, .62), (.27, -.05, .42)); cd.dof.aperture_fstop = 2.5
        if SHOT == 'shrink':
            k = lerp(1, .0125, ss((f-18)/40)**.42 if f > 18 else 0); g.scale = wt.scale = (k,)*3; on = f > 58; g.hide_render = wt.hide_render = on; core.hide_render = not on; pl.energy = .035 if on else 0
            d = lerp(8.0, .52, ss((f-20)/70)); look((-.35*d, -.90*d, .34*d+.02), (0, 0, lerp(1.15, .02, ss((f-14)/46)))); cd.dof.aperture_fstop = 4 if d > 2 else 8
if SHOT == 'press':
    table(); studio(.8); backdrop(); st, sp = mat('steel', (.45, .46, .48), .26, 1.); bump(st, sp, 40, .05); dk, _ = mat('dark', (.05, .055, .065), .4, .9)
    gm, _ = glassmat('tube', (1, 1, 1), 1.47); lathe([(.80, .3), (1.05, .3), (1.05, 2.9), (.80, 2.9)], 'tube', gm); lathe([(0, 0), (1.5, 0), (1.5, .26), (1.4, .3), (0, .3)], 'base', st, close=False); lathe([(1.02, 2.86), (1.35, 2.86), (1.4, 2.92), (1.4, 3.12), (1.35, 3.18), (.86, 3.18), (.86, 2.9), (1.02, 2.9)], 'ring', st)
    for i in range(6):
        an = i/6*6.283+.5; r = lathe([(0, .26), (.075, .26), (.075, 3.0), (0, 3.0)], 'rod', st, 24, close=False); r.location = (1.24*math.cos(an), 1.24*math.sin(an), 0); n = lathe([(0, 3.18), (.13, 3.18), (.13, 3.30), (0, 3.30)], 'nut', dk, 6, False, False); n.location = r.location
    wm, wp = glassmat('water', WAT, 1.33); wt = lathe([(0, .301), (.803, .301), (.803, 1.301), (0, 1.301)], 'water', wm, close=False); base = [v.co.copy() for v in wt.data.vertices]
    if CAM:   # frost front: noise + height mask mixes clear water with white cracked ice
        nt = wm.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); n1 = node(nt, 'ShaderNodeTexNoise', Scale=3.2, Detail=8.); nt.links.new(tc.outputs['Object'], n1.inputs['Vector']); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sx.inputs[0]); a1 = nt.nodes.new('ShaderNodeMath'); a1.operation = 'MULTIPLY_ADD'; a1.inputs[1].default_value = -.45; nt.links.new(sx.outputs[2], a1.inputs[0]); nt.links.new(n1.outputs[0], a1.inputs[2])
        ad = nt.nodes.new('ShaderNodeMath'); ad.inputs[1].default_value = .62; nt.links.new(a1.outputs[0], ad.inputs[0]); fz = nt.nodes.new('ShaderNodeMapRange'); fz.clamp = True; nt.links.new(ad.outputs[0], fz.inputs[0]); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 5.5; n9 = node(nt, 'ShaderNodeTexNoise', Scale=2.2, Detail=5.); nt.links.new(tc.outputs['Object'], n9.inputs['Vector']); mv = nt.nodes.new('ShaderNodeMix'); mv.data_type = 'VECTOR'; mv.inputs[0].default_value = .42; nt.links.new(tc.outputs['Object'], mv.inputs[4]); nt.links.new(n9.outputs['Color'], mv.inputs[5]); nt.links.new(mv.outputs[1], vo.inputs['Vector']); vr = nt.nodes.new('ShaderNodeMapRange'); vr.inputs['From Max'].default_value = .10; vr.inputs['To Min'].default_value = 1.; vr.inputs['To Max'].default_value = .62; nt.links.new(vo.outputs[0], vr.inputs[0])
        icm, icp = mat('icevi', (.80, .92, 1), .35, 0., Transmission_Weight=.35, IOR=1.31, Subsurface_Weight=.3); bump(icm, icp, 7, .6, 6, .05); icp.inputs['Emission Color'].default_value = (.45, .75, 1, 1); icp.inputs['Emission Strength'].default_value = .10
        nt2 = wm.node_tree; ice = nt2.nodes.new('ShaderNodeBsdfPrincipled'); ice.inputs['Base Color'].default_value = (.80, .92, 1, 1); ice.inputs['Roughness'].default_value = .4; ice.inputs['Transmission Weight'].default_value = .30; ice.inputs['IOR'].default_value = 1.31; ice.inputs['Emission Color'].default_value = (.45, .75, 1, 1); em_ = nt2.nodes.new('ShaderNodeMath'); em_.operation = 'MULTIPLY'; em_.inputs[1].default_value = .28; nt2.links.new(vr.outputs[0], em_.inputs[0]); nt2.links.new(em_.outputs[0], ice.inputs['Emission Strength'])
        mx = nt2.nodes.new('ShaderNodeMixShader'); nt2.links.new(fz.outputs[0], mx.inputs[0]); nt2.links.new(wp.outputs[0], mx.inputs[1]); nt2.links.new(ice.outputs[0], mx.inputs[2]); nt2.links.new(mx.outputs[0], [n for n in nt2.nodes if n.type == 'OUTPUT_MATERIAL'][0].inputs[0])
    ps = lathe([(0, 0), (.77, 0), (.795, .03), (.795, .13), (.76, .15), (.76, .20), (.795, .22), (.795, .42), (.77, .45), (.42, .47), (.42, 4), (0, 4)], 'piston', st, close=False); cd.lens = 58; cd.dof.aperture_fstop = 4.5
    def upd(f):
        z = 2.45 if f < 0 else lerp(2.75, 2.02, ss(f/40)) if f < 40 else lerp(2.02, 1.90, ss((f-40)/90)); z += (.004*math.sin(f*2.1) if f > 40 else 0); ps.location.z = z; lv = min(z, 2.02)
        for v, b in zip(wt.data.vertices, base): v.co.z = b.z if b.z < .8 else lv+.0005
        an = math.radians(lerp(-104, -78, f/150)); r = lerp(11.5, 8.8, ss(f/150)); look((r*math.cos(an), r*math.sin(an), 2.5), (0, 0, 1.66))
        if CAM:
            q = ss((f-46)/44); fz.inputs['From Min'].default_value = lerp(1.35, -.35, q); fz.inputs['From Max'].default_value = lerp(1.75, .05, q); ps.location.z = lerp(1.95, 1.86, ss(f/150))+.004*math.sin(f*2.1)*(1-q); lv = ps.location.z
            for v, b in zip(wt.data.vertices, base): v.co.z = b.z if b.z < .8 else lv+.0005
            an = math.radians(lerp(-62, -88, f/150)); r = lerp(5.6, 4.7, ss(f/150)); look((r*math.cos(an), r*math.sin(an), 1.75), (0, 0, 1.12)); cd.dof.aperture_fstop = 3
if SHOT == 'jet':
    table((.02, .022, .026), .5); st, sp = mat('steel', (.42, .43, .45), .30, 1.); bump(st, sp, 50, .06); br, _ = mat('brass', (.78, .50, .18), .25, 1.); dk, _ = mat('dk', (.004, .004, .005), .8, 0.)
    area((-4, -2, 4), (0, 0, .5), 1.2, 420, (.8, .9, 1), 3); area((4, 3, 3), (0, 0, .5), 1., 520, (1, .88, .7), 3); area((0, 6, 2), (0, 0, .6), 5, 85, (.12, .3, .7), 2)
    pA = box((5, 1.9, .34), 'pa', st, (0, -.965, .55)); pB = box((5, 1.9, .34), 'pb', st, (0, .965, .55)); fill = box((5, .032, .336), 'fill', st, (0, 0, .55), 0)
    jm, jp = mat('jet', (.9, .97, 1), .15, 0., Emission_Strength=1.6); jp.inputs['Emission Color'].default_value = (.75, .9, 1, 1)
    nz = lathe([(0, 1.02), (.03, 1.02), (.10, 1.12), (.10, 1.5), (.17, 1.58), (.17, 2.0), (.26, 2.05), (.26, 2.5), (.17, 2.55), (.17, 5), (0, 5)], 'nz', st, 48, close=False); cl = lathe([(.175, 1.62), (.23, 1.62), (.23, 1.9), (.175, 1.9)], 'cl', br, 6, False); jt = lathe([(0, .72), (.013, .72), (.011, 1.03), (0, 1.03)], 'jt', jm, 16, close=False); j2 = lathe([(0, .0), (.05, .0), (.014, .4), (0, .4)], 'j2', jm, 16, close=False)
    random.seed(8); dm = ball(1, jm, 1); dr_, drp = mat('drop', (.72, .88, 1), .08, 0., Emission_Strength=.55); drp.inputs['Emission Color'].default_value = (.55, .8, 1, 1); drp.inputs['Alpha'].default_value = .62; dm = ball(1, dr_, 1); DR = [(inst(dm), random.random(), random.random()*6.283, random.uniform(.3, 3.6)*(1 if random.random() < .55 else .45), random.uniform(.3, 3.0), .00055+.0016*random.random()**3) for _ in range(5200)]; mm, mp = mat('mist', (.8, .9, 1), 1, 0., Emission_Strength=.35); mp.inputs['Emission Color'].default_value = (.7, .85, 1, 1); mp.inputs['Alpha'].default_value = .035
    MS = [(inst(ball(1, mm, 2)), random.random(), random.random()*6.28) for _ in range(0)]; cd.lens = 62; cd.dof.aperture_fstop = 3.2
    def upd(f):
        x = lerp(-.9, .75, f/130)
        for o in (nz, cl, jt, j2): o.location.x = x
        fill.location.x = x+2.5+.015
        for o, ph, an, vr, vz, r in DR:
            u = ((f/30*2.2+ph) % 1)*.42; o.location = (x+vr*u*math.cos(an)*(.8), vr*u*math.sin(an), .73+vz*u-6.5*u*u); s = r*(1 if o.location.z > .725 else 0); o.scale = (s, s, s*17); o.rotation_euler = Vector((vr*math.cos(an)*.8, vr*math.sin(an), vz-13*u)).to_track_quat('Z', 'Y').to_euler()
        for o, ph, an in MS:
            u = (f/30*.9+ph) % 1; o.location = (x+.55*u*math.cos(an), .55*u*math.sin(an), .75+.35*u); o.scale = (.05+.24*u,)*3
        an = math.radians(lerp(-118, -96, f/130)); r = 4.9; look((x*.6+r*math.cos(an), r*math.sin(an), 2.0), (x*.75, 0, .95), (x, 0, .8))
        if CAM: an = math.radians(lerp(-70, -92, f/130)); r = 2.7; look((x*.8+r*math.cos(an), r*math.sin(an), 1.35), (x*.92, 0, .86), (x, 0, .75)); cd.dof.aperture_fstop = 1.8
if SHOT in ('lock', 'split'):
    w.node_tree.nodes['Background'].inputs[0].default_value = (.004, .008, .016, 1); area((6, -6, 8), (0, 0, 0), 4, 1500, (1, .95, .9)); area((-8, 3, 3), (0, 0, 0), 4, 1700, (.35, .6, 1)); area((2, 8, -3), (0, 0, 0), 4, 900, (.5, .8, 1))
    om, op = mat('O', (.62, .035, .03), .22, 0., Coat_Weight=.6); hm, hp = mat('H', (.82, .85, .9), .22, 0., Coat_Weight=.6); op.inputs['Emission Color'].default_value = (1, .05, .03, 1); op.inputs['Emission Strength'].default_value = .10
    hp.inputs['Emission Color'].default_value = (.3, .7, 1, 1); hp.inputs['Emission Strength'].default_value = 0
    mo, mh = ball(.42, om), ball(.27, hm); random.seed(2); M = []; n = 5; d = 1.42
    from mathutils import Euler, Quaternion
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for h in (0, 1):
                    if h and (i == n-1 or j == n-1 or k == n-1): continue
                    c = Vector(((i-(n-1)/2+h/2)*d, (j-(n-1)/2+h/2)*d, (k-(n-1)/2+h/2)*d)); liq = c*1.22+Vector((random.gauss(0, .42), random.gauss(0, .42), random.gauss(0, .42)))
                    M.append((inst(mo), inst(mh), inst(mh), c, liq, Euler([random.random()*6.28 for _ in range(3)]).to_quaternion(), Euler((0, 0, math.pi/2*((i+j+k) % 4))).to_quaternion(), [random.random()*6.28 for _ in range(6)], Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1))), Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1)))))
    h1, h2 = Vector((.40, .30, 0)), Vector((-.40, .30, 0)); cd.lens = 50; cd.dof.aperture_fstop = 1.4
    def upd(f):
        q = ss((f-66)/16) if SHOT == 'lock' else 1; b = 0 if SHOT == 'lock' else max(0, (f-(0 if CAM else 40))/(60 if CAM else 30))
        am = lerp(.16, .025, q) if SHOT == 'lock' else .03+.05*ss(f/40)
        if SHOT == 'split': hp.inputs['Emission Strength'].default_value = .9*ss(b*1.3)
        for idx, (o, a1, a2, c, l, r0, r1, ph, v1, v2) in enumerate(M):
            s = Vector([am*math.sin(f*w_+p) for w_, p in zip((.31, .27, .35), ph)]); dl = ss((f-66-(c.length)*2.2)/14) if SHOT == 'lock' else 1; pos = l.lerp(c, dl)+s
            rr = r0.slerp(r1, dl); rr = Quaternion((math.sin(ph[3]), math.cos(ph[4]), .3), .5*(1-dl)*math.sin(f*.15+ph[5])*2) @ rr
            pair = Vector((.36 if idx % 2 else -.36, 0, 0))*ss(b*.9) if SHOT == 'split' else Vector(); o.location = pos+pair
            a1.location = pos+rr @ h1+v1*b*1.3+pair*0; a2.location = pos+rr @ h2+(v2*b*1.3 if idx % 2 else pair)
        an = math.radians(lerp(-66, -32, f/150)); r = lerp(21, 17.5, f/150); look((r*math.cos(an), r*math.sin(an), 6.2), (0, 0, -.15), (r*.2*math.cos(an), r*.2*math.sin(an), 1.4))
        if CAM: an = math.radians(lerp(-24, -50, f/150)); r = lerp(10.5, 12.5, f/150); look((r*math.cos(an), r*math.sin(an), 2.2), (0, 0, 0), (r*.3*math.cos(an), r*.3*math.sin(an), .6)); cd.dof.aperture_fstop = 1.1
if SHOT == 'super':
    w.node_tree.nodes['Background'].inputs[0].default_value = (.010, .003, .002, 1); area((6, -6, 8), (0, 0, 0), 4, 700, (1, .8, .6)); area((-8, 3, 3), (0, 0, 0), 4, 1100, (1, .25, .08)); area((2, 8, -3), (0, 0, 0), 4, 700, (.3, .5, 1))
    om, op = mat('O', (.035, .035, .045), .18, .6, Coat_Weight=.8); hm, hp = mat('H', (1, .7, .3), .3, 0., Emission_Strength=5.); hp.inputs['Emission Color'].default_value = (1, .45, .10, 1); mo, mh = ball(.40, om), ball(.10, hm, 2); random.seed(6); d = 1.9; n = 4; OO = []
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for b in ((0, 0, 0), (.5, .5, 0), (.5, 0, .5), (0, .5, .5)): c = Vector([(x-(n-1)/2-.25+y)*d for x, y in zip((i, j, k), b)]); OO.append((inst(mo), c, random.random()*6.28))
    HH = [(inst(mh), Vector([random.uniform(-4, 4) for _ in range(3)]), Vector((random.uniform(.8, 1.6), random.gauss(0, .25), random.gauss(0, .25))), [random.random()*6.28 for _ in range(3)]) for _ in range(420)]; cd.lens = 50; cd.dof.aperture_fstop = 1.6
    def upd(f):
        for o, c, p in OO: o.location = c+Vector((.03*math.sin(f*.5+p), .03*math.sin(f*.43+p*2), .03*math.sin(f*.57+p*3)))
        for o, c, v, p in HH:
            q = c+v*(f/30*1.9); q += Vector((.25*math.sin(f*.12+p[0]), .30*math.sin(f*.15+p[1]), .30*math.sin(f*.13+p[2]))); o.location = [((x+4) % 8)-4 for x in q]
        an = math.radians(lerp(-70, -40, f/150)); r = lerp(16.5, 13.5, f/150); look((r*math.cos(an), r*math.sin(an), 5.6), (0, 0, 0), (r*.22*math.cos(an), r*.22*math.sin(an), 1.2))
        if CAM: an = math.radians(lerp(-20, -48, f/150)); r = lerp(7.6, 6.4, f/150); look((r*math.cos(an), r*math.sin(an), 1.6), (0, 0, 0), (r*.42*math.cos(an), r*.42*math.sin(an), .5)); cd.dof.aperture_fstop = .9
if SHOT == 'black':
    table((.02, .02, .022), .28); area((-3, 2.6, 2.4), (0, 0, .7), .6, 260, (.75, .86, 1), 3); area((3.2, 2, 2), (0, 0, .7), .5, 160, (1, .8, .6), 3); area((-1, -4, 5), (0, 0, .6), 1.6, 90)
    m, p = mat('blk', (.004, .004, .006), .07, 0., Coat_Weight=1.); nt = m.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 2.1; nz = node(nt, 'ShaderNodeTexNoise', Scale=3., Detail=6.); mxv = nt.nodes.new('ShaderNodeMix'); mxv.data_type = 'VECTOR'; mxv.inputs[0].default_value = .22
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); nt.links.new(tc.outputs['Object'], mxv.inputs[4]); nt.links.new(nz.outputs['Color'], mxv.inputs[5]); nt.links.new(mxv.outputs[1], vo.inputs['Vector']); cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = 0; e[0].color = (1, .30, .03, 1); e[1].position = .045; e[1].color = (0, 0, 0, 1); q = e.new(.014); q.color = (.8, .06, .0, 1); nt.links.new(vo.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], p.inputs['Emission Color'])
    o = box((1.2, 1.2, 1.2), 'cube', m, (0, 0, .605), .05); pl = bpy.data.lights.new('p', 'POINT'); pl.color = (1, .22, .04); po = bpy.data.objects.new('p', pl); C.objects.link(po); po.visible_camera = False; po.visible_glossy = False; po.location = (0, -1.2, .12); pl.shadow_soft_size = .5; pl.specular_factor = 0; cd.lens = 66; cd.dof.aperture_fstop = 3
    def upd(f):
        k = .75+.25*math.sin(f*.21)+.1*math.sin(f*.53); p.inputs['Emission Strength'].default_value = 3.2*k; pl.energy = 26*k; an = math.radians(lerp(-120, -74, f/150)); r = lerp(5.4, 4.2, ss(f/150)); look((r*math.cos(an), r*math.sin(an), 1.75), (0, 0, .58), (r*.13*math.cos(an), r*.13*math.sin(an), .6))
if SHOT == 'anvil':
    dm, dp = mat('dia', (1, 1, 1), 0., 0., IOR=2.2, Transmission_Weight=1.); w.node_tree.nodes['Background'].inputs[0].default_value = (.006, .012, .03, 1); pr = [(.05, 0), (.92, .98), (.96, 1.05), (.55, 1.42), (0, 1.42), (0, 0)]
    for s in (1, -1): o = lathe(pr, 'd', dm, 16, False); o.scale = (1, 1, s); o.location.z = s*.022
    area((-3, 2.6, 1.4), (0, 0, 0), .7, 330, (.55, .75, 1), 3.5); area((3.2, 2, 1), (0, 0, 0), .6, 260, (1, .85, .75), 3.5); area((0, -3.5, 4), (0, 0, 0), 1.5, 90); area((0, 5, 0), (0, 0, 0), 4, 160, (.08, .2, .6), 3)
    wm, wp = glassmat('water', WAT, 1.33); ds = lathe([(0, -.02), (.10, -.02), (.10, .02), (0, .02)], 'w', wm, 32); wp.inputs['Emission Color'].default_value = (.5, .85, 1, 1); rm, _ = mat('rim', (.5, .5, .53), .25, 1.); rg = lathe([(.10, -.021), (.42, -.05), (.42, .05), (.10, .021)], 'gasket', rm, 64)
    lm, lp = mat('laser', (.1, 1, .3), .5, 0., Emission_Strength=0.); lp.inputs['Emission Color'].default_value = (.12, 1, .30, 1); LS = []
    for i in range(6):
        an = i/6*6.283+.4; o = lathe([(0, 1.0), (.014, 1.0), (.014, 7), (0, 7)], 'l', lm, 10, close=False); sgn = 1 if i % 2 else -1; o.rotation_euler = (Vector((math.cos(an)*.42, math.sin(an)*.42, sgn)).to_track_quat('Z', 'Y')).to_euler(); LS.append(o)
    pl = bpy.data.lights.new('p', 'POINT'); po = bpy.data.objects.new('p', pl); C.objects.link(po); po.visible_camera = False; po.visible_glossy = False; po.location = (0, -.35, 0); pl.shadow_soft_size = .1; cd.lens = 62; cd.dof.aperture_fstop = 5
    def upd(f):
        F0_ = 60 if CAM else 128; on = 1 if f >= F0_ else 0; k = math.exp(-max(0, f-F0_)/16.)*on; gl = on*(.25+.75*k); lp.inputs['Emission Strength'].default_value = 26*k; [setattr(o, 'hide_render', k < .04) for o in LS]; wp.inputs['Emission Strength'].default_value = 60*gl; pl.energy = 420*gl; pl.color = (.75, .92, 1) if f < F0_+6 else (1, .55, .25)
        an = math.radians(lerp(-112, -80, f/150)); r = lerp(8.0, 4.6, ss(f/130)); look((r*math.cos(an), r*math.sin(an), .62*r/5), (0, 0, 0)); cam.location.x += .02*k*math.sin(f*5)
        if CAM: an = math.radians(lerp(-70, -104, f/150)); r = lerp(3.0, 1.75, ss(f/70)); look((r*math.cos(an), r*math.sin(an), .22*r), (0, 0, 0)); cam.location.x += .01*k*math.sin(f*5); cd.dof.aperture_fstop = 3
if SHOT == 'bact':
    w.node_tree.nodes['Background'].inputs[0].default_value = (.004, .020, .018, 1); area((3, -4, 6), (0, 0, 0), 3, 420, (.8, 1, .95)); area((-5, 3, 2), (0, 0, 0), 3, 620, (.15, .9, .65)); area((3, 5, -1), (0, 0, 0), 3, 420, (.2, .5, 1))
    m, p = mat('bac', (.10, .42, .22), .35, 0., Subsurface_Weight=.6); p.inputs['Subsurface Radius'].default_value = (.2, .5, .3); bump(m, p, 9, .5, 5, .05); em, ep = mat('core', (.4, .8, 1), .1, 0., Emission_Strength=1.1); ep.inputs['Emission Color'].default_value = (.25, .7, 1, 1)
    def bacterium(L, R, loc, rot, seed):
        prof = [(R*math.sin(a_), -L/2-R*math.cos(a_)) for a_ in [math.pi/2*i/10 for i in range(11)]]+[(R*math.sin(a_), L/2+R*math.cos(a_)) for a_ in [math.pi/2*(10-i)/10 for i in range(11)]]; prof[0] = (0, prof[0][1]); prof[-1] = (0, prof[-1][1]); o = lathe(prof, 'b', m, 48, close=False); o.location = loc; o.rotation_euler = rot
        fl = []
        for i in range(5):
            cu = bpy.data.curves.new('f', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .028; sp = cu.splines.new('POLY'); sp.points.add(39); cu.materials.append(m); fo = bpy.data.objects.new('f', cu); C.objects.link(fo); fo.parent = o; fl.append((sp, i*1.25+seed))
        return o, fl, L, R
    B = [bacterium(2.0, .55, (-.6, .2, 0), (0, 1.25, .35), 0), bacterium(1.7, .5, (5.6, 5.2, 1.9), (.5, 1.0, 1.4), 2), bacterium(1.8, .5, (-4.6, 5.2, 1.2), (1.2, .6, .2), 4)]
    core = box((.80,)*3, 'core', em, (2.1, -.9, .1), .06); pl = bpy.data.lights.new('p', 'POINT'); pl.energy = 60; pl.color = (.35, .75, 1); pl.shadow_soft_size = .4; po = bpy.data.objects.new('p', pl); C.objects.link(po); po.visible_camera = False; po.visible_glossy = False; po.location = (1.4, -1.6, .4); cd.lens = 50; cd.dof.aperture_fstop = 1.4
    def upd(f):
        for k, (o, fl, L, R) in enumerate(B):
            o.location.z += .004*math.sin(f*.13+k); o.rotation_euler.x += .002
            for sp, ph in fl:
                for i, pt in enumerate(sp.points): u = i/39; pt.co = (R*.5*math.cos(ph)+.16*u*3*math.sin(u*14-f*.28+ph)*.5+u*1.2*math.cos(ph), R*.5*math.sin(ph)+.16*u*3*math.cos(u*14-f*.28+ph)*.5+u*1.2*math.sin(ph), -L/2-R*.6-u*2.7, 1)
        core.rotation_euler = (f*.012, f*.017, .4); an = math.radians(lerp(-104, -84, f/150)); r = lerp(11.5, 9.2, ss(f/150)); look((r*math.cos(an), r*math.sin(an), 2.6), (.4, 0, 0), (.6, -.5, 0))
if SHOT == 'block':
    w.node_tree.nodes['Background'].inputs[0].default_value = (.012, .022, .050, 1); table((.03, .032, .036), .35); cm, cp = mat('con', (.34, .30, .27), .8, 0.); bump(cm, cp, 6, .2); lit = [mat('w%d' % i, (.02, .02, .03), .1, 0., Emission_Strength=e)[0:2] for i, e in enumerate((0, 2.2, 3.4))]; [q[1].inputs['Emission Color'].__setattr__('default_value', (1, .62, .28, 1)) for q in lit]
    random.seed(11); box((3, 3, 3.0), 'b', cm, (-1.95, 0, 1.5), .02); box((3.12, 3.12, .10), 'roof', cm, (-1.95, 0, 3.05), .02)
    for fl in range(5):
        for k in range(5):
            for (px, py, sx, sy) in ((-1.95-1.2+k*.6, -1.505, .34, .03), (-1.95+1.505, -1.2+k*.6, .03, .34)): box((sx, sy, .34), 'w', random.choice(lit)[0], (px, py, .34+fl*.58), 0)
    om, op = mat('oce', (.01, .10, .30), .08, 0., Transmission_Weight=.35, Emission_Strength=1.1); op.inputs['Emission Color'].default_value = (.02, .28, .85, 1); n_ = bump(om, op, 2.2, .6, 5, .12); n_.noise_dimensions = '4D'; cu = box((3, 3, 3), 'oce', om, (1.95, 0, 1.5), .06)
    pl = bpy.data.lights.new('p', 'POINT'); pl.energy = 260; pl.color = (.1, .45, 1); pl.shadow_soft_size = 1; po = bpy.data.objects.new('p', pl); C.objects.link(po); po.visible_camera = False; po.visible_glossy = False; po.location = (2.4, -3.2, 1.2); area((-6, -7, 8), (0, 0, 1.5), 4, 520, (.55, .7, 1)); area((7, 6, 4), (0, 0, 1.5), 3, 600, (1, .5, .25)); cd.lens = 42; cd.dof.aperture_fstop = 6
    tm, tp = mat('tree', (.02, .05, .025), .9, 0.)
    for x, y in ((-4.2, -2.6), (-4.9, -1.2), (-4.4, 1.6), (4.6, 2.4), (.05, 2.8)): o = inst(ball(.42, tm, 2), (x, y, .72)); o.scale = (1, 1, 1.25)
    def upd(f):
        n_.inputs['W'].default_value = f*.012; an = math.radians(lerp(-112, -84, f/150)); r = lerp(13.5, 11, ss(f/150)); look((r*math.cos(an), r*math.sin(an), 3.4), (0, 0, 1.55))
if SHOT == 'flood':   # generic coastal skyline, sea level +30 m
    w.node_tree.nodes['Background'].inputs[0].default_value = (.030, .055, .105, 1); area((-30, -20, 30), (0, 10, 5), 20, 26000, (.55, .72, 1)); area((25, 60, 14), (0, 10, 4), 30, 38000, (1, .50, .22)); backdrop((.02, .045, .10), (.85, .36, .14), 1., 3., 75, 34)
    random.seed(12); mats = []
    for i in range(4):
        m, p = mat('b%d' % i, random.choice(((.10, .11, .13), (.16, .14, .12), (.07, .09, .12))), .5, 0.); nt = m.node_tree; tc = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (math.pi/2, 0, 0); br = nt.nodes.new('ShaderNodeTexBrick')
        cx = nt.nodes.new('ShaderNodeSeparateXYZ'); ad = nt.nodes.new('ShaderNodeMath'); cb = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(tc.outputs['Position'], cx.inputs[0]); nt.links.new(cx.outputs[0], ad.inputs[0]); nt.links.new(cx.outputs[1], ad.inputs[1]); nt.links.new(ad.outputs[0], cb.inputs[0]); nt.links.new(cx.outputs[2], cb.inputs[1]); nt.links.new(cb.outputs[0], br.inputs['Vector'])
        br.offset = 0; br.inputs['Scale'].default_value = 1.; br.inputs['Brick Width'].default_value = .34; br.inputs['Row Height'].default_value = .36; br.inputs['Mortar Size'].default_value = .085; br.inputs['Color1'].default_value = (1, .62, .28, 1); br.inputs['Color2'].default_value = (.03, .035, .05, 1); br.inputs['Mortar'].default_value = (0, 0, 0, 1); br.inputs['Bias'].default_value = .15+.12*i
        nt.links.new(br.outputs['Color'], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 1.5; mats.append(m)
    for gx in range(-9, 10):
        for gy in range(0, 9):
            if random.random() < .12: continue
            h = random.uniform(2.2, 6) + (random.uniform(4, 13) if gy > 1 and random.random() < .42 else 0)*(1-min(1, abs(gx)/12)); sx, sy = random.uniform(1.5, 2.1), random.uniform(1.5, 2.1); x, y = gx*2.7+random.uniform(-.2, .2), 4+gy*2.9
            box((sx, sy, h), 'h', random.choice(mats), (x, y, h/2), .02)
            if h > 9: box((sx*.6, sy*.6, h*.16), 't', random.choice(mats), (x, y, h*1.08), .02); box((.06, .06, h*.18), 'a', mats[0], (x, y, h*1.22), 0)
    box((60, 40, .5), 'land', mat('land', (.05, .055, .06), .8, 0.)[0], (0, 22, 0), 0)
    wm, wp = mat('sea', (.012, .07, .13), .06, 0., IOR=1.33); nn = bump(wm, wp, .55, .55, 6, .5); nn.noise_dimensions = '4D'; sea = box((160, 160, .2), 'sea', wm, (0, 20, 0), 0); cd.lens = 34; cd.dof.use_dof = False
    def upd(f):
        sea.location.z = lerp(.12, 3.4, ss((f-20)/100)); nn.inputs['W'].default_value = f*.016; look((lerp(-9, -4, f/150), -17, lerp(4.6, 5.4, f/150)), (lerp(1.5, .5, f/150), 14, 5.2))
if SHOT == 'diamond':   # rough diamond holding a tiny drop of trapped water-ice
    w.node_tree.nodes['Background'].inputs[0].default_value = (.008, .010, .020, 1); area((-3, 2.6, 2.4), (0, 0, 0), .8, 300, (.62, .78, 1), 3); area((3.2, 2, 1), (0, 0, 0), .7, 260, (1, .82, .62), 3); area((0, -4, 4), (0, 0, 0), 1.5, 100); area((0, 6, -1), (0, 0, 0), 5, 160, (.10, .16, .45), 3)
    dm, dp = mat('dia', (.97, .99, 1), .02, 0., IOR=1.75, Transmission_Weight=1.); b = bmesh.new(); bmesh.ops.create_cone(b, cap_ends=False, segments=4, radius1=1.35, radius2=0, depth=1.45); [setattr(v.co, 'z', v.co.z+.725) for v in b.verts]; r2 = bmesh.ops.create_cone(b, cap_ends=False, segments=4, radius1=0, radius2=1.35, depth=1.45); [setattr(v.co, 'z', v.co.z-.725) for v in r2['verts']]
    bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-3); bmesh.ops.bevel(b, geom=b.edges[:], offset=.10, segments=2, affect='EDGES'); bmesh.ops.triangulate(b, faces=b.faces); bmesh.ops.subdivide_edges(b, edges=b.edges[:], cuts=3, use_grid_fill=True)
    for v in b.verts: v.co += v.co.normalized()*.045*N.noise(v.co*2.6)
    bmesh.ops.recalc_face_normals(b, faces=b.faces); me = bpy.data.meshes.new('d'); b.to_mesh(me); b.free(); o = obj(me, 'd', dm); [setattr(q, 'use_smooth', True) for q in me.polygons]; me.set_sharp_from_angle(angle=math.radians(25)); bump(dm, dp, 14, .12, 4, .02)
    em, ep = mat('drop', (.2, .6, 1), .1, 0., Emission_Strength=5.); ep.inputs['Emission Color'].default_value = (.10, .50, 1, 1); random.seed(5); D = []
    for i in range(7): q = inst(ball(.055 if i == 0 else random.uniform(.012, .03), em, 3)); q.parent = o; q.location = (0, 0, 0) if i == 0 else [random.gauss(0, .22) for _ in range(3)]; q.scale = (1, .8, 1.15); D.append(q)
    pl = bpy.data.lights.new('p', 'POINT'); pl.energy = 8; pl.color = (.2, .55, 1); pl.shadow_soft_size = .05; po = bpy.data.objects.new('p', pl); C.objects.link(po); po.visible_camera = False; po.visible_glossy = False; po.location = (0, 0, .15); cd.lens = 62; cd.dof.aperture_fstop = 4
    def upd(f):
        o.rotation_euler = (.12, .10, .35+f*.0085); r = lerp(8.4, 3.2, ss((f-20)/200)); an = math.radians(-92); look((r*math.cos(an), r*math.sin(an), .22*r), (0, 0, 0)); 
        if CAM: r = lerp(3.4, 1.62, ss(f/130)); look((r*math.cos(an), r*math.sin(an), .10*r), (0, 0, .02))
        ep.inputs['Emission Strength'].default_value = 4+1.6*math.sin(f*.15)
if SHOT == 'row':   # thumbnail: four shrinking cubes on a wet black floor (black hole is composited later)
    table((.006, .008, .012), .16); w.node_tree.nodes['Background'].inputs[0].default_value = (.002, .004, .010, 1); area((-6, 5, 3.4), (0, 0, .8), 2, 700, (.35, .65, 1), 5); area((6, 4, 3.4), (0, 0, .8), 2, 500, (1, .55, .25), 5); area((0, -6, 6), (0, 0, .6), 3, 260); area((-1, 7, 1.6), (0, 0, .8), 9, 420, (.06, .22, .60), 2)
    def nz(m, p, sc, a0, a1, col, lo=.40, hi=.62): nt = m.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); n = node(nt, 'ShaderNodeTexNoise', Scale=sc, Detail=9.); nt.links.new(tc.outputs['Object'], n.inputs['Vector']); r = nt.nodes.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = lo; r.inputs['From Max'].default_value = hi; r.inputs['To Min'].default_value = a0; r.inputs['To Max'].default_value = a1; nt.links.new(n.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], p.inputs['Emission Strength']); p.inputs['Emission Color'].default_value = (*col, 1)
    m1, p1 = glassmat('w1', (.55, .84, 1), 1.33); bump(m1, p1, 3.2, .35, 4, .05); nz(m1, p1, 1.8, .02, .30, (.05, .42, 1)); c1 = box((1.75,)*3, 'c1', m1, (-3.55, 0, .885), .12); bm_, bp = glassmat('bub', (1, 1, 1), 1.0); random.seed(3)
    for i in range(46): inst(ball(random.uniform(.015, .07), bm_, 2), (-3.55+random.uniform(-.75, .75), random.uniform(-.75, .75), .885+random.uniform(-.75, .8)))
    m2, p2 = mat('w2', (.80, .93, 1), .35, 0., IOR=1.35, Transmission_Weight=.5, Subsurface_Weight=.3); bump(m2, p2, 5, .8, 8, .06); nz(m2, p2, 2.4, .03, .55, (.42, .78, 1)); box((1.42,)*3, 'c2', m2, (-1.30, 0, .715), .09)
    m3, p3 = mat('blk', (.004, .004, .006), .10, 0., Coat_Weight=1.); nt = m3.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 3.1; n9 = node(nt, 'ShaderNodeTexNoise', Scale=3.4, Detail=6.); mv = nt.nodes.new('ShaderNodeMix'); mv.data_type = 'VECTOR'; mv.inputs[0].default_value = .24
    nt.links.new(tc.outputs['Object'], n9.inputs['Vector']); nt.links.new(tc.outputs['Object'], mv.inputs[4]); nt.links.new(n9.outputs['Color'], mv.inputs[5]); nt.links.new(mv.outputs[1], vo.inputs['Vector']); cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = 0; e[0].color = (1, .34, .04, 1); e[1].position = .06; e[1].color = (0, 0, 0, 1); q = e.new(.022); q.color = (.8, .07, .0, 1); nt.links.new(vo.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], p3.inputs['Emission Color']); p3.inputs['Emission Strength'].default_value = 4.; box((1.12,)*3, 'c3', m3, (.72, 0, .565), .06)
    pl = bpy.data.lights.new('p', 'POINT'); pl.energy = 22; pl.color = (1, .25, .05); pl.shadow_soft_size = .4; pl.specular_factor = 0; po = bpy.data.objects.new('p', pl); C.objects.link(po); po.visible_camera = False; po.visible_glossy = False; po.location = (.72, -1.1, .2); cd.lens = 41; cd.dof.use_dof = False
    def upd(f): look((-.35, -11.2, 2.0), (-.35, 0, 1.50))
cd.lens *= float(os.environ.get('LENS', 1)); SHX, SHY = float(os.environ.get('SHX', 0)), float(os.environ.get('SHY', 0)); cd.shift_x += SHX; cd.shift_y += SHY      # vertical (Shorts) framing
os.makedirs(OUT, exist_ok=True)
for f in range(F0, F1, ST):
    fn = f'{OUT}/f_{f:04d}.jpg'
    if os.path.exists(fn): continue
    upd(f); S.render.filepath = fn; bpy.ops.render.render(write_still=True)
