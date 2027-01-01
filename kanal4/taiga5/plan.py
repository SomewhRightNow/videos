# plan.py (taiga5: kisa kurgu) : Z kelime zamanlarina bagli cekim listesi. (baslangic, ad[, kaynakta atla])
import json
Z={z['i']:z for z in json.load(open('/dev/shm/taiga/zaman.json'))['sat']}; SURE=json.load(open('/dev/shm/taiga/zaman.json'))['sure']; SON=round(SURE+2.6,2)
def w(i,k=None,n=0,d=-.14): return round((Z[i]['a'] if k is None else [a for q,a,b in Z[i]['w'] if q.startswith(k)][n])+d,3)
L=[(0,'n0'),(6.3,'n5'),(9.9,'n6'),(12.2,'n7'),(16.1,'n8'),(17.8,'n3',2.95),(19.8,'m35055'),(21.4,'t1'),(w(4),'m24596'),(w(4,'she',0,1.1),'m35822'),(w(4,'then',0,-.05),'m26581'),(w(5),'m24697'),(w(5,'pilot',0,.9),'m35078'),
 (w(6),'m6926'),(w(6,'looking'),'m41380'),(w(7),'g1'),(w(7,'nobody',0,-.5),'g2'),(w(8),'g3x'),(w(8,None,0,1.88),'m14774'),(w(9),'g5'),(w(9,'hut',0,-.5),'g6'),(w(9,'window',0,-.5),'g7'),(w(9,'door',0,-.4),'g8'),
 (w(10),'g9'),(w(10,None,0,3.6),'g11'),(w(10,None,0,8.0),'i1'),(w(10,None,0,12.6),'i2',.7),(w(12),'m21856'),(w(12,'bread',0,-.5),'m43171'),(w(12,'old',0,-.4),'i4'),(w(12,"haven't",0,-.9),'m7090'),
 (w(14),'r1'),(w(14,'russian',0,-.1),'m28343'),(w(14,'nineteen',0,-.3),'m5289'),(w(14,'patrol',0,-.3),'r2'),(w(14,'wife',0,-.5),'m10070'),(w(14,'disappeared',0,-.3),'r3',2.6),(w(15),'m11145'),(w(15,'group',0,-.2),'r4x'),(w(15,'group',0,1.82),'m10086'),(w(15,'they',0,-.2),'r5'),
 (w(16),'m45669'),(w(16,'three',0,-.3),'t3'),(w(16,'food',0,-.2),'r7'),(w(17),'r8'),(w(18),'l4'),(w(19,None,0,-1.),'l1'),(w(20),'l5'),(w(23),'s4'),(w(23,'and',1,-.2),'l7'),(w(23,'one',0,-.3),'l8',.1),(w(24),'d1'),(w(24,'middle',0,-.5),'m10244'),(w(24,'mother',0,-.6),'d2'),
 (w(25),'d3'),(w(25,'how',0,-.3),'d4'),(w(26),'d5'),(w(26,'rye',0,-.5),'d6'),(w(27),'d7'),(w(28),'d8x'),(w(28,None,0,1.88),'d9'),(w(29),'d10'),(w(29,'four',0,-.6),'d11',4.8),
 (w(30),'d12'),(w(30,'helicopter',0,-.5),'m6952'),(w(31),'d13'),(w(33,None,0,-.3),'m25136'),(w(33,'sick',0,-.5),'c4'),(w(33,'no',0,-.8),'c5'),(w(34),'c6'),(w(35),'m16129'),(w(35,"they'd",0,-.2),'c7'),(w(35,'other',0,-.2),'c8'),(w(35,'end',0,-.6),'m3453'),(w(35,'feel',0,-.3),'m19240'),
 (w(36),'m23817'),(w(36,'light',0,.1),'c10'),(w(36,'sixteenth',0,-.3),'c11'),(w(37),'c13'),(w(37,'fifteen',0,-.4),'t4'),(w(37,'everybody',0,-.2),'c14'),
 (w(38),'m27029'),(w(38,'father',0,-.5),'m48790'),(w(38,'anyway',0,-.7),'m34631'),(w(39),'m3298'),(w(39,'train',0,-.5),'m27715'),(w(39,'city',0,-.8),'m4154'),(w(40,'when',0,-.4),'w8'),(w(41,None,0,-.3),'m31733'),(w(41,'air',0,-.5),'w7'),(w(41,'father',0,-.5),'m48789'),
 (w(42,'something'),'m34951'),(w(42,"isn't",0,-.6),'w10'),(w(43),'t5'),(w(43,'old',0,-1.05),'w11'),(w(43,'place',0,-.6),'w12'),(w(44),'m38516'),(w(44,'look',0,-.3),'w13'),
 (w(45),'e1'),(w(45,'year',0,-.3),'m38827'),(w(45,'september',0,-.3),'m48989'),(w(45,'stopped',0,-.4),'m9773'),(w(45,'then',0,-.2),'e2'),(w(46),'e3'),(w(46,"she's",0,-.2),'m34873'),(w(46,'save',0,-.6),'e3b'),(w(47),'e5'),(w(48),'e6')]
def cekim():
    o=[]
    for k,x in enumerate(L):
        ad=x[1]; g=ad[0]=='m'; b=L[k+1][0] if k+1<len(L) else SON; o.append(dict(a=x[0],b=b,tur='m' if g else 's',ad=int(ad[1:]) if g else ad,of=x[2] if len(x)>2 else 0.))
    A=[c['ad'] for c in o]; assert len(A)==len(set(A)); return o
if __name__=='__main__':
    import subprocess,os
    C=cekim(); print(len(C),SON)
    for c in C:
        d=c['b']-c['a']; f=f"/dev/shm/taiga/s/{c['ad']}.mp4" if c['tur']=='s' else f"/dev/shm/taiga/mk/v/{c['ad']}.mp4"; r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip() or '0'; x='' if float(r)-c['of']>=d-.05 else '  <-- KISA'
        if d<1.2 or d>7 or x: print(c['ad'],round(c['a'],2),'sn',round(d,2),'kaynak',r,x)
