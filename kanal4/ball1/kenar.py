# ara kare hesabinin biraktigi tirtikli kenari yumusatir (yeniden cizim gerekmez): sadece guclu kontrastli kenar seridinde ortanca + hafif bulanik
import cv2,numpy as np
PUR={'k4','a5','a1'}   # ince ip gecen cekimlerde (a4..) kapali: ortanca ipi siler
def pur(im,esik=34):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); s=cv2.GaussianBlur(g,(0,0),1.2); e=(cv2.morphologyEx(s,cv2.MORPH_GRADIENT,np.ones((5,5),np.uint8))>esik).astype(np.uint8); e=cv2.dilate(e,np.ones((3,3),np.uint8)); m=cv2.GaussianBlur(e.astype(np.float32),(0,0),1.3)[...,None]
    b=cv2.GaussianBlur(cv2.medianBlur(cv2.medianBlur(im,7),5),(0,0),1.0); return (im*(1-m)+b*m+.5).astype(np.uint8)
