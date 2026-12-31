# dokular.py : el yazisi satirlari dokusu (okunmaz; gercek metin degil) -> /dev/shm/taiga/k/<ad>.png
import cv2,math,numpy as np
def yap(ad,satir=17,mektup=False):
    W,H=900,1240; im=np.full((H,W,3),(96,140,178),np.float32); R=np.random.default_rng(5 if mektup else 3); im*=(1+.10*cv2.GaussianBlur(R.normal(size=(H,W)).astype(np.float32),(0,0),40)[...,None]*8); g=np.zeros((H,W),np.uint8)
    for s in range(satir):
        y=120+s*(H-220)//satir; x=95+(40 if s%6==0 else 0)
        while x<W-110:
            w=int(R.integers(38,130)); k=max(3,w//13); P=[(x+int(w*i/(k*4)),int(y-R.choice([0,0,14,16,26,-9])*abs(math.sin(i*1.57))-(10 if i%4==1 else 0))) for i in range(k*4+1)]; cv2.polylines(g,[np.array(P,np.int32)],False,255,3 if not mektup else 2,cv2.LINE_AA); x+=w+int(R.integers(16,28))
        if s%6==0 and not mektup: cv2.rectangle(g,(70,y-44),(92,y+6),255,-1)
    im=im*(1-g[...,None]/255*.80); f=f'/dev/shm/taiga/k/{ad}.png'; cv2.imwrite(f,np.clip(im,0,255).astype(np.uint8)); return f
yap('yazim'); yap('mektup',11,True)
