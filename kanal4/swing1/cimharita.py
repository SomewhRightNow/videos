"""Hava fotoğrafından pürüzsüz çim maskesi: /dev/shm/sal/orto/cim_<ad>.png"""
import numpy as np; from PIL import Image; from scipy import ndimage as N
Image.MAX_IMAGE_PIXELS=None
for ad,px in(('merkez',4000),('sehir',4000)):
    im=np.asarray(Image.open(f'/dev/shm/sal/orto/{ad}.jpg').convert('RGB').resize((px,px),Image.BOX),'f4'); s=5 if ad=='merkez' else 2.5
    b=np.stack([N.gaussian_filter(im[:,:,i],s) for i in range(3)],2); e=(2*b[:,:,1]-b[:,:,0]-b[:,:,2])/(b.sum(2)+20); L=b.mean(2); m=(e>.035)&(L>28)&(L<175)&(b[:,:,2]<b[:,:,1]*.93)
    m=N.binary_opening(m,iterations=3 if ad=='merkez' else 1); m=N.binary_closing(m,iterations=4 if ad=='merkez' else 1); m=N.gaussian_filter(m.astype('f4'),1.3)
    Image.fromarray((m*255).astype('u1')).save(f'/dev/shm/sal/orto/cim_{ad}.png'); print(ad,round(float(m.mean()),3),np.percentile(e,[5,25,50,75,95]).round(3))
    if ad=='merkez': c=Image.new('RGB',(1800,900)); c.paste(Image.fromarray(im.astype('u1')).resize((900,900)),(0,0)); c.paste(Image.fromarray((m*255).astype('u1')).resize((900,900)).convert('RGB'),(900,0)); c.save('/dev/shm/sal/m2.png')
