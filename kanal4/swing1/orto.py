"""IGN gerçek hava fotoğrafı (HR.ORTHOIMAGERY.ORTHOPHOTOS, Etalab 2.0), EPSG:2154: merkez 0,15 m, şehir 0,75 m, çevre 4 m."""
import urllib.request,urllib.parse,io
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as T
Image.MAX_IMAGE_PIXELS=None; X,Y=648235.88,6862268.36
def al(a):
    x,y,s,n=a; q=dict(SERVICE='WMS',VERSION='1.3.0',REQUEST='GetMap',LAYERS='HR.ORTHOIMAGERY.ORTHOPHOTOS',STYLES='',CRS='EPSG:2154',BBOX=f'{X+x},{Y+y},{X+x+s},{Y+y+s}',WIDTH=n,HEIGHT=n,FORMAT='image/jpeg')
    for k in range(4):
        try: return Image.open(io.BytesIO(urllib.request.urlopen('https://data.geopf.fr/wms-r/wms?'+urllib.parse.urlencode(q),timeout=40).read())).convert('RGB')
        except Exception as e: h=e
    print('HATA',a,h); return Image.new('RGB',(n,n),(120,115,105))
for ad,R,N,px in (('merkez',600,4,2000),('sehir',3000,4,2000),('cevre',12000,3,2000)):
    s=2*R/N; J=[(-R+i*s,-R+j*s,s,px) for i in range(N) for j in range(N)]; B=Image.new('RGB',(N*px,)*2)
    with T(8) as p:
        for (x,y,_,_),im in zip(J,p.map(al,J)): B.paste(im,(round((x+R)/s)*px,(N-1-round((y+R)/s))*px))
    B.save(ad+'.jpg',quality=93); print(ad,B.size,flush=True)
