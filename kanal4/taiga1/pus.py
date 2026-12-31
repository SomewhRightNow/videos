# pus.py : derinlik pusu (renk 0..1, yogunluk 1/m, baslangic m, en cok) ; ara.py ve deneme kareleri ayni yerden okur
import numpy as np,cv2
Y=((.60,.68,.64),.016,7.,.80); K=((.66,.71,.74),.034,5.,.93); G=((.055,.085,.15),.012,12.,.75); KS=((.74,.80,.87),.014,9.,.85); A=((.20,.26,.36),.020,7.,.85)
PUS={**{a:G for a in 'n2 n5 n7 n8 w13 e3 e5 n6 d4 w10 c14'.split()},'n5':((.06,.09,.16),.022,8.,.85),'e6':((.05,.08,.145),.0075,20.,.80),**{a:KS for a in 'e1 e2 d3 c13 w1 w7'.split()},**{a:Y for a in 'g5 g6 g3 g10 c1 d12 l7 d8 w11 w11b'.split()},**{a:((.63,.71,.80),.030,3.,.88) for a in 't2 t3 t5'.split()},'t4':((.10,.15,.26),.030,5.,.80),'t1':((.035,.055,.11),.045,7.,.85),'s2':((.05,.09,.20),.050,7.,.88),'w3':((.62,.62,.62),.030,8.,.85),'w6':((.70,.76,.84),.012,14.,.7),'g4':((.60,.68,.60),.030,4.,.75),'g1':((.62,.70,.72),.0035,30.,.75),**{a:K for a in 'r3 r4 r2 d13'.split()},'r4':((.66,.71,.74),.060,3.5,.96),'r2':((.70,.74,.76),.022,12.,.95),'r7':A,'r6':G,'d9':G,'s1':G,'s4':((.055,.085,.15),.006,14.,.6)}
def uygula(s,Z,ad):
    P=PUS.get(ad.rstrip('_'))
    if not P: return s
    Z0=np.minimum(Z,400.).astype(np.float32); k=np.minimum(1-np.exp(-np.maximum(Z0-P[2],0)*P[1]),P[3]).astype(np.float32); k=cv2.GaussianBlur(cv2.medianBlur(k,5),(0,0),1.3*k.shape[1]/1280+.4)[...,None]; return s*(1-k)+np.array(P[0][::-1],np.float32)*255*k
if __name__=='__main__':
    import sys,glob,OpenEXR,os
    for f in glob.glob(sys.argv[1]+'/*.png'):
        ad=os.path.basename(sys.argv[1].rstrip('/')); z=None
        for p in OpenEXR.File(f[:-3]+'exr').parts:
            for k,v in p.channels.items():
                if k.endswith('Depth.Z'): z=v.pixels.astype(np.float32)
        cv2.imwrite(f,np.clip(uygula(cv2.imread(f).astype(np.float32),z,ad),0,255).astype(np.uint8))
