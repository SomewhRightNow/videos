# hizala.py : gecici klasor silinirse satir zamanlarini bitmis filmin sesinden (faster-whisper kelimeleri) yeniden kurar -> zaman_k.json
import json,re,difflib,glob
from metin2 import TM; from kurgu import ATILAN,SON
L=[s for i,s in enumerate(TM['en']) if i not in ATILAN]; n=lambda s:re.sub(r"[^a-z0-9']",'',s.lower())
W=[w for f in sorted(glob.glob('/dev/shm/ball/w/w?.json')) for w in json.load(open(f)) if n(w[2])]; H=[n(w[2]) for w in W]
T=[(i,x) for i,s in enumerate(L) for x in (n(q) for q in re.split(r'[\s-]+',s)) if x]
E={}; es=0
for a,b,k in difflib.SequenceMatcher(None,[x for _,x in T],H,autojunk=False).get_matching_blocks():
    for q in range(k): E.setdefault(T[a+q][0],[]).append((a+q,W[b+q])); es+=1
print('eslesen',es,'/',len(T)); o=[]
for i,s in enumerate(L):
    ix=[k for k,(j,_) in enumerate(T) if j==i]; e=E[i]; a,b=e[0][1][0],e[-1][1][1]; bas,son=e[0][0]-ix[0],ix[-1]-e[-1][0]
    if bas or son: print('kenar',i,bas,son,s[:50],round(a,2),round(b,2))
    o.append(dict(i=i,a=max(0,round(a-.29*bas,3)),b=round(b+.45*son,3)))
for x,y in zip(o,o[1:]):
    if x['b']>y['a']: x['b']=round(y['a']-.02,3)
    assert x['a']<x['b'],(x,y)
json.dump(dict(sure=SON,sat=o),open('/dev/shm/ball/zaman_k.json','w')); print(len(o),o[0],o[-1])
