"""Ağaç üretici: uzay kolonileme iskeleti + gerçek yaprak biçimi (1 birim boy). uret(tohum, yaprak_sayisi, yaprak_boyu) -> dal (v,f), yaprak (v,f,ton)"""
import numpy as np, math
def iskelet(tohum):
    r=np.random.default_rng(tohum); lob=[(r.normal(0,1,3)*(.15,.15,.12)+(0,0,.64),r.uniform(.15,.23)) for _ in range(10)]; A=[]
    while len(A)<1500:
        p=r.uniform((-.42,-.42,.27),(.42,.42,1.0)); 
        if any(((p-c)**2).sum()<q*q for c,q in lob): A.append(p)
    A=np.array(A); P=[np.zeros(3)]; E=[-1]; egr=r.normal(0,.05,2)
    for i in range(1,11): P.append(np.array([egr[0]*i/10+r.normal(0,.003),egr[1]*i/10+r.normal(0,.003),.03*i])); E.append(i-1)
    for it in range(70):
        Q=np.array(P); d=((A[:,None]-Q[None])**2).sum(2); j=d.argmin(1); m=np.sqrt(d[np.arange(len(A)),j]); ek={}
        for a,k,mm in zip(A,j,m):
            if mm<.40: ek.setdefault(k,[]).append((a-Q[k])/max(mm,1e-6))
        for k,v in ek.items():
            y=np.sum(v,0)+r.normal(0,.25,3); y/=np.linalg.norm(y)+1e-9; P.append(Q[k]+y*.026); E.append(k)
        Q=np.array(P); A=A[np.sqrt(((A[:,None]-Q[None])**2).sum(2)).min(1)>.045]
        if len(A)<12: break
    P=np.array(P); E=np.array(E); n=len(P); al=np.zeros(n)
    for i in range(n-1,0,-1):
        if al[i]==0: al[i]=1
        al[E[i]]+=al[i]
    R=.0016*al**.44; return P,E,R,al
def uret(tohum,NY,boy):
    P,E,R,al=iskelet(tohum); r=np.random.default_rng(tohum+99); V=[];F=[]
    for i in range(1,len(P)):
        if R[i]<.0019: kn=3
        else: kn=8 if R[i]>.008 else 5
        a,b=P[E[i]],P[i]; t=(b-a)/(np.linalg.norm(b-a)+1e-9); u=np.cross(t,[.3,.9,.2]); u/=np.linalg.norm(u); w=np.cross(t,u); k0=len(V); ra=min(R[E[i]],R[i]*1.5)*(1.5 if E[i]==0 else 1)
        for q,rr in((a,ra),(b,R[i])): V+=[q+rr*(math.cos(6.2832*j/kn)*u+math.sin(6.2832*j/kn)*w) for j in range(kn)]
        F+=[(k0+j,k0+(j+1)%kn,k0+kn+(j+1)%kn,k0+kn+j) for j in range(kn)]
    uc=np.where(al<5)[0]; s=r.choice(uc,NY); c=P[s]+r.normal(0,.0155,(NY,3)); mer=np.array([0,0,.6]); dis=c-mer; dis/=np.linalg.norm(dis,axis=1)[:,None]
    nr=r.normal(0,.62,(NY,3))+(0,0,.75)+dis*.55; nr/=np.linalg.norm(nr,axis=1)[:,None]; y=r.normal(size=(NY,3))+dis*.6-(0,0,.45); y-=nr*(y*nr).sum(1)[:,None]; y/=np.linalg.norm(y,axis=1)[:,None]; x=np.cross(y,nr); L=boy*r.uniform(.7,1.25,(NY,1)); W=L*.42
    # yaprak: orta damardan hafif katlı 4 dörtgenlik ok ucu biçimi
    o0=c; o1=c+y*L*.35-nr*L*.05; o2=c+y*L; a1=c+y*L*.38+x*W+nr*L*.06; b1=c+y*L*.38-x*W+nr*L*.06
    v=np.stack([o0,a1,o2,b1,o1],1).reshape(-1,3); i=(np.arange(NY)*5)[:,None]; f=np.concatenate([i+np.array([0,1,2,4]),i+np.array([0,4,2,3])]); ic=np.clip(np.linalg.norm((c-mer)/(.36,.36,.38),axis=1),0,1); ton=np.clip(.25+.55*ic+.25*(c[:,2]-.6)+r.normal(0,.13,NY),0,1)
    return np.array(V),F,v,f,np.repeat(ton,5)
if __name__=='__main__':
    import time; t=time.time(); a=uret(1,30000,.0125); print(len(a[0]),len(a[1]),a[2].shape,a[2].min(0),a[2].max(0),time.time()-t)
