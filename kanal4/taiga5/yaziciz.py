# yaziciz.py [ad...] : yazi.py'nin HTML+GSAP sayfasini tek tarayicida kare kare cizer (saydam PNG). Duran bolum cizilmez: yalniz giris ve cikis -> /dev/shm/taiga/yazi/<ad>/{g,c}_NNNN.png + bilgi.json
import sys,os,json,shutil,subprocess; sys.path[:0]=['/home/user/Filmler/kanal4/taiga5','/home/user/Filmler/kanal4/taiga1']; from yazi import Y,D,kur
F=24
def oturma(y):
    u,t=y['tur'],y['t']; so=max((z[0] for z in y.get('o',[(t,)])),default=t)
    return {'etiket':t+.7,'sorular':so+.65,'alt':t+1.0,'num':t+(1.75 if len(str(y.get('n',0)))>2 else 1.25),'liste':so+.85,'ikili':so+.75,'metin':t+1.15,'soz':t+max(1.75,.09*len(y.get('m','').split())+.75),'soru':t+4.25,'buyuk':t+.95,'buyuk2':t+1.6,'isim':so+.75}[u]
if __name__=='__main__':
    kur(); W=[y for y in Y if len(sys.argv)<2 or y['ad'] in sys.argv[1:]]; J=[]
    for y in W:
        n=round((y['b']-y['t'])*F); g=min(n,int((oturma(y)-y['t'])*F)+2); c=max(g,n-10); o=f"{D}/{y['ad']}"; shutil.rmtree(o,ignore_errors=True); os.makedirs(o); json.dump(dict(n=n,g=g,c=c),open(o+'/bilgi.json','w')); J+=[(y['t']+(i+.5)/F,f'{o}/{"g" if i<g else "c"}_{i:04d}.png') for i in list(range(g))+list(range(c,n))]
    json.dump(J,open(D+f'/is{os.getpid()}.json','w')); js=f'''const {{chromium}}=require('playwright');const fs=require('fs');(async()=>{{const J=JSON.parse(fs.readFileSync('{D}/is{os.getpid()}.json'));const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:2560,height:1440}}}});await p.goto('file://{D}/p/index.html');await p.evaluate(()=>document.fonts.ready);for(const [t,f] of J){{await p.evaluate(t=>{{window.__timelines.main.time(t);}},t);await p.screenshot({{path:f,omitBackground:true}});}}await b.close();console.log('CIZILDI',J.length)}})()'''
    open(D+f'/is{os.getpid()}.js','w').write(js); r=subprocess.run(['node',D+f'/is{os.getpid()}.js'],capture_output=True,text=True); print(r.stdout[-300:],r.stderr[-600:])
