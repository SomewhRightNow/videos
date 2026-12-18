#!/usr/bin/env python3
"""FORMAT ARBİTRAJI TARAMASI (kullanıcı 15.12: 'Hindistan'da/Almanya'da/İtalya'da tutan konuyu alıp İngilizce yaparız;
YouTube'u global araştır, şunu yapalım diye gel').

1. tur (keşif): her dilde geniş format sorguları, 'bu ay + izlenmeye göre' ilk 40 video. 300K+ videoların kanalı
   About sayfasından okunur (abone, açılış). Sinyal = GENÇ (<=365 gün) veya KÜÇÜK (<=100K) kanalda 300K+ video.
   Çıktı: arb/discover.json (dil başına sinyal videoları) -> başlıklar okunup formatlara ayrılır (elle/Claude).
2. tur (İngilizce boşluk): python3 arbitrage.py gap arb/gap_queries.txt  (satır: format_adı<TAB>ingilizce sorgu)
   her sorgu için bu ay 100K+ video sayısı, farklı kanal, genç kanal, bu hafta yükleyen kanal sayısı -> arb/gap.json
"""
import json, os, sys, collections, datetime, concurrent.futures as cf
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import panel_scan as P
OUT = os.path.join(D, 'arb'); os.makedirs(OUT, exist_ok=True)
MONTH, WEEK = 'CAMSBAgEEAE', 'CAISBAgDEAE'

Q = {
 'hi': 'hindi kahani|cartoon kahani|sachi ghatna|rahasya|itihas ki kahani|kya hoga agar|horror story hindi|moral story hindi|3d animation hindi|gaon ki kahani|crime story hindi|business story hindi|facts hindi|documentary hindi',
 'es': 'historia real|historias animadas|documental|misterio sin resolver|qué pasaría si|curiosidades|caso real|leyenda|historia de terror|la verdad sobre|resumen|sobrevivir|historia de fútbol|animación',
 'pt': 'história real|histórias animadas|documentário|mistério|o que aconteceria se|curiosidades|caso real|lenda|história de terror|a verdade sobre|resumo|sobreviver|história do futebol|animação',
 'de': 'wahre geschichte|doku|geheimnis|was wäre wenn|kurioses|kriminalfall|legende|gruselgeschichte|die wahrheit über|überleben|geschichte erklärt|animation deutsch|fußball geschichte|zusammenfassung',
 'it': 'storia vera|documentario|mistero|cosa succederebbe se|curiosità|caso di cronaca|leggenda|storia horror|la verità su|sopravvivere|storia spiegata|animazione italiano|storia del calcio|riassunto',
 'fr': 'histoire vraie|documentaire|mystère|que se passerait-il si|anecdotes|affaire criminelle|légende|histoire d\'horreur|la vérité sur|survivre|histoire expliquée|animation français|histoire du football|résumé',
 'id': 'kisah nyata|cerita animasi|dokumenter|misteri|apa yang terjadi jika|fakta unik|kasus nyata|legenda|cerita horor|kebenaran tentang|bertahan hidup|sejarah|kisah sepak bola|kartun',
 'ar': 'قصة حقيقية|قصص كرتون|وثائقي|لغز|ماذا لو|معلومات غريبة|قضية حقيقية|أسطورة|قصص رعب|الحقيقة وراء|النجاة|تاريخ|قصة لاعب|رسوم متحركة',
 'tr': 'gerçek hikaye|animasyon hikaye|belgesel|gizem|ya olsaydı|ilginç bilgiler|gerçek olay|efsane|korku hikayesi|gerçek yüzü|hayatta kalma|tarih|futbol hikayesi|çizgi film',
 'ja': '実話|アニメ 物語|ドキュメンタリー|謎|もしも|雑学|事件|伝説|怖い話|真実|サバイバル|歴史 解説|サッカー 物語|漫画動画',
 'ko': '실화|애니메이션 이야기|다큐멘터리|미스터리|만약에|신기한 사실|사건|전설|무서운 이야기|진실|생존|역사 이야기|축구 이야기|썰 애니',
 'ru': 'реальная история|мультик история|документальный|загадка|что если|интересные факты|реальное дело|легенда|страшная история|правда о|выживание|история объяснение|история футбола|анимация',
 'vi': 'câu chuyện có thật|truyện hoạt hình|phim tài liệu|bí ẩn|điều gì xảy ra nếu|sự thật thú vị|vụ án|truyền thuyết|truyện ma|sự thật về|sinh tồn|lịch sử|câu chuyện bóng đá|hoạt hình',
 'th': 'เรื่องจริง|การ์ตูน นิทาน|สารคดี|ปริศนา|จะเกิดอะไรขึ้นถ้า|เรื่องน่ารู้|คดีดัง|ตำนาน|เรื่องผี|ความจริง|เอาชีวิตรอด|ประวัติศาสตร์|เรื่องฟุตบอล|แอนิเมชัน',
 'fil': 'totoong kwento|kwentong animasyon|dokumentaryo|misteryo|paano kung|kaalaman|krimen|alamat|kwentong aswang|katotohanan|survival kwento|kasaysayan|kwento ng buhay|pinoy animation',
}

