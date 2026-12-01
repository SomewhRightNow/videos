import json, base64, time, urllib.request, sys
P = ("Two legendary football rivals seen from behind, standing shoulder to shoulder with an arm around each other, looking at a glowing golden sunset "
     "over a giant football stadium and a city skyline. Left: a tall athletic player with short dark styled hair in a pure white football shirt with "
     "the big number 7. Right: a shorter player with brown hair and a beard in a blue and dark red vertical striped football shirt with the big number 10. "
     "Classic El Clasico rivalry, high quality anime illustration, painterly detailed background, warm golden rim light on both players, epic emotional "
     "mood, centred square composition, lots of sky space at the top, no logos, no watermark")
for seed in map(int, sys.argv[1:]):
    t = time.time(); body = json.dumps({'prompt': P, 'width': 768, 'height': 768, 'steps': 8, 'cfg_scale': 1.0, 'seed': seed}).encode()
    r = urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:1234/sdapi/v1/txt2img', body, {'Content-Type': 'application/json'}), timeout=3600)
    open(f'rm_{seed}.png', 'wb').write(base64.b64decode(json.load(r)['images'][0])); print(seed, round(time.time() - t), flush=True)
