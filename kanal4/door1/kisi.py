# bekci figurleri (MPFB2, CC0). BLENDER_USER_RESOURCES=/dev/shm/film12/bl blender -b --addons bl_ext.user_default.mpfb --python kisi.py -- /dev/shm/door/kisi.blend
# Gercek kisiye benzetme YOK: genel bir adam, yuz uzak plan.
import sys,bpy; sys.path.insert(0,'/home/user/Filmler/_engine/tools'); from futbolcu import *
def otur(k=0):
    def f(d):
        for s,g in (('L',1),('R',-1)): d('upperleg01.'+s,-g*5,'Y'); d('upperleg01.'+s,-84,'X'); d('lowerleg01.'+s,80+k,'X')
        d('spine03',6,'X'); d('neck01',8+k,'X')
    return f
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
g=mat('giysi',(.6,.6,.6),.9,karma(([(.42,.25,.17),(.42,.25,.17)],1.),([(.035,.055,.095),(.035,.055,.095)],1.),([(.035,.04,.05),(.035,.04,.05)],1.))); kr=mat('cizme',(.012,.012,.012),.4); sc=mat('sac',(.05,.035,.025),.95,kumas(26.,1.)); S=[g,g,g,g,kr,sc]
yap('ayakta',[bir(kollar(33,-14,(14,0),(0,34),(10,30)),bacak(2,3)),bir(kollar(30,-18,(20,0),(0,40),(14,32)),bacak(3,6))],S,boy=1.78,kas=.6,kilo=.5,seyirci=True,tohum=1)
yap('oturan',[bir(kollar(40,40,(36,0),(40,0),(12,14)),otur(0)),bir(kollar(40,40,(42,0),(48,0),(14,18)),otur(4))],S,boy=1.78,kas=.6,kilo=.55,seyirci=True,tohum=2)
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index('--')+1],compress=False)
