import sys,cv2,numpy as np; sys.path.insert(0,'.'); from plan import cekim
C=cekim(); T=[]
for c in C:
    t=round((c['a']+c['b'])/2,2); f=cv2.imread(f'/dev/shm/taiga/k/film_{t:g}.jpg'); f=cv2.resize(f,(460,259),interpolation=cv2.INTER_AREA); cv2.putText(f,f"{c['ad']} {c['a']:.0f}s",(5,20),0,.6,(0,255,255),2); T.append(f)
while len(T)%4: T.append(T[0]*0)
R=[np.hstack(T[i:i+4]) for i in range(0,len(T),4)]
for k in range(0,len(R),10): cv2.imwrite(f'/dev/shm/q/T{k//10}.jpg',np.vstack(R[k:k+10]))
