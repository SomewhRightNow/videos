import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
from orman import *
A=sys.argv[sys.argv.index('--')+1:]; out=A[0]; A=A[1:]
basla('forest_slope',.8,0); kutu(0,0,-.05,60,60,.1,duz('y',(.18,.18,.18),.9))
def getir(ad):
    with bpy.data.libraries.load(f'/dev/shm/taiga/kisi/{ad}.blend') as (f,t): t.objects=[ad]
    return t.objects[0]
n=len(A)
for i,a in enumerate(A):
    o=getir(a)
    for j,r in enumerate((25,180-20)):
        q=o.copy(); bpy.context.scene.collection.objects.link(q); q.location=((i*2+j-(2*n-1)/2)*1.05,0,0); q.rotation_euler=(0,0,math.radians(r))
alan((-5,-6,6),(0,0,1),500,3,(1,.95,.88)); W=n*2*1.05+.3
kamera([(0,(0,-9,1.5)),(1,(0,-9,1.5))],[(0,(0,0,.86))],mm=36*9/W*.98,f=None,sars=0,T=1)
r=bpy.context.scene.render; import motor
motor.ciz('kisi_'+out,1,S=12,poz=.3,tek=[0],W=1800,H=int(1800*1.95/W))
