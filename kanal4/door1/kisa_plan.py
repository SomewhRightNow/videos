# kisa_plan.py : uc dikey kisanin cekim cizelgesi (kisanin kendi saati). (sahne, sahnede giris sn, bas) ; bitis = sonraki bas
KP={
'kapi':dict(tot=27.05,s=[('k1',0,0),('a2',.3,2.1),('a3',1.2,3.7),('h5b',0,6.0),('h4',.3,7.5),('h4p',0,10.2),('k5',0,12.5),('h5a',.4,14.5),('h5c',0,17.3),('h8',0,20.3),('h9',0,21.4),('k10',0,24.05)]),
'oda':dict(tot=31.15,s=[('o1',0,0),('f2b',0,3.9),('f2a',.3,5.8),('f2d',0,8.25),('f6b',0,10.9),('f3b',.4,14.6),('f4a',0,16.85),('f4b',0,19.5),('f4c',0,22.75),('f4d',.5,24.5),('f5',0,28.35),('o9',0,29.65)]),
'halat':dict(tot=30.95,s=[('i3',0,0),('i1b',0,2.55),('d4',.5,4.1),('e7',.35,7.0),('e8',0,10.3),('i6',0,13.2),('i7',.4,17.35),('i8',0,19.95),('i4a',.5,22.5),('i10',0,26.35),('n9',0,28.75)])}
RFS=dict(i3=6,f2a=6,h5b=10,h8=8,k1=5,k10=5,k5=3,o1=6,o9=4,n9=4,f6b=3,f3b=3,f4a=4,f4b=10,f4c=6,f4d=6,f5=2,i8=3)
def cizelge(ad): S=KP[ad]['s']; return [(a,g,b,(S[i+1][2] if i+1<len(S) else KP[ad]['tot'])) for i,(a,g,b) in enumerate(S)]
def sahneler():                                                 # sahne -> cizilecek sure (giris + sure + pay) ; ayni sahne iki kisada gecerse uzun olan
    o={}
    for ad in KP:
        for a,g,b,e in cizelge(ad): o[a]=round(max(o.get(a,0),g+e-b+.12),2)
    return o
if __name__=='__main__':
    for ad in KP: print(ad,[(a,round(e-b,2)) for a,g,b,e in cizelge(ad)])
    print(round(sum(sahneler().values()),1),'sn')
