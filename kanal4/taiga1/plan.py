# plan.py : taiga1 cekim plani. ad = 3D sahne (sahne.py'deki islev) | mNNN = Mixkit gercek goruntu ; bitis = sonraki cekimin basi. rf: cizim kare/sn
SON=519.3
P='''0 n0|6.3 n5|9.9 n6|12.2 n7|16.1 n8|17.8 n3|19.8 m35055|21.4 t1|24.5 m24596|27.5 m26581|29.6 m35822|31.7 m38516|33.4 m24697|36.2 m35078
38.9 m6926|43.3 t2|48.7 m41380|52.1 g1|57.8 g2|61 g3|65.4 g4|69.5 g5|74.1 g6|77.2 g7|80 g8|82.2 g9|85.8 g10|91.3 g11|95.7 i1|100.1 i2|105.9 i3|111.3 m21856|114 i4|116.1 m7090
121.7 r1|126.7 m28343|131.3 r2|137.5 r3|143.9 m11145|146.7 r4|151.9 r5|155.3 r6|161 t3|165.1 r7|167.8 r8|172.5 m10070
176.7 l1|182.8 l2|187.2 l3|189.9 l4|193.2 l5|196.8 l6|202 m45669|209.4 s1|212.4 s2|218.2 m46100|220.7 s4|223.7 l7|229.2 l8
233.7 d1|239 m10244|242.6 d2|246.4 d3|252.5 d4|256.9 d5|262.3 d6|268.4 d7|274.7 d8|279.4 d9|283 d10|287.3 d11|294.7 m6952|298.4 d12|304.5 d13
307.3 c1|311.7 c2|316.6 c3|320.5 m25136|324.9 c4|330.1 c5|333.1 c6|342.9 c7|349.8 c8|354.9 c9|361.9 m19240|366.1 c10|371.7 c11|376.8 c12|380.5 c13|383.9 t4|388.4 c14
393 m27029|396.6 w1|403 w2|407.4 w3|410.8 m4154|413.9 m17165|415.7 w5|422.3 w6|426.2 w7|431 w8|435.8 m34951|440.4 w10|443.7 t5|449 w11|452.7 w11b|457.5 w12|462.4 w13
470.5 e1|476.3 m48989|479 m9773|483.5 e2|485.8 e3|491.5 m34873|494.4 e3b|496.7 e4|499.1 m6965|500.8 e5|508.9 e6'''
OF=dict(n3=2.95,n5=.85,l8=.1,g8=.2,w6=.35)                     # sahne basindan atlanan sn (31.12 kisaltma: sonu onemli sahneler)
HIZ=dict(n0=8,w1=4,l6=8,w13=8,n5=6,n6=8,n7=8,g3=8,g8=6,g11=4,i3=5,i4=4,r3=8,r4=8,r5=8,r6=8,r7=8,r8=4,l2=8,l3=3,s2=5,c1=8,c2=6,c3=6,c6=5,c13=8,d2=6,d11=4,w5=5,w6=5,w7=6,e4=12,i2=4,n4=3,n3=4,n2=3,s1=4,d9=4,c12=6)
DIS=set('n0 n2 n3 n5 n6 n7 n8 g1 g2 g3 g5 g6 g7 g9 g10 r2 r3 r4 r6 r7 s1 s4 l7 d1 d3 d5 d8 d9 d12 d13 c1 c13 c14 w1 w7 w10 w11 w11b w13 e1 e2 e3 e3b e5 e6 t1 t2 t3 t4 t5 s2'.split())
def cekim():
    L=[x.split() for x in P.replace('\n','|').split('|')]; o=[]
    for k,(t,ad) in enumerate(L):
        b=float(L[k+1][0]) if k+1<len(L) else SON; g=ad[0]=='m' and ad[1:].isdigit(); o.append(dict(a=float(t),b=b,tur='m' if g else 's',ad=int(ad[1:]) if g else ad,rf=0 if g else HIZ.get(ad,3),of=0. if g else OF.get(ad,0.)))
    A=[c['ad'] for c in o]; assert len(A)==len(set(A)),[x for x in A if A.count(x)>1]; assert all(c['b']>c['a'] for c in o); return o
if __name__=='__main__':
    C=cekim(); s=[c for c in C if c['tur']=='s']; print(len(C),'cekim;',len(s),'3D',round(sum(c['b']-c['a'] for c in s)),'sn;',len(C)-len(s),'gercek',round(sum(c['b']-c['a'] for c in C if c['tur']=='m')),'sn'); print('cizilecek kare',sum(int((c['b']-c['a']+.12)*c['rf'])+2 for c in s)); print('uzun',[(c['ad'],round(c['b']-c['a'],1)) for c in C if c['b']-c['a']>7.5])
    import re,glob; ad=set(re.findall(r'^def (\w+)\(',''.join(open(f).read() for f in glob.glob('/home/user/Filmler/kanal4/taiga1/sahne*.py')),re.M)); print('eksik sahne',[c['ad'] for c in s if c['ad'] not in ad])
