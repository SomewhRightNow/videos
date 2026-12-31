# kisa_plan.py : iki dikey kisanin cekim cizelgesi (kisanin kendi saati). (sahne, sahnede giris sn, bas) ; bitis = sonraki bas ; rakam = gercek klip (Mixkit)
KP={
'kurt':dict(tot=24.35,s=[('kk1',0,0),('n8',.3,2.35),('n7',.8,4.85),('t1',.6,5.98),('n3',1.2,8.55),('n4',0,11.05),('n5',1.0,12.95),('n6',0,14.95),('kk2',0,17.15),('kk3',0,20.11),('w13',0,22.52)]),
'torba':dict(tot=27.95,s=[('kt1',0,0),('i2',.6,2.05),('g10',1.2,3.64),('g9',0,5.13),('i4',.6,8.77),('c1',.8,10.6),('kt2',0,12.45),('24616',1.,13.62),('t2',.2,14.5),('kt3',0,15.57),('kt4',0,17.82),('c3',0,21.04),('c2',.6,25.02),('g11',.6,26.36)])}
RFS=dict(kk1=6,kk2=5,kk3=6,kt1=8,kt2=6,kt3=8,kt4=6,n8=4,n7=6,n3=4,n5=9,w13=12,c3=6,c2=6,i2=5,i4=4,g9=5,g10=5,c1=8,g11=6,t2=24,t1=4)
def cizelge(ad): S=KP[ad]['s']; return [(a,g,b,(S[i+1][2] if i+1<len(S) else KP[ad]['tot'])) for i,(a,g,b) in enumerate(S)]
def sahneler():                                                 # sahne -> cizilecek sure (giris + sure + pay)
    o={}
    for ad in KP:
        for a,g,b,e in cizelge(ad):
            if not a.isdigit(): o[a]=round(max(o.get(a,0),g+e-b+.12),2)
    return o
if __name__=='__main__':
    for ad in KP: print(ad,[(a,round(e-b,2)) for a,g,b,e in cizelge(ad)])
    print(round(sum(sahneler().values()),1),'sn')
