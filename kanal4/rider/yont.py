"""Rider'ın kafası, sıfırdan yontma (SDF -> yüzey). python3 yont.py cikti.npz ; göz hizası z=0, yüz +Y"""
import numpy as np,sys; from skimage.measure import marching_cubes as MC; f4=np.float32
AD=.0014; X=np.arange(-.135,.1351,AD,f4); Y=np.arange(-.150,.1401,AD,f4); Z=np.arange(-.185,.170,AD,f4); x,y,z=np.meshgrid(X,Y,Z,indexing='ij',sparse=True); ax=np.abs(x)
def el(c,r,m=True): a=ax if m else x; q=np.sqrt(((a-c[0])/r[0])**2+((y-c[1])/r[1])**2+((z-c[2])/r[2])**2); return (q-1)*min(r)
def U(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def K(a,b,k): return -U(-a,b,k)                                   # a eksi b
GZ=(.0440,.0545,.0); GR=.0345; AG=-.0610
def agiz(t): return (.0180*t, .0+t*0, AG+.0075*t*t)              # gülüş: köşeler yukarı
def kur():
    d=el((0,-.014,.040),(.103,.108,.098)); d=U(d,el((0,.008,-.030),(.090,.084,.062)),.045); d=U(d,el((.047,.047,-.041),(.041,.039,.036)),.030); d=U(d,el((0,.040,-.078),(.042,.038,.027)),.032)
    d=U(d,el((0,.066,AG),(.030,.022,.022)),.022)                                          # ağız tepesi
    bz=np.clip((z+.11)/.05,0,1); bo=np.sqrt(x**2+(y+.022-(z+.10)*.12)**2)-(.034+.012*np.clip((-.13-z)/.05,0,1)**2); bo=np.maximum(bo,z+.055); d=U(d,bo,.024)
    d=U(d,el((0,.084,-.012),(.0060,.010,.016)),.022); d=U(d,el((0,.1000,-.0290),(.0125,.0125,.0098)),.013); d=U(d,el((.0090,.0940,-.0315),(.0052,.0075,.0052)),.007)   # burun
    d=K(d,el((.0052,.0975,-.0392),(.0024,.0040,.0024)),.003)
    d=U(d,el((GZ[0],GZ[1]+.002,.031),(.031,.030,.012)),.020)                                                  # kaş kemeri
    a=np.sqrt((ax-GZ[0])**2+(y-GZ[1])**2+(z-GZ[2])**2); d=U(d,a-(GR+.0030),.010)                          # göz kapağı kabuğu
    u=(ax-GZ[0])/.0285; ic=np.clip(u,-1,1); ust=.0196*(1-np.abs(ic)**2.3)**.62+.0022*ic; alt=-.0158*(1-np.abs(ic)**2.2)**.70+.0022*ic
    ac=np.maximum(np.maximum(z-GZ[2]-ust,alt-(z-GZ[2])),np.maximum((np.abs(u)-1)*.02,GZ[1]-.002-y)); d=K(d,ac,.0022); d=np.maximum(d,-(a-(GR-.0012)))
    d=U(d,el((GZ[0]-.0262,GZ[1]+.0195,-.0022),(.0075,.0062,.0078)),.003); d=U(d,el((GZ[0]+.0274,GZ[1]+.0155,.0020),(.0045,.0050,.0055)),.003)
    kv=np.abs(z-GZ[2]-ust-.0068-.0015*ic)-.0006; kv=np.maximum(kv,(np.abs(u)-.92)*.02); d=K(d,np.maximum(kv,np.abs(d)-.0022),.0030)   # kapak kıvrımı
    # dudak
    t=np.clip(ax/.0180,0,1); cz=AG+.0048*t*t; yp=.0905-.55*ax**2/.03-.0; 
    yl=Yh(ax,cz) ; r1=.0046*(1-t**2.2)+.0009; r2=.0058*(1-t**2)+.0009; d_=ax-.0180
    for dz,r,ek in((+.0038,r1,-.0010*np.exp(-(ax/.004)**2)),(-.0052,r2,0)):
        q=np.sqrt(((y-yl+.0030)/1.)**2+((z-cz-dz*(1-.75*t)-ek)/1.)**2+np.maximum(0,d_)**2)-r; d=U(d,q,.0042)
    q=np.sqrt((y-yl-.0008)**2*.35+(z-cz)**2+np.maximum(0,ax-.0200)**2)-.0009; d=K(d,q,.0022)
    q=np.sqrt((ax-.0240)**2+(y-Yh(np.float32(.0240),AG+.0060)-.001)**2+(z-AG-.0060)**2)-.0006; d=K(d,q,.0070)  # gamze
    # kulak
    s,c=np.sin(.28),np.cos(.28); yy=(y+.010)*c+(z+.010)*s; zz=-(y+.010)*s+(z+.010)*c; e=lambda o,r:(np.sqrt(((ax-o[0])/r[0])**2+((yy-o[1])/r[1])**2+((zz-o[2])/r[2])**2)-1)*min(r)
    ku=e((.1045,-.004,.002),(.0125,.0200,.0285)); ku=K(ku,e((.1170,.000,.006),(.0090,.0125,.0185)),.005); ku=U(ku,e((.1060,-.001,.000),(.0050,.0060,.0110)),.005); return U(d,ku,.008)
def Yh(a,zz):                                                       # yüz önü yaklaşık y(x,z): kaba gövdeden ölçülür
    return np.interp(np.broadcast_to(a,np.broadcast_shapes(np.shape(a),np.shape(zz))),YX,YV).astype(f4)
def on_yuz():                                                       # ağız hattında gövde yüzeyi
    global YX,YV; YX=np.linspace(0,.034,18); YV=[]
    ys=np.linspace(.03,.125,1400)
    for q in YX:
        global ax,x,y,z; sak=(ax,x,y,z); ax=x=np.full(1,q,f4); y=ys.astype(f4); z=np.full(1,AG+.0048*min(1,q/.0180)**2,f4)
        d=el((0,-.014,.040),(.103,.108,.098)); d=U(d,el((0,.008,-.030),(.090,.084,.062)),.045); d=U(d,el((.047,.047,-.041),(.041,.039,.036)),.030); d=U(d,el((0,.040,-.078),(.042,.038,.027)),.032); d=U(d,el((0,.066,AG),(.030,.022,.022)),.022); YV.append(ys[np.where(d<0)[0].max()]); ax,x,y,z=sak
on_yuz(); print('agiz y',np.round(YV[::4],4)); D=kur().astype(f4); v,f,n,_=MC(D,0,spacing=(AD,)*3); v=v+np.array([X[0],Y[0],Z[0]]); k=v[:,2]>-.172
# renk
g=lambda c,r:np.exp(-(((np.abs(v[:,0])-c[0])/r[0])**2+((v[:,1]-c[1])/r[1])**2+((v[:,2]-c[2])/r[2])**2))[:,None]; c=np.tile([.76,.37,.205],(len(v),1)); al=lambda c,r,w:c*(1-w)+np.array(r)*w
c=al(c,(.78,.20,.13),g((.060,.078,-.042),(.024,.05,.018))*.60); c=al(c,(.78,.20,.13),g((0,.112,-.028),(.012,.02,.010))*.40); c=al(c,(.74,.18,.12),g((.116,-.01,0),(.012,.04,.04))*.45); c=al(c,(.50,.17,.11),g((GZ[0],.085,.016),(.026,.03,.006))*.22)
t=np.clip(np.abs(v[:,0])/.0180,0,1); cz=AG+.0048*t*t; yl=np.interp(np.abs(v[:,0]),YX,YV); dz=v[:,2]-cz; up=.0070*(1-t**2.4)**.8+.0006; dn=.0096*(1-t**2.2)**.8+.0006; w=np.clip((1.05-np.where(dz>0,dz/up,-dz/dn))/.30,0,1)*(np.abs(v[:,0])<.0190)*(v[:,1]>yl-.012); c=al(c,(.60,.135,.105),w[:,None]*.60)
c=al(c,(.20,.03,.025),(np.exp(-(dz/.0011)**2)*(np.abs(v[:,0])<.0198)*(v[:,1]>yl-.012))[:,None]*.75)
np.savez(sys.argv[1],v=v.astype(f4),f=f[:, ::-1] if False else f,c=c.astype(f4),gz=GZ,gr=GR); print(len(v),len(f))
