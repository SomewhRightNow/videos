"""Gerçek sarkaç (sürtünmesiz): boy L, başlangıç 85°. aci(t) derece; hız ve yük tek kaynaktan."""
import math
L=291.; PIV=300.; A0=85.; g=9.81; BEK=1.2
def tablo(T=60.,dt=.001):
    a=-math.radians(A0);w=0.;o=[];n=int(T/dt)
    for i in range(n):
        o.append((a,w)); k=lambda x:-g/L*math.sin(x)
        w2=w+k(a)*dt/2; a2=a+w2*dt; w=w2+k(a2)*dt/2; a=a2
    return o
TB=tablo()
def aci(t): return TB[0] if t<BEK else TB[min(int((t-BEK)*1000),len(TB)-1)]
def yuk(t): a,w=aci(t); return PIV-L*math.cos(a)
if __name__=='__main__':
    V=math.sqrt(2*g*L*(1-math.cos(math.radians(A0)))); print('tepe yükseklik',round(yuk(0),1),'dip',round(PIV-L,1),'hız m/s',round(V,1),'km/h',round(V*3.6),'mph',round(V*2.237),'yük g',round(1+2*(1-math.cos(math.radians(A0))),2))
    i=next(i for i,(a,w) in enumerate(TB) if a>0); print('dibe varış sn',i/1000,'tam tur sn',i*4/1000)
