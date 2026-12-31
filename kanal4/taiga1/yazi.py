# yazi.py : ekran yazilari (HyperFrames: HTML + GSAP -> saydam PNG dizisi). yazi.py kur | ciz [ad...] ; cikti /dev/shm/taiga/yazi/<ad>/frame_*.png (24 kare/sn, 2560x1440)
import json,sys,os,subprocess,shutil
D='/dev/shm/taiga/yazi'; HF='/dev/shm/film12/hf'
# tur: num(sayac) | alt(alt bant) | soz(alinti) | buyuk(tek satir) ; t: giris, b: cikis (sn, film saati)
Z={z['i']:z for z in json.load(open('/dev/shm/taiga/zaman.json'))['sat']}
def w(i,k,n=0): return [a for q,a,b in Z[i]['w'] if q.lower().strip('.,?!"').startswith(k)][n]
SURE=520
E=lambda ad,t,b:dict(ad=ad,t=t,b=b,tur='etiket',m='3D RECREATION')
_H=json.load(open('/home/user/Filmler/kanal4/taiga1/harita.json'))
def h(t):                                                     # eski film saati -> yeni (kes.py haritasi)
    for a,b,p in _H['M']:
        if t<=b: return round(p+max(0,t-a),3)
    a,b,p=_H['M'][-1]; return round(p+t-a,3)
