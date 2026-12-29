# yazi.py : ekran yazilari (HyperFrames: HTML + GSAP -> saydam PNG dizisi). yazi.py kur | ciz [ad...] ; cikti /dev/shm/ball/yazi/<ad>/frame_*.png (24 kare/sn, 2560x1440)
import json,sys,os,subprocess,shutil
D='/dev/shm/ball/yazi'; HF='/dev/shm/film12/hf'
# tur: num(sayac) | alt(alt bant) | soz(alinti) | buyuk(tek satir) ; t: giris, b: cikis (sn, film saati)
Y=[dict(ad='bul',t=15.1,b=18.9,tur='buyuk',m='FIND THE LAST STITCH'),
 dict(ad='p32',t=45.2,b=49.95,tur='liste',o=[(45.25,32,'PIECES'),(47.1,20,'HEXAGONS'),(48.45,12,'PENTAGONS')]),
 dict(ad='on2',t=66.35,b=69.9,tur='uclu',o=[(66.4,'12',1),(68.2,'11',0),(69.2,'13',0)],m='PENTAGONS'),
 dict(ad='pet',t=80.4,b=83.6,tur='num',n=22536,m='SIGNATURES',k='UK PARLIAMENT PETITION, 2017'),
 dict(ad='s90',t=93.0,b=97.5,tur='liste',o=[(93.05,32,'PIECES'),(95.2,90,'SEAMS'),(96.4,60,'CORNERS')]),
 dict(ad='s690',t=98.0,b=104.5,tur='toplam'),
 dict(ad='nasil',t=164.1,b=167.3,tur='buyuk',m='HOW WOULD YOU CLOSE IT?'),
 dict(ad='stir',t=175.3,b=181.6,tur='alt',m='STIRLING CASTLE, SCOTLAND',k='THE OLDEST KNOWN FOOTBALL, AROUND 1540'),
 dict(ad='rug',t=190.0,b=194.4,tur='alt',m='RUGBY, ENGLAND',k='RICHARD AND REBECCA LINDON'),
 dict(ad='final',t=247.4,b=252.0,tur='alt',m='1930',k='THE FIRST WORLD CUP FINAL'),
 dict(ad='polo',t=265.5,b=271.2,tur='alt',m='ROMANO LUIS POLO',k='ELECTRICIAN. STRIKER AT THE WEEKEND'),
 dict(ad='toss',t=284.2,b=287.9,tur='alt',m='ANTONIO TOSSOLINI',k='CARPENTER'),
 dict(ad='valb',t=288.3,b=291.0,tur='alt',m='JUAN VALBONESI',k='SHOP WORKER'),
 dict(ad='sup',t=399.1,b=403.2,tur='alt',m='1931: THE SUPERBALL',k='PATENTED IN BELL VILLE, ARGENTINA'),
 dict(ad='y37',t=414.2,b=417.4,tur='alt',m='1937',k='OFFICIAL IN ARGENTINA'),
 dict(ad='y50',t=418.2,b=422.6,tur='alt',m='1950',k='THE FIRST WORLD CUP WITHOUT A LACE'),
 dict(ad='sel',t=438.4,b=443.5,tur='soz',m='“The finishing stitching is always done by hand.”',k='SELECT, BALL MAKER, DENMARK'),
 dict(ad='sial',t=452.4,b=455.8,tur='alt',m='SIALKOT, PAKISTAN',k='HOME OF THE HAND-SEWN FOOTBALL'),
 dict(ad='iki',t=457.9,b=461.2,tur='num',n=2,m='BALLS A DAY',k='ONE PERSON, SEWING BY HAND'),
 dict(ad='y06',t=471.1,b=477.9,tur='alt',m='SINCE 2006',k='GLUED TOGETHER WITH HEAT'),
 dict(ad='soru',t=507.7,b=516.6,tur='soru',m='WHAT ELSE IN YOUR HOUSE|SHOULDN’T BE POSSIBLE TO MAKE?',k='TELL ME IN THE COMMENTS')]
