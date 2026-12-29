# kes.py : yeniden seslendirilen bloklari eski saate yerlestirir, kurgu.py kesimlerini uygular -> vo_k.wav ; satir/kelime -> zaman2.json (eski saat, efektler icin) + zaman_k.json (film saati)
import json,re,subprocess,numpy as np,soundfile as sf; from kurgu import KV,yeni,ATILAN,SON,YER
O='/dev/shm/ball/'; y,sr=sf.read(O+'vo.wav',dtype='float32'); y=y if y.ndim==1 else y.mean(1); Z={z['i']:z for z in json.load(open(O+'zaman.json'))['sat']}; r=int(.02*sr); u=np.linspace(0,1,r)
def lufs(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr)[-1])
L0=lufs(O+'vo.wav')
for ad,(f,t0,m0,m1) in YER.items():
    q=O+f'ek/{f}_t.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',O+f'ek/{f}.wav','-af','highpass=f=65,equalizer=f=220:t=q:w=1:g=-1.2,equalizer=f=3400:t=q:w=1.2:g=1.2,deesser=i=0.25,acompressor=threshold=-21dB:ratio=2.2:attack=12:release=160:makeup=2,aecho=0.9:0.35:11|17:0.05|0.035','-ar',str(sr),'-ac','1',q],check=True)
    x,_=sf.read(q,dtype='float32'); x=x*10**((L0-lufs(q))/20); y[int(m0*sr):int(m1*sr)]=0; a=int(t0*sr); son=max(z['b'] for z in json.load(open(O+f'ek/{f}.json')))+.22; x=x[:int(son*sr)].copy(); x[-r*4:]*=np.linspace(1,0,r*4); assert a+len(x)<=int(m1*sr),(ad,t0+son,m1); y[a:a+len(x)]+=x; print(ad,round(lufs(q),1),'->',round(L0,1),'tepe',round(float(np.abs(x).max()),2),'bitis',round(t0+son-.22,2))
    for z in json.load(open(O+f'ek/{f}.json')): Z[z['i']]=dict(i=z['i'],a=round(z['a']+t0,3),b=round(z['b']+t0,3),w=[(k,round(p+t0,3),round(s+t0,3)) for k,p,s in z['w']])
y=np.clip(y,-.97,.97); json.dump(dict(sat=[Z[i] for i in sorted(Z)]),open(O+'zaman2.json','w')); p=[]; bas=0
np.linspace(0,1,r)
for a,b in KV+[(len(y)/sr,None)]:
    x=y[int(bas*sr):int(a*sr)].copy()
    if bas: x[:r]*=u
    if b: x[-r:]*=u[::-1]
    p.append(x); bas=b
x=np.concatenate(p); n=int(SON*sr); x=np.pad(x,(0,max(0,n-len(x))))[:n]; sf.write(O+'vo_k.wav',x,sr); f=lambda t:round(yeni(t,KV),3); o=[]
for i in sorted(Z):
    if i in ATILAN: continue
    z=Z[i]; o.append(dict(i=i,a=f(z['a']),b=f(z['b']),w=[(k,f(a),f(b)) for k,a,b in z['w'] if not any(s-.05<=(a+b)/2<t for s,t in KV)]))
json.dump(dict(sure=SON,sat=o),open(O+'zaman_k.json','w')); print(len(o),'satir',len(x)/sr,[w[0] for z in o if z['i']==57 for w in z['w']])
