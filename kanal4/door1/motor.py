# motor.py : door1 cizim motoru (Blender icinde). RF kare/sn PNG + EXR(vektor, derinlik) + kam.json -> ara.py 24 kare/sn + hareketli su
import sys,os,time,json,math
sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); from fener import *; import kit
RF=int(os.environ.get('RF','6')); kit.RF=RF; K='/dev/shm/door'
def ciz(ad,T,S=8,poz=0.,W=1280,H=720,sic=4,tek=None,kare24=False,gec=2):
    if os.environ.get('DIK'): W,H=H,W
    S=int(os.environ.get('SPP',S)); sic=int(os.environ.get('SIC',sic))
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; c=s.cycles; c.samples=S; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.max_bounces=max(sic,gec); c.diffuse_bounces=min(3,sic); c.glossy_bounces=min(3,sic); c.transmission_bounces=gec; c.transparent_max_bounces=6; c.use_adaptive_sampling=False; c.use_light_tree=True; c.sample_clamp_indirect=4; c.caustics_reflective=c.caustics_refractive=False; c.blur_glossy=1.; r.use_persistent_data=True; r.use_motion_blur=False; r.resolution_x=W; r.resolution_y=H; c.seed=0
    r.threads_mode='FIXED'; r.threads=int(os.environ.get('TH','2')); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=poz; v=s.view_layers[0]; v.use_pass_vector=True; v.use_pass_z=True; r.fps=RF
    O=f'{K}/{"sd" if os.environ.get("DIK") else "s"}/{ad}'; os.makedirs(O,exist_ok=True); n=int(math.ceil(T*RF))+1; s.frame_start=0; s.frame_end=n; k=dict(rf=RF,yer=[],bak=[],mm=[],odak=[],T=T)
    for f in range(n+1):
        s.frame_set(f); m=s.camera.matrix_world; k['yer'].append(list(m.translation)); k['bak'].append([list(x) for x in m.to_3x3()]); k['mm'].append(s.camera.data.lens); k['odak'].append(s.camera.data.dof.focus_distance)
    c_=s.camera; k['y24']=[];k['b24']=[]; fc={}
    if c_.animation_data and c_.animation_data.action:
        for la in c_.animation_data.action.layers:
            for st in la.strips:
                for cb in st.channelbags:
                    for f_ in cb.fcurves: fc[(f_.data_path,f_.array_index)]=f_
        from mathutils import Quaternion
        for i in range(int(T*24)+40):
            fr=i/24*RF; l=[fc[('location',a)].evaluate(fr) for a in range(3)]; q=Quaternion([fc[('rotation_quaternion',a)].evaluate(fr) for a in range(4)]).normalized(); k['y24'].append(l); k['b24'].append([list(x) for x in q.to_matrix()])
        e=max((V(k['y24'][round(f/RF*24)])-V(k['yer'][f])).length for f in range(0,n+1) if abs(f/RF*24-round(f/RF*24))<1e-6); assert e<1e-3,('kamera 24 uyusmuyor',e)
    json.dump(k,open(O+'/kam.json','w')); a=time.time(); n0=0; F=[round(t*RF) for t in tek] if tek else range(n+1)
    for f in F:
        if os.path.exists(f'{O}/{f:04d}.exr') and not tek: continue
        s.frame_set(f); bpy.ops.render.render(); im=bpy.data.images['Render Result']; g=r.image_settings; g.media_type='IMAGE'; g.file_format='PNG'; g.color_mode='RGB'; g.color_depth='8'; g.compression=10; im.save_render(f'{O}/{f:04d}.png'); g.media_type='MULTI_LAYER_IMAGE'; g.file_format='OPEN_EXR_MULTILAYER'; g.color_depth='16'; g.exr_codec='DWAA'; im.save_render(f'{O}/.{f:04d}.exr'); os.rename(f'{O}/.{f:04d}.exr',f'{O}/{f:04d}.exr'); n0+=1
        if n0<4: print('KARE',ad,f,round(time.time()-a,1),flush=True)
    print('BITTI',ad,n0,'kare',round((time.time()-a)/max(1,n0),2),'sn/kare',flush=True)
