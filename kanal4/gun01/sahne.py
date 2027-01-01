# gun01 sahneleri (Blender 5.x, dikey 720x1280, 24 kare/sn dogrudan): blender -b --python sahne.py -- <ad> <sure> [kare,kare]  ; KUC=1 yarim boy; ISCI=i/n kare paylasimi
import bpy,sys,os,math,time,random
from mathutils import Vector as V
G='/dev/shm/gun01'; A=sys.argv[sys.argv.index('--')+1:]; ad,T=A[0],float(A[1]); TEK=[int(x) for x in A[2].split(',')] if len(A)>2 else None; F=24
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=S.collection.objects
FD='/home/user/Filmler/fonts/'
def mal(ad,renk=(.8,.8,.8),pur=.5,**k):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Roughness'].default_value=pur
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def bump(m,olcek=300.,guc=.25,tip='NOISE',mes=.002):
    n=m.node_tree; b=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexNoise' if tip=='NOISE' else 'ShaderNodeTexWave'); t.inputs['Scale'].default_value=olcek
    if tip=='NOISE': t.inputs['Detail'].default_value=6
    c=n.nodes.new('ShaderNodeTexCoord'); n.links.new(c.outputs['Object'],t.inputs['Vector']); u=n.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=guc; u.inputs['Distance'].default_value=mes; n.links.new(t.outputs[0],u.inputs['Height']); n.links.new(u.outputs[0],b.inputs['Normal']); return m
def doku(ad,klas,tek=3.,ton=(1,1,1),nor=1.):
    m=mal(ad); n=m.node_tree; b=n.nodes['Principled BSDF']; c=n.nodes.new('ShaderNodeTexCoord'); p=n.nodes.new('ShaderNodeMapping'); p.inputs['Scale'].default_value=(tek,)*3; n.links.new(c.outputs['Object'],p.inputs[0])
    def im(f,dz):
        i=n.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'{G}/ph/{klas}/{f}.jpg'); i.projection='BOX'; i.projection_blend=.3; i.image.colorspace_settings.name='sRGB' if not dz else 'Non-Color'; n.links.new(p.outputs[0],i.inputs[0]); return i
    x=n.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; n.links.new(im('renk',0).outputs[0],x.inputs[6]); x.inputs[7].default_value=(*ton,1); n.links.new(x.outputs[2],b.inputs['Base Color']); n.links.new(im('puruz',1).outputs[0],b.inputs['Roughness']); q=n.nodes.new('ShaderNodeNormalMap'); q.inputs[0].default_value=nor; n.links.new(im('normal',1).outputs[0],q.inputs[1]); n.links.new(q.outputs[0],b.inputs['Normal']); return m
def ekle(o,m=None):
    if m: o.data.materials.append(m)
    return o
def kutu(x,y,z,a,b,c,m,pah=.004,ad='k'):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(a,b,c); bpy.ops.object.transform_apply(location=False,rotation=False); o.name=ad
    if pah: q=o.modifiers.new('p','BEVEL'); q.width=pah; q.segments=4; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    return ekle(o,m)
def yazi(t,x,y,z,boy,m,font='Outfit-Bold.ttf',don=(90,0,0),hiza='CENTER',kal=.0006):
    c=bpy.data.curves.new('y','FONT'); c.body=t; c.size=boy; c.font=bpy.data.fonts.load(FD+font,check_existing=True); c.align_x=hiza; c.align_y='CENTER'; c.extrude=kal; o=bpy.data.objects.new('y',c); C.link(o); o.location=(x,y,z); o.rotation_euler=[math.radians(q) for q in don]; c.materials.append(m); return o
