# blender -b --python sahne.py -- <cekim> <sure> [tek t1,t2]
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); from motor import *
A=sys.argv[sys.argv.index('--')+1:]; ad,T=A[0],float(A[1]); TEK=[float(x) for x in A[2].split(',')] if len(A)>2 else None
def a1():                                                       # kapidaki adam -> geri ve yukari: arkadaki dev dalga
    firtina(kesik=(12.75,23.)); kisi('ayakta',(0.,-4.35,9.03),0)
    kamera([(0,(.5,-9.6,10.9)),(.7,(.55,-10.2,11.0)),(T,(2.,-30.,16.4))],[(0,(-.1,-4.4,10.6)),(.7,(-.1,-4.4,10.6)),(T,(-2.,0,15.))],mm=34,f=None,sars=.6,T=T); ciz(ad,T,poz=.35,tek=TEK)
globals()[ad]()