def dogrusal(o):
    for la in o.animation_data.action.layers:
        for st in la.strips:
            for cb in st.channelbags:
                for fc in cb.fcurves:
                    for q in fc.keyframe_points: q.interpolation='LINEAR'
def akit(m,yol,a,hiz):
    setattr(m,yol,a); m.keyframe_insert(yol,frame=0); setattr(m,yol,a+hiz*40); m.keyframe_insert(yol,frame=40*RF); dogrusal(m.id_data)
def parla(ad,renk,guc,taban=(.02,.02,.02),puruz=.4):
    m=duz(ad,taban,puruz); b=bs(m); b.inputs['Emission Color'].default_value=(*renk,1); b.inputs['Emission Strength'].default_value=guc; return m
def gos(o,t0,t1=None):
    for t,v in ((0,t0>0),(t0,False))+(((t1,True),) if t1 else ()): o.hide_render=v; o.keyframe_insert('hide_render',frame=round(t*RF))
def helikopter(yer,rot,T,olcek=1.,isik=True):
    """hafif helikopter (AS350 boyunda, genel bicim): govde+kuyruk+pal; pervane doner"""
    e=bpy.data.objects.new('heli',None); s=bpy.context.scene.collection.objects; s.link(e); g=duz('hg',(.10,.13,.16),.35,Metallic=.3); c=duz('hc',(.01,.015,.02),.05); k=duz('hk',(.02,.02,.02),.5); L=[]
    A_=np.array([(-2.62,.04,-.28,-.40),(-2.50,.30,-.02,-.58),(-2.2,.58,.24,-.74),(-1.7,.84,.66,-.88),(-1.1,.98,.96,-.95),(-.4,1.03,1.06,-.97),(.5,1.02,1.08,-.95),(1.3,.90,1.04,-.80),(2.0,.62,.94,-.36),(2.6,.36,.86,.10),(3.4,.25,.82,.28),(5.4,.19,.86,.48),(7.3,.12,.94,.68)]); ys=np.linspace(-2.62,7.3,120); S_=np.stack([np.interp(ys,A_[:,0],A_[:,i]) for i in (1,2,3)],1)
    for _ in range(4): S_[1:-1]=.5*S_[1:-1]+.25*(S_[2:]+S_[:-2])
    n_=56; V_=[]; F_=[]; us=lambda q:math.copysign(abs(q)**.78,q)                                # govde: yuvarlatilmis dortgen kesitler
    for y,(w_,zt,zb) in zip(ys,S_): V_+=[(w_*us(math.cos(6.2832*j/n_)),y,(zt+zb)/2+(zt-zb)/2*us(math.sin(6.2832*j/n_))) for j in range(n_)]
    for i in range(len(ys)-1):
        for j in range(n_):
            F_.append((i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j))
    F_+=[tuple(range(n_))[::-1],tuple((len(ys)-1)*n_+j for j in range(n_))]; g=duz('hg',(.62,.65,.67),.30,Coat_Weight=.4); kz_=duz('hs',(.30,.02,.015),.35); hb=duz('hb',(1,1,1),.30,Coat_Weight=.5); nt=hb.node_tree; tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=bpy.data.images.load('/dev/shm/door/heli.png'); tx.image.alpha_mode='CHANNEL_PACKED'; tx.extension='EXTEND'; uvn=nt.nodes.new('ShaderNodeUVMap'); uvn.uv_map='uv'; nt.links.new(uvn.outputs[0],tx.inputs[0]); nt.links.new(tx.outputs[0],bs(hb).inputs['Base Color']); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.34; mr.inputs['To Max'].default_value=.05; nt.links.new(tx.outputs[1],mr.inputs[0]); nt.links.new(mr.outputs[0],bs(hb).inputs['Roughness'])
    o=mesh('govde',V_,F_,[hb],np.array([((p[1]+2.7)/10.1,(p[2]+1.1)/2.3) for p in V_])); L.append(o)
    v,f=kure(1,24,14)[:2]; o=mesh('motorkap',[(us(x)*.44,us(y)*1.05+.75,us(z)*.36+1.14) for x,y,z in v],f,[g]); L.append(o); L.append(kutu(0,7.15,1.55,.07,.62,1.35,kz_,pah=.03)); L.append(kutu(0,5.9,.78,1.9,.42,.05,g,pah=.02)); L.append(kutu(0,0,1.42,.16,.16,.5,k)); tk_=halka([(.05,0),(.72,0),(.72,.015),(.05,.015)],28,0,duz('kd2',(.05,.05,.06),.6,Alpha=.22),'krot',kapak=False); tk_.location=(.14,7.25,1.0); tk_.rotation_euler=(0,math.pi/2,0); L.append(tk_)
    for x in (-.95,.95):
        P,F=boru([(x,-2.,-1.25),(x,1.6,-1.25)],.05,8); L.append(mesh('kizak',P,F,[k]))
        for y in (-1.1,.8): P,F=boru([(x*.6,y,-.7),(x,y,-1.25)],.04,8); L.append(mesh('ayak',P,F,[k]))
    r=bpy.data.objects.new('pal',None); s.link(r); r.location=(0,0,1.6); L.append(r)
    pm=duz('palm',(.03,.03,.035),.5,Alpha=.30); dm=duz('palk',(.05,.055,.06),.6,Alpha=.10); D_=halka([(.3,.0),(5.35,.0),(5.35,.02),(.3,.02)],48,0,dm,'disk',kapak=False); D_.parent=r; D_.visible_shadow=False   # hizli donen pervane: yari saydam disk + soluk palalar
    for i in range(3): p=kutu(2.65,0,.01,5.3,.62,.03,pm); q=bpy.data.objects.new('q',None); s.link(q); q.parent=r; q.rotation_euler=(0,0,i*2.0944); p.parent=q
    r.rotation_euler=(0,0,0); r.keyframe_insert('rotation_euler',frame=0); r.rotation_euler=(0,0,T*1.1); r.keyframe_insert('rotation_euler',frame=T*RF); dogrusal(r)
    for o in L: o.parent=e
    if isik: q=mesh('far',*kure(.085,14,10)[:2],[parla('fr',(1,.95,.85),60.)]); q.location=(0,-2.16,-.73); q.parent=e
    e.location=yer; e.rotation_euler=(0,0,math.radians(rot)); e.scale=(olcek,)*3; return e
