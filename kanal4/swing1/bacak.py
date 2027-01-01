"""Kot bacak: diz bükümü b (0 = uzanmış, 1 = toplanmış). Aynı köşe sırası, her karede yeniden hesaplanır."""
import math,numpy as np
import fizik as FZ
YOL=[(.105,-.30,.13,.105,.10),(.11,-.14,.10,.100,.096),(.115,.03,.095,.095,.090),(.122,.18,.10,.086,.082),(.128,.32,.108,.077,.076),(.131,.43,.105,.072,.075),(.133,.52,.075,.069,.072),(.136,.62,.025,.066,.068),(.139,.72,-.03,.062,.065),(.142,.81,-.08,.060,.063),(.143,.85,-.102,.064,.067)]
AG=[0,0,0,0,.02,.30,.78,1,1,1,1]; PV=(.455,.055); TAM=math.radians(-86); NS=28
def don(y,z,a): c,s=math.cos(a),math.sin(a); dy,dz=y-PV[0],z-PV[1]; return PV[0]+dy*c-dz*s,PV[1]+dy*s+dz*c
def orgu(s,b):
    P=[]
    for (x,y,z,a,c),w in zip(YOL,AG): y,z=don(y,z,TAM*b*w); P.append((s*x,y,z,a,c))
    P=np.array(P); ince=[]; n=len(P)
    for i in range(n-1):
        for t in np.linspace(0,1,7,endpoint=i==n-2):
            p0,p1,p2,p3=P[max(i-1,0),:3],P[i,:3],P[i+1,:3],P[min(i+2,n-1),:3]; ince.append((.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3),*(P[i,3:]*(1-t)+P[i+1,3:]*t)))
    V=[];F=[];u=np.arange(NS)*2*math.pi/NS
    for i,(q,a,c) in enumerate(ince):
        t=ince[min(i+1,len(ince)-1)][0]-ince[max(i-1,0)][0]; t=t/np.linalg.norm(t); x=np.array([1.,0,0]); x=x-t*x.dot(t); x/=np.linalg.norm(x); w=np.cross(t,x); V.append(q+np.cos(u)[:,None]*x*a+np.sin(u)[:,None]*w*c)
        if i: F+=[((i-1)*NS+k,(i-1)*NS+(k+1)%NS,i*NS+(k+1)%NS,i*NS+k) for k in range(NS)]
    return np.vstack(V),np.array(F)
def ayak(s,b):   # ayakkabı yeri + yunuslama (derece)
    y,z=don(.945,-.10,TAM*b); return (s*.146,y,z),38+math.degrees(TAM)*b+34*b
_w=[w for _,w in FZ.TB]; _tep=[FZ.BEK+i/1000 for i in range(1,len(_w)) if (_w[i-1]<0<=_w[i]) or (_w[i-1]>0>=_w[i])]; TEP=[(FZ.BEK,0)]+[(t,0 if k%2 else 1) for k,t in enumerate(_tep)]   # tepeler: yeni hedef büküm
def bukum(t):    # tepeden hemen sonra 1,5 sn'de değişir
    b=1.
    for tt,h in TEP:
        u=max(0,min(1,(t-tt+.45)/1.15)); u=u*u*(3-2*u); b=b+(h-b)*u
    return b
if __name__=='__main__': print(TEP,[(t,round(bukum(t),2)) for t in(0,1.2,1.6,2,2.5,3,15,20.9,21.5,22.5,31,40.5,41.23)])
