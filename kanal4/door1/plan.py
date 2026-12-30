# plan.py : door1 cekim plani. ('s',sahne) 3D | ('m',mixkit) gercek goruntu ; bitis = sonraki cekimin basi. rf: cizim kare/sn
import json
ESKI_SON=783.0                                                  # uzun surum (13:03); film saati artik kurgu.py'den gelir (kisa surum)
SON=ESKI_SON
P='''0 a1|4.55 a2|8.55 a3|13.2 a4|16.15 a5h|18.05 a5|22.5 a6|29.05 m48525|32.6 a7|39.75 a8|45.4 a9
52.1 b1|59.6 m1932|63.0 b2|71.0 m48824|73.9 b3|80.8 m1089|83.5 b4|92.2 b4b|94.65 m45239|97.75 b5|106.45 b6|115.1 b7
121.3 m21114|124.5 c0|129.4 c2|133.4 c1|139.0 c3|145.4 c6|149.2 m48524|152.2 m46423|155.25 c4|162.0 d0|167.25 d1|176.5 d2|183.0 m9666|185.4 d3|189.65 m47822|193.0 m6973|196.2 d4|206.0 c5|210.0 d7|214.0 d6
220.75 e1|228.5 c7|232.75 e2|238.2 m48918|239.95 e3|249.3 e3b|252.9 e3c|256.75 e4|261.6 e4b|265.7 e4c|269.85 e5|276.25 e6a|282.4 e6|291.8 m43603|296.5 m34741|298.3 e7|304.05 e8|310.75 e9
316.1 f1|323.75 f2a|331.3 f2b|338.5 f2d|342.5 f2c|345.25 f3a|350.4 f3b|356.65 f4a|364.7 f4b|367.5 f4c|371.7 f4d|376.7 f5|383.8 f6c|387.1 f6a|391.8 f6b|396.95 m20749|399.4 f7|405.45 f8b|412.1 f8a|420.45 f9|429.55 f10|434.1 f11a|440.7 f11c|445.4 f11b|451.4 f12|459.0 f13|465.3 m15504
468.95 m45241|472.7 g1|479.0 g2b|484.2 g2|492.25 g3|500.95 g4|507.2 g4b|512.95 g5|521.6 g6a|526.1 g6l|532.0 g6r|538.35 g7
546.25 h1|554.05 h2|562.75 h3|566.15 h4|571.0 h4p|576.45 h5a|583.0 h5b|592.45 h5c|599.1 h6|605.85 h7a|613.4 h7b|618.55 h8|625.05 h9|629.35 h10b|635.4 h10|644.25 h11
647.35 i1|654.2 i1b|660.0 i2b|665.7 i2|670.55 i3|677.25 i4b|684.85 i4a|689.3 i4c|692.15 i5|698.45 i6a|704.1 i6|710.75 i7|718.85 i8|724.95 i10|730.1 i9|737.1 i11
740.35 j1|748.1 j2a|750.95 j2b|757.35 j3|764.5 j4|767.15 j5|775.2 j6'''
HIZLI={'f4b':12,'f4c':10,'e4':8,'h7b':8,'f13':8,'h9':8,'e3':6,'e3c':8,'g2':5,'c3':6,'c4':8,'c5':6,'d1':6,'i6':8,'i4b':6,'i6a':6,'c7':8,'f3a':6,'g4':6,'j2b':6,'e1':5,'g6a':5,'d3':5,'e3b':8,'f7':5,'e4b':5,'e4c':5,'f12':5,'h1':5,'i8':6,'i11':6,'d0':6,'a6':6,'b7':5,'g7':5,'c2':5,'f4d':5}
ORTA=set('a9 b1 b2 b3 b4 b5 b6 d2 d7 e2 e6 e6a e7 f3b f4a f8b f9 f10 f11c f11b g1 h6 h10 i1 i1b i2 i2b i4c j1 j3 j5 j6 b4b c1 c0 f5 f6a f6c f2c f2d g2b'.split()); HIZLI['c6']=6; HIZLI['j2a']=3
DIS=set('a3 a4 a5 a5h a8 a9 b1 b2 b3 b4 b4b b5 b6 b7 d2 d3 d4 d6 d7 e1 e2 e3b e4c e5 e6 e6a f3b f4a f4c f8b f11a f13 g1 g2b g4 g4b g5 g6a g6r h3 h4 h4p h5a h5b h6 h8 h9 h10b i1 i1b i3 i4c i9 i10 j2b j3 j4 j6'.split())   # dis sahneler: 2 sekme yeter
IKI=set('a3 a4 a5 a8 g2b h3 h4 h5a i3 i5 i10 f11a a7 f2a j4 j2a h10'.split())
HIZLI.update(i4a=8,e7=6,i5=4,i9=12,i11=16,c3=12,a1=4,h1=4,g7=4,j1=4,g5=4,g4=4,g4b=4,h2=3,f2d=4,g6a=4,e3b=4,j5=3,f7=5,f2c=4,h7a=4,i2b=4,f6c=4)
def eski():
    L=[x.split() for x in P.replace('\n','|').split('|')]; o=[]
    for k,(t,ad) in enumerate(L):
        b=float(L[k+1][0]) if k+1<len(L) else ESKI_SON; g=ad[0]=='m' and ad[1:].isdigit(); o.append(dict(a=float(t),b=b,tur='m' if g else 's',ad=int(ad[1:]) if g else ad,rf=0 if g else HIZLI.get(ad,2 if ad in IKI else 3)))
    A=[c['ad'] for c in o]; assert len(A)==len(set(A)),[x for x in A if A.count(x)>1]; assert all(c['b']>c['a'] for c in o); return o
import os
if os.path.exists('/dev/shm/door/kurgu.json') and not os.environ.get('UZUN'):
    SON=json.load(open('/dev/shm/door/kurgu.json'))['son']
    def cekim():
        L=json.load(open('/dev/shm/door/kurgu.json'))['p']; o=[]
        for k,(t,ad) in enumerate(L):
            g=ad[0]=='m' and ad[1:].isdigit(); o.append(dict(a=t,b=L[k+1][0] if k+1<len(L) else SON,tur='m' if g else 's',ad=int(ad[1:]) if g else ad,rf=0 if g else HIZLI.get(ad,2 if ad in IKI else 3)))
        A=[c['ad'] for c in o]; assert len(A)==len(set(A)),[x for x in A if A.count(x)>1]; assert all(c['b']>c['a'] for c in o); return o
else: cekim=eski
if __name__=='__main__':
    C=cekim(); s=[c for c in C if c['tur']=='s']; print(len(C),'cekim;',len(s),'3D',round(sum(c['b']-c['a'] for c in s)),'sn;',len(C)-len(s),'gercek',round(sum(c['b']-c['a'] for c in C if c['tur']=='m')),'sn'); print('cizilecek kare',sum(int((c['b']-c['a']+.12)*c['rf'])+2 for c in s)); print('uzun',[(c['ad'],round(c['b']-c['a'],1)) for c in C if c['b']-c['a']>9])
    import ast,re; ad=set(re.findall(r'^def (\w+)\(',''.join(open(f'/home/user/Filmler/kanal4/door1/{f}.py').read() for f in ('sahne','sahne2','sahne3','sahne4')),re.M)); print('eksik sahne',[c['ad'] for c in s if c['ad'] not in ad])
