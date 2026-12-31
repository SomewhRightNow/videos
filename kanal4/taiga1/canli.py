# canli.py : iskeletli insanlari sahneye getir + canlandir (nefes, bas cevirme, yuruyus)
from orman import *
from mathutils import Quaternion as Q_
def adam(ad,x,y,rot=0.,z=0.,olcek=1.,egik=0.):
    with bpy.data.libraries.load(f'/dev/shm/taiga/kisi/{ad}.blend') as (f,t): t.objects=[ad,ad+'_rig']
    [setattr(i,'filepath','/dev/shm/taiga/ph/'+i.filepath.replace(chr(92),'/').split('/taiga/ph/')[1]) for i in bpy.data.images if '/taiga/ph/' in i.filepath.replace(chr(92),'/')]   # Windows'ta doku yolu (paket.py bastaki yolu cevirir)
    o,g=t.objects; [bpy.context.scene.collection.objects.link(q) for q in (g,o)]; g.location=(x,y,z); g.rotation_euler=(math.radians(egik),0,math.radians(rot)); g.scale=(olcek,)*3; g.hide_render=True; g['em']=o['el']; cilt(o); return g
_S=lambda s:math.sin(s)
def oynat(g,T,L):
    """L=[(kemik,eksen,fn(t)->derece)] dinlenme pozuna gore, kisi ekseninde"""
    D={}
    for b,e,f in L: D.setdefault(b,[]).append((e,f))
    E=dict(X=V((1,0,0)),Y=V((0,1,0)),Z=V((0,0,1)))
    for b,l in D.items():
        pb=g.pose.bones.get(b)
        if not pb: continue
        R=pb.bone.matrix_local.to_quaternion(); pb.rotation_mode='QUATERNION'
        for fr in range(-1,int(T*RF)+3):
            t=max(0,fr/RF); q=Q_()
            for e,f in l: q=Q_(E[e],math.radians(f(t)))@q
            pb.rotation_quaternion=R.inverted()@q@R; pb.keyframe_insert('rotation_quaternion',frame=fr)
    act=g.animation_data.action
def nefes(t0=0.,g=1.): return [('spine03','X',lambda t:g*1.1*_S(1.75*t+t0)),('spine01','X',lambda t:g*.7*_S(1.75*t+t0+.3)),('head','X',lambda t:g*(1.4*_S(.9*t+t0*2)+.8*_S(1.7*t))),('head','Z',lambda t:g*2.2*_S(.62*t+t0*3)),('upperarm01.L','X',lambda t:g*.8*_S(1.2*t+t0)),('upperarm01.R','X',lambda t:g*.8*_S(1.1*t+t0+1))]
def ease(t,a,b): u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
def yurut(g,T,A=20.,f=.85,yon=None,t0=0.,zf=None,kol=9.,ek=(),dur=None):
    """yuruyus: bacak/diz/kol dongusu + govde ilerler (kendi -Y yonunde). zf(x,y) zemin"""
    w=2*math.pi*f; ph=lambda t:w*t+t0; k=lambda t:1. if dur is None else 1-ease(t,dur-.5,dur+.2)
    L=[('upperleg01.L','X',lambda t:-A*_S(ph(t))*k(t)),('upperleg01.R','X',lambda t:A*_S(ph(t))*k(t)),('lowerleg01.L','X',lambda t:(4+34*max(0,math.cos(ph(t)))**1.3)*k(t)),('lowerleg01.R','X',lambda t:(4+34*max(0,-math.cos(ph(t)))**1.3)*k(t)),('foot.L','X',lambda t:-8*_S(ph(t))*k(t)),('foot.R','X',lambda t:8*_S(ph(t))*k(t)),
       ('upperarm01.L','X',lambda t:kol*_S(ph(t))*k(t)),('upperarm01.R','X',lambda t:-kol*_S(ph(t))*k(t)),('spine03','Z',lambda t:3.2*_S(ph(t))*k(t)),('spine04','X',lambda t:1.4*_S(2*ph(t))),('head','Z',lambda t:-2.5*_S(ph(t))*k(t)+2*_S(.5*t+t0))]+list(ek)
    oynat(g,T,L); a=g.rotation_euler.z if yon is None else math.radians(yon); hiz=4*.80*g.scale.x*math.sin(math.radians(A))*f*.92; x0,y0,z0=g.location; d=V((math.sin(a),-math.cos(a),0)); s=0.
    for fr in range(-1,int(T*RF)+3):
        t=max(0,fr/RF); 
        if fr>0: s+=hiz/RF*k(t)
        x,y=x0+d.x*s,y0+d.y*s; z=(zf(x,y) if zf else z0)-.022*math.cos(2*ph(t))*k(t)-.01; g.location=(x,y,z); g.keyframe_insert('location',frame=fr)
    dogrusal(g)

def cilt(o):
    """ten: yipranmis, lekeli, gozenekli (duz plastik gorunmesin)"""
    for m in o.data.materials:
        if not m or not m.name.startswith('ten') or m.get('ok'): continue
        m['ok']=1; b=bs(m); N,L=nodlar(m); c=b.inputs['Base Color']; k=tuple(c.default_value[:3]); tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=38; n.inputs['Detail'].default_value=6; L(tc.outputs['Object'],n.inputs['Vector']); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.30; e[1].position=.70; e[0].color=(k[0]*.34,k[1]*.22,k[2]*.17,1); e[1].color=(k[0]*.70,k[1]*.55,k[2]*.45,1); L(n.outputs[0],r.inputs[0])
        for q in list(c.links): m.node_tree.links.remove(q)
        L(r.outputs[0],c); n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=260; n2.inputs['Detail'].default_value=4; L(tc.outputs['Object'],n2.inputs['Vector']); bu=N('ShaderNodeBump'); bu.inputs['Distance'].default_value=.0016; bu.inputs['Strength'].default_value=.9; L(n2.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.62
def bagla(q,g,kemik='spine03'):                                  # q'yu (dunyadaki yerini koruyarak) kemige bagla
    bpy.context.view_layer.update(); W=q.matrix_world.copy(); q.parent=g; q.parent_type='BONE'; q.parent_bone=kemik; bpy.context.view_layer.update(); q.matrix_world=W; return q
def yerel(g,p): bpy.context.view_layer.update(); return g.matrix_world@V(p)
