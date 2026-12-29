# yazi.py : ekran yazilari (HyperFrames: HTML + GSAP -> saydam PNG dizisi). yazi.py kur | ciz [ad...] ; cikti /dev/shm/door/yazi/<ad>/frame_*.png (24 kare/sn, 2560x1440)
import json,sys,os,subprocess,shutil
D='/dev/shm/door/yazi'; HF='/dev/shm/film12/hf'
# tur: num(sayac) | alt(alt bant) | soz(alinti) | buyuk(tek satir) ; t: giris, b: cikis (sn, film saati)
Y=[dict(ad='rec1',t=.25,b=15.9,tur='etiket',m='3D RECREATION'),
 dict(ad='mil',t=23.55,b=28.6,tur='num',n=1000000,m='POSTERS',k='OF THIS ONE SECOND'),
 dict(ad='sor1',t=33.1,b=45.25,tur='sorular',o=[(33.1,'WAS THIS HIS LAST SECOND?',0),(34.45,'WHY OPEN THE DOOR?',0),(41.6,'WHY WAS THE TOWER STILL STANDING?',0)]),
 dict(ad='ush',t=52.9,b=57.6,tur='alt',m='USHANT, FRANCE',k='THE LAST ISLAND BEFORE THE ATLANTIC'),
 dict(ad='mare',t=60.0,b=62.9,tur='alt',m='LA JUMENT',k='“THE MARE”'),
 dict(ad='g31',t=77.0,b=80.7,tur='num',n=31,m='SHIPS LOST',k='1888 TO 1904'),
 dict(ad='drum',t=83.7,b=88.6,tur='alt',m='DRUMMOND CASTLE',k='JUNE 16, 1896'),
 dict(ad='pot',t=125.0,b=129.2,tur='alt',m='CHARLES-EUGÈNE POTRON',k='PARIS'),
 dict(ad='f400',t=140.9,b=145.2,tur='num',n=400000,m='FRANCS',k='LEFT IN HIS WILL, 1904'),
 dict(ad='yil7',t=157.4,b=161.8,tur='num',n=7,m='YEARS TO FINISH IT',k='OR THE MONEY GOES TO SOMEBODY ELSE'),
 dict(ad='s17',t=171.0,b=177.9,tur='liste',o=[(171.1,17,'LANDINGS'),(176.4,52,'HOURS OF WORK')]),
 dict(ad='p6',t=184.8,b=189.4,tur='liste',o=[(184.85,59,'LANDINGS'),(187.8,6,'OF THE STONEWORK','%')]),
 dict(ad='g85',t=196.2,b=201.6,tur='num',n=85,m='DAYS OF WORK',k='IN SEVEN YEARS'),
 dict(ad='o15',t=221.4,b=226.0,tur='alt',m='OCTOBER 15, 1911',k='THE LAMP IS LIT, HALF A YEAR LATE'),
 dict(ad='t1000',t=305.6,b=309.4,tur='num',n=1000,m='TONNES',k='OF PULL, PLANNED FOR EACH CABLE'),
 dict(ad='g20',t=346.3,b=350.2,tur='liste',o=[(346.4,20,'DAYS INSIDE'),(348.5,10,'DAYS AT HOME')]),
 dict(ad='m17',t=367.8,b=371.6,tur='num',n=17,m='METRES',k='STRAIGHT DOWN'),
 dict(ad='l2',t=393.6,b=396.9,tur='num',n=2200,m='LITRES OF LAMP OIL',k='UNDER THE FLOOR'),
 dict(ad='cok',t=402.6,b=405.4,tur='soz',m='“It moves a lot.”',k='JEAN, KEEPER OF LA JUMENT'),
 dict(ad='e74',t=435.6,b=440.5,tur='alt',m='SEPTEMBER 1974',k='THE SEA COMES IN FROM ABOVE'),
 dict(ad='d89',t=469.0,b=472.6,tur='alt',m='DECEMBER 1989',k='A STORM FROM IRELAND'),
 dict(ad='mal',t=480.9,b=484.1,tur='alt',m='THÉODORE MALGORN',k='KEEPER'),
 dict(ad='gui',t=503.4,b=507.0,tur='alt',m='JEAN GUICHARD',k='PHOTOGRAPHER'),
 dict(ad='d21',t=513.4,b=517.6,tur='alt',m='DECEMBER 21, 1989',k='LA JUMENT'),
 dict(ad='iki',t=528.0,b=538.2,tur='ikili',o=[(528.1,'RESCUE?'),(535.6,'JUST CURIOUS?')]),
 dict(ad='rec2',t=546.4,b=604.9,tur='etiket',m='3D RECREATION'),
 dict(ad='yarim',t=603.4,b=605.9,tur='metin',n='0.5–1',m='SECOND',k='FROM BREAKING TO THE TOP OF THE TOWER'),
 dict(ad='t18',t=614.9,b=618.5,tur='num',n=18,m='TONNES',k='ON EVERY SQUARE METRE'),
 dict(ad='rec3',t=618.6,b=634.9,tur='etiket',m='3D RECREATION'),
 dict(ad='deniz',t=636.6,b=643.6,tur='soz',m='“If I’d been a little further out, I wouldn’t have made it back inside.”',k='THÉODORE MALGORN, KEEPER'),
 dict(ad='sor2',t=647.6,b=653.9,tur='sorular',o=[(647.6,'WAS THIS HIS LAST SECOND?',1),(647.8,'WHY OPEN THE DOOR?',1),(649.4,'WHY WAS THE TOWER STILL STANDING?',2)]),
 dict(ad='w18',t=661.0,b=665.3,tur='alt',m='WINTER 2018',k='SENSORS INSIDE LA JUMENT'),
 dict(ad='m19',t=673.3,b=677.1,tur='num',n=19,m='METRE WAVE',k='JANUARY 3, 2018'),
 dict(ad='mm35',t=680.3,b=684.7,tur='metin',n='3.5',m='MILLIMETRES',k='ABOUT FOUR CREDIT CARDS'),
 dict(ad='t3',t=707.3,b=713.0,tur='liste',o=[(707.4,3000,'TONNES PLANNED'),(709.9,1000,'TONNES, ROUGHLY')]),
 dict(ad='t5',t=730.9,b=735.4,tur='alt',m='NEARLY 5,000 TONNES',k='OF STONE, ON A FOOT THEY KEPT WIDENING'),
 dict(ad='s91',t=742.2,b=747.4,tur='alt',m='JULY 26, 1991',k='THE LAST KEEPERS LEAVE'),
 dict(ad='f3',t=753.7,b=757.2,tur='alt',m='3 RED FLASHES',k='EVERY 15 SECONDS'),
 dict(ad='soru',t=769.0,b=782.6,tur='soru',m='YOU HEAR A HELICOPTER.|WHAT DO YOU DO?',k='TELL ME IN THE COMMENTS')]
