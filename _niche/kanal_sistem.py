import sys,json,subprocess,statistics as st,concurrent.futures as cf
sys.path.insert(0,'/home/user/Filmler/_niche'); import isabet as I
I.T='/dev/shm/mumkun'; I.RAW=I.T+'/ham.jsonl'
R=I.satirlar(); C={}
for x in R:
    c=C.setdefault(x['channel_id'],{'ad':x['channel'],'subs':x['subs'],'yas':x['yas'],'nv':x['nv'],'m':0}); c['m']=max(c['m'],x['view_count'])
S=[(k,v) for k,v in C.items() if v['m']>=90000 and v['subs']<=25000]
def g(k):
    for _ in range(2):
        try:
            r=subprocess.run(['yt-dlp','--no-warnings','--flat-playlist','-J','-I','1:60',f'https://www.youtube.com/channel/{k}/videos'],capture_output=True,text=True,timeout=60)
            E=[e for e in json.loads(r.stdout).get('entries') or [] if e.get('view_count') is not None]
            if E: return [(e['view_count'],int(e.get('duration') or 0),e['title'],e['id']) for e in E]
        except Exception: pass
    return []
with cf.ThreadPoolExecutor(8) as ex:
    for (k,v),l in zip(S,ex.map(g,[s[0] for s in S])): v['l']=l
json.dump(dict(S),open('kanal.json','w'))
o=[]
for k,v in S:
    l=v.get('l') or []
    if len(l)<3: continue
    a=[x[0] for x in l]; o.append((st.median(a),sum(z>=1e4 for z in a)/len(a),sum(z>=1e5 for z in a),len(l),st.median([x[1] for x in l])/60,v['subs'],v['yas'],v['ad'],k,max(a)))
print('kanal',len(S),'okunan',len(o)); print('ortanca|%10B+|100B+|video|dk|abone|yaş|ad|id|en iyi')
for x in sorted(o,reverse=True): print(f'{x[0]:>8.0f}|{100*x[1]:3.0f}|{x[2]}|{x[3]}|{x[4]:.1f}|{x[5]}|{x[6]:.0f}g|{x[7][:24]}|{x[8]}|{x[9]}')
