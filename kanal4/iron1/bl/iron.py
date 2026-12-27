# Blender 5.x (Cycles CPU) iron cube scenes. usage: blender -b -P iron.py -- SHOT outdir W H spp f0 f1 step
import bpy, sys, math, random, os
from mathutils import Vector, noise as N
a = sys.argv[sys.argv.index('--')+1:]
SHOT, OUT, W, H, SPP, F0, F1, ST = a[0], a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5]), int(a[6]), int(a[7])
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; C = S.collection
S.render.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.05
cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 4; cy.diffuse_bounces = 2; cy.glossy_bounces = 3; cy.transmission_bounces = 2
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
GL = {}
def ironmat(name='iron'):
    m, p = mat(name, (.30, .30, .31), .34, 1.); nt = m.node_tree; L = nt.links
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.2, 60, 60); n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 3; n1.inputs['Detail'].default_value = 6
    L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], n1.inputs['Vector'])
    n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 2.2; n2.inputs['Detail'].default_value = 8; L.new(tc.outputs['Object'], n2.inputs['Vector'])
    r = nt.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .22; r.inputs['To Max'].default_value = .55; L.new(n2.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], p.inputs['Roughness'])
    b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .10; b.inputs['Distance'].default_value = .02; L.new(n1.outputs['Fac'], b.inputs['Height']); L.new(b.outputs[0], p.inputs['Normal'])
    # glow: local temperature varies over the surface (cooler scale patches), mapped to blackbody-like colour + strength
    n3 = nt.nodes.new('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value = 3.4; n3.inputs['Detail'].default_value = 9; n3.inputs['Roughness'].default_value = .62; L.new(tc.outputs['Object'], n3.inputs['Vector'])
    mx = nt.nodes.new('ShaderNodeMapRange'); mx.inputs['From Min'].default_value = .33; mx.inputs['From Max'].default_value = .66; mx.inputs['To Min'].default_value = -.17; mx.inputs['To Max'].default_value = .05; L.new(n3.outputs['Fac'], mx.inputs[0])
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .35; le = nt.nodes.new('ShaderNodeMath'); le.operation = 'MULTIPLY'; le.inputs[1].default_value = -.10; L.new(lw.outputs['Facing'], le.inputs[0])
    a1 = nt.nodes.new('ShaderNodeMath'); L.new(mx.outputs[0], a1.inputs[0]); L.new(le.outputs[0], a1.inputs[1])
    ad = nt.nodes.new('ShaderNodeMath'); ad.use_clamp = True; ad.inputs[1].default_value = 0; L.new(a1.outputs[0], ad.inputs[0])
    cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = 0; e[0].color = (0, 0, 0, 1); e[1].position = 1; e[1].color = (1, .66, .26, 1)
    for pos, c in ((.05, (.05, .001, 0)), (.18, (.42, .010, .0)), (.36, (.95, .075, .003)), (.55, (1, .20, .018)), (.78, (1, .42, .08))): q = e.new(pos); q.color = (*c, 1)
    L.new(ad.outputs[0], cr.inputs[0]); L.new(cr.outputs[0], p.inputs['Emission Color'])
    pw = nt.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.7; L.new(ad.outputs[0], pw.inputs[0])
    mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; mu.inputs[1].default_value = 1.15; mu.inputs[2].default_value = .55; L.new(pw.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], p.inputs['Emission Strength'])
    GL.update(le=le, mx=mx, lw=lw)
    def heat(T):
        ad.inputs[1].default_value = -1 if T < 470 else (T-480)/1300
        k = ss((T-250)/500); p.inputs['Base Color'].default_value = (lerp(.30, .10, k), lerp(.30, .09, k), lerp(.31, .085, k), 1)
    return m, heat
def cubemesh(n=1, s=1.):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=s)
    if n > 1: bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=n, use_grid_fill=True)
    me = bpy.data.meshes.new('cube'); bm.to_mesh(me); bm.free(); return me