SURE=783
if os.path.exists('/dev/shm/door/kurgu.json') and not os.environ.get('UZUN'):   # kisa surum: eski saatler film saatine; cikan yerlerin yazisi duser, yeni bloklarinki eklenir
    sys.path.insert(0,'/home/user/Filmler/kanal4/door1'); import kurgu; SURE=int(kurgu.SON)+1; E={y['ad']:y for y in Y}; _z={s['i']:s for s in json.load(open('/dev/shm/door/zaman.json'))['sat']}
    def _w(i,k,n=0): return [a for q,a,b in _z[i]['w'] if q.lower().startswith(k)][n]
    def _cev(y):
        t,b=kurgu.yeni(y['t']),kurgu.yeni(y['b'])
        if t is None: return None
        if b is None: b=max(n+min(y['b'],v)-u for u,v,n in kurgu.K['h'] if u<=y['b'] and n+min(y['b'],v)-u>t)   # sonu kesimde: parcanin sonuna kadar
        y=dict(y,t=t,b=round(min(b,SURE-1),3))
        if 'o' in y: y['o']=[(kurgu.yeni(o[0]),*o[1:]) for o in y['o']]; assert all(o[0] is not None for o in y['o']),y
        return y
    Y=[z for z in (_cev(y) for y in Y if y['ad'] not in ('drum','pot','f400','yil7','s17','p6','g85','t1000','g20','m17','l2','cok','e74','w18','m19','f3')) if z]
    def _n(ad,t,b): y=dict(E[ad],t=round(t,3),b=round(b,3)); Y.append(y)
    _n('pot',_w(101,'rich')-.1,_w(101,'four',1)-.3); _n('f400',_w(101,'four',1),_w(101,'dangerous')+.3); _n('yil7',_w(101,'seven'),_w(101,'now')-.2); _n('g85',_w(101,'comes')+.1,_z[102]['a']+1.1)
    _n('e74',_w(104,'september'),_w(104,'poured')-.1); _n('w18',_w(105,'winter'),_w(105,'inside')+1.); _n('m19',_w(105,'nineteen'),_z[105]['b']+.3)
    Y.sort(key=lambda y:y['t'])
