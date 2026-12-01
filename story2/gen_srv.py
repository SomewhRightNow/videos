# Client for persistent sd-server (Z-Image loaded once). Usage: python3 gen_srv.py s2 s3 ...
import sys, json, base64, time, urllib.request
STYLE = open('style.txt').read().strip()
MESSI = "a caricature of Lionel Messi at age 39, Argentinian football legend with a full brown beard and short brown hair, calm eyes"
YAMAL = "a caricature of Lamine Yamal, 19-year-old Spanish winger, slim, dark curly hair short on the sides, thin moustache, confident playful smile"
S = {
 's2': "A proud young mother holding a smiling baby with dark curly hair, a photographer with a big camera and a flash in a bright studio, a calendar on the wall, joyful moment",
 's3': f"{YAMAL}, wearing a red Spain football kit, walking out of a stadium tunnel towards bright floodlights, crowd roaring, dramatic low angle",
 's4': f"Wide shot at the centre circle of a huge stadium at night: {MESSI} in a light blue and white striped Argentina kit facing {YAMAL} in a red Spain kit, the World Cup trophy glowing on a pedestal between them, tense mood",
 's5': "A football hitting the back of the net under floodlights in extra time, a goalkeeper in a green kit diving and missing, players in red kits starting to celebrate, confetti of light",
 's6': f"{YAMAL} in a red Spain kit celebrating with arms raised under golden confetti, teammates in red hugging, in the background {MESSI} in a light blue and white striped kit stands alone looking down",
}
for k in sys.argv[1:]:
    t = time.time(); body = json.dumps({'prompt': f"{S[k]}. {STYLE}", 'width': 480, 'height': 832, 'steps': 6, 'cfg_scale': 1.0, 'seed': 7}).encode()
    r = urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:1234/sdapi/v1/txt2img', body, {'Content-Type': 'application/json'}), timeout=3600)
    open(f'img/{k}.png', 'wb').write(base64.b64decode(json.load(r)['images'][0])); print(k, round(time.time() - t), 's', flush=True)