def bench():
    import bmesh
    fm, fp = mat('floor', (.045, .047, .05), .42, .0); nt = fm.node_tree; n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 5; n.inputs['Detail'].default_value = 10; tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
    r = nt.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = .24; r.inputs['To Max'].default_value = .62; nt.links.new(n.outputs['Fac'], r.inputs[0]); nt.links.new(r.outputs[0], fp.inputs['Roughness'])
    me = bpy.data.meshes.new('f'); me.from_pydata([(-14, -14, 0), (14, -14, 0), (14, 14, 0), (-14, 14, 0)], [], [(0, 1, 2, 3)]); obj(me, 'floor', fm)
    # firebrick slab under the cube
    bm, bp = mat('brick', (.42, .33, .25), .9, 0.); me = cubemesh(1, 1); o = obj(me, 'slab', bm, (0, 0, .09)); o.scale = (3.3, 3.3, .18); bv = o.modifiers.new('b', 'BEVEL'); bv.width = .03; bv.segments = 3
    n = bm.node_tree.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 40; bu = bm.node_tree.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .35; bm.node_tree.links.new(n.outputs['Fac'], bu.inputs['Height']); bm.node_tree.links.new(bu.outputs[0], bp.inputs['Normal'])
    k = area((3.2, -2.2, 4.2), (0, 0, .6), 2.2, 260, (1, .95, .88)); r1 = area((-4.2, 2.8, 2.6), (0, 0, .6), 1.2, 330, (.55, .75, 1), 3); r2 = area((3.5, 4.2, 1.6), (0, 0, .7), .8, 150, (.7, .85, 1), 3)
    return k, r1, r2
upd = None
if SHOT in ('cold', 'heat', 'magnet', 'melt', 'boil'):
    key, rim1, rim2 = bench(); im, heat = ironmat()
    E0 = (key.energy, rim1.energy, rim2.energy)
    def dim(k):
        for l, e in zip((key, rim1, rim2), E0): l.energy = e*k
if SHOT in ('cold', 'heat', 'magnet'):
    me = cubemesh(1, 1.); cu = obj(me, 'cube', im, (0, 0, .681)); bv = cu.modifiers.new('b', 'BEVEL'); bv.width = .035; bv.segments = 5; cu.rotation_euler[2] = math.radians(28)
    for p in me.polygons: p.use_smooth = True
    cu.modifiers.new('wn', 'WEIGHTED_NORMAL')
if SHOT == 'cold':
    def upd(f):
        t = f/180; heat(20); an = math.radians(lerp(-62, -34, t)); r = lerp(3.0, 4.9, ss(t*1.02)); z = lerp(1.05, 1.75, ss(t)); look((r*math.cos(an), r*math.sin(an), z), (0, 0, lerp(.78, .60, t)), (.35, -.35, .7))
if SHOT == 'heat':
    def upd(f):   # 20 -> 1100 C
        t = f/300; T = lerp(300, 1120, t**.9); heat(T); dim(lerp(1, .34, ss((T-450)/450))); an = math.radians(lerp(-40, -66, t)); r = lerp(5.0, 3.5, ss(t)); look((r*math.cos(an), r*math.sin(an), lerp(1.55, 1.15, t)), (0, 0, .64), (.3, -.4, .7))
