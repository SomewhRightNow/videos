# helikopter govde boyasi (yandan izdusum): y -2.7..7.4 -> x ; z -1.1..1.2 -> yukari. alfa = cam. -> /dev/shm/door/heli.png
import numpy as np,cv2
W,H=4040,920; X=lambda y:int((y+2.7)*400); Y=lambda z:int((1.2-z)*400); o=np.zeros((H,W,3),np.uint8); o[:]=(214,219,222)[::1]; m=np.zeros((H,W),np.uint8)
kir=cv2.resize(np.random.default_rng(2).normal(0,1,(46,202)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); o=np.clip(o+kir[...,None]*5,0,255).astype(np.uint8)
def cok(P,r=.07,im=None,renk=255):
    a=np.zeros((H,W),np.uint8); cv2.fillPoly(a,[np.array([(X(y),Y(z)) for y,z in P])],255); k=int(r*400); e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,2*k+1)); a=cv2.dilate(cv2.erode(a,e),e); return cv2.GaussianBlur(a,(0,0),1.6)
def boya(a,r): global o; q=a[...,None]/255.; o=(o*(1-q)+np.array(r[::-1])*q).astype(np.uint8)
# lacivert alt govde + kirmizi serit (kuyruga dogru yukselir)
cz=lambda d:[(-2.7,-.52+d),(-1.2,-.36+d),(1.0,-.30+d),(2.2,-.02+d),(3.4,.34+d),(7.4,.72+d)]
a=np.zeros((H,W),np.uint8); cv2.fillPoly(a,[np.array([(X(y),Y(z)) for y,z in cz(0)+[(7.4,-1.1),(-2.7,-1.1)]])],255); boya(cv2.GaussianBlur(a,(0,0),1.4),(24,42,72))
a=np.zeros((H,W),np.uint8); cv2.fillPoly(a,[np.array([(X(y),Y(z)) for y,z in cz(.10)+cz(.02)[::-1]])],255); boya(cv2.GaussianBlur(a,(0,0),1.2),(190,38,28))
G=[cok([(-2.55,-.28),(-1.62,-.24),(-1.22,.80),(-1.42,.84),(-1.95,.50),(-2.40,.10)],.05),cok([(-1.46,-.20),(-.32,-.16),(-.32,.78),(-1.08,.80)],.07),cok([(-.16,-.06),(.78,-.04),(.70,.74),(-.16,.76)],.07)]
for g in G: d=cv2.GaussianBlur(cv2.dilate(g,np.ones((17,17),np.uint8)),(0,0),1.2); boya(d,(40,44,50)); m=np.maximum(m,g)
for g in G: boya(g,(9,13,18))
for y0,y1,z0,z1 in ((-1.55,-.24,-.86,.86),(-.24,.90,-.86,.84)): cv2.polylines(o,[np.array([(X(y0),Y(z0)),(X(y1),Y(z0)),(X(y1),Y(z1)),(X(y0),Y(z1))])],True,(70,74,78),3,cv2.LINE_AA)
for y,z in ((-.42,.05-.32),(.72,-.30)): cv2.rectangle(o,(X(y)-26,Y(z)-6),(X(y)+26,Y(z)+6),(40,40,42),-1,cv2.LINE_AA)
for y in np.arange(1.0,1.9,.14): cv2.line(o,(X(y),Y(.92)),(X(y+.10),Y(.62)),(60,62,66),7,cv2.LINE_AA)
for y in (2.3,3.4,4.6,5.8): cv2.line(o,(X(y),0),(X(y),H),(150,154,158),2,cv2.LINE_AA)
cv2.imwrite('/dev/shm/door/heli.png',np.dstack([o,m]))