CSS='''@font-face{font-family:O;src:url(Outfit-Bold.ttf)}@font-face{font-family:C;src:url(CormorantItalic-400.ttf)}
*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent;overflow:hidden}#root{position:absolute;inset:0;font-family:O;color:#F6EFE2;text-shadow:0 6px 46px rgba(0,0,0,.72),0 2px 8px rgba(0,0,0,.55)}
.g{position:absolute;left:150px;bottom:150px;opacity:0}.m{padding:10px 0;white-space:nowrap}.m>div{display:inline-block}
.b{font-size:104px;letter-spacing:.015em;line-height:1.12}.k{font-size:46px;letter-spacing:.14em;color:#FFC068;white-space:nowrap}.c{height:6px;width:210px;background:#FFB03A;margin:14px 0 20px;transform-origin:0 50%;box-shadow:0 0 26px rgba(255,160,40,.55)}
.n{font-size:330px;line-height:.92;letter-spacing:-.02em}.r{display:flex;align-items:baseline;gap:34px}.r .n{font-size:200px;min-width:270px}.r .u{font-size:74px;letter-spacing:.1em}
.x{position:relative;display:inline-block}.x i{position:absolute;left:-6%;top:52%;width:112%;height:16px;background:#F0442E;transform-origin:0 50%;box-shadow:0 0 22px rgba(240,60,40,.6)}.q{font-family:C;font-size:132px;line-height:1.08;max-width:1500px}'''
def govde(y):
    a,t,b,u=y['ad'],y['t'],y['b'],y['tur']; g=f'#{a}'; J=[]; H=''
    cik=f"tl.fromTo('{g}',{{opacity:1,filter:'blur(0px)'}},{{opacity:0,filter:'blur(14px)',duration:.32,ease:'power2.in',immediateRender:false}},{b-.34:.3f});"
    J.append(f"tl.set('{g}',{{opacity:1}},{t:.3f});")
    yuk=lambda s,z,d=.62: J.append(f"tl.fromTo('{s}',{{yPercent:46,opacity:0,filter:'blur(18px)'}},{{yPercent:0,opacity:1,filter:'blur(0px)',duration:{d},ease:'power4.out'}},{z:.3f});")
    gel=lambda s,z,d=.5: J.append(f"tl.fromTo('{s}',{{opacity:0,letterSpacing:'.34em'}},{{opacity:1,letterSpacing:'.14em',duration:{d},ease:'power3.out'}},{z:.3f});")
    ciz=lambda s,z: J.append(f"tl.fromTo('{s}',{{scaleX:0}},{{scaleX:1,duration:.55,ease:'power3.inOut'}},{z:.3f});")
    say=lambda s,z,n,d=.75: J.append(f"(()=>{{const e=document.querySelector('{s}'),o={{v:0}};tl.fromTo(o,{{v:0}},{{v:{n},duration:{d},ease:'power3.out',onUpdate:()=>e.textContent=Math.round(o.v).toLocaleString('en-US')}},{z:.3f});tl.fromTo(e,{{opacity:0,filter:'blur(22px)',scale:1.25}},{{opacity:1,filter:'blur(0px)',scale:1,duration:.45,ease:'power3.out',transformOrigin:'0 100%'}},{z:.3f});}})();")
    if u=='buyuk': H=f'<div class="c"></div><div class="m"><div class="b" style="font-size:132px">{y["m"]}</div></div>'; ciz(f'{g} .c',t); yuk(f'{g} .b',t+.10)
    if u=='alt': H=f'<div class="m"><div class="b">{y["m"]}</div></div><div class="c"></div><div class="k">{y["k"]}</div>'; yuk(f'{g} .b',t); ciz(f'{g} .c',t+.12); gel(f'{g} .k',t+.32)
    if u=='num': H=f'<div class="n" style="margin-bottom:{40 if y["n"]>999 else 0}px">0</div><div class="b">{y["m"]}</div><div class="c"></div><div class="k">{y["k"]}</div>'; say(f'{g} .n',t,y['n'],1.15 if y['n']>99 else .5); gel(f'{g} .k',t+.6); ciz(f'{g} .c',t+.4); J.append(f"tl.fromTo('{g} .b',{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:'power3.out'}},{t+.25:.3f});")
    if u=='liste':
        for q,(z,n,m) in enumerate(y['o']): H+=f'<div class="r" id="{a}{q}"><div class="n">0</div><div class="u">{m}</div></div>'; say(f'#{a}{q} .n',z,n,.6); J.append(f"tl.fromTo('#{a}{q} .u',{{opacity:0,x:-46}},{{opacity:1,x:0,duration:.5,ease:'power3.out'}},{z+.12:.3f});")
    if u=='uclu':
        H='<div style="display:flex;gap:90px;align-items:flex-end">'+''.join(f'<div class="x n" id="{a}{q}" style="font-size:{430 if iy else 250}px;{"" if iy else "color:#CFC7BA"}">{n}{"" if iy else "<i></i>"}</div>' for q,(z,n,iy) in enumerate(y['o']))+f'</div><div class="b">{y["m"]}</div>'
        for q,(z,n,iy) in enumerate(y['o']):
            J.append(f"tl.fromTo('#{a}{q}',{{opacity:0,filter:'blur(24px)',scale:1.35}},{{opacity:1,filter:'blur(0px)',scale:1,duration:.4,ease:'power4.out',transformOrigin:'0 100%'}},{z:.3f});")
            if not iy: J.append(f"tl.fromTo('#{a}{q} i',{{scaleX:0}},{{scaleX:1,duration:.22,ease:'power3.in'}},{z+.30:.3f});")
        J.append(f"tl.fromTo('{g} .b',{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:'power3.out'}},{t+.35:.3f});")
    if u=='toplam':
        H=f'<div class="r" id="{a}0"><div class="u" style="color:#FFC068">7 × 90 SEAMS</div></div><div class="r" id="{a}1"><div class="u" style="color:#FFC068">+ 1 × 60 CORNERS</div></div><div class="c" style="width:760px"></div><div class="n">0</div><div class="b">STITCHES, BY HAND</div>'
        for q,z in ((0,98.0),(1,100.1)): J.append(f"tl.fromTo('#{a}{q}',{{opacity:0,x:-46}},{{opacity:1,x:0,duration:.5,ease:'power3.out'}},{z:.3f});")
        ciz(f'{g} .c',101.7); say(f'{g} .n',102.1,690,1.1); J.append(f"tl.fromTo('{g} .b',{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.5,ease:'power3.out'}},103.7);")
    if u=='soz': H=f'<div class="q">'+' '.join(f'<span class="w" style="display:inline-block">{w}</span>' for w in y['m'].split())+f'</div><div class="c"></div><div class="k">{y["k"]}</div>'; J.append(f"tl.fromTo('{g} .w',{{opacity:0,y:34,filter:'blur(10px)'}},{{opacity:1,y:0,filter:'blur(0px)',duration:.55,stagger:.09,ease:'power3.out'}},{t:.3f});"); ciz(f'{g} .c',t+.9); gel(f'{g} .k',t+1.1)
    if u=='soru':
        for q,s in enumerate(y['m'].split('|')): H+=f'<div class="m"><div class="b" id="{a}{q}" style="font-size:92px">{s}</div></div>'; yuk(f'#{a}{q}',t+[0,2.1][q],.7)
        H+=f'<div class="c"></div><div class="k">{y["k"]}</div>'; ciz(f'{g} .c',t+4.6); gel(f'{g} .k',t+4.8)
    return f'<div class="g" id="{a}">{H}</div>',J+[cik]
