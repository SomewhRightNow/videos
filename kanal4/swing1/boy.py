"""Kareye göre çizim boyu: hareket bulanıklığı büyükse ayrıntı zaten görünmez -> daha küçük çiz, kurguda büyüt. en(k) -> (genişlik, örnek)"""
import hareket as H,math
def akis(t):   # (şehir, bacak) bulanıklığı, 1440 genişlikte piksel
    d=.02; a,w=H.aci(t); e0,y0=H.bakis(t-d); e1,y1=H.bakis(t+d); de,dy=(e1-e0)/(2*d),(y1-y0)/(2*d); px=.45/H.FPS*1440/90
    return (math.hypot(de,dy)+abs(w)*H.L/max(20,H.yuk(t))*40)*px,math.hypot(de-math.degrees(w),dy)*px
def en(k):
    s,b=akis(max(.02,k/H.FPS)); q=min(s,b); return (1440,3) if q<3 else (1260,3) if q<7 else (1080,4)
if __name__=='__main__':
    import collections; N=int(H.SON*H.FPS); C=collections.Counter(en(k) for k in range(N)); print(C,sum(v*(6+(8*n+7.6)*(w/1440)**2) for (w,n),v in C.items())/3600)
    print([(round(k/24,1),*[round(x,1) for x in akis(max(.02,k/24))],en(k)[0]) for k in range(0,N,25)])