if SHOT == 'magnet':
    import bmesh
    heat(745); dim(.62)
    red, _ = mat('red', (.55, .012, .012), .32, 0.); wh, _ = mat('wh', (.62, .62, .64), .3, 1.)
    root = bpy.data.objects.new('mag', None); C.objects.link(root)
    cu2 = bpy.data.curves.new('h', 'CURVE'); cu2.dimensions = '3D'; cu2.bevel_depth = .13; cu2.bevel_resolution = 6; sp = cu2.splines.new('POLY'); pts = [(-.30, 0, 0)]+[(-.30, 0, .34)]+[(.30*math.cos(math.pi-a*math.pi/16), 0, .34+.30*math.sin(math.pi-a*math.pi/16)) for a in range(1, 16)]+[(.30, 0, .34), (.30, 0, 0)]
    sp.points.add(len(pts)-1)
    for q, p in zip(sp.points, pts): q.co = (*p, 1)
    cu2.use_fill_caps = True; ho = bpy.data.objects.new('h', cu2); C.objects.link(ho); cu2.materials.append(red); ho.parent = root
    for x in (-.30, .30):
        bmm = bmesh.new(); bmesh.ops.create_cone(bmm, cap_ends=True, segments=48, radius1=.134, radius2=.134, depth=.2); m2 = bpy.data.meshes.new('t'); bmm.to_mesh(m2); bmm.free(); t = obj(m2, 't', wh, (x, 0, -.02)); t.parent = root
        for p in m2.polygons: p.use_smooth = len(p.vertices) == 4
    # stuck to the front-right face, poles against the iron; slips, falls, bounces
    ang = math.radians(28-90); nrm = Vector((math.cos(ang), math.sin(ang), 0))
    def upd(f):
        heat(lerp(700, 800, f/120)); t = (f-46)/30.; yaw = ang+math.pi/2
        base = nrm*(.5+.12)+Vector((0, 0, .80)); tilt = math.radians(90)
        if t < 0:
            j = .004*math.sin(f*2.3)*ss((f-26)/20); root.location = base+Vector((0, 0, j)); root.rotation_euler = (tilt, 0, yaw)
        else:
            g = 9.8*.42; tf = math.sqrt(2*(.80-.33)/g)  # first contact with the slab
            if t < tf: z = .80-.5*g*t*t; out = .10*t; rot = tilt*(1-.35*t/tf)
            else:
                u = t-tf; v = 1.05; tb = 2*v/g; z = .33+(v*u-.5*g*u*u if u < tb else 0); out = .10*tf+.42*min(u, .8)*(1-.35*min(u, .8)); rot = lerp(tilt*.65, 0.02, ss(u/.55))
                z = lerp(z, .33, ss((u-.3)/.4))
            root.location = nrm*(.62+out)+Vector((0, 0, z-(.0 if t < tf else .0))); root.rotation_euler = (rot, 0, yaw+.12*t)
        look((2.9+.15*f/120, -3.3, 1.35), (.28, -.42, .62), nrm*.7+Vector((0, 0, .7)))
