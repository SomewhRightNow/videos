# plan.py : taiga1 cekim plani. ad = 3D sahne (sahne.py'deki islev) | mNNN = Mixkit gercek goruntu ; bitis = sonraki cekimin basi. rf: cizim kare/sn
SON=550.4
P='''0 m35055|4.0 n2|5.7 t1|9.4 n3|14.2 n4|16.0 n5|20.4 n6|22.7 n7|27.8 n8|31.0 m24596|33.6 m26581|37.7 m4390|40.2 m38516|43.0 m24697|44.8 m35078
47.4 m6926|52.0 t2|57.6 m16129|60.0 m41380|62.6 g1|68.3 g2|71.5 g3|76.2 g4|80.4 g5|85.2 g6|88.5 g7|91.3 g8|93.6 g9|97.3 g10|103.0 g11|107.4 i1|112.0 i2|117.8 i3|123.2 m21856|126.1 i4|128.2 m7090
133.8 r1|139.0 m28343|143.7 r2|150.0 r3|156.3 m10086|160.9 m11145|165.2 r4|170.5 r5|173.9 r6|179.8 t3|183.9 r7|186.6 r8|191.6 m10070
195.8 l1|202.1 l2|206.6 l3|209.3 l4|212.6 l5|216.3 l6|221.6 m45669|229.0 s1|232.0 s2|238.0 m46100|240.5 s4|243.5 l7|249.2 l8
253.7 d1|259.2 m10244|262.9 d2|266.8 d3|272.9 d4|277.4 d5|282.8 d6|289.1 d7|295.4 d8|302.6 d9|306.3 d10|310.6 d11|318.2 m6952|322.0 d12|328.2 d13
331.0 c1|335.7 c2|340.7 c3|344.6 m25136|349.3 c4|354.6 c5|357.7 c6|367.9 c7|375.0 c8|380.2 c9|387.4 m19240|391.8 c10|397.6 c11|402.7 c12|406.5 c13|410.1 t4|414.6 c14
419.2 m27029|423.0 w1|429.8 w2|434.2 w3|437.8 m4154|441.0 m17165|442.8 w5|449.8 w6|454.0 w7|458.9 w8|463.8 m34951|468.8 w10|472.2 t5|477.6 w11|481.5 w11b|486.3 w12|491.4 w13
499.6 e1|505.7 m48989|508.5 m9773|513.2 e2|515.5 e3|521.4 m34873|524.4 e3b|526.9 e4|529.3 m6965|531.0 e5|539.3 e6'''
HIZ=dict(w1=4,l6=8,w13=8,n5=6,n6=8,n7=8,g3=8,g8=6,g11=4,i3=5,i4=4,r3=8,r4=8,r5=8,r6=8,r7=8,r8=4,l2=8,l3=3,s2=5,c1=8,c2=6,c3=6,c6=5,c13=8,d2=6,d11=4,w5=5,w6=5,w7=6,e4=12,i2=4,n4=3,n3=4,n2=3,s1=4,d9=4,c12=6)
DIS=set('n2 n3 n5 n6 n7 n8 g1 g2 g3 g5 g6 g7 g9 g10 r2 r3 r4 r6 r7 s1 s4 l7 d1 d3 d5 d8 d9 d12 d13 c1 c13 c14 w1 w7 w10 w11 w11b w13 e1 e2 e3 e3b e5 e6 t1 t2 t3 t4 t5 s2'.split())
def cekim():
    L=[x.split() for x in P.replace('\n','|').split('|')]; o=[]
    for k,(t,ad) in enumerate(L):
        b=float(L[k+1][0]) if k+1<len(L) else SON; g=ad[0]=='m' and ad[1:].isdigit(); o.append(dict(a=float(t),b=b,tur='m' if g else 's',ad=int(ad[1:]) if g else ad,rf=0 if g else HIZ.get(ad,3)))
    A=[c['ad'] for c in o]; assert len(A)==len(set(A)),[x for x in A if A.count(x)>1]; assert all(c['b']>c['a'] for c in o); return o
if __name__=='__main__':
    C=cekim(); s=[c for c in C if c['tur']=='s']; print(len(C),'cekim;',len(s),'3D',round(sum(c['b']-c['a'] for c in s)),'sn;',len(C)-len(s),'gercek',round(sum(c['b']-c['a'] for c in C if c['tur']=='m')),'sn'); print('cizilecek kare',sum(int((c['b']-c['a']+.12)*c['rf'])+2 for c in s)); print('uzun',[(c['ad'],round(c['b']-c['a'],1)) for c in C if c['b']-c['a']>7.5])
    import re,glob; ad=set(re.findall(r'^def (\w+)\(',''.join(open(f).read() for f in glob.glob('/home/user/Filmler/kanal4/taiga1/sahne*.py')),re.M)); print('eksik sahne',[c['ad'] for c in s if c['ad'] not in ad])