def firtina(kesik=None,ic=True,dalga=True,H=20.,dy=9.,orta=9.,oda=True,gokg=1.,den=(0.,0.),dolcek=3.4,kapi=True,on=22000.,arka=26000.,kapan=1.,kapi_ac=104.,merd=False,su_=True):
    """dis dekor: kule + deniz + dev dalga + isik. den=(baslangic, hiz) deniz zamani"""
    basla(None); gok(guc=gokg); kule(kesik=kesik,kapi=kapi,ic=ic,kapi_ac=kapi_ac); merd and merdiven()
    if oda and ic: odalar()
    d=su_ and deniz(den[0],olcek=dolcek); d and den[1] and akit(d.modifiers['o'],'time',den[0],den[1])
    T=None
    if dalga: o,T=dalga_duvar(H,y0=dy,orta=orta,kapan=kapan); np.save(f"{K}/tepe_{sys.argv[sys.argv.index('--')+1]}.npy",T)
    alan((-26,-24,34),(0,0,14),on,12,(.66,.80,1.)); alan((20,30,32),(0,6,16),arka,12,(.55,.74,1.)); alan((-22,24,26),(0,4,14),arka*.6,10,(.55,.74,1.)); alan((30,-14,16),(0,0,14),on*.20,16,(.50,.64,.86))      # dolgu: sag on yuz zifiri siyah kalmasin
    if kapi: nokta(0,-6.4,11.2,70,(1,.62,.32),.4)
    return T
def mentese(L):
    h=bpy.data.objects['mentese']
    for t,a in L: h.rotation_euler=(0,0,math.radians(-a)); h.keyframe_insert('rotation_euler',frame=t*RF)
def yansimasiz(o): o.visible_glossy=False; return o