if SHOT in ('melt', 'boil'):
    me = cubemesh(46 if W > 700 else 30, 1.); base = [v.co.copy() for v in me.vertices]; o = obj(me, 'blob', im, (0, 0, 0)); o.rotation_euler[2] = math.radians(28)
    for p in me.polygons: p.use_smooth = True
    GL['le'].inputs[1].default_value = -.34 if SHOT == 'melt' else -.75; GL['mx'].inputs['To Min'].default_value = -.30; GL['lw'].inputs['Blend'].default_value = .30 if SHOT == 'melt' else .22
    sb = o.modifiers.new('s', 'SUBSURF'); sb.levels = 1; sb.render_levels = 1
    im.node_tree.nodes['Principled BSDF'].inputs['Normal'].links and im.node_tree.links.remove(im.node_tree.nodes['Principled BSDF'].inputs['Normal'].links[0])
    G3 = math.gamma
    def shape(m, tm, bub=0):   # half superellipsoid: box -> dome -> puddle, volume kept
        n = lerp(26, 2.5, ss(m*2.6)**.55) if m < .42 else lerp(2.5, 2.9, (m-.42)/.58); hgt = lerp(1., .25, ss((m-.10)/.9)); c = 4*G3(1+1/n)**3/G3(1+3/n); A = math.sqrt(1/(hgt*c)); 
        for v, b in zip(me.vertices, base):
            x, y, z = b.x*2, b.y*2, b.z+.5
            if b.z > -.499:
                L = (abs(x)**n+abs(y)**n+z**n)**(1/n); x, y, z = x/L, y/L, z/L
            else: L = max(1e-6, (abs(x)**n+abs(y)**n)**(1/n)); q = max(abs(x), abs(y)); x, y, z = x/L*q, y/L*q, 0.
            X, Y, zz = x*A, y*A, z*hgt; w1 = ss(m*1.5)
            k = 1+w1*(.20*N.noise(Vector((x*1.3+3, y*1.3, 1.7)))+.07*N.noise(Vector((x*3.1, y*3.1, 4.7)))); X *= k; Y *= k
            if m > .3: zz += z*.016*m*(N.noise(Vector((X*4, Y*4, tm*1.6)))+.6*N.noise(Vector((X*9, Y*9, tm*2.4))))
            if bub and z > .55:
                for (bx, by, t0, br, lf) in BUB:
                    u = (tm-t0)/lf
                    if 0 < u < 1:
                        d2 = ((X-bx)**2+(Y-by)**2)/(br*br)
                        if d2 < 4: zz += br*.8*(math.sin(math.pi*min(1, u*1.15)) if u < .87 else -.35*(1-(u-.87)/.13))*math.exp(-d2*1.9)*bub
            v.co = (X, Y, .182+max(0, zz))
        me.update()
    random.seed(5); BUB = [(random.uniform(-.95, .95), random.uniform(-.95, .95), random.uniform(-.4, 5), random.choice((.07, .09, .11, .14, .2)), random.uniform(.3, .75)) for _ in range(300)]
    DR = []
    if SHOT == 'boil':
        dm, dp = mat('drop', (.1, .05, .02), .3, 0.); dp.inputs['Emission Color'].default_value = (1, .30, .04, 1); dp.inputs['Emission Strength'].default_value = 2.2
        import bmesh
        bmm = bmesh.new(); bmesh.ops.create_icosphere(bmm, subdivisions=2, radius=1); dme = bpy.data.meshes.new('d'); bmm.to_mesh(dme); bmm.free(); dme.materials.append(dm)
        for bx, by, t0, br, lf in BUB:
            for _ in range(2): o2 = bpy.data.objects.new('d', dme); C.objects.link(o2); DR.append((o2, bx, by, t0+lf*.87, random.uniform(-.5, .5), random.uniform(-.5, .5), random.uniform(1.2, 2.3), random.uniform(.010, .026)))
    def upd(f):
        if SHOT == 'melt':
            t = f/210; m = max(0, min(1, (t-.10)/.88)); m = lerp(m, ss(m), .5); T = lerp(1420, 1640, ss(t*1.4)); shape(m, f/30); r = lerp(3.7, 4.5, ss(t)); an = math.radians(lerp(-68, -50, t)); look((r*math.cos(an), r*math.sin(an), lerp(1.2, 1.85, ss(t))), (0, 0, lerp(.62, .30, ss(t))), (.3, -.5, .45))
        else:
            t = f/150; shape(1., f/30, 1.)
            for o2, bx, by, t0, vx, vy, vz, sz in DR:
                u = f/30-t0; z = .40+vz*u-2.6*u*u; on = 0 < u and z > .28; o2.location = (bx+vx*u, by+vy*u, z) if on else (0, 0, -5); o2.scale = (sz,)*3
            T = lerp(1690, 1800, t); an = math.radians(lerp(-52, -74, t)); r = lerp(5.6, 4.7, t); look((r*math.cos(an), r*math.sin(an), 1.55), (0, 0, .30), (.1, -.5, .33))
        heat(T); dim(.26)
