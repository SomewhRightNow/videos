# dinle.py k n [ses] : filmin sesini parca parca dinler (whisper), beklenen satirlarla (metin2 + kurgu.ATILAN) karsilastirir; kesim yerlerinde yutulan/fazla kelime var mi
import sys,json,difflib,librosa; from vo import say,yaz,n; from metin2 import TM; from faster_whisper import WhisperModel
k,N=int(sys.argv[1]),int(sys.argv[2]); f=sys.argv[3] if len(sys.argv)>3 else '/dev/shm/ball/vo_k.wav'; Z=json.load(open('/dev/shm/ball/zaman_k.json'))['sat']; Z=Z[len(Z)*k//N:len(Z)*(k+1)//N]; a=max(0,Z[0]['a']-.15); y,_=librosa.load(f,sr=16000,offset=a,duration=Z[-1]['b']+.3-a)
w=WhisperModel('small.en',compute_type='int8',cpu_threads=2); h=n(yaz(' '.join(s.text for s in w.transcribe(y,beam_size=1)[0]))); r=n(' '.join(say(TM['en'][z['i']]) for z in Z)); sm=difflib.SequenceMatcher(None,r,h,autojunk=False)
print('PARCA',k,'esles',round(sm.ratio(),3),[(t,' '.join(r[x-2 if x>1 else 0:y_]),'->',' '.join(h[p:q])) for t,x,y_,p,q in sm.get_opcodes() if t!='equal'],flush=True)