CSS='''@font-face{font-family:O;src:url(Outfit-Bold.ttf)}@font-face{font-family:C;src:url(CormorantItalic-400.ttf)}
*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent;overflow:hidden}#root{position:absolute;inset:0;font-family:O;color:#F6EFE2;text-shadow:0 6px 46px rgba(0,0,0,.72),0 2px 8px rgba(0,0,0,.55)}
.g{position:absolute;left:150px;bottom:150px;opacity:0}.m{padding:10px 0;white-space:nowrap}.m>div{display:inline-block}
.b{font-size:104px;letter-spacing:.015em;line-height:1.12}.k{font-size:46px;letter-spacing:.14em;color:#FFC068;white-space:nowrap}.c{height:6px;width:210px;background:#FFB03A;margin:14px 0 20px;transform-origin:0 50%;box-shadow:0 0 26px rgba(255,160,40,.55)}
.n{font-size:330px;line-height:.92;letter-spacing:-.02em}.r{display:flex;align-items:baseline;gap:34px}.r .n{font-size:200px;min-width:270px}.r .u{font-size:74px;letter-spacing:.1em}
.x{position:relative;display:inline-block}.x i{position:absolute;left:-6%;top:52%;width:112%;height:16px;background:#F0442E;transform-origin:0 50%;box-shadow:0 0 22px rgba(240,60,40,.6)}.g.et{left:96px;bottom:auto;top:84px}.et .k{font-size:32px;color:#F6EFE2;opacity:.82;letter-spacing:.2em;padding:12px 24px;border-left:5px solid #FFB03A;background:rgba(6,8,12,.42)}
.s{display:flex;align-items:center;gap:36px;margin:16px 0}.s .no{font-size:58px;width:96px;height:96px;border:6px solid #FFB03A;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#FFC068;flex:none;background:rgba(6,8,12,.5)}.s .t{font-size:80px;letter-spacing:.012em;white-space:nowrap}.s.ok{opacity:.62}.s.ok .no{background:#FFB03A;color:#0B0D12}
.q{font-family:C;font-size:132px;line-height:1.08;max-width:1500px}'''
def govde(y):
    a,t,b,u=y['ad'],y['t'],y['b'],y['tur']; g=f'#{a}'; J=[]; H=''
    cik=f"tl.fromTo('{g}',{{opacity:1,filter:'blur(0px)'}},{{opacity:0,filter:'blur(14px)',duration:.32,ease:'power2.in',immediateRender:false}},{b-.34:.3f});"
    J.append(f"tl.set('{g}',{{opacity:1}},{t:.3f});")
    yuk=lambda s,z,d=.62: J.append(f"tl.fromTo('{s}',{{yPercent:46,opacity:0,filter:'blur(18px)'}},{{yPercent:0,opacity:1,filter:'blur(0px)',duration:{d},ease:'power4.out'}},{z:.3f});")
    gel=lambda s,z,d=.5: J.append(f"tl.fromTo('{s}',{{opacity:0,letterSpacing:'.34em'}},{{opacity:1,letterSpacing:'.14em',duration:{d},ease:'power3.out'}},{z:.3f});")
    ciz=lambda s,z: J.append(f"tl.fromTo('{s}',{{scaleX:0}},{{scaleX:1,duration:.55,ease:'power3.inOut'}},{z:.3f});")
    say=lambda s,z,n,d=.75,ek='': J.append(f"(()=>{{const e=document.querySelector('{s}'),o={{v:0}};tl.fromTo(o,{{v:0}},{{v:{n},duration:{d},ease:'power3.out',onUpdate:()=>e.textContent=Math.round(o.v).toLocaleString('en-US')+'{ek}'}},{z:.3f});tl.fromTo(e,{{opacity:0,filter:'blur(22px)',scale:1.25}},{{opacity:1,filter:'blur(0px)',scale:1,duration:.45,ease:'power3.out',transformOrigin:'0 100%'}},{z:.3f});}})();")
    if u=='buyuk': H=f'<div class="c"></div><div class="m"><div class="b" style="font-size:132px">{y["m"]}</div></div>'; ciz(f'{g} .c',t); yuk(f'{g} .b',t+.10)
    if u=='alt': H=f'<div class="m"><div class="b">{y["m"]}</div></div><div class="c"></div><div class="k">{y["k"]}</div>'; yuk(f'{g} .b',t); ciz(f'{g} .c',t+.12); gel(f'{g} .k',t+.32)
    if u=='num': H=f'<div class="n" style="margin-bottom:{40 if y["n"]>999 else 0}px">0</div><div class="b">{y["m"]}</div><div class="c"></div><div class="k">{y["k"]}</div>'; say(f'{g} .n',t,y['n'],1.15 if y['n']>99 else .5); gel(f'{g} .k',t+.6); ciz(f'{g} .c',t+.4); J.append(f"tl.fromTo('{g} .b',{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:'power3.out'}},{t+.25:.3f});")
    if u=='liste':
        for q,(z,n,m,*ek) in enumerate(y['o']): H+=f'<div class="r" id="{a}{q}"><div class="n">0</div><div class="u">{m}</div></div>'; say(f'#{a}{q} .n',z,n,.6,ek[0] if ek else ''); J.append(f"tl.fromTo('#{a}{q} .u',{{opacity:0,x:-46}},{{opacity:1,x:0,duration:.5,ease:'power3.out'}},{z+.12:.3f});")
    if u=='uclu':
        H='<div style="display:flex;gap:90px;align-items:flex-end">'+''.join(f'<div class="x n" id="{a}{q}" style="font-size:{430 if iy else 250}px;{"" if iy else "color:#CFC7BA"}">{n}{"" if iy else "<i></i>"}</div>' for q,(z,n,iy) in enumerate(y['o']))+f'</div><div class="b">{y["m"]}</div>'
        for q,(z,n,iy) in enumerate(y['o']):
            J.append(f"tl.fromTo('#{a}{q}',{{opacity:0,filter:'blur(24px)',scale:1.35}},{{opacity:1,filter:'blur(0px)',scale:1,duration:.4,ease:'power4.out',transformOrigin:'0 100%'}},{z:.3f});")
            if not iy: J.append(f"tl.fromTo('#{a}{q} i',{{scaleX:0}},{{scaleX:1,duration:.22,ease:'power3.in'}},{z+.30:.3f});")
        J.append(f"tl.fromTo('{g} .b',{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:'power3.out'}},{t+.35:.3f});")
    if u=='etiket': H=f'<div class="k">{y["m"]}</div>'; J.append(f"tl.fromTo('{g} .k',{{opacity:0,x:-30}},{{opacity:.82,x:0,duration:.6,ease:'power3.out'}},{t:.3f});")
    if u=='sorular':
        for q,(z,m,d) in enumerate(y['o']):
            H+=f'<div class="s{" ok" if d==1 else ""}" id="{a}{q}"><div class="no">{"✓" if d==1 else q+1}</div><div class="t"{chr(32)+"style=font-size:104px" if d==2 else ""}>{m}</div></div>'; J.append(f"tl.fromTo('#{a}{q}',{{opacity:0,x:-70,filter:'blur(14px)'}},{{opacity:{.62 if d==1 else 1},x:0,filter:'blur(0px)',duration:.55,ease:'power4.out'}},{z:.3f});")
    if u=='ikili':
        for q,(z,m) in enumerate(y['o']): H+=f'<div class="m"><div class="b" id="{a}{q}" style="font-size:150px">{m}</div></div>'; yuk(f'#{a}{q}',z)
    if u=='metin': H=f'<div class="n">{y["n"]}</div><div class="b">{y["m"]}</div><div class="c"></div><div class="k">{y["k"]}</div>'; J.append(f"tl.fromTo('{g} .n',{{opacity:0,filter:'blur(22px)',scale:1.25}},{{opacity:1,filter:'blur(0px)',scale:1,duration:.45,ease:'power3.out',transformOrigin:'0 100%'}},{t:.3f});"); J.append(f"tl.fromTo('{g} .b',{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:'power3.out'}},{t+.2:.3f});"); ciz(f'{g} .c',t+.35); gel(f'{g} .k',t+.5)
    if u=='soz': H=f'<div class="q">'+' '.join(f'<span class="w" style="display:inline-block">{w}</span>' for w in y['m'].split())+f'</div><div class="c"></div><div class="k">{y["k"]}</div>'; J.append(f"tl.fromTo('{g} .w',{{opacity:0,y:34,filter:'blur(10px)'}},{{opacity:1,y:0,filter:'blur(0px)',duration:.55,stagger:.09,ease:'power3.out'}},{t:.3f});"); ciz(f'{g} .c',t+.9); gel(f'{g} .k',t+1.1)
    if u=='soru':
        for q,s in enumerate(y['m'].split('|')): H+=f'<div class="m"><div class="b" id="{a}{q}" style="font-size:92px">{s}</div></div>'; yuk(f'#{a}{q}',t+[0,2.1][q],.7)
        H+=f'<div class="c"></div><div class="k">{y["k"]}</div>'; ciz(f'{g} .c',t+3.4); gel(f'{g} .k',t+3.6)
    return f'<div class="g{" et" if u=="etiket" else ""}" id="{a}">{H}</div>',J+[cik]
