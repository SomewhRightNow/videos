# kes.py : konusmayi kurgu.py'deki kesimlere gore kisaltir -> vo_k.wav ; satir/kelime zamanlari -> zaman_k.json (yeni saat)
import json,numpy as np,soundfile as sf; from kurgu import KV,yeni,ATILAN,SON
O='/dev/shm/ball/'; y,sr=sf.read(O+'vo.wav',dtype='float32'); y=y if y.ndim==1 else y.mean(1); p=[]; bas=0; r=int(.02*sr); u=np.linspace(0,1,r)
for a,b in KV+[(len(y)/sr,None)]:
    x=y[int(bas*sr):int(a*sr)].copy()
    if bas: x[:r]*=u
    if b: x[-r:]*=u[::-1]
    p.append(x); bas=b
x=np.concatenate(p); n=int(SON*sr); x=np.pad(x,(0,max(0,n-len(x))))[:n]; sf.write(O+'vo_k.wav',x,sr); f=lambda t:round(yeni(t,KV),3); o=[]
for z in json.load(open(O+'zaman.json'))['sat']:
    if z['i'] in ATILAN: continue
    w=[(k,f(a),f(b)) for k,a,b in z['w'] if not any(s-.05<=(a+b)/2<t for s,t in KV)]; o.append(dict(i=z['i'],a=f(z['a']),b=f(z['b']),w=w))
json.dump(dict(sure=SON,sat=o),open(O+'zaman_k.json','w')); print(len(o),'satir',len(x)/sr); print([w[0] for z in o if z['i']==57 for w in z['w']])
