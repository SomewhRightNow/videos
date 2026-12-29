# bekci figurleri (MPFB2, CC0). BLENDER_USER_RESOURCES=/dev/shm/film12/bl blender -b --addons bl_ext.user_default.mpfb --python kisi.py -- /dev/shm/door/kisi.blend
# Gercek kisiye benzetme YOK: genel bir adam, yuz uzak plan.
import sys,bpy; sys.path.insert(0,'/home/user/Filmler/_engine/tools'); from futbolcu import *
def otur(k=0):
    def f(d):
        for s,g in (('L',1),('R',-1)): d('upperleg01.'+s,-g*5,'Y'); d('upperleg01.'+s,-84,'X'); d('lowerleg01.'+s,80+k,'X')
        d('spine03',6,'X'); d('neck01',8+k,'X')
    return f
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
g=mat('giysi',(.6,.6,.6),.9,karma(([(.42,.25,.17),(.42,.25,.17)],1.),([(.035,.055,.095),(.035,.055,.095)],1.),([(.035,.04,.05),(.035,.04,.05)],1.))); kr=mat('cizme',(.012,.012,.012),.4); sc=mat('sac',(.020,.030,.055),.97,kumas(26.,1.)); S=[g,g,g,g,kr,sc]
yap('ayakta',[bir(kollar(33,-14,(14,0),(0,34),(10,30)),bacak(2,3)),bir(kollar(30,-18,(20,0),(0,40),(14,32)),bacak(3,6))],S,boy=1.78,kas=.6,kilo=.5,seyirci=True,tohum=1)
yap('oturan',[bir(kollar(40,40,(36,0),(40,0),(12,14)),otur(0)),bir(kollar(40,40,(42,0),(48,0),(14,18)),otur(4))],S,boy=1.78,kas=.6,kilo=.55,seyirci=True,tohum=2)
import numpy as np; from mathutils import noise,Vector
for o in [x for x in bpy.data.objects if x.type=='MESH']:            # kalin kazak, bol pantolon, cizme, yun bere
    me=o.data; n=len(me.vertices); gf=np.empty(n,np.float32); al=np.empty(n,np.float32); me.attributes['gf'].data.foreach_get('value',gf); me.attributes['alt'].data.foreach_get('value',al); mi=np.zeros((n,6),bool)
    for f in me.polygons: mi[list(f.vertices),f.material_index]=True
    N=np.empty(n*3,np.float32); me.vertices.foreach_get('normal',N); N=N.reshape(-1,3); P=np.empty(n*3,np.float32); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); w=np.array([noise.noise(Vector(p*9))*.6+noise.noise(Vector(p*np.array([22,22,9.])))*.4 for p in P])
    g=np.clip((gf-.35)/.3,0,1)*(~mi[:,4]); d=g*(1-al)*(.026+.012*w)+al*(~mi[:,4])*(.030+.018*w)+mi[:,4]*.022+(mi[:,5]&(P[:,2]>P[:,2].max()-.13))*.030
    for _ in range(3):
        q=np.zeros(n); c=np.zeros(n); E=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',E); E=E.reshape(-1,2); np.add.at(q,E[:,0],d[E[:,1]]); np.add.at(q,E[:,1],d[E[:,0]]); np.add.at(c,E.ravel(),1); d=.5*d+.5*q/np.maximum(c,1)
    D=N*d[:,None]
    for k in (me.shape_keys.key_blocks if me.shape_keys else []): v=np.empty(n*3,np.float32); k.data.foreach_get('co',v); k.data.foreach_set('co',(v.reshape(-1,3)+D).ravel())
    me.vertices.foreach_set('co',(P+D).ravel()); print('GIYDIR',o.name,mi.sum(0),round(float(d.max()),3))
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index('--')+1],compress=False)
