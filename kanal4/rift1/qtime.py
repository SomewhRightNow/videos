# quake times from the narration: VO=vo LB=/dev/shm/rift/L python3 qtime.py
import json, film as G
a = G.start[24] - G.GAP / 2; b = G.start[26] - G.GAP / 2; q = dict(T0=round(G.wt(24, 'went') + .12 - a, 2), T1=round(G.wt(25, 'turns') - .1 - a, 2), B2=round(max(.15, G.wt(26, 'back') - .25 - b), 2), B3=round(G.wt(26, 'barrier') + .15 - b, 2), LEN=round(b - a + .3, 2), LEN2=round(G.start[27] - G.start[26] + .3, 2)); json.dump(q, open('qt.json', 'w')); print(q)
