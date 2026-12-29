# python vo.py tohum,tohum -> /dev/shm/g1000/vo_<tohum>.wav + kelime zamanlari
import sys,os,json; sys.path[:0]=['/home/user/Filmler/kanal4/ball1','/home/user/Filmler/_engine/voice']; T=sys.argv[1]; sys.argv=['vo.py']
O='/dev/shm/g1000'; os.makedirs(O,exist_ok=True); sys.path.insert(0,'/home/user/Filmler/live/goal1000'); from metin import L; from vo_ortak import kontrol,say
from zonos import oku; from faster_whisper import WhisperModel; w=WhisperModel('small.en',compute_type='int8',cpu_threads=2)
B=[L[0:4],L[4:7],L[7:11]]
for sd in T.split(','):
    for b,q in enumerate(B):
        f=f'{O}/b{b}_{sd}.wav'; ref=say(' '.join(q))
        if not os.path.exists(f): oku(ref,'Wyatt',f,15.,int(sd))
        r,rw,h,sm=kontrol(f,ref,w); json.dump([(a,float(x),float(y)) for a,x,y in h],open(f[:-4]+'.json','w')); print('BLOK',b,sd,round(r,3),'sure',round(h[-1][2],1),[(' '.join(rw[a:c]),' '.join(x[0] for x in h[d:e])) for t,a,c,d,e in sm.get_opcodes() if t!='equal'][:6],flush=True)
