"""Yufflo logosu (animasyon filmi başlığı): krem şişkin ön yüz + kırmızı kalın çerçeve. blender -b -t 2 --python logo.py -- <png> [en boy örnek]"""
import bpy,sys,math,os; from mathutils import Vector as V,Matrix as M; A=sys.argv[sys.argv.index('--')+1:]; EN,BOY,ORN=[int(q) for q in(A[1:4] or (1700,820,24))]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; F=bpy.data.fonts.load('/home/user/Filmler/fonts/TitanOne-Regular.ttf')
def mlz(ad,r,p,coat,sss=0,ust=None):
    m=bpy.data.materials.new(ad); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*r,1); b.inputs['Roughness'].default_value=p; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.12; b.inputs['Subsurface Weight'].default_value=sss
    if ust:   # dikey renk geçişi
        g=n.nodes.new('ShaderNodeNewGeometry'); s=n.nodes.new('ShaderNodeSeparateXYZ'); q=n.nodes.new('ShaderNodeMapRange'); q.inputs[1].default_value=-.02; q.inputs[2].default_value=.62 if not os.environ.get('YAZI') else 1.3; x=n.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*r,1); x.inputs[7].default_value=(*ust,1); n.links.new(g.outputs['Position'],s.inputs[0]); n.links.new(s.outputs['Z'],q.inputs[0]); n.links.new(q.outputs[0],x.inputs[0]); n.links.new(x.outputs[2],b.inputs['Base Color'])
    return m
on=mlz('krem',(1.,.66,.24),.30,.5,.0,(1.,.93,.78)); al_=mlz('altin',(1.,.40,.015),.30,.5,.0,(1.,.70,.09)); ar=mlz('kirmizi',(.62,.018,.012),.34,.6)
# harf, x, z, dönüş(°), ölçek
def gen(c,o_): t=bpy.data.curves.new('o','FONT'); t.body=c; t.font=F; q=bpy.data.objects.new('o',t); S.collection.objects.link(q); bpy.context.view_layer.update(); b=[v[0] for v in q.bound_box]; bpy.data.objects.remove(q); return min(b),max(b)
if os.environ.get('YAZI'):   # kapak yazısı: satırlar '|' ile; her harfe küçük dönüş/zıplama
    import random; rn=random.Random(3); SAT=os.environ['YAZI'].split('|'); z0=0; PL=[]; ARA=.05
    for st in reversed(SAT):
        xx=0; K=[]
        for q,c in enumerate(st):
            if c==' ': xx+=.28; continue
            o_=1+.05*((q%2)*2-1); a,b=gen(c,o_); K.append((c,xx-a*o_,(a+b)/2*o_,(4 if q%2 else -4)+rn.uniform(-1.5,1.5),z0+rn.uniform(-.012,.02),o_)); xx+=(b-a)*o_+ARA
        PL.append([K,xx-ARA]); z0+=.86*(1.0)
    gm=max(w for _,w in PL); HEP=[]
    for n_,(K,w) in enumerate(PL):
        HEP+=[(c,px-w/2,ort,d,z,o_) for c,px,ort,d,z,o_ in K]
    K=HEP; x=0; UST=z0
else:
    L=[('Y',5,.0,1.10),('u',-4,.0,1.),('f',3,.0,1.),('f',-3,.03,1.06),('l',4,.0,1.02),('o',-5,.0,1.06)]; x=0; K=[]; ARA=float(os.environ.get('ARA','.045')); UST=0
    for c,d,z,o_ in L: a,b=gen(c,o_); K.append((c,x-a*o_,(a+b)/2*o_,d,z,o_)); x+=(b-a)*o_+ARA
for i,(c,px,ort,d,z,o_) in enumerate(K):
    for tur in(0,1):
        t=bpy.data.curves.new(c,'FONT'); t.body=c; t.font=F; t.resolution_u=10
        if tur==0: t.offset=-.020; t.extrude=.022; t.bevel_depth=.032; t.bevel_resolution=6
        else: t.offset=.022; t.extrude=.085; t.bevel_depth=.022; t.bevel_resolution=4
        o=bpy.data.objects.new(c+str(tur),t); S.collection.objects.link(o); t.materials.append((al_ if os.environ.get('YAZI') and z<.5 and '|' in os.environ['YAZI'] else on,ar)[tur]); y=(-.075,.075)[tur]+i*.0006
        o.matrix_world=M.Translation((px-x/2+ort,y,z+.3))@M.Rotation(math.radians(d),4,'Y')@M.Translation((-ort,0,-.3))@M.Rotation(math.radians(90),4,'X')@M.Scale(o_,4)
def alan(k,h,g,r,b): l=bpy.data.lights.new('a','AREA'); l.energy=g; l.color=r; l.size=b; q=bpy.data.objects.new('a',l); q.location=k; q.rotation_euler=(V(h)-V(k)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(q)
alan((1.2,-3.2,3.0),(0,0,.3),330,(1,.93,.82),1.5); alan((-3.,-2.6,1.2),(0,0,.3),60,(.70,.76,1),2.5); alan((2.8,1.4,1.6),(0,0,.4),260,(1,.52,.18),1.2); alan((-1.5,1.6,2.4),(0,0,.4),120,(1,.58,.28),1.6)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; g=w.node_tree.nodes['Background']; g.inputs[0].default_value=(.80,.52,.50,1); g.inputs[1].default_value=.38
k=bpy.data.objects.new('k',bpy.data.cameras.new('k')); S.collection.objects.link(k); S.camera=k; k.data.lens=float(os.environ.get('ODAK','54')); ORTA=.33 if not UST else UST/2-.06; k.location=(.55,-5.6,-.25+(UST/2-.3 if UST else 0)); k.rotation_euler=(V((0,0,ORTA))-k.location).to_track_quat('-Z','Y').to_euler()
S.render.resolution_x,S.render.resolution_y=EN,BOY; S.render.engine='CYCLES'; C=S.cycles; C.samples=ORN; C.use_denoising=True; S.render.film_transparent=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Punchy'; S.render.image_settings.color_mode='RGBA'; S.render.filepath=A[0]; bpy.ops.render.render(write_still=True); print('LOGO',x)
