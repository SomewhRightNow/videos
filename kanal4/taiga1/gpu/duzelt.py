# duzelt.py (PC, BIR KEZ elle calistirilir): insanlarin kumas dokusu Linux yolundan araniyordu -> kumas pembe/duz cikti.
# 1) canli.py'ye yol duzeltmesi  2) o an cizilen sahnenin bitmesini bekler  3) kumasi yanlis cikan sahneleri siler, gpu_isci.py onlari kendisi yeniden cizer
import os,sys,time,re,subprocess
KOK=os.environ.get('TAIGA_KOK','C:/Filmler/taiga').replace('\\','/').rstrip('/'); L='s/n4 s/g4 s/g9 s/g10 s/g11 s/i2 s/i3 s/i4 s/r3 s/r5 s/r6 s/r7 s/r8 s/l2 s/s1 s/s4 s/l7 s/l8 s/d2 s/d3 s/d8 s/d9 s/d11 s/d12 s/c1 s/c4 s/c9 s/c10 s/c12 s/c13 s/w2 s/w3 s/w5 s/w6 s/w7 s/w11b s/w12 sd/n3 sd/n4 sd/n6 sd/i2 sd/g10 sd/g9 sd/i4 sd/c1 sd/kt2 sd/kt3 sd/g11'.split()
D="[setattr(i,'filepath','"+KOK+"/shm/ph/'+i.filepath.replace(chr(92),'/').split('/taiga/ph/')[1]) for i in bpy.data.images if '/taiga/ph/' in i.filepath.replace(chr(92),'/')]"
if 'DOKU_YOLU' in open(KOK+'/kod/taiga1/canli.py',encoding='utf-8').read(): sys.exit('ZATEN UYGULANMIS: hicbir sey silinmedi. gpu_isci.py calismiyorsa baslat.')   # ikinci kez calisirsa biten sahnelere dokunma
# once dokular bulunuyor mu bak (kart kullanmaz, birkac saniye); bulunmuyorsa HICBIR SEY silme
X="import bpy,os,glob\nfor f in glob.glob('"+KOK+"/shm/kisi/*.blend'):\n  with bpy.data.libraries.load(f) as (a,b): b.images=list(a.images)\n"+D+"\nY=[i.filepath for i in bpy.data.images if i.filepath]\nE=[y for y in Y if not os.path.exists(y)]\nprint('SONUC',len(Y),len(E),E[:3])\n"
r=subprocess.run([os.environ.get('BLENDER',KOK+'/blender/blender.exe'),'-b','--factory-startup','--python-expr',X],capture_output=True,text=True,encoding='utf-8',errors='replace'); z=re.search(r'SONUC (\d+) (\d+)(.*)',r.stdout)
print('0) doku denemesi:',z[0] if z else (r.stdout+r.stderr)[-600:],flush=True)
if not z or int(z[1])<10 or int(z[2]): sys.exit('DURDU: dokular bulunamadi, hicbir sey silinmedi. Ustteki satiri buluta gonder.')
p=KOK+'/kod/taiga1/canli.py'; s=open(p,encoding='utf-8').read(); a='    o,g=t.objects; '
if 'DOKU_YOLU' not in s:
    assert s.count(a)==1,'canli.py beklenen gibi degil, buluta haber ver'
    s=s.replace(a,'    '+D+'   # DOKU_YOLU\n'+a,1); open(p,'w',encoding='utf-8',newline='\n').write(s)
# 1b) kapi/pencere ustundeki kara bosluk: tomruk (ws klonundaki set_.py'den ayni satirlar)
y=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','set_.py'); k=open(y,encoding='utf-8').read(); i=k.index('    for a,b,c,d in B:'); blok=k[i:k.index('    if ic:\n',i)]
p=KOK+'/kod/taiga1/set_.py'; s=open(p,encoding='utf-8').read(); a='    if ic:\n        kutu(0,0,z+.05'
if '# lnt' not in s:
    assert s.count(a)==1 and blok.isascii(),'set_.py beklenen gibi degil, buluta haber ver'
    for u,v in (('(d-c)*.62,cw,.06,.028,fr)', '(d-c)*.62,cw,.068,.028,fr)'), ('z+d+.03,w+.2,.16,.08,fr)', 'z+d+.03,w+.2,.172,.08,fr)')): assert s.count(u)==1,u; s=s.replace(u,v)   # cakisan tahtalar (siyah kare)
    s=s.replace(a,blok+a,1); open(p,'w',encoding='utf-8',newline='\n').write(s)
print('1) kumas yolu ve kapi ustu duzeltildi',flush=True)
def cizilen():
    o=None
    for x in open(KOK+'/gunluk.txt',encoding='utf-8',errors='replace'):
        m=re.search(r' (basladi|bitti|HATA) (sd?/\w+)',x)
        if m: o=m[2] if m[1]=='basladi' else None
    return o
c=cizilen(); t=time.time(); print('2) su an cizilen (eski kodla):',c,flush=True)
while c and cizilen()==c and time.time()-t<900: time.sleep(1)
n=[]
for y in L:
    f=KOK+'/cikti/'+y+'.mp4'
    if os.path.exists(f): os.remove(f); n.append(y)
    f=KOK+'/shm/'+y+'.mp4'
    if os.path.exists(f): os.remove(f)
print('3) yeniden cizilecek',len(n),n); print('DUZELTME TAMAM. gpu_isci.py calisiyorsa DOKUNMA; durduysa yeniden baslat.')
