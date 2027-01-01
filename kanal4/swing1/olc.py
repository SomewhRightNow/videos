import bpy,sys,time
sys.argv=['x','--','/dev/shm/sal/olc','0.5']; import os; os.environ['BUL']='0'; os.environ['EN']='540'
exec(open('/home/user/Filmler/kanal4/swing1/cek.py').read())
for ad,orn,dn,tr in (('8spp',8,1,1),('8spp dn yok',8,0,1),('1spp dn yok',1,0,1),('1spp dn yok agacsiz',1,0,0)):
    c.samples=orn; c.use_denoising=bool(dn)
    for q in range(3): bpy.data.objects[f'ag{q}'].hide_render=not tr
    for k in (16,17):
        S.frame_set(k); poz(k/FPS); t0=time.time(); S.render.filepath='/dev/shm/sal/olc/x.jpg'; bpy.ops.render.render(write_still=True)
    print('OLC',ad,round(time.time()-t0,1),flush=True)
