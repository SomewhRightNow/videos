# baslik_denet.py "<baslik>" --konu "lighthouse,storm" [--aciklama "ilk satir"] : baslik hedefleme denetimi (kural: CLAUDE.md 'BASLIK HEDEFLEME'). Cikis 0 = GECTI
import sys,re,argparse
p=argparse.ArgumentParser(); p.add_argument('baslik'); p.add_argument('--konu',required=True); p.add_argument('--aciklama',default=''); a=p.parse_args(); t=a.baslik; K=[k.strip().lower() for k in a.konu.split(',') if k.strip()]; H=[]
if len(t)>100: H.append(f'{len(t)} karakter (en cok 100)')
if not any(k in t[:40].lower() for k in K): H.append(f'konu kelimesi ilk 40 karakterde yok: "{t[:40]}"')
g=re.findall(r'\b(tips?|tricks?|secrets?|hacks?|amazing|incredible|insane|unbelievable|crazy|things|facts|you won.t believe)\b',t,re.I)
if g: H.append('genel/bos kelime: '+', '.join(g))
if len(re.findall(r'\b[A-Z]{4,}\b',t))>1: H.append('birden cok BUYUK HARF kelime')
if a.aciklama and not any(k in a.aciklama.split('\n')[0].lower() for k in K): H.append('aciklamanin ilk satirinda konu yok')
print('GECTI' if not H else 'KALDI: '+' | '.join(H)); print('Elle sor: bambaska konudaki bir kanal bu basligi aynen kullanabilir mi? Evetse cok genel.'); sys.exit(1 if H else 0)
