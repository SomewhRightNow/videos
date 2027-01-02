"""Uydu karosundan bina gölgelerini sil: koyu (su ve yeşil olmayan) pikseller çevrenin orta rengiyle dolar."""
import numpy as np; from PIL import Image; from scipy import ndimage as N
a=np.asarray(Image.open('/dev/shm/swing2/uydu_yerel.png').convert('RGB'),'f4'); L=a.mean(2); r,g,b=a.transpose(2,0,1)
su=N.binary_opening((b>r*1.25)&(r<70)&(g<130),iterations=2); gol=(L<105)&~su&~(g>1.08*np.maximum(r,b)); gol=N.binary_dilation(gol,iterations=1)&~su
w=(~gol&~su).astype('f4'); s=5; W=N.gaussian_filter(w,s)+1e-4; d=np.stack([N.gaussian_filter(a[:,:,i]*w,s)/W for i in range(3)],2); m=N.gaussian_filter(gol.astype('f4'),.8)[:,:,None]; o=a*(1-m)+d*m
Image.fromarray(o.clip(0,255).astype('u1')).save('/dev/shm/swing2/uydu_temiz.png'); Image.fromarray((su*255).astype('u1')).save('/dev/shm/swing2/uydu_su.png'); print(gol.mean(),su.mean())
