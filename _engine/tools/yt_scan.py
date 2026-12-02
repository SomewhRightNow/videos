import yt_search as y, json, sys, collections, time
Q = ["football story animation","football animated story","craziest football story","football story shorts","footballer life story animation",
     "messi story animation","ronaldo story animation","football history shorts","football facts shorts","football explained animation",
     "football edit","football edits shorts","football news shorts","unbelievable football moments","football documentary short",
     "football cartoon","soccer story animation","soccer animated shorts","football 2d animation","football ai animation",
     "football story you didn't know","football mystery story","football heartbreaking story","the player who","why football"]
SP = {'year': 'CAMSAggF', 'all': 'CAM%253D'}
rows = []
for q in Q:
    for k, sp in SP.items():
        try: r = y.search(q, sp)
        except Exception as e: print('ERR', q, e); continue
        for v in r: v.update(q=q, win=k, n=y.num(v['views'])); rows.append(v)
        time.sleep(1.5)
json.dump(rows, open('/home/user/Filmler/research/scan.json', 'w'))
print(len(rows))
