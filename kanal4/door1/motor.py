# motor.py : door1 cizim motoru (Blender icinde). RF kare/sn PNG + EXR(vektor, derinlik) + kam.json -> ara.py 24 kare/sn + hareketli su
import sys,os,time,json,math
sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); from fener import *; import kit
RF=int(os.environ.get('RF','6')); kit.RF=RF; K='/dev/shm/door'
def ciz(ad,T,S=8,poz=0.,W=1280,H=720,sic=4,tek=None,kare24=False):
    if os.environ.get('DIK'): W,H=H,W
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; c=s.cycles; c.samples=S; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.max_bounces=sic; c.diffuse_bounces=min(3,sic); c.glossy_bounces=min(3,sic); c.transmission_bounces=2; c.transparent_max_bounces=6; c.use_adaptive_sampling=False; c.use_light_tree=True; c.sample_clamp_indirect=4; c.caustics_reflective=c.caustics_refractive=False; c.blur_glossy=1.; r.use_persistent_data=True; r.use_motion_blur=False; r.resolution_x=W; r.resolution_y=H; c.seed=0
    r.threads_mode='FIXED'; r.threads=int(os.environ.get('TH','2')); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=poz; v=s.view_layers[0]; v.use_pass_vector=True; v.use_pass_z=True; r.fps=RF
    O=f'{K}/{"sd" if os.environ.get("DIK") else "s"}/{ad}'; os.makedirs(O,exist_ok=True); n=int(math.ceil(T*RF))+1; s.frame_start=0; s.frame_end=n; k=dict(rf=RF,yer=[],bak=[],mm=[],odak=[],T=T)
    for f in range(n+1):
        s.frame_set(f); m=s.camera.matrix_world; k['yer'].append(list(m.translation)); k['bak'].append([list(x) for x in m.to_3x3()]); k['mm'].append(s.camera.data.lens); k['odak'].append(s.camera.data.dof.focus_distance)
    json.dump(k,open(O+'/kam.json','w')); a=time.time(); n0=0; F=[round(t*RF) for t in tek] if tek else range(n+1)
    for f in F:
        if os.path.exists(f'{O}/{f:04d}.exr') and not tek: continue
        s.frame_set(f); bpy.ops.render.render(); im=bpy.data.images['Render Result']; g=r.image_settings; g.media_type='IMAGE'; g.file_format='PNG'; g.color_mode='RGB'; g.color_depth='8'; g.compression=10; im.save_render(f'{O}/{f:04d}.png'); g.media_type='MULTI_LAYER_IMAGE'; g.file_format='OPEN_EXR_MULTILAYER'; g.color_depth='16'; g.exr_codec='DWAA'; im.save_render(f'{O}/.{f:04d}.exr'); os.rename(f'{O}/.{f:04d}.exr',f'{O}/{f:04d}.exr'); n0+=1
        if n0<4: print('KARE',ad,f,round(time.time()-a,1),flush=True)
    print('BITTI',ad,n0,'kare',round((time.time()-a)/max(1,n0),2),'sn/kare',flush=True)
def firtina(kesik=None,ic=True,dalga=True,H=20.,dy=9.,orta=9.,oda=True,gokg=1.,den=(0.,.25),kapi=True,on=22000.,arka=26000.,kapan=1.):
    """dis dekor: kule + deniz + dev dalga + isik. den=(baslangic, hiz) deniz zamani"""
    basla(None); gok(guc=gokg); kule(kesik=kesik,kapi=kapi,ic=ic)
    if oda and ic: odalar()
    d=deniz(); m=d.modifiers['o']; m.time=den[0]; m.keyframe_insert('time',frame=0); m.time=den[0]+den[1]*40; m.keyframe_insert('time',frame=40*RF)
    for la in d.animation_data.action.layers:
        for st in la.strips:
            for cb in st.channelbags:
                for fc in cb.fcurves:
                    for q in fc.keyframe_points: q.interpolation='LINEAR'
    T=None
    if dalga: o,T=dalga_duvar(H,y0=dy,orta=orta,kapan=kapan); np.save(f'{K}/tepe.npy',T)
    alan((-26,-24,34),(0,0,14),on,12,(.66,.80,1.)); alan((20,30,32),(0,6,16),arka,12,(.55,.74,1.)); alan((-22,24,26),(0,4,14),arka*.6,10,(.55,.74,1.)); 
    if kapi: nokta(0,-6.4,11.2,70,(1,.62,.32),.4)
    return T
