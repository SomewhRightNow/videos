# hangi cekimde hangi su: uret=[(sinif, arg, kwarg, baslangic zamani, zaman hizi)], ek=su.ciz parametreleri
TP=('Tepe',('/dev/shm/door/tepe_@.npy',),{},0.,.10)    # C(b,h): carpma ani = b+h*t (b: kacinci sn'den girilir, h: hiz) ; @ = cekim adi (iki isci birbirinin dudagini ezmesin)
def C(b,h,**k): return ('Carpma',(),k,b,h)
KP=((0,-6.4,11.2),26.)
def F(yer,hiz,h=1.,b=0.,**k): return ('Fiskiye',(yer,hiz),k,b,h)
SU={
'a1':dict(uret=[C(.52,.014,guc=.8),TP],ek=dict(kapi=KP)),
'a3':dict(uret=[C(.10,.05,guc=.85),TP]),
'a5h':dict(uret=[C(.12,.05,guc=.8),TP]),
'a4':dict(uret=[C(.42,.03,guc=.8),TP],ek=dict(kapi=KP)),
'a8':dict(uret=[C(.05,.045,guc=.8),TP],ek=dict(kapi=KP)),
'b5':dict(uret=[F((-1.6,4.4,.6),(.3,-1.6,8.6),.8,yay=.55,n=170000,boy=(4.2,.7,.3),omur=2.3,zem=.3,r=(.004,.036),dalga=.42,demet=1.5),F((2.4,4.0,.6),(1.6,-1.4,6.4),.8,b=1.1,yay=.5,n=100000,boy=(2.6,.6,.3),omur=1.9,zem=.2,r=(.004,.030),tohum=9,dalga=.45,demet=1.3),F((-4.6,4.2,.4),(-1.4,-1.2,5.),.8,b=.5,yay=.45,n=70000,boy=(1.8,.6,.3),omur=1.6,zem=.2,r=(.004,.028),tohum=6,dalga=.5,demet=1.1)],ek='B'),
'e4':dict(uret=[F((0,3.4,1.6),(0,-5.5,1.2),.16,yay=1.3,n=160000,boy=(3.2,.8,2.4),omur=1.2,zem=-.2,r=(.001,.008),tb=-9)]),
'a5':dict(uret=[C(.30,.02,guc=.8),TP],ek=dict(kapi=KP)),
'a9':dict(uret=[F((0,-9.,3.0),(0,2.2,7.2),.7,yay=.55,n=110000,boy=(15,1.5,.4),omur=1.9,zem=2.6,r=(.004,.03),dalga=.5,demet=1.6,n_demet=90)],ek=dict(sisg=.45,amb=(.45,.56,.63),ust=(.9,1.05,1.18))),
'e3b':dict(uret=[C(.05,.12,guc=.85),TP]),
'e4b':dict(uret=[F((1.4,3.0,1.9),(-1.6,-4.6,.8),.5,yay=1.3,n=150000,boy=(3.0,.6,2.0),omur=1.2,zem=.0,r=(.001,.009),tb=-9)],ek=dict(on=(.36,.42,.46),ust=(.5,.58,.64),arka=(.5,.42,.32))),
'e4c':dict(uret=[C(0.,.40,guc=.8)],ek=dict(on=(.07,.10,.15),ust=(.12,.17,.24),arka=(.16,.22,.30),amb=(.04,.06,.09))),
'e6a':dict(uret=[C(1.2,.12,guc=.75)]),
'g4b':dict(uret=[C(.10,.06,guc=.8),TP]),
'g6a':dict(uret=[C(.2,.10,guc=.8),TP]),
'h5c':dict(uret=[F((-5.8,-5.2,11.5),(3.2,-1.6,1.),.35,yay=.8,n=230000,boy=(1.2,3.4,5.),omur=1.6,zem=9.0,r=(.003,.032),demet=1.1,n_demet=70),F((5.8,-5.2,11.5),(-3.2,-1.6,1.),.35,yay=.8,n=230000,boy=(1.2,3.4,5.),omur=1.6,zem=9.0,r=(.003,.032),tohum=8,demet=1.1,n_demet=70)],ek=dict(on=(.50,.62,.70),ust=(1.0,1.15,1.25),arka=(.6,.75,.85),amb=(.30,.39,.45),sisr=.42,sisg=.7,asi=.3,gf=1.5,par=.8,gz=.35,kal=.35)),
'j6':dict(uret=[C(.05,.10,guc=.8),TP],ek=dict(on=(.20,.27,.34),ust=(.34,.42,.50),arka=(.28,.40,.50),amb=(.10,.15,.19))),
'f1':dict(uret=[C(.60,.02,guc=.8),TP],ek=dict(kapi=KP)),
'f4c':dict(uret=[F((9.5,-9.,2.4),(0,0,7.5),.5,yay=2.0,n=160000,boy=(1.2,1.2,.2),omur=1.7,zem=2.3,r=(.004,.03),tb=9)]),
'f8b':dict(uret=[C(0.,.45,guc=.85)]),
'f11a':dict(uret=[F((1.,7.5,33.),(-1.2,-4.6,17.5),.42,yay=1.0,n=230000,boy=(13,2.5,2.),omur=3.2,r=(.004,.032),dalga=.45,demet=2.2,n_demet=130),F((-3.4,5.,36.),(-2.4,-4.,9.5),.42,b=.8,yay=.8,n=110000,boy=(3.,3.,3.),omur=2.4,r=(.004,.030),tohum=9,dalga=.5,demet=1.8,n_demet=60)],ek='B'),
'f11b':dict(uret=[F((1.6,.6,11.9),(-.6,-1.4,.6),.8,yay=.5,n=130000,boy=(1.4,.9,.25),omur=1.05,zem=9.7,r=(.002,.012)),F((-1.2,1.9,12.),(.6,-1.1,.5),.8,yay=.45,n=110000,boy=(1.4,.6,.2),omur=1.1,zem=9.4,r=(.002,.012),tohum=9)],ek=dict(on=(.5,.42,.30),ust=(.7,.62,.5),arka=(.4,.5,.55),amb=(.16,.16,.15))),
'f11c':dict(uret=[F((0.9,-0.2,15.6),(-0.4,-.7,-1.2),.8,yay=.32,n=80000,boy=(1.15,.6,.1),omur=1.25,zem=12.66,r=(.002,.015),tohum=4,demet=.55,n_demet=16,sek=.62),F((-0.8,-0.1,19.2),(0.4,-.7,-1.2),.8,yay=.32,n=80000,boy=(1.15,.6,.1),omur=1.25,zem=16.26,r=(.002,.015),tohum=8,demet=.55,n_demet=16,sek=.62),F((0.6,-0.1,22.7),(-0.1,-.7,-1.2),.8,yay=.32,n=80000,boy=(1.15,.6,.1),omur=1.25,zem=19.86,r=(.002,.015),tohum=7,demet=.55,n_demet=16,sek=.62)],ek=dict(amb=(.28,.33,.34),on=(.40,.40,.36),ust=(.95,1.02,1.02),arka=(.5,.6,.65),sisr=.16,sisg=.6,asi=.35,gf=3.,par=.9,gz=.14,kal=.16)),
'f13':dict(uret=[F((0,-4.4,9.45),(0,-5.2,1.1),.8,yay=.38,n=300000,boy=(1.0,.5,.75),omur=1.5,zem=9.02,r=(.003,.030),tb=1.0,demet=.75,n_demet=90,sek=.30)],ek=dict(kapi=((0,-5.2,10.6),3.),amb=(.26,.34,.38),on=(.40,.50,.56),ust=(.95,1.08,1.15),sisr=.22,sisg=.5,asi=.35,gf=2.,par=.9,gz=.20,kal=.12)),
'g1':dict(uret=[('Tepe',('/dev/shm/door/tepe_g1.npy',),dict(n=420000),0.,.5)]),
'g2':dict(uret=[F((-1.5,1.9,11.4),(1.9,-3.4,.6),.8,yay=.20,n=150000,boy=(.5,.25,.55),omur=1.15,zem=9.75,r=(.002,.020),demet=.42,n_demet=46,sek=.34),F((1.75,1.7,11.5),(-1.8,-2.8,.5),.8,yay=.18,n=110000,boy=(.45,.25,.5),omur=1.15,zem=9.75,r=(.002,.020),tohum=8,demet=.40,n_demet=38,sek=.34)],ek=dict(amb=(.26,.31,.32),on=(.30,.34,.34),ust=(.95,1.05,1.08),arka=(.75,.95,1.05),sisr=.13,sisg=.55,asi=.35,gf=3.2,par=.9,gz=.14,kal=.16)),
'g2b':dict(uret=[C(0.,.42,guc=.72),TP]),
'g3':dict(uret=[C(.35,.03,guc=.8),TP]),
'g5':dict(uret=[C(0.,.22,guc=.8),TP]),
'g7':dict(uret=[C(.05,.045,guc=.78),TP],ek=dict(kapi=KP)),
'h1':dict(uret=[C(.52,.008,guc=.8),TP],ek=dict(kapi=KP)),
'h3':dict(uret=[C(.12,.05,guc=.85),TP]),
'h4':dict(uret=[C(.02,.055,guc=.8),TP]),
'h5a':dict(uret=[C(.30,.045,guc=.8),TP],ek=dict(kapi=KP)),
'h5b':dict(uret=[C(.62,.022,guc=.8),TP],ek=dict(kapi=KP)),
'h6':dict(uret=[C(0.,.115,guc=.95)]),
'h8':dict(uret=[C(.78,.035,guc=.8),TP],ek=dict(kapi=KP)),
'h9':dict(uret=[C(.95,.16,guc=.85),TP],ek=dict(kapi=KP)),
'h10':dict(uret=[F((-.58,-3.75,10.),(1.0,1.9,.2),.9,yay=.35,n=40000,boy=(.03,.05,1.7),omur=.7,zem=9.05,r=(.001,.008)),F((.58,-3.75,10.),(-1.0,1.9,.2),.9,yay=.35,n=40000,boy=(.03,.05,1.7),omur=.7,zem=9.05,r=(.001,.008),tohum=8),F((0,-3.75,9.06),(0,2.4,.5),.9,yay=.4,n=50000,boy=(1.1,.05,.04),omur=.6,zem=9.04,r=(.001,.008),tohum=6)],ek=dict(on=(.42,.44,.42),ust=(.9,.96,.98),amb=(.26,.30,.31),sisr=.09,sisg=.5,asi=.3,gf=4.,par=.9,gz=.12,kal=.10)),
'i1':dict(uret=[C(1.05,.10,guc=.8)]),
'i3':dict(uret=[C(0.,.14,guc=.8),TP]),
'k1':dict(uret=[C(.52,.014,guc=.8),TP],ek=dict(kapi=KP)),
'k10':dict(uret=[C(.60,.02,guc=.8),TP],ek=dict(kapi=KP)),
'k5':dict(uret=[C(.05,.14,guc=.85),TP]),
'n9':dict(uret=[C(.32,.12,guc=.9),TP]),
'post':dict(uret=[C(.80,.01,guc=1.05),TP]),
'j3':dict(uret=[C(.05,.10,guc=.8),TP],ek=dict(on=(.10,.14,.20),ust=(.16,.22,.30),arka=(.20,.28,.36),amb=(.05,.08,.11))),
}
# beyaz, taneli deniz suyu (acik hava): sis kucuk ve parcali, golge yumusak -> dalga tepesi de gorunur
BEYAZ=dict(sisr=.40,sisg=3.2,asi=.35,gf=1.,par=.8,gz=.45,kal=.36,izsn=1/110,amb=(.34,.46,.54),ust=(.95,1.08,1.16))
for _k,_v in SU.items():
    if _v.get('ek')=='B': _v['ek']=dict(BEYAZ)                                      # b5 f11a: Fiskiye'li ama ayni beyaz su
    elif _v['uret'][0][0]=='Carpma' and _k!='post': _v['ek']=dict(BEYAZ,**_v.get('ek',{}))      # gece sahneleri (j3 j6 e4c) kendi rengini korur
