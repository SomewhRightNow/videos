# yurudene.py : yuruyusu bos zeminde yandan+arkadan hizli dener (workbench) -> /dev/shm/taiga/k/yd_<ad>.png ; ayak kaymasini olcer
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
exec(open('/home/user/Filmler/kanal4/taiga1/sahne2.py').read().split('# ------------------------------------------------ yuruyenler')[0])
A=sys.argv[sys.argv.index('--')+1:]; ad=A[0]; bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; T=1.4; g=adam(ad,0,0,90); yurut(g,T,17,.88,None,0,None)
o=[q for q in bpy.data.objects if q.parent is g and q.type=='MESH'] or [q for q in bpy.data.objects if q.type=='MESH']; r=s.render; r.engine='BLENDER_WORKBENCH'; r.resolution_x,r.resolution_y=300,420; s.display.shading.light='STUDIO'; s.display.shading.show_cavity=True
import numpy as np; P=[]
for fr in range(int(T*RF)):
    s.frame_set(fr); P.append([list((g.matrix_world@g.pose.bones['foot.'+k].head)) for k in 'LR'])
P=np.array(P); c=np.arange(len(P))/RF*.88%1; v=[np.abs(np.diff(P[:,j,0]))[((c[:-1]+(0 if j==0 else .5))%1<.36)].max()*100 for j in (0,1)]; print('OLCUM',ad,'kayma cm/kare',np.round(v,2),'ilerleme m/s',round(float(g.location.x)/T,2),'bilek z min',P[:,:,2].min(0).round(3),'max',P[:,:,2].max(0).round(3))
k=bpy.data.cameras.new('k'); k.type='ORTHO'; k.ortho_scale=2.1; q=bpy.data.objects.new('k',k); s.collection.objects.link(q); s.camera=q
import math
for j in range(8):
    fr=round(j/8/.88*RF); s.frame_set(fr); x=g.location.x
    for y,l,ro in (('a',(x,-6,.9),(math.pi/2,0,0)),('b',(x-6,0,.9),(math.pi/2,0,-math.pi/2))): q.location=l; q.rotation_euler=ro; r.filepath=f'/dev/shm/taiga/k/yd_{ad}_{y}{j}.png'; bpy.ops.render.render(write_still=True)