def alan(yer,hedef,guc,boy,renk=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.energy=guc; l.size=boy; l.color=renk; o=bpy.data.objects.new('a',l); C.link(o); o.location=yer; o.rotation_euler=(V(hedef)-V(yer)).to_track_quat('-Z','Y').to_euler(); return o
def ortam(f=None,guc=1.,don=0.,renk=(.02,.03,.05)):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; n=w.node_tree; b=n.nodes['Background']; b.inputs[1].default_value=guc; b.inputs[0].default_value=(*renk,1)
    if f: e=n.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(f'{G}/ph/{f}.hdr'); c=n.nodes.new('ShaderNodeTexCoord'); p=n.nodes.new('ShaderNodeMapping'); p.inputs['Rotation'].default_value[2]=math.radians(don); n.links.new(c.outputs['Generated'],p.inputs[0]); n.links.new(p.outputs[0],e.inputs[0]); n.links.new(e.outputs[0],b.inputs[0])
def anahtar(o,yol,L,tip='BEZIER'):
    for t,v in L: setattr(o,yol,v); o.keyframe_insert(yol,frame=t*F)
    for la in o.animation_data.action.layers:
        for st in la.strips:
            for cb in st.channelbags:
                for fc in cb.fcurves:
                    if fc.data_path==yol:
                        for q in fc.keyframe_points: q.interpolation=tip
def kamera(yol,bak,mm=35,f=2.,odak=None):
    import mathutils; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); C.link(o); S.camera=o; c.lens=mm; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.dof.use_dof=True; c.dof.aperture_fstop=f; c.clip_start=.01; rn=random.Random(3); fz=[rn.uniform(0,6.28) for _ in range(6)]; o.rotation_mode='QUATERNION'
    def ar(L,t):
        for (a,p),(b,q) in zip(L,L[1:]):
            if t<=b: u=(t-a)/max(1e-6,b-a); u=max(0,min(1,u)); u=u*u*(3-2*u) if len(L)>2 else u; return V(p).lerp(V(q),u)
        return V(L[-1][1])
    for k in range(int(T*F)+2):
        t=k/F; p=ar(yol,t); h=ar(bak,t); d=(p-h).length; s=.0035*d; h=h+V((s*math.sin(1.9*t+fz[0])+s*.5*math.sin(4.3*t+fz[1]),0,s*math.sin(2.3*t+fz[2])+s*.5*math.sin(5.1*t+fz[3]))); o.location=p; o.rotation_quaternion=(h-p).to_track_quat('-Z','Y'); o.keyframe_insert('location',frame=k); o.keyframe_insert('rotation_quaternion',frame=k); c.dof.focus_distance=(p-V(odak)).length if odak else d; c.dof.keyframe_insert('focus_distance',frame=k)
def toz(mer,yay,n=60,r=.0012,guc=.5):
    n=n//3; r*=.6
    m=mal('toz',(1,.95,.85),.6,Emission_Color=(1,.93,.8,1),Emission_Strength=guc); rn=random.Random(8); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); me=bpy.context.object.data; me.materials.append(m); C.unlink(bpy.context.object)
    for i in range(n):
        o=bpy.data.objects.new('t',me); C.link(o); o.scale=(r*rn.uniform(.4,1.3),)*3; p=V([mer[j]+rn.uniform(-yay[j],yay[j]) for j in range(3)]); anahtar(o,'location',[(0,p),(T,p+V((rn.uniform(-.05,.05),rn.uniform(-.03,.03),rn.uniform(-.02,.06))))],'LINEAR')
def gltf(n): a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{G}/ph/{n}/{n}.gltf'); return [o for o in bpy.data.objects if o not in a]
# --- saat ---
def saat(dk,ikinci=True):                                        # dk: [(t, gece yarisindan dakika)] ; duvar y=0, saat yuzu -y'ye bakar
    L={o.name.split('.')[0]:o for o in gltf('wall_clock')}; ref={}
    for k,n in (('h','wall_clock_hours_hand'),('m','wall_clock_minute_hand'),('s','wall_clock_second_hand')):
        o=L[n]; v=max((o.matrix_world@q.co for q in o.data.vertices),key=lambda p:p.x**2+p.z**2); ref[k]=(o,math.atan2(v.x,v.z)); o.rotation_mode='XYZ'
    yz=min((L['wall_clock'].matrix_world@q.co).y for q in L['wall_clock'].data.vertices); print('YUZ',yz,{k:round(math.degrees(a)) for k,(o,a) in ref.items()})
    for i in range(int(T*F)+2):
        t=i/F; d=dk[-1][1]
        for (a,p),(b,q) in zip(dk,dk[1:]):
            if t<=b: u=max(0,min(1,(t-a)/(b-a))); u=u*u*(3-2*u); d=p+(q-p)*u; break
        for k,ac in (('h',d/720*2*math.pi),('m',d/60*2*math.pi),('s',(round(t*1.0-.35)*6+18)/180*math.pi)):
            o,a0=ref[k]; o.rotation_euler=(0,ac-a0,0); o.keyframe_insert('rotation_euler',frame=i)
    d=doku('duvar','duvar',1.6,(.62,.78,.80),.8); kutu(0,.06,0,6,.06,6,d,0); return L