# kapi kapaninca (3.5 sn) su iki yandan dolanip kapinin onunde birlesir ; dikey kisada ayni an 2.05 sn
import os
def _iki(t0,g=.75): return [F((q*-6.4,-2.6,10.9),(q*11.,-3.2,2.4),g,yay=1.1,n=170000,boy=(1.4,2.6,3.8),omur=1.15,zem=9.0,r=(.001,.008),tb=g*t0,tohum=4+k*4,demet=2.6,n_demet=60) for k,q in enumerate((1,-1))]
_d=os.environ.get('DIK')=='1'
SU['h9']=dict(uret=[C(1.0,.05,guc=.85),TP]+_iki(1.95 if _d else 3.38),ek=dict(kapi=KP+((1.3,2.0) if _d else (2.6,3.45)),izsn=1/200,sisr=.24,sisg=3.2,asi=.3,gf=1.5,par=.85,gz=.18,kal=.45,ust=(1.0,1.12,1.2)))
if _d:
    for _k in ('k5','a3','i3','n9'): SU[_k]['ek']=dict(SU[_k]['ek'],sisg=.6)      # dikeyde sis kaide tasinin onunde yumusak leke yapiyordu
SU['i3']=dict(uret=[C(.58,.35,guc=.9),TP],ek=dict(BEYAZ,sisg=.6)) if _d else dict(uret=[C(-1.5,.55,guc=.9),TP],ek=BEYAZ)          # 'broke right there, and hit it': carpma sozle ayni anda
# derinlik sisi: (renk RGB 0..1, yogunluk 1/m, baslangic m)
PUS={'b1':((.34,.42,.49),.010,7.),'b3':((.34,.42,.49),.010,9.),'b4':((.085,.115,.135),.045,6.),'c2':((.015,.13,.15),.10,2.5),'f4d':((.02,.15,.17),.085,2.),'g1':((.42,.52,.58),.006,30.),'g5':((.30,.38,.44),.006,20.),'a8':((.30,.38,.44),.004,20.),'j3':((.03,.05,.07),.006,15.),'b5':((.32,.40,.45),.006,15.),'b2':((.32,.40,.45),.006,15.),'d4':((.28,.35,.41),.005,15.),'i1':((.32,.40,.45),.006,15.),'h6':((.30,.38,.44),.006,20.)}
