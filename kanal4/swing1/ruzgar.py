"""Rüzgâr: kumaş, hava hızına göre dalgalanır ve rüzgâr altına doğru şişer. P: koltuk uzayında noktalar, N: normaller, v: m/sn (+ ileri gidiş)."""
import numpy as np
S=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1)); PI2=2*np.pi
def agir_kot(fl): return .16+.84*S((.33-fl)/.24)                                   # paça en serbest, uyluk gergin
def agir_ust(P):
    x,y,z=np.abs(P[:,0]),P[:,1],P[:,2]; kol=S((x-.17)/.06); bilek=S((z-.40)/.06)*S((x-.27)/.04); etek=S((.36-z)/.2); return np.clip(np.maximum(kol*(1-.95*bilek),.30+.45*etek)*(1-S((z-.50)/.08)*(1-kol)),0,1)
def dalga(P,N,t,v,w,A,tek=0.):
    s=min(1.25,(abs(v)/75)**1.35); yn=1. if v>=0 else -1.; x,y,z=P.T; yan=np.sign(x)*.9; q=y*yn            # dalga hava akışıyla arkaya yürür
    g=1+.45*np.sin(PI2*.9*t+yan)+.25*np.sin(PI2*1.7*t+2*yan)                                             # esinti
    d=.55*np.sin(PI2*(q/.21+.9*z+x*1.3+4.1*t)+yan)+.34*np.sin(PI2*(q/.115-z/.26+5.6*t)+2.3*yan)+.20*np.sin(PI2*(z/.085+q/.17-x/.3+6.9*t)+4*yan)
    alt=np.clip(-N[:,1]*yn,-1,1); sis=np.where(alt>0,1.15*alt,.25*alt)                                    # rüzgâr altı şişer, önü yapışır
    k=w*g*s*(d*(.55+.45*np.clip(alt+.4,0,1))+sis); k=np.where(tek>0,k*(1-tek)+np.abs(k)*tek,k); return N*(A*k)[:,None]
