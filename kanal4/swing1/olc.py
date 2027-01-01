import sys,os,time
sys.argv=['x','--','/dev/shm/sal/olc','9']; os.environ.update(BUL='1',EN='540',ORN='4')
exec(open('/home/user/Filmler/kanal4/swing1/cek.py').read())
for en,orn in ((54,1),(1080,4),(1080,8)):
    S.render.resolution_x=en; S.render.resolution_y=en*16//9; c.samples=orn; S.render.filepath=f'/dev/shm/sal/olc/{en}_{orn}.jpg'; t0=time.time(); bpy.ops.render.render(write_still=True); print('OLC',en,orn,round(time.time()-t0,1),flush=True)
