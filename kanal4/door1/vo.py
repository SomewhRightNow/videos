# door1 VO: Zonos3 WYATT (rate 15, kullanici secimi 28.12). Satirlar bolum icinde ~70 kelimelik parcalarda okunur (dogal akis), whisper ile kontrol, en iyi tohum secilir, satir zamanlari cikarilir.
# python vo.py k n -> k. isci (n isciden); sonra python vo.py birlestir
import sys,json,re,os,difflib,numpy as np,soundfile as sf
sys.path.insert(0,'.'); from script import L
O='/dev/shm/door/vo'; os.makedirs(O,exist_ok=True)
Y={'1888':'eighteen eighty-eight','1904':'nineteen oh four','1896':'eighteen ninety-six','1911':'nineteen eleven','1974':'nineteen seventy-four','1989':'nineteen eighty-nine','2018':'twenty eighteen','1991':'nineteen ninety-one'}
def say(t):
    for a,b in Y.items(): t=t.replace(a,b)
    return t
G=[]
for i,(s,t) in enumerate(L):
    if G and G[-1]['s']==s and G[-1]['w']+len(t.split())<=72: G[-1]['i'].append(i); G[-1]['w']+=len(t.split())
    else: G.append(dict(s=s,i=[i],w=len(t.split())))
ON='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TE='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def sayi(k): return ON[k] if k<20 else TE[k//10]+(' '+ON[k%10] if k%10 else '') if k<100 else sayi(k//100)+' hundred'+(' and '+sayi(k%100) if k%100 else '') if k<1000 else sayi(k//1000)+' thousand'+(' '+sayi(k%1000) if k%1000 else '')
def yaz(w):                                                   # whisper rakam yazar -> kelimeye cevir
    w=re.sub(r'(?<=\d),(?=\d)','',w); w=re.sub(r'1540s','fifteen forties',w)
    for a,b in Y.items(): w=w.replace(a,b)
    return re.sub(r'\d+',lambda m:sayi(int(m[0])),w)
n=lambda s:re.findall(r"[a-z']+",s.lower().replace('-',' '))
def kontrol(f,ref,w):
    import librosa; y,_=librosa.load(f,sr=16000); W=[x for s in w.transcribe(y,beam_size=1,word_timestamps=True)[0] for x in s.words]; h=[(p,x.start,x.end) for x in W for p in n(yaz(x.word))]
    r=n(ref); sm=difflib.SequenceMatcher(None,r,[x[0] for x in h],autojunk=False); return sm.ratio(),r,h,sm
if __name__=='__main__' and sys.argv[1]!='birlestir':
    k,N=int(sys.argv[1]),int(sys.argv[2]); sys.path.insert(0,'/home/user/Filmler/_engine/voice'); from zonos import oku; from faster_whisper import WhisperModel; w=WhisperModel('small.en',compute_type='int8',cpu_threads=int(os.environ.get('TH','2')))
    for g in range(k,len(G),N):
        if os.path.exists(f'{O}/g{g:02d}.json'): continue
        ref=say(' '.join(L[i][1] for i in G[g]['i'])); best=None
        for sd in (7,21,33,54):
            f=f'{O}/g{g:02d}_{sd}.wav'; os.path.exists(f) or oku(ref,'Wyatt',f,15.,sd); r,rw,h,sm=kontrol(f,ref,w); bas=h and difflib.SequenceMatcher(None,rw[:4],[x[0] for x in h[:4]]).ratio(); son=h and difflib.SequenceMatcher(None,rw[-4:],[x[0] for x in h[-4:]]).ratio(); sk=r+.05*bas+.05*son
            print('G',g,'tohum',sd,round(r,3),'bas/son',bas,son,flush=True)
            if not best or sk>best[0]: best=(sk,f,r,rw,h,sm)
            if r>.95 and bas>=.74 and son>=.74: break
        sk,f,r,rw,h,sm=best; mp={}
        for a,b,c in sm.get_matching_blocks():
            for q in range(c): mp[a+q]=b+q
        out=[];p=0
        for i in G[g]['i']:
            c=len(n(say(L[i][1]))); ix=[mp[x] for x in range(p,p+c) if x in mp]; out.append(dict(i=i,a=h[min(ix)][1],b=h[max(ix)][2],w=[(rw[x],h[mp[x]][1],h[mp[x]][2]) for x in range(p,p+c) if x in mp])); p+=c
        json.dump(dict(f=f,r=r,sat=out),open(f'{O}/g{g:02d}.json','w')); print('SECILDI',g,f,round(r,3),'| duyulan fark:',[(' '.join(rw[a:b]),' '.join(x[0] for x in h[c:d])) for t,a,b,c,d in sm.get_opcodes() if t!='equal'][:6],flush=True)
print(len(G),'parca',[x['w'] for x in G]) if len(sys.argv)<2 or sys.argv[1]=='birlestir' else print('BITTI')
