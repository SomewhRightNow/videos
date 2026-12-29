import sys,os,time; sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); from fener import *
E=lambda k,d:type(d)(os.environ.get(k,d)); W=E('W',640); S=E('S',16); basla(None); gok(guc=E('GOK',1.)); kule(); odalar(); deniz(); a=time.time()
A,B,r=serpinti_iz(E('TT',.95),n=E('N',700000),rmin=.006,rmax=.045,guc=E('GUC',.95),acik=E('ACIK',112)); cizgi_bulut(A,B,r)
if E('DV',1): o,T=dalga_duvar(E('H',21.),y0=E('DY',9.),orta=E('DO',9.)); A2,B2,r2=tepe_puskurtu(T); cizgi_bulut(A2,B2,r2,'iz2'); A=np.concatenate([A,A2[::3]])
if E('BUH',1): buhar(A,E('BG',.14),.08)
print('SU',round(time.time()-a,1)); kisi('ayakta',(0.,-4.35,9.03),0,E('ADK',1.)); E('OTUR',0) and kisi('oturan',(-.60,.10,KAT[1]-.38),35)
alan((-26,-24,34),(0,0,14),E('ON',22000.),12,(.66,.80,1.)); alan((20,30,32),(0,6,16),E('ARKA',26000.),12,(.55,.74,1.)); alan((-22,24,26),(0,4,14),E('ARKA',26000.)*.6,10,(.55,.74,1.))
nokta(0,-6.4,11.2,E('KAPI',70.),(1,.62,.32),.4)
kamera([(0,(E('KX',2.2),E('KY',-25.),E('KZ',17.5)))],[(0,(E('BX',1.2),0,E('BZ',14.4)))],mm=E('MM',34.),f=None,sars=0,T=1); cek(os.environ.get('AD','kapak'),W,W*9//16,S,E('POZ',0.))
