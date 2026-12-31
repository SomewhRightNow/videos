# ana.py -- <ad> <sure> : butun sahne dosyalarindan islevi bulup cizer
import sys; sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1')
import glob,os
A=sys.argv[sys.argv.index('--')+1:]; ad,T=A[0],float(A[1])
for f in sorted(glob.glob('/home/user/Filmler/kanal4/taiga1/sahne*.py')):
    if f'\ndef {ad}(' in open(f).read(): g={'__name__':'s'}; exec(compile(open(f).read(),f,'exec'),g); g['ciz'](ad,T,S=5,poz=(g[ad](T) or 0.)+float(os.environ.get('POZ','0'))); break
else: print('SAHNE YOK',ad)