if SHOT == 'lattice':
    # iron atoms: body-centred (hot, loose) snaps into face-centred (tighter) : Bain path, 12.25 -> 12.13 A^3 per atom (spacing change shown as is, camera close)
    w.node_tree.nodes['Background'].inputs[0].default_value = (.004, .005, .008, 1); area((5, -5, 7), (0, 0, 0), 4, 900, (1, .93, .85)); area((-7, 3, 3), (0, 0, 0), 3, 1100, (.45, .65, 1)); area((2, 7, -2), (0, 0, 0), 3, 500, (1, .5, .25))
    import bmesh
    m, p = mat('atom', (.42, .20, .11), .24, .75); p.inputs['Emission Color'].default_value = (1, .16, .02, 1); p.inputs['Emission Strength'].default_value = .22
    bmm = bmesh.new(); bmesh.ops.create_icosphere(bmm, subdivisions=4, radius=1.); sm = bpy.data.meshes.new('s'); bmm.to_mesh(sm); bmm.free(); sm.materials.append(m)
    for q in sm.polygons: q.use_smooth = True
    ids = []
    R = 2
    for i in range(-R, R+1):
        for j in range(-R, R+1):
            for k in range(-R, R+1):
                for h in (0, 1):
                    if h and (i == R or j == R or k == R): continue
                    o = bpy.data.objects.new('a', sm); C.objects.link(o); ids.append((o, Vector((i+h/2, j+h/2, k+h/2)), random.random()*6.28, random.random()*6.28))
    def upd(f):
        t = ss((f-70)/16.); a0 = 2.904; af = 3.647/math.sqrt(2); cf = 3.647; a = lerp(a0, af, t); c = lerp(a0, cf, t); am = lerp(.13, .10, t)
        for o, u, p1, p2 in ids:
            o.location = (u.x*a+am*math.sin(f*.55+p1), u.y*a+am*math.sin(f*.63+p2), u.z*c+am*math.sin(f*.47+p1*2)); o.scale = (.86,)*3
        an = math.radians(lerp(-58, -22, f/180)); r = 36; look((r*math.cos(an), r*math.sin(an), 15), (0, 0, -.9), (r*.26*math.cos(an), r*.26*math.sin(an), 3)); cd.lens = 46; cd.dof.aperture_fstop = .9
if SHOT == 'nucleus':
    # iron nucleus (26 p + 30 n) shakes, then breaks into helium nuclei
    import bmesh
    w.node_tree.nodes['Background'].inputs[0].default_value = (.006, .003, .012, 1); area((5, -5, 6), (0, 0, 0), 4, 800, (1, .9, .8)); area((-6, 2, 2), (0, 0, 0), 3, 1200, (.4, .55, 1)); area((1, 6, -3), (0, 0, 0), 3, 900, (1, .35, .6))
    ms = [mat('p', (.75, .06, .03), .25, .1), mat('n', (.10, .20, .62), .25, .1)]
    for (m, p), c in zip(ms, ((1, .18, .05, 1), (.2, .4, 1, 1))): p.inputs['Emission Color'].default_value = c; p.inputs['Emission Strength'].default_value = .5
    me2 = []
    for m, p in ms:
        bmm = bmesh.new(); bmesh.ops.create_icosphere(bmm, subdivisions=4, radius=.62); sm = bpy.data.meshes.new('s'); bmm.to_mesh(sm); bmm.free(); sm.materials.append(m); [setattr(q, 'use_smooth', True) for q in sm.polygons]; me2.append(sm)
    random.seed(3); P = [Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1))) for _ in range(56)]
    for _ in range(400):
        for i in range(56):
            P[i] *= .985
            for j in range(56):
                if i != j:
                    d = P[i]-P[j]; l = d.length
                    if l < 1.06: P[i] += d/max(l, 1e-3)*(1.06-l)*.5
    kinds = [0]*26+[1]*30; order = sorted(range(56), key=lambda i: (math.atan2(P[i].y, P[i].x), P[i].z)); kind = {}; grp = {}
    # 13 helium nuclei (2p+2n) + 4 free neutrons, groups of neighbours
    left = set(range(56)); g = 0
    while left:
        s = max(left, key=lambda i: P[i].length); near = sorted(left, key=lambda i: (P[i]-P[s]).length)[:4 if g < 13 else 1]
        for q, i in enumerate(near): grp[i] = g; kind[i] = (0, 1, 0, 1)[q] if g < 13 else 1; left.discard(i)
        g += 1
    os_ = [bpy.data.objects.new('n', me2[kind[i]]) for i in range(56)]; [C.objects.link(o) for o in os_]
    cen = {k: sum((P[i] for i in range(56) if grp[i] == k), Vector())/max(1, sum(1 for i in range(56) if grp[i] == k)) for k in set(grp.values())}
    tet = [Vector(v).normalized()*.62 for v in ((1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1))]; loc = {}
    for k in cen:
        for q, i in enumerate([i for i in range(56) if grp[i] == k]): loc[i] = tet[q] if k < 13 else Vector()
    def upd(f):
        sh = .02+.10*ss(f/62); t = max(0, (f-66)/30.); s = 1-math.exp(-t*2.2)
        for i, o in enumerate(os_):
            k = grp[i]; d = cen[k].normalized() if cen[k].length > .01 else Vector((0, 0, 1)); jit = Vector((math.sin(f*1.9+i), math.sin(f*2.3+i*2.1), math.sin(f*1.6+i*3.3)))*sh*(1-.6*min(1, t*3))
            rt = t*(1.2+.3*(k % 5)); lx = loc[i].copy(); lx.rotate(Vector((0, 0, 1)).rotation_difference(d)); 
            from mathutils import Matrix
            lx = Matrix.Rotation(rt, 3, d) @ lx
            o.location = (P[i]*(1+.02*math.sin(f*.7)) if t == 0 else P[i].lerp(cen[k]+lx, min(1, t*3))+d*(s*(3.0+1.5*(k % 4))))+jit
        look((0+1.5*math.sin(f/90), -17+2.6*ss(f/66)-2*ss((f-66)/50), 2.6), (0, 0, 0), (0, -2, 0)); cd.lens = 50; cd.dof.aperture_fstop = 4
