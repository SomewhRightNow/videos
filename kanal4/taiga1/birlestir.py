# secilen parcalar -> master VO (ornekteki ayni ton islemi) + satir/kelime zamanlari: /dev/shm/taiga/vo.wav, zaman.json
import json,glob,numpy as np,soundfile as sf,subprocess,sys
from script import L
O='/dev/shm/taiga'; SR=44100; out=[]; t=0.; Z=[]; W=[]; once=None
g=lambda s:np.zeros(int(s*SR),np.float32); out.append(g(.35)); t=.35
for f in sorted(glob.glob(O+'/vo/g??.json')):
    d=json.load(open(f)); a,_=sf.read(d['f'],dtype='float32'); a=a if a.ndim==1 else a[:,0]; e=np.abs(a); k=int(.01*SR); env=np.convolve(e,np.ones(k)/k,'same'); ix=np.where(env>.006)[0]; b0=max(0,ix[0]-int(.04*SR)); b1=min(len(a),ix[-1]+int(.12*SR)); sb=L[d['sat'][0]['i']][0]
    if once: n=.95 if sb!=once else .42; out.append(g(n)); t+=n
    once=sb; q=quiet=env[b0:b1]<.006; x=a[b0:b1].copy(); r=int(.015*SR); x[:r]*=np.linspace(0,1,r); x[-r*3:]*=np.linspace(1,0,r*3)
    # parca icindeki 0.75 sn'den uzun sessizlikler 0.62'ye iner
    kes=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if (j-i)/SR>.75: m=(i+j)//2; y=(j-i)-int(.62*SR); kes.append((m-y//2,m-y//2+y))
            i=j
        else: i+=1
    def yer(s):                                                 # parca saniyesi -> master saniyesi
        p=s*SR-b0; return t+(p-sum(min(max(p-a_,0),b_-a_) for a_,b_ in kes))/SR
    for s in d['sat']: Z.append(dict(i=s['i'],a=round(yer(s['a']),3),b=round(yer(s['b']),3),w=[(w,round(yer(p),3),round(yer(q_),3)) for w,p,q_ in s['w']]))
    p=0
    for a_,b_ in kes: out.append(x[p:a_]); p=b_
    out.append(x[p:]); t+=(len(x)-sum(b_-a_ for a_,b_ in kes))/SR
out.append(g(1.2)); y=np.concatenate(out); sf.write(O+'/vo_ham.wav',y,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',O+'/vo_ham.wav','-af','highpass=f=65,equalizer=f=220:t=q:w=1:g=-1.2,equalizer=f=3400:t=q:w=1.2:g=1.2,deesser=i=0.25,acompressor=threshold=-21dB:ratio=2.2:attack=12:release=160:makeup=2,aecho=0.9:0.35:11|17:0.05|0.035,loudnorm=I=-16:TP=-1.5:LRA=9','-ar','48000',O+'/vo.wav'],check=True)
json.dump(dict(sure=len(y)/SR,sat=Z),open(O+'/zaman.json','w')); print('sure',round(len(y)/SR,1),'satir',len(Z))
for z in Z: print(z['i'],L[z['i']][0],z['a'],round(z['b']-z['a'],1),L[z['i']][1][:60])
