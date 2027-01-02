"""Uydurma kanal adı taraması: YouTube kanal aramasında aynı/çok benzer ad var mı + @kullanıcı adı boş mu. python3 isim_tara.py ad1 ad2 ..."""
import sys,re,json,urllib.request,urllib.parse,urllib.error,concurrent.futures as cf
H={'User-Agent':'Mozilla/5.0','Accept-Language':'en-US,en'}
def al(u):
    try: r=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=20); return r.status,r.read().decode('utf8','ignore')
    except urllib.error.HTTPError as e: return e.code,''
    except Exception as e: return 0,''
def bak(n):
    k,t=al('https://www.youtube.com/results?sp=EgIQAkICCAE%253D&search_query='+urllib.parse.quote(n)); ad=re.findall(r'"channelRenderer":\{"channelId":"[^"]+","title":\{"simpleText":"((?:[^"\\]|\\.)*)"',t); d=lambda s:re.sub(r'[^a-z0-9]','',s.lower()); m=n.lower()
    tam=[a for a in ad if d(a)==d(n)]; ic=[a for a in ad if m in [d(w) for w in a.split()] and a not in tam]; h,_=al('https://www.youtube.com/@'+m); return n,k,len(ad),tam,ic,h,ad[:3]
if __name__=='__main__':
    with cf.ThreadPoolExecutor(5) as e:
        R=list(e.map(bak,sys.argv[1:]))
    for n,k,c,t,i,h,ilk in sorted(R,key=lambda r:(len(r[3]),len(r[4]))): print(f"{n:11s} arama={k}/{c:2d} aynı={len(t)} içinde={len(i)} @={'BOŞ' if h==404 else h} {i[:2]} ~{ilk}")