if SHOT == 'blood':
    import bmesh
    w.node_tree.nodes['Background'].inputs[0].default_value = (.07, .004, .004, 1); cd.dof.aperture_fstop = 1.6
    area((3, -4, 6), (0, 0, 0), 4, 700, (1, .75, .65)); area((-5, 4, 1), (0, 8, 0), 3, 700, (1, .3, .2)); area((0, 16, 2), (0, 0, 0), 5, 1300, (1, .45, .3))
    m, p = mat('rbc', (.52, .012, .010), .34, 0.); p.inputs['Subsurface Weight'].default_value = .25; p.inputs['Subsurface Radius'].default_value = (.4, .05, .03); p.inputs['Coat Weight'].default_value = .4
    bmm = bmesh.new(); bmesh.ops.create_uvsphere(bmm, u_segments=56, v_segments=36, radius=1)
    for v in bmm.verts:
        r = min(1, math.sqrt(v.co.x**2+v.co.y**2)); h = .5*math.sqrt(max(0, 1-r*r))*(.21+2.0*r*r-1.12*r**4)*1.05; v.co.z = math.copysign(h, v.co.z) if abs(v.co.z) > 1e-6 else 0
    sm = bpy.data.meshes.new('rbc'); bmm.to_mesh(sm); bmm.free(); sm.materials.append(m); [setattr(q, 'use_smooth', True) for q in sm.polygons]
    random.seed(9); R = []
    for i in range(150):
        o = bpy.data.objects.new('r', sm); C.objects.link(o); an = random.random()*6.28; rr = 1.1+4.6*random.random()**.6; R.append((o, rr*math.cos(an), rr*math.sin(an)*.72, random.uniform(0, 34), random.uniform(.8, 1.25), [random.uniform(-1, 1) for _ in range(6)], random.uniform(.55, .8)))
    def upd(f):
        for o, x, z, y0, sp, q, s in R:
            y = (y0-f/30*5.2*sp) % 34-4; o.location = (x+.2*math.sin(f/40+q[0]*5), y, z+.2*math.sin(f/37+q[1]*5)); o.rotation_euler = (q[2]*3+f*.012*q[3], q[4]*3+f*.010*q[5], q[0]*3); o.scale = (s,)*3
        look((0, -6.2, .2), (.25*math.sin(f/50), 6, 0), (0, 1.2, 0)); cd.lens = 32
os.makedirs(OUT, exist_ok=True)
for f in range(F0, F1, ST):
    out = f'{OUT}/f_{f:04d}.jpg'
    if os.path.exists(out) and os.path.getsize(out) > 5000: continue
    S.frame_set(f)
    if S.render.use_motion_blur:   # key prev/next so blur is right
        pass
    upd(f); S.render.filepath = out; bpy.ops.render.render(write_still=True)
print('SHOT_DONE', SHOT)
