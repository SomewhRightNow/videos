import sys,os; sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); from fener import *
E=lambda k,d:type(d)(os.environ.get(k,d)); basla(None); gok(); kule(); odalar(); K=E('YER','kapi')
if E('ADAM',1): kisi('ayakta',(0.,-4.35,9.03),0)
if E('OTUR',1): kisi('oturan',(-.60,.10,KAT[1]-.38),35)
alan((-26,-24,34),(0,0,14),22000,12,(.66,.80,1.)); nokta(0,-6.2,11.4,60,(1,.62,.32),.5)
C={'kapi':((1.2,-10.5,10.9),(0,-3,10.3),40),'mutfak':((.5,-10,14.6),(0,.5,13.95),52),'salon':((.5,-10,18.3),(0,.5,17.5),52),'yatak':((.5,-10,21.9),(0,.5,21.1),52)}[K]; kamera([(0,C[0])],[(0,C[1])],mm=C[2],f=None,sars=0,T=1); cek('y_'+K,640,400,16,.35)
