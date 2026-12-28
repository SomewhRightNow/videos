# goz.py <cikti.jpg> ad ad ... : her sahnenin kurgudaki halinden 3 kare (yazi, golge, toz dahil), 1067x600
import sys,os,subprocess; sys.path.insert(0,'/home/user/Filmler/kanal4/ball1'); import film,cv2,numpy as np; from concurrent.futures import ThreadPoolExecutor
A=[]; 
for ad in sys.argv[2:]:
    c=next(c for c in film.C if str(c['ad'])==ad); A+=[(ad,c['a']+(c['b']-c['a'])*q) for q in (.15,.5,.88)]
def g(x):
    k=int(x[1]*24); f=[f for _,f in film.aralik(k,k+1)][0]; f=cv2.resize(f,(1067,600),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{x[0]} {x[1]:.1f}',(8,24),0,.7,(0,255,255),2); return f
with ThreadPoolExecutor(2) as e: I=list(e.map(g,A))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]),[1,86])