def kur():
    os.makedirs(D+'/p',exist_ok=True); H='';J=[]
    for y in Y: h,j=govde(y); H+=h; J+=j
    for f in ('Outfit-Bold.ttf','CormorantItalic-400.ttf'): shutil.copy('/home/user/Filmler/fonts/'+f,D+'/p/')
    shutil.copy('/dev/shm/film12/hyper/node_modules/hyperframes/dist/vendor/npm/gsap@3.15.0/dist/gsap.min.js',D+'/p/gsap.min.js')
    open(D+'/p/index.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style><script src="gsap.min.js"></script></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="517" data-width="2560" data-height="1440" data-fps="24">{H}</div><script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});\n'+'\n'.join(J)+'\nwindow.__timelines["main"]=tl;</script></body></html>')
if __name__=='__main__':
    kur()
    if sys.argv[1:2]==['ciz']:
        for y in Y:
            if len(sys.argv)>2 and y['ad'] not in sys.argv[2:]: continue
            o=f"{D}/{y['ad']}"; shutil.rmtree(o,ignore_errors=True); r=subprocess.run([HF,'render',D+'/p','--format','png-sequence','-f','24','-w','1','--start',f"{y['t']:.3f}",'--end',f"{y['b']:.3f}",'-o',o],capture_output=True,text=True); print(y['ad'],len(os.listdir(o)) if os.path.isdir(o) else r.stdout[-600:]+r.stderr[-600:],flush=True)
