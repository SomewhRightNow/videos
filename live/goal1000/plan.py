# (baslangic, ad, tur, kaynak girisi, kare hizi) ; sonraki satirin baslangicina kadar surer
P=[(0,'p1','s',0,24),(3.35,'p2','s',0,12),(8.05,'p3','s',0,8),(12.95,'p4','s',0,24),(15.55,'p5','s',0,24),(18.0,'9585','m',9.,0),(20.6,'p6','s',0,8),(24.85,'p7','s',0,8),(27.35,'p8','s',0,12),(30.6,'p9','s',0,8),(35.7,'p10','s',0,12),(40.45,'p11','s',0,8),(44.1,'p19','s',0,12),(46.2,'p12','s',0,12),(48.95,'p13','s',0,8),(54.0,'p14','s',0,12),(59.5,'p15','s',0,24),(65.5,'p16','s',0,12),(69.6,'p17','s',0,8),(75.0,'p18','s',0,8)]; TOT=78.7
C=[(a,(P[i+1][0] if i+1<len(P) else TOT),ad,t,g,rf) for i,(a,ad,t,g,rf) in enumerate(P)]
SUR={ad:round(b-a+.12,2) for a,b,ad,t,g,rf in C if t=='s'}; HIZ={c[2]:c[5] for c in C}