def saatisik(k=1.): ortam(None,.5,renk=(.10,.16,.24)); alan((-.9,-1.1,1.0),(0,0,0),26*k,.35,(1,.80,.55)); alan((1.1,-.9,-.3),(0,0,0),9*k,.8,(.45,.68,1))
def c1(): saat([(0,98.4),(T,99.4)]); saatisik(); toz((0,-.35,0),(.3,.2,.4)); kamera([(0,(.34,-.62,-.16)),(T,(.05,-.50,-.02))],[(0,(0,0,-.01)),(T,(.0,0,-.01))],38,2.8)
def c2(): saat([(0,99),(.15,99),(T-.5,130),(T,130)]); saatisik(); toz((0,-.35,0),(.3,.2,.4)); kamera([(0,(-.05,-.56,.02)),(T,(.10,-.72,.05))],[(0,(0,0,0)),(T,(.0,0,0))],36,2.8)
def c3(): saat([(0,120),(.12,120),(1.75,60),(T,60)]); saatisik(1.2); toz((0,-.35,0),(.3,.2,.4),90); kamera([(0,(.12,-.80,-.10)),(T,(-.03,-.50,.02))],[(0,(0,0,0)),(T,(.0,0,0))],36,2.8)
# --- kayit kagidi ---
def kagit(L,sade=False):                                          # L: (t, satir ad, saat, renk) ; saat harfleri daktilo gibi duser
    ortam('hospital_room_2',.16); msa=doku('masa','ahsap',2.,(.55,.50,.48)); kutu(0,0,-.02,2,2,.04,msa,0); kg=bump(mal('kg',(.90,.87,.79),.75),900,.25,mes=.0004); kutu(0,0,.0006,.21,.297,.0012,kg,0); mu=mal('mu',(.02,.025,.05),.6); sol=mal('sol',(.20,.22,.28),.6); kir=mal('kir',(.55,.02,.02),.5)
    Y=lambda t,x,y,b,m=mu,f='Outfit-Bold.ttf',h='CENTER':yazi(t,x,y,.0014,b,m,f,(0,0,0),h,.00008)
    Y('RECORD OF BIRTH',0,.118,.0165); kutu(0,.101,.0013,.17,.0008,.0002,sol,0); alan((-.28,.16,.34),(0,0,0),3.4,.10,(1,.78,.50)); alan((.3,-.3,.4),(0,0,0),1.,.3,(.45,.66,1))
    for i,(t0,ad_,sa) in enumerate(L):
        y=.058-.090*i; Y(ad_,-.082,y+.026,.0125,sol,h='LEFT'); kutu(0,y-.028,.0013,.17,.0005,.0002,sol,0)
        xs=-.078; 
        for j,h in enumerate(sa):
            o=Y(h,xs,y-.002,.052,mu,'BigShoulders-Bold.ttf','LEFT'); bpy.context.view_layer.update(); w=o.dimensions.x; xs+=(w if h!=' ' else .010)+.0035
            if t0>0: a=t0+.085*j; o.hide_render=True; o.keyframe_insert('hide_render',frame=0); o.hide_render=False; o.keyframe_insert('hide_render',frame=round(a*F)); anahtar(o,'location',[(a,o.location.copy()+V((0,0,.02))),(a+.06,o.location.copy())])
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=.0042,depth=.135); k=bpy.context.object; k.location=(.088,-.02,.0055); k.rotation_euler=(math.radians(90),0,math.radians(-18)); ekle(k,mal('kal',(.01,.03,.09),.15,Coat_Weight=1.)); toz((0,-.05,.10),(.10,.12,.07),50,.0004)
    return kir
def p0(): kagit([(.45,'SECOND TWIN','1ST BORN')]); kamera([(0,(.07,-.22,.24)),(T,(.02,-.12,.235))],[(0,(-.012,.050,0)),(T,(-.012,.058,0))],36,5.)
def p1(): kagit([(1.30,'SECOND TWIN','1:10 AM')]); kamera([(0,(-.07,-.17,.25)),(T,(-.02,-.095,.20))],[(0,(-.016,.055,0)),(T,(-.016,.060,0))],36,5.)
def p2(): kagit([(0,'SECOND TWIN','1:10 AM'),(.15,'FIRST TWIN','1:39 AM')]); kamera([(0,(.03,-.20,.31)),(T,(-.01,-.14,.31))],[(0,(-.014,.022,0)),(T,(-.014,.018,0))],36,5.6)
globals()[ad]()
r=S.render; r.engine='CYCLES'; c=S.cycles; c.samples=int(os.environ.get('SPP','12')); c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=2; c.transmission_bounces=2; c.transparent_max_bounces=10; c.sample_clamp_indirect=3; c.caustics_reflective=c.caustics_refractive=False; r.use_persistent_data=True; r.use_motion_blur=not os.environ.get('NOMB'); r.motion_blur_shutter=.45; r.fps=F
q=2 if os.environ.get('KUC') else 1; r.resolution_x=int(os.environ.get('EN','900'))//q; r.resolution_y=r.resolution_x*16//9; r.threads_mode='FIXED'; r.threads=int(os.environ.get('TH','2')); S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=float(os.environ.get('POZ','0')); r.image_settings.file_format='PNG'; r.image_settings.compression=10
O=f'{G}/{"t" if TEK else "s"}/{ad}'; os.makedirs(O,exist_ok=True); i,n=[int(x) for x in os.environ.get('ISCI','0/1').split('/')]; N=int(math.ceil(T*F)); S.frame_end=N+1; t=time.time(); k=0
for f in (TEK or range(i,N,n)):
    y=f'{O}/{f:04d}.png'
    if os.path.exists(y) and not TEK: continue
    S.frame_set(f); r.filepath=y; bpy.ops.render.render(write_still=True); k+=1
print('BITTI',ad,k,'kare',round((time.time()-t)/max(1,k),2),'sn/kare',flush=True)
