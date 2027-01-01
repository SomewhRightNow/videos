#!/usr/bin/env python3
"""İSABET ORANI: bir konu ailesinde YENİ kanalların videolarının yüzde kaçı tutuyor? (31.12, kullanıcı: 'kendimizi patlatacak videolar lazım, tara')
gece.py sadece kazananları görür (izlenmeye göre sıralı). Burada sıralama 'alaka' (relevance) + bu ay + 4-20 dk; 4 izlenen video da listeye girer.
python3 isabet.py ara|kanal|rapor   (ham: /dev/shm/isabet)   UYARI: alaka sıralaması da izlenmeye hafif yanlı; oranlar AİLELERİ KARŞILAŞTIRMAK içindir, tek başına başarı ihtimali değildir."""
import json,os,sys,time,statistics as st,collections,concurrent.futures as cf
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
import panel_scan as P
T='/dev/shm/isabet'; os.makedirs(T,exist_ok=True); RAW=f'{T}/ham.jsonl'; SP='EgYIBBABGAM='
Q={
'nasil-yapilir':'how is it made impossible|how do they make it 3D animation|how do they put it inside|why is this so hard to manufacture|engineering of everyday objects|how it works inside animation',
'dev-makine':'inside the biggest machine in the world|how giant ship works|life inside nuclear submarine|how do they build under the sea|engineering megaproject explained|how do they repair undersea',
'denizde-hayatta':'days lost at sea how did he survive|crossed the ocean alone in tiny boat|stranded on an island survival true story|trapped underwater survived story|survived alone in antarctica|survived the impossible true story',
'orada-nasil-yasar':'how do people live there extreme place|how do they sleep in extreme job|life at the most isolated place on earth|a day in the life most dangerous job|how do astronauts live|coldest town on earth life',
'futbol-hikaye':'footballer untold story|why did this footballer disappear|the footballer who|football story explained|what happened to football prodigy|the strangest football story',
'futbol-soru':'what happens if footballer|football rule nobody knows|why do footballers|why football clubs|how footballers live|most hated football player why',
'futbol-ronaldo-messi':'Ronaldo 1000 goals|Messi story explained|Ronaldo why|Lamine Yamal story|Haaland explained|Mbappe why',
'harita-cografya':'why nobody lives here map|why is this border so strange|geography explained country|why does this island belong to|strange borders explained|why this country is empty',
'tarih':'what life was like medieval|history mystery explained|ancient rome how did they|how did people in the past|forgotten history story|why did ancient people',
'uzay':'what would happen if space|black hole explained simulation|nasa found something|how big is the universe|what is inside planet|voyager explained',
'vucut-saglik':'what happens to your body when|why does your body|how the human body works 3D|what happens inside your brain|what if you stopped eating|why do we sleep explained',
'hayvan-doga':'why do animals|animal that cannot die|deep sea creature explained|how does this animal survive|strangest animal on earth|how animals sleep',
'para-sirket':'how this company makes money|why is it so expensive|the downfall of company|how rich people|business story explained|why this brand failed',
'ya-olsaydi':'what if the earth|what if you fell|what would happen if you|simulation comparison 3D|how long would you survive|what if everyone',
'gizem':'unsolved mystery explained|something strange was found|mystery nobody can explain|discovered hidden inside|scientists cannot explain|strange signal discovered',
'dolandirici-soygun':'greatest heist explained|con man who fooled everyone|prison escape true story|how he escaped|man who tricked|the perfect robbery',
'cop-adam':'stickman animation story explained|stick figure explains|animated story explained simple drawing|doodle explained history|paint explainer|every type of explained',
'ucak-tren':'why do airplanes|what happens if plane|pilot explained emergency landing|how trains|why ships|what happens when airplane engine'}
def ara():
    done={(r['c'],r['q']) for r in map(json.loads,open(RAW))} if os.path.exists(RAW) else set()
    J=[(c,q) for i in range(max(s.count('|')+1 for s in Q.values())) for c,s in Q.items() for q in s.split('|')[i:i+1] if (c,q) not in done]; t=time.time(); bad=seri=n=0
    with cf.ThreadPoolExecutor(7) as ex,open(RAW,'a') as f:
        fu={ex.submit(P.search,q,SP,40):(c,q) for c,q in J}
        for x in cf.as_completed(fu):
            if x.cancelled(): continue
            r=x.result(); n+=1
            if not r or P.unread(r):
                bad+=1; seri+=1
                if seri>=12: print('DURDU: art arda 12 başarısız',flush=True); [y.cancel() for y in fu]
                continue
            seri=0; c,q=fu[x]; f.write(json.dumps({'c':c,'q':q,'e':[{k:e.get(k) for k in('id','title','view_count','channel','channel_id','duration')} for e in r]},ensure_ascii=False)+'\n'); f.flush()
            if n%20==0: print(n,'/',len(J),'boş',bad,round(time.time()-t),'sn',flush=True)
    print('ARAMA BİTTİ',n,'boş',bad,round(time.time()-t),'sn',flush=True)
def kanal():
    import gzip; t=time.time(); p=f'{T}/kanal.json'; K=json.load(open(p)) if os.path.exists(p) else {}
    PK=json.load(gzip.open(f'{D}/gece/son.json.gz','rt'))['kanal']; need={e['channel_id'] for r in map(json.loads,open(RAW)) for e in r['e'] if e.get('channel_id')}
    for c in need:
        if c not in K and (PK.get(c) or {}).get('joined'): K[c]=PK[c]
    todo=[c for c in need if not K.get(c,{}).get('ok')]; print('kanal',len(need),'okunacak',len(todo),flush=True)
    with cf.ThreadPoolExecutor(14) as ex:
        for c,i in zip(todo,ex.map(P.chan,todo)): K[c]=i
    json.dump(K,open(p,'w')); print('KANAL BİTTİ okunamayan',sum(1 for c in need if not K[c].get('ok')),round(time.time()-t),'sn',flush=True)
def satirlar(gun=90):
    K=json.load(open(f'{T}/kanal.json')); S={}
    for r in map(json.loads,open(RAW)):
        for e in r['e']:
            k=K.get(e['channel_id']) or {}
            if not k.get('joined') or e.get('view_count') is None: continue
            S.setdefault((r['c'],e['id']),{**e,'c':r['c'],'yas':P.age(k),'subs':k.get('subs') or 0,'nv':k.get('videos') or 0})
    return [x for x in S.values() if x['yas']<=gun]
def rapor():
    R=satirlar(); print('90 günden genç kanal videoları',len(R)); out=[]
    for c in Q:
        v=[x for x in R if x['c']==c]; a=[x['view_count'] for x in v]; ch=collections.defaultdict(list)
        for x in v: ch[x['channel_id']].append(x['view_count'])
        if not a: continue
        f=lambda m:100*sum(max(z)>=m for z in ch.values())/len(ch)
        out.append((f(1e4),c,len(a),len(ch),st.median(a),f(1e3),f(1e4),f(1e5)))
    print('aile | video | kanal | ortanca | kanalların %1B+ | %10B+ | %100B+')
    for o in sorted(out,reverse=True): print(f'{o[1]:22s}|{o[2]:4d}|{o[3]:4d}|{o[4]:8.0f}|{o[5]:5.0f}|{o[6]:5.0f}|{o[7]:5.0f}')
if __name__=='__main__': {'ara':ara,'kanal':kanal,'rapor':rapor}[sys.argv[1]]()
