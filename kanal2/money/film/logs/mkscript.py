# script.md -> script.json (take = bölüm, satır = cümle grubu)
import json, re, sys
P = '/home/user/Filmler/kanal2/money'
SP = {"1694": "sixteen ninety-four", "2014": "twenty fourteen", "August 2026": "August twenty twenty-six",
      "Until 1971": "Until nineteen seventy-one", "August 15th, 1971": "August fifteenth, nineteen seventy-one",
      "2020": "twenty twenty", "2022": "twenty twenty-two", "July 1923": "July nineteen twenty-three",
      "1929": "nineteen twenty-nine", "US dollar": "U.S. dollar"}
takes, cur, lid = [], None, 0
for raw in open(f'{P}/script.md'):
    s = raw.strip()
    if s.startswith('## '):
        cur = {"take": "T%02d_%s" % (len(takes) + 1, re.sub(r'[^a-z]+', '_', s[3:].split('(')[0].lower()).strip('_')[:20]), "lines": []}
        takes.append(cur); continue
    if not s or s.startswith('#') or cur is None: continue
    hero = ' '.join(re.findall(r'\[([^\]]*)\]', s))
    txt = re.sub(r'\[[^\]]*\]', '', s).strip()
    if not txt:
        cur.setdefault('_hero', hero); continue
    sp = txt
    for k, v in SP.items(): sp = sp.replace(k, v)
    lid += 1
    cur['lines'].append({"id": lid, "text": txt, "spoken": sp, "hero": cur.pop('_hero', '') or hero, "typed": ""})
for t in takes: t.pop('_hero', None)
json.dump({"title": "If Every Country Is in Debt, Where Did All The Money Come From?", "takes": takes,
           "fact_notes": ["see ../facts.md"]}, open(f'{P}/film/script.json', 'w'), indent=1, ensure_ascii=False)
print(lid, 'lines', len(takes), 'takes')
for t in takes:
    for l in t['lines']:
        if re.search(r'\d', l['spoken']): print('DIGIT', l['id'], l['spoken'])
