import sys, json, base64, time, urllib.request, os
from scenes import S
STYLE = open(os.environ.get('STY', 'style.txt')).read().strip()
# object/empty scenes: drop the character cues (they made the model add faces/hands)
STYLE_OBJ = STYLE.replace('expressive caricature proportions with large hands and exaggerated facial features, ', '').replace('very expressive faces, ', '').replace('soft subsurface skin, big expressive eyes, stylised but recognisable caricature proportions, detailed fabric of the football kits, ', '') + ', still life, empty scene without any people'
ONLY = os.environ.get('ONLY', '').split()
for k in sorted(S):
    if ONLY and k not in ONLY: continue
    if os.path.exists(f"{os.environ.get('OUT', 'img')}/{k}.png"): continue
    t = time.time(); body = json.dumps({'prompt': f"{S[k]}. {STYLE_OBJ if 'NO people' in S[k] or 'no people' in S[k] else STYLE}", 'width': 832, 'height': 480, 'steps': 6, 'cfg_scale': 1.0, 'seed': 21}).encode()
    r = urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:1234/sdapi/v1/txt2img', body, {'Content-Type': 'application/json'}), timeout=3600)
    open(f"{os.environ.get('OUT', 'img')}/{k}.png", 'wb').write(base64.b64decode(json.load(r)['images'][0])); print(k, round(time.time() - t), 's', flush=True)
