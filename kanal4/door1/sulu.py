# hangi cekimde hangi su: uret=[(sinif, arg, kwarg, baslangic zamani, zaman hizi)], ek=su.ciz parametreleri
TP=('Tepe',('/dev/shm/door/tepe.npy',),{},0.,.10)
def C(b,h,**k): return ('Carpma',(),k,b,h)
KP=((0,-6.4,11.2),26.)
def F(yer,hiz,h=1.,b=0.,**k): return ('Fiskiye',(yer,hiz),k,b,h)
SU={
'a1':dict(uret=[C(.52,.014,guc=.8),TP],ek=dict(kapi=KP)),
'a3':dict(uret=[C(.10,.05,guc=.85),TP]),
'a4':dict(uret=[C(.42,.03,guc=.8),TP],ek=dict(kapi=KP)),
'a8':dict(uret=[C(.05,.045,guc=.8),TP],ek=dict(kapi=KP)),
'b5':dict(uret=[F((0,5.5,1.5),(0,-2.5,8.5),.8,yay=2.2,n=260000,boy=(9,1,.6),omur=2.1,zem=.3,r=(.004,.035))]),
'e4':dict(uret=[F((0,3.4,1.6),(0,-5.5,1.2),.16,yay=1.3,n=160000,boy=(3.2,.8,2.4),omur=1.2,zem=-.2,r=(.001,.008),tb=-9)]),
'f1':dict(uret=[C(.60,.02,guc=.8),TP],ek=dict(kapi=KP)),
'f4c':dict(uret=[F((9.5,-9.,2.4),(0,0,7.5),.5,yay=2.0,n=160000,boy=(1.2,1.2,.2),omur=1.7,zem=2.3,r=(.004,.03),tb=9)]),
'f8b':dict(uret=[C(0.,.45,guc=.85)]),
'f11a':dict(uret=[F((0,3.,42.),(0,-9.,3.),.5,yay=3.2,n=420000,boy=(9,3,3),omur=2.4,r=(.004,.035))]),
'f11b':dict(uret=[F((1.6,.6,11.9),(-.6,-1.4,.6),.8,yay=.5,n=130000,boy=(1.4,.9,.25),omur=1.05,zem=9.7,r=(.002,.012)),F((-1.2,1.9,12.),(.6,-1.1,.5),.8,yay=.45,n=110000,boy=(1.4,.6,.2),omur=1.1,zem=9.4,r=(.002,.012),tohum=9)],ek=dict(on=(.5,.42,.30),ust=(.7,.62,.5),arka=(.4,.5,.55),amb=(.16,.16,.15))),
'f11c':dict(uret=[F((.9,-.2,15.6),(-.3,-.5,-1.),.8,yay=.35,n=90000,boy=(1.,.5,.1),omur=.85,zem=12.66,r=(.002,.014)),F((-.8,-.1,19.2),(.3,-.5,-1.),.8,yay=.35,n=90000,boy=(1.,.5,.1),omur=.85,zem=16.26,r=(.002,.014),tohum=8),F((.6,-.1,22.7),(0,-.5,-1.),.8,yay=.35,n=90000,boy=(1.2,.5,.1),omur=.85,zem=19.86,r=(.002,.014),tohum=7)],ek=dict(on=(.5,.44,.34),ust=(.7,.64,.54))),
'f13':dict(uret=[F((0,-4.4,9.45),(0,-5.2,1.1),.8,yay=.9,n=330000,boy=(1.0,.5,.75),omur=1.5,zem=9.02,r=(.003,.026),tb=1.0)],ek=dict(kapi=KP)),
'g1':dict(uret=[('Tepe',('/dev/shm/door/tepe_g1.npy',),dict(n=420000),0.,.5)]),
'g2':dict(uret=[F((-1.5,1.9,11.4),(1.9,-3.4,.6),.8,yay=.55,n=200000,boy=(.5,.3,.6),omur=1.2,zem=9.75,r=(.002,.016)),F((1.75,1.7,11.5),(-1.8,-2.8,.5),.8,yay=.5,n=150000,boy=(.45,.3,.5),omur=1.2,zem=9.75,r=(.002,.016),tohum=8)],ek=dict(on=(.42,.44,.42),ust=(.66,.70,.70))),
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
'h10':dict(uret=[F((-.58,-3.75,10.),(1.0,1.9,.2),.9,yay=.35,n=40000,boy=(.03,.05,1.7),omur=.7,zem=9.05,r=(.001,.008)),F((.58,-3.75,10.),(-1.0,1.9,.2),.9,yay=.35,n=40000,boy=(.03,.05,1.7),omur=.7,zem=9.05,r=(.001,.008),tohum=8),F((0,-3.75,9.06),(0,2.4,.5),.9,yay=.4,n=50000,boy=(1.1,.05,.04),omur=.6,zem=9.04,r=(.001,.008),tohum=6)],ek=dict(on=(.5,.5,.46),ust=(.66,.68,.66))),
'i1':dict(uret=[C(1.05,.10,guc=.8)]),
'i3':dict(uret=[C(0.,.14,guc=.8),TP]),
'j3':dict(uret=[C(.05,.10,guc=.8),TP],ek=dict(on=(.10,.14,.20),ust=(.16,.22,.30),arka=(.20,.28,.36),amb=(.05,.08,.11))),
}
# derinlik sisi: (renk RGB 0..1, yogunluk 1/m, baslangic m)
PUS={'b4':((.085,.115,.135),.045,6.),'c2':((.015,.13,.15),.10,2.5),'f4d':((.02,.15,.17),.085,2.),'g1':((.42,.52,.58),.006,30.),'g5':((.30,.38,.44),.006,20.),'a8':((.30,.38,.44),.004,20.),'j3':((.03,.05,.07),.006,15.),'b5':((.32,.40,.45),.006,15.),'b2':((.32,.40,.45),.006,15.),'d4':((.28,.35,.41),.005,15.),'i1':((.32,.40,.45),.006,15.),'h6':((.30,.38,.44),.006,20.)}