Y=[E('rec1',.6,6.1),
 dict(ad='mil',t=w(3,'hundred')-.35,b=w(4,'but')-.12,tur='num',n=150,m='MILES',k='TO THE NEAREST VILLAGE'),
 dict(ad='y81',t=w(3,'eighty')-.05,b=w(3,"there's")-.1,tur='num',n=81,m='YEARS OLD',k='AND STILL OUT THERE'),
 dict(ad='sor',t=w(4,'then')+.15,b=w(5,'what')+1.1,tur='buyuk2',m='SHE CAME BACK.',k='WHY?'),
 dict(ad='yaz',t=w(6,'summer')-.1,b=h(51.8),tur='alt',m='SUMMER 1978',k='THE ABAKAN VALLEY, SIBERIA'),
 E('rec2',h(68.6),h(79.9)),
 dict(ad='gel',t=w(10,'since'),b=h(109.4),tur='soz',m='“Since you’ve come, you’d better come in.”',k='KARP LYKOV'),
 E('rec3',h(109.9),h(117.6)),
 dict(ad='karp',t=w(14,'karp')-.1,b=h(138.8),tur='alt',m='KARP LYKOV',k='OLD BELIEVER'),
 dict(ad='yuz3',t=w(14,'three')-.1,b=h(143.6),tur='num',n=300,m='YEARS',k='OF STAYING OUT OF THE WAY'),
 dict(ad='g45',t=w(15,'autumn')-.1,b=h(169.2),tur='alt',m='AUTUMN 1945',k='ARMED MEN, LOOKING FOR DESERTERS'),
 dict(ad='h3',t=w(16,'three')-.1,b=h(183.7),tur='num',n=3,m='WEEKS',k='TO CARRY EVERYTHING UPHILL'),
 dict(ad='aga',t=w(17,'agafia')-.1,b=h(191.5),tur='alt',m='AGAFIA',k='BORN 1945'),
 E('rec4',h(196.0),h(206.4)),
 dict(ad='tuz',t=w(20,'salt')-.1,b=h(216.1),tur='alt',m='NO SALT',k='NOT A GRAIN'),
 dict(ad='uydu',t=w(21,'people')-.1,b=w(21,'stars',1)+1.1,tur='soz',m='“People must have thought something up.”',k='KARP, WATCHING THE STARS MOVE'),
 dict(ad='haz',t=w(23,'june')-.1,b=h(253.3),tur='alt',m='JUNE',k='THE GARDEN IS WHITE'),
 dict(ad='s61',t=w(25,'sixteenth')-.15,b=w(25,'her')-.1,tur='alt',m='FEBRUARY 16, 1961',k='AKULINA DIES'),
 dict(ad='nas',t=w(25,'how')-.05,b=w(25,'remember')+2.0,tur='soz',m='“How will you manage without me?”',k='HER LAST WORDS'),
 dict(ad='cav',t=w(27,'single')-.35,b=h(297.6),tur='num',n=1,m='STALK OF RYE',k='IN A FIELD OF PEAS'),
 dict(ad='g18',t=w(29,'eighteen')-.1,b=h(310.4),tur='num',n=18,m='GRAINS',k='ALL THE RYE THEY HAD'),
 dict(ad='y4',t=w(29,'four')-.1,b=h(318.1),tur='num',n=4,m='YEARS',k='BEFORE THEY COOKED ANY'),
 E('rec5',h(331.2),h(340.6)),
 dict(ad='cam',t=w(32,"it's",1)-.05 if sum(q.lower().startswith("it's") for q,_,_ in Z[32]['w'])>1 else w(32,'glass')-.2,b=h(345.5),tur='soz',m='“It’s glass, but it crumples.”',k='KARP, HOLDING A PLASTIC BAG'),
 dict(ad='g81',t=w(33,'autumn')-.1,b=h(349.2),tur='alt',m='AUTUMN 1981',k='THREE YEARS AFTER THE HELICOPTER'),
 dict(ad='uc',t=w(34,'sixth')-.3,b=h(367.7),tur='isim',o=[(w(34,'sixth')-.2,'DMITRY','OCTOBER 6'),(w(34,'savin')-.05,'SAVIN','DECEMBER 20'),(w(34,'natalia')-.05,'NATALIA','DECEMBER 30')]),
 dict(ad='uzg',t=w(35,'feel')-.2,b=h(388.2),tur='soz',m='“I feel sorry for you. You’re going to be left alone.”',k='NATALIA, TO HER LITTLE SISTER'),
 dict(ad='s88',t=w(36,'sixteenth')-.15,b=h(402.5),tur='alt',m='FEBRUARY 16, 1988',k='27 YEARS AFTER HER MOTHER, TO THE DAY'),
 dict(ad='kay',t=w(37,'fifteen')-.1,b=h(414.5),tur='liste',o=[(w(37,'fifteen')-.05,15,'MILES'),(w(37,'eight')-.05,8,'HOURS')]),
 dict(ad='gor',t=w(38,'want')-.2,b=h(433.9),tur='soz',m='“I want to see how people live.”',k='AGAFIA, TO HER FATHER'),
 dict(ad='siv',t=w(39,'mosquitoes')-1.6,b=h(440.9),tur='soz',m='“As many people as mosquitoes.”',k='AGAFIA, IN THE CITY'),
 dict(ad='eri',t=w(43,'river')-.1,b=h(481.4),tur='alt',m='THE ERINAT RIVER',k='1987'),
 dict(ad='dog',t=w(43,'where',1)-.1 if sum(q.lower().startswith('where') for q,_,_ in Z[43]['w'])>1 else w(43,'born')-.6,b=h(489.0),tur='alt',m='WHERE SHE WAS BORN',k='THE PLACE THEY RAN FROM IN 1945'),
 E('rec6',h(499.8),h(505.6)),
 dict(ad='ayi',t=w(45,'twenty')-.1,b=h(513.1),tur='num',n=20,m='METRES',k='FROM A CHARGING BEAR, SEPTEMBER 2026'),
 dict(ad='ara',t=w(46,'december')-.6,b=h(521.3),tur='alt',m='DECEMBER 2026',k='ALONE, TWENTY BELOW'),
 dict(ad='soru',t=w(48,'if')-.1,b=h(550.0),tur='soru',m='WHAT WOULD HAVE|MADE YOU STAY?',k='TELL ME IN THE COMMENTS')]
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
    if u=='buyuk2': H=f'<div class="m"><div class="b" style="font-size:132px">{y["m"]}</div></div><div class="m"><div class="b s2" style="font-size:230px;color:#FFC068">{y["k"]}</div></div>'; yuk(f'{g} .b:not(.s2)',t); yuk(f'{g} .s2',t+.75)
    if u=='isim':
        for q,(z,n,m) in enumerate(y['o']): H+=f'<div class="r" id="{a}{q}" style="margin:14px 0"><div class="b" style="font-size:112px;min-width:640px">{n}</div><div class="k" style="font-size:62px">{m}</div></div>'; J.append(f"tl.fromTo('#{a}{q}',{{opacity:0,x:-60,filter:'blur(14px)'}},{{opacity:1,x:0,filter:'blur(0px)',duration:.6,ease:'power4.out'}},{z:.3f});")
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
