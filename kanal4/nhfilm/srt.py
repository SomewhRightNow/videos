# srt.py : kelime zamanlarindan Ingilizce altyazi parcalari -> en.json [[a,b,metin],...]
import json,re,difflib
from metin import K
T=0; O=[]
sy={'fifteen twenty-two':'1522','twenty twenty-seven':'2027','twenty twenty-six':'2026','twenty eleven':'2011','thirty-seven':'37','thirty-five':'35','twelve fifty':'12:50','ten fifty':'10:50','five fifty':'5:50'}
for u,v in K.items():
    z=json.load(open(f'/dev/shm/uf/kv/{u}_z.json'))
    for l,s in zip(v['s'],z['sat']):
        W=[(re.sub(r'\W','',w.lower()),a,b) for w,a,b in s['w']]; P=[]
        for c in re.split(r'(?<=[.?!])\s+',l):
            while len(c)>84:
                k=[m.end() for m in re.finditer(r',\s|\s(?=and |but |to |where |with )',c) if 25<m.end()<84]; i=min(k,key=lambda x:abs(x-len(c)/2)) if k else c.rfind(' ',0,len(c)//2+12); P.append(c[:i].strip()); c=c[i:].strip()
            P.append(c)
        tk=[[re.sub(r'\W','',x.lower()) for x in re.split(r'[\s-]+',c)] for c in P]; F=[(x,i) for i,q in enumerate(tk) for x in q]; m=dict(); 
        for a,b,n in difflib.SequenceMatcher(None,[x for x,_ in F],[w[0] for w in W],autojunk=False).get_matching_blocks():
            for j in range(n): m[a+j]=b+j
        ofs=0
        for i,c in enumerate(P):
            idx=[m[j] for j in range(ofs,ofs+len(tk[i])) if j in m]; ofs+=len(tk[i]); a=W[idx[0]][1] if idx else O[-1][1]-T; b=W[idx[-1]][2] if idx else a+1
            for x,y in sy.items(): c=re.sub(x,y,c,flags=re.I)
            O.append([round(T+a-.05,2),round(T+b+.25,2),c])
    T+=z['sure']+.4
for i in range(len(O)-1): O[i][1]=min(max(O[i][1],O[i][0]+.8),O[i+1][0]-.02)
json.dump(O,open('en.json','w'),ensure_ascii=False,indent=0); [print(i,*o) for i,o in enumerate(O)]
