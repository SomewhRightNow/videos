# ek_zaman.py : ek/ blok ses dosyalarinin kelime zamanlari -> ek/<blok>_<tohum>.json (satir satir)
import sys,json; from vo import say,kontrol,n; from ek_vo import B; from faster_whisper import WhisperModel; import re
w=WhisperModel('small.en',compute_type='int8',cpu_threads=2); O='/dev/shm/ball/ek/'
for x in sys.argv[1:]:
    ad,sd=x.split('_'); ref=say(' '.join(t for _,t in B[ad])); r,rw,h,sm=kontrol(f'{O}{x}.wav',ref,w); mp={}
    for a,b,c in sm.get_matching_blocks():
        for q in range(c): mp[a+q]=b+q
    p=0; o=[]
    for i,t in B[ad]:
        c=len(n(say(t))); W=[(rw[k],h[mp[k]][1],h[mp[k]][2]) for k in range(p,p+c) if k in mp]; o.append(dict(i=i,a=W[0][1],b=W[-1][2],w=W)); p+=c
    json.dump(o,open(f'{O}{x}.json','w')); print(x,[(z['i'],round(z['a'],2),round(z['b'],2)) for z in o],flush=True)