def kur():
    os.makedirs(D+'/p',exist_ok=True); H='';J=[]
    for y in Y: h,j=govde(y); H+=h; J+=j
    for f in ('Outfit-Bold.ttf','CormorantItalic-400.ttf'): shutil.copy('/home/user/Filmler/fonts/'+f,D+'/p/')
    shutil.copy('/dev/shm/film12/hyper/node_modules/hyperframes/dist/vendor/npm/gsap@3.15.0/dist/gsap.min.js',D+'/p/gsap.min.js')
    open(D+'/p/index.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style><script src="gsap.min.js"></script></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{SURE:.0f}" data-width="2560" data-height="1440" data-fps="24">{H}</div><script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});\n'+'\n'.join(J)+'\nwindow.__timelines["main"]=tl;</script></body></html>')
if __name__=='__main__':
    kur()
    if sys.argv[1:2]==['ciz']:
        for y in Y:
            if len(sys.argv)>2 and y['ad'] not in sys.argv[2:]: continue
            o=f"{D}/{y['ad']}"; shutil.rmtree(o,ignore_errors=True); r=subprocess.run([HF,'render',D+'/p','--format','png-sequence','-f','24','-w','1','--start',f"{y['t']:.3f}",'--end',f"{y['b']:.3f}",'-o',o],capture_output=True,text=True); print(y['ad'],len(os.listdir(o)) if os.path.isdir(o) else r.stdout[-600:]+r.stderr[-600:],flush=True)
