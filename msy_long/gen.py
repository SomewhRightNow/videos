import sys, json, base64, time, urllib.request, os
from scenes import S, MESSI20
STYLE = open('style.txt').read().strip()
ks = sys.argv[1:] or sorted(S)
for k in ks:
    if os.path.exists(f'img/{k}.png'): continue
    t = time.time(); body = json.dumps({'prompt': f"{S[k]}. {STYLE}", 'width': 832, 'height': 480, 'steps': 6, 'cfg_scale': 1.0, 'seed': 11}).encode()
    r = urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:1234/sdapi/v1/txt2img', body, {'Content-Type': 'application/json'}), timeout=3600)
    open(f'img/{k}.png', 'wb').write(base64.b64decode(json.load(r)['images'][0])); print(k, round(time.time() - t), 's', flush=True)
