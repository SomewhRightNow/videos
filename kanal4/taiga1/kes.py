# kes.py (31.12 kisaltma): yeni acilis sesi + govdeden kelime sinirinda kesimler + uzun sessizliklerin kisalmasi
# -> /dev/shm/taiga/vo.wav, zaman.json, harita.json (eski saniye -> yeni saniye; plan/yazi/ses bunu kullanir)
import json,numpy as np,soundfile as sf,subprocess
E='/home/user/taiga_tmp/ek/'; O='/dev/shm/taiga'; SR=44100; Z=json.load(open(E+'zaman_eski.json'))['sat']; y,_=sf.read(E+'vo_ham_eski.wav',dtype='float32'); a7,_=sf.read(E+'a7.wav',dtype='float32'); A=json.load(open(E+'a7.json'))['h']
if a7.ndim>1: a7=a7[:,0]
W=lambda i,k,n=0:[(p,q) for w,p,q in Z[i]['w'] if w.startswith(k)][n]
def zarf(x): k=int(.012*SR); return np.sqrt(np.convolve(x**2,np.ones(k)/k,'same'))
def sessiz(x,es=.005):                                          # (bas,son) sn: sessiz araliklar
    q=np.r_[False,zarf(x)<es,False]; d=np.flatnonzero(q[1:]!=q[:-1]); return [(a/SR,b/SR) for a,b in zip(d[::2],d[1::2]) if b-a>.12*SR]
kis=lambda g,ag: g if g<=.40 else min(g,.40+.34*(g-.40)) if not ag else min(g,.95)
kisa=lambda g,ag: g if g<=.28 else min(g,.28+.30*(g-.28)) if not ag else min(g,.62)          # acilis daha hizli
def parcala(x,bas,son,at,agir,kis=kis):                                 # at: atilacak (a,b) sozler ; agir: sessizligi korunacak anlar -> tutulan (a,b)
    S=sessiz(x); orta=lambda t:min(S,key=lambda s:0 if s[0]<=t<=s[1] else min(abs(s[0]-t),abs(s[1]-t))); D=[]
    for a,b in at: p,q=orta(a-.06),orta(b-.06); D.append((p[0]+.10,q[1]-.30,'at'))                    # onceki sessizligin basindan, sonraki sozun hemen onune
    for s,e in S:
        if s<bas or e>son or any(s<d1 and e>d0 for d0,d1,_ in D): continue
        ag=any(s-.25<=t<=e+.35 for t in agir); g=e-s; k=kis(g,ag)
        if g-k>.03: m=(s+e)/2; D.append((m-(g-k)/2,m+(g-k)/2,'es'))
    D.sort(); T=[];p=bas
    for a,b,_ in D: T.append((p,a)); p=b
    T.append((p,son)); return T,D
def yapis(x,T):
    r=int(.006*SR); P=[]
    for a,b in T: s=x[int(a*SR):int(b*SR)].copy(); s[:r]*=np.linspace(0,1,r); s[-r:]*=np.linspace(1,0,r); P.append(s)
    return np.concatenate(P)
# --- acilis: "She is." oncesi agir sessizlik
at=[(p,q) for w,p,q in A]; is_=next(p for (w,p,q),(w2,_,_) in zip(A,A[1:]) if w=='she' and w2=='is'); so=[p for w,p,q in A if w=='so'][-1]
TA,_=parcala(a7,max(0,A[0][1]-.05),A[-1][2]+.10,[],[is_],kisa); ya=yapis(a7,TA)
# --- govde: 6. satirdan sona
AT=[(W(6,'and')[0],W(6,'just')[0]),(W(15,"you'll")[0],W(15,'in')[0]),(W(28,'from')[0],W(28,'five')[0])]
AG=[W(9,'and',1)[0],W(13,'so')[0],W(23,'and',3)[0] if len([1 for w in Z[23]['w'] if w[0]=='and'])>3 else W(23,'the')[0],W(25,'she')[0],W(31,'three')[0],W(35,"you're")[0],W(36,'twenty')[0],W(40,'and')[0],W(44,'and',1)[0],W(14,'his')[0],W(19,'mostly')[0],W(24,'it')[0],W(32,'at')[0],W(38,'and')[0],W(45,'these')[0],W(47,"they're")[0],W(48,'and')[0]]
b0=W(6,"it's")[0]-.06; b1=len(y)/SR; TB,D=parcala(y,b0,b1,AT,AG); yb=yapis(y,TB)
rms=lambda x:float(np.sqrt((x[zarf(x)>.02]**2).mean())); kz=rms(yb)/rms(ya); BOS=.30; ARA=.62; ham=np.concatenate([np.zeros(int(BOS*SR),np.float32),ya*kz,np.zeros(int(ARA*SR),np.float32),yb]); t1=BOS+len(ya)/SR+ARA
def esle(T,t0):
    M=[];p=t0
    for a,b in T: M.append((a,b,p)); p+=b-a
    return M
MA,MB=esle(TA,BOS),esle(TB,t1)
def f(M,t):
    for a,b,p in M:
        if t<a: return p
        if t<=b: return p+t-a
    return M[-1][2]+M[-1][1]-M[-1][0]
L=[]; import importlib; ac=importlib.import_module('ac_vo') if False else None
AC=["That isn't a person. It's a scarecrow, in a red shirt. And it's not there for the birds.","A few weeks ago, a wolf came right up to this door. So the woman inside fired a gun, and then she put that out there, so the wolf would think she wasn't alone.","She is.","She's eighty-one. That light is hers. There's no road to it, and the nearest village is about a hundred and fifty miles away.","But she isn't lost. She's seen our world. People have begged her to come and live in it. She went, she had a look, and then she came back to this.","So what's out there? It starts with a pilot, looking down at something that shouldn't exist."]
import re; p=0; r3=lambda v:round(v,3)
for i,s in enumerate(AC):
    n=len(re.findall(r"[a-z']+",s.lower().replace('-',' '))); w=[(q,r3(f(MA,a)),r3(f(MA,b))) for q,a,b in A[p:p+n]]; p+=n; L.append(dict(i=i,a=w[0][1],b=w[-1][2],w=w))
assert p==len(A),(p,len(A)); sil=lambda t:any(a-.02<=t<b-.05 for a,b in AT)
for z in Z[6:]:
    w=[(q,r3(f(MB,a)),r3(f(MB,b))) for q,a,b in z['w'] if not sil(a)]; L.append(dict(i=z['i'],a=w[0][1],b=w[-1][2],w=w))
sf.write(O+'/vo_ham.wav',ham,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',O+'/vo_ham.wav','-af','highpass=f=65,equalizer=f=220:t=q:w=1:g=-1.2,equalizer=f=3400:t=q:w=1.2:g=1.2,deesser=i=0.25,acompressor=threshold=-21dB:ratio=2.2:attack=12:release=160:makeup=2,aecho=0.9:0.35:11|17:0.05|0.035,loudnorm=I=-16:TP=-1.5:LRA=9','-ar','48000',O+'/vo.wav'],check=True)
json.dump(dict(sure=len(ham)/SR,sat=L),open(O+'/zaman.json','w')); json.dump(dict(t1=r3(t1),b0=r3(b0),M=[[r3(q) for q in m] for m in MB]),open('/home/user/Filmler/kanal4/taiga1/harita.json','w'))
print('eski',round(b1,1),'yeni',round(len(ham)/SR,1),'acilis',round(t1,1),'kazanc ses',round(kz,2),'| govdede kisalan sessizlik',round(sum(b-a for a,b,k in D if k=='es'),1),'atilan soz',[round(b-a,1) for a,b,k in D if k=='at'])
