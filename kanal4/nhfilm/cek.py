# cek.py : blender -b -P cek.py -- <cekim> [kare k,k | yap [i/n]]  -> /dev/shm/uf/p/<cekim>/%04d.{png,exr} (8 kare/sn, arasi hareket vektoruyle doldurulur: birles.py)
import bpy,sys,math,os,mathutils
sys.path.insert(0,'/home/user/Filmler/kanal4/nhfilm'); V=mathutils.Vector
from cekimler import C,F,ADIM
a=sys.argv[sys.argv.index('--')+1:]; ad=a[0]; c=C[ad]; ADIM=c.get('adim',ADIM); O=f'/dev/shm/uf/p/{ad}'; os.makedirs(O,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
import ucak; d,R=ucak.kur(teker=c.get('teker',False),gece=c.get('gece',0.),fan=c.get('fan',True)); d.rotation_euler=[math.radians(x) for x in c.get('poz',(0,0,0))]
s.render.engine='CYCLES'; s.cycles.samples=c.get('spp',9); s.cycles.use_denoising=True; s.cycles.denoising_prefilter='FAST'; s.cycles.denoising_quality='BALANCED'; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.05; s.cycles.max_bounces=3; s.render.use_persistent_data=True; s.render.film_transparent=True; s.render.resolution_x,s.render.resolution_y=1600,900; s.render.fps=F; s.render.resolution_percentage=100 if ad in('a1','p1','n1','n2') else 82; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=c.get('ex',0.); s.view_layers[0].use_pass_vector=True
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; N=w.node_tree; L=N.links.new; g=N.nodes['Background']; tc=N.nodes.new('ShaderNodeTexCoord'); sp=N.nodes.new('ShaderNodeSeparateXYZ'); mr=N.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; r=N.nodes.new('ShaderNodeValToRGB'); L(tc.outputs['Generated'],sp.inputs[0]); L(sp.outputs[2],mr.inputs[0]); L(mr.outputs[0],r.inputs[0]); L(r.outputs[0],g.inputs[0])
E=r.color_ramp.elements; E[0].position=.30; E[0].color=(*c['alt'],1); E[1].position=.80; E[1].color=(*c['ust'],1); u=E.new(.49); u.color=(*c['ufuk'],1); u=E.new(.54); u.color=(*c['ufuk'],1); u=E.new(.44); u.color=(*[x*.8 for x in c['alt']],1); g.inputs[1].default_value=c.get('dun',1.)
for k,(az,el,gc,rk,ac) in enumerate(c['gun']): l=bpy.data.lights.new(f'g{k}','SUN'); l.energy=gc; l.color=rk; l.angle=math.radians(ac); o=bpy.data.objects.new(f'g{k}',l); s.collection.objects.link(o); az,el=math.radians(az),math.radians(el); o.rotation_euler=V((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el))).to_track_quat('Z','Y').to_euler()   # az: 0 burun yonu, + saga
def isik(p,rk,gc,b=.12): l=bpy.data.lights.new('i','POINT'); l.energy=gc; l.color=rk; l.shadow_soft_size=b; o=bpy.data.objects.new('i',l); s.collection.objects.link(o); o.parent=d; o.location=p; return l
if c.get('gece'): isik((-29.9,-13.9,4.2),(1,.05,.03),90); isik((29.9,-13.9,4.2),(.05,1,.25),90)
[isik((x,14.5,-1.6),(1,.95,.85),260,.25) for x in(-2.4,2.4)] if c.get('far') else 0
fl=isik((0,11.1,5.2),(1,.06,.04),0,.2) if c.get('fener') else None
k=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(k); s.camera=k; k.data.clip_end=5000; T=c['sn']
if c.get('odak'): k.data.dof.use_dof=True; k.data.dof.aperture_fstop=c['odak'][1]; k.data.dof.focus_distance=c['odak'][0]
ez=lambda x:x*x*(3-2*x)
def yer(f):
    t=f/F; v=t/T; v=.5*v+.5*ez(min(1,max(0,v))) if c.get('yum',1) else v; P=c['kam']; p=V(P[0][0]).lerp(V(P[1][0]),v); h=V(P[0][1]).lerp(V(P[1][1]),v); q=(h-p).to_track_quat('-Z','Y').to_euler(); el=c.get('el',.0016); return p,(q[0]+el*math.sin(t*2.3)+el*.5*math.sin(t*5.1),q[1]+math.radians(P[0][3]+(P[1][3]-P[0][3])*v if len(P[0])>3 else 0),q[2]+el*math.sin(t*1.7+1)),P[0][2]+(P[1][2]-P[0][2])*v
n=round(T*F)
for f in range(-1,n+ADIM+2): p,e,z=yer(f); k.location=p; k.rotation_euler=e; k.data.lens=z; k.keyframe_insert('location',frame=f); k.keyframe_insert('rotation_euler',frame=f); k.data.keyframe_insert('lens',frame=f)
if a[1]=='kare': fs=[round(float(x)*F) for x in a[2].split(',')]
else: i,m=map(int,(a[2] if len(a)>2 else '0/1').split('/')); fs=[f for f in range(0,n+ADIM,ADIM)][i::m]
I=s.render.image_settings
for f in fs:
    y=f'{O}/{f:04d}'
    if a[1]!='kare' and os.path.exists(y+'.exr'): continue
    s.frame_set(f)
    if fl: fl.energy=900 if (f//ADIM)%9==0 else 0
    I.media_type='MULTI_LAYER_IMAGE'; I.color_depth='16'; I.exr_codec='DWAA'; s.render.filepath=y+'_t.exr'; bpy.ops.render.render(write_still=True); I.media_type='IMAGE'; I.file_format='PNG'; I.color_mode='RGBA'; I.color_depth='8'; I.compression=20; bpy.data.images['Render Result'].save_render(y+'.png'); os.rename(y+'_t.exr',y+'.exr'); print('KARE',ad,f,flush=True)