def discover():
    Qx = json.load(open(os.environ['ARB_Q'])) if os.environ.get('ARB_Q') else Q
    jobs = [(l, q) for l, qs in Qx.items() for q in qs.split('|')]
    res = {}
    with cf.ThreadPoolExecutor(8) as ex:
        for (l, q), r in zip(jobs, ex.map(lambda j: P.search(j[1], MONTH, 40), jobs)):
            res[(l, q)] = r or []
    print('arama bitti', len(jobs), 'başarısız', sum(1 for v in res.values() if not v), file=sys.stderr)
    cache = json.load(open(P.CACHE)) if os.path.exists(P.CACHE) else {}
    need = {e['channel_id'] for v in res.values() for e in v if (e.get('view_count') or 0) >= 300000 and e.get('channel_id')}
    todo = [c for c in need if not cache.get(c, {}).get('ok')]
    with cf.ThreadPoolExecutor(12) as ex:
        for c, info in zip(todo, ex.map(P.chan, todo)): cache[c] = info
    json.dump(cache, open(P.CACHE, 'w'))
    out = collections.defaultdict(list); seen = set()
    for (l, q), v in res.items():
        for e in v:
            vc = e.get('view_count') or 0; c = cache.get(e.get('channel_id'), {})
            if vc < 300000 or not c.get('ok') or e['id'] in seen: continue
            a = P.age(c); s = c.get('subs') or 0
            if not ((a is not None and a <= 365) or s <= 100000): continue
            seen.add(e['id'])
            out[l].append({'q': q, 'title': e.get('title'), 'views': vc, 'channel': e.get('channel'), 'cid': e.get('channel_id'),
                           'subs': s, 'age': a, 'cvideos': c.get('videos'), 'dur': round((e.get('duration') or 0) / 60, 1),
                           'url': 'https://youtu.be/' + e['id']})
    for l in out: out[l].sort(key=lambda r: -r['views'])
    json.dump(out, open(os.path.join(OUT, os.environ.get('ARB_OUT', 'discover.json')), 'w'), ensure_ascii=False, indent=0)
    for l, rs in out.items(): print(l, len(rs), 'sinyal video,', len({r['cid'] for r in rs}), 'kanal')

def gap(path):
    rows = [l.rstrip('\n').split('\t') for l in open(path) if l.strip() and not l.startswith('#')]
    jobs = [(n, q, k) for n, q in rows for k in (MONTH, WEEK)]
    res = {}
    with cf.ThreadPoolExecutor(8) as ex:
        for (n, q, k), r in zip(jobs, ex.map(lambda j: P.search(j[1], j[2], 40 if j[2] == MONTH else 60), jobs)):
            res[(n, k)] = r or []
    cache = json.load(open(P.CACHE)) if os.path.exists(P.CACHE) else {}
    need = {e['channel_id'] for (n, k), v in res.items() if k == MONTH for e in v if (e.get('view_count') or 0) >= 100000 and e.get('channel_id')}
    todo = [c for c in need if not cache.get(c, {}).get('ok')]
    with cf.ThreadPoolExecutor(12) as ex:
        for c, info in zip(todo, ex.map(P.chan, todo)): cache[c] = info
    json.dump(cache, open(P.CACHE, 'w'))
    out = []
    for n, q in rows:
        M = res[(n, MONTH)]; W = res[(n, WEEK)]
        hits = [e for e in M if (e.get('view_count') or 0) >= 100000]
        hc = {e['channel_id'] for e in hits if e.get('channel_id')}
        young = {c for c in hc if (P.age(cache.get(c, {})) or 9999) <= 365}
        big = {c for c in hc if (cache.get(c, {}).get('subs') or 0) >= 1000000}
        out.append({'format': n, 'q': q, 'hits_100k': len(hits), 'hit_channels': len(hc), 'young_hit_channels': len(young),
                    'million_sub_channels': len(big), 'week_uploaders': len({e.get('channel_id') for e in W}),
                    'top': [(e.get('title'), e.get('view_count'), e.get('channel'), cache.get(e.get('channel_id'), {}).get('subs'),
                             P.age(cache.get(e.get('channel_id'), {}))) for e in sorted(hits, key=lambda e: -e['view_count'])[:4]]})
    json.dump(out, open(os.path.join(OUT, 'gap.json'), 'w'), ensure_ascii=False, indent=0)
    for o in out: print(o['format'], '| 100K+:', o['hits_100k'], 'kanal', o['hit_channels'], 'genç', o['young_hit_channels'], 'dev', o['million_sub_channels'], 'haftalık', o['week_uploaders'])

if __name__ == '__main__':
    gap(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[1] == 'gap' else discover()
