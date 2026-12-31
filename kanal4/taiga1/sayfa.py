# sayfa.py cikti.jpg ad1 ad2 .. : deneme karelerini tek sayfada toplar (en yeni kare)
import sys,glob,cv2,numpy as np,os
L=[]; 
for a in sys.argv[2:]:
    for f in sorted(glob.glob(f'/dev/shm/taiga/d/{a}_[0-9]*.png')): im=cv2.imread(f); im=cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA); cv2.putText(im,a+' '+f[-8:-4],(8,22),0,.6,(0,255,255),2); L.append(im)
k=2 if len(L)<=4 else 3
while len(L)%k: L.append(np.zeros((360,640,3),np.uint8))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+k]) for i in range(0,len(L),k)]),[1,88])
