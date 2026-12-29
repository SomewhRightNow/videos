# ball1/vo.py'den ortak islevler (say, kontrol)
import re,difflib,os,sys
Y={'2017':'twenty seventeen','1930':'nineteen thirty','1931':'nineteen thirty-one','1937':'nineteen thirty-seven','1959':'nineteen fifty-nine','1969':'nineteen sixty-nine','1995':'nineteen ninety-five','1950':'nineteen fifty','2006':'two thousand and six'}
def say(t):
    for a,b in Y.items(): t=t.replace(a,b)
    return t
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
