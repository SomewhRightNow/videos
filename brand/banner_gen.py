import json, base64, time, urllib.request, sys
P = ("Epic wide night football banner in a deep navy blue and midnight purple palette: a huge floodlit stadium at night, silver light beams sweeping the sky, "
     "hundreds of small silver five-pointed stars sparkling and floating in the dark blue air, a glossy dark pitch. In the centre two football legends face "
     "each other in profile with determined expressions: on the left a tall athletic player with short dark styled hair in a pure white football shirt, "
     "on the right a shorter bearded player with brown hair in a blue and dark red vertical striped shirt. Elegant prestigious anthem night atmosphere, "
     "high quality anime illustration, cinematic lighting, silver and navy colour grading, wide empty dark space on the left and right sides, no text, no logos, no watermark")
for seed in map(int, sys.argv[1:]):
    t = time.time(); body = json.dumps({'prompt': P, 'width': 1344, 'height': 576, 'steps': 8, 'cfg_scale': 1.0, 'seed': seed}).encode()
    r = urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:1234/sdapi/v1/txt2img', body, {'Content-Type': 'application/json'}), timeout=3600)
    open(f'bn_{seed}.png', 'wb').write(base64.b64decode(json.load(r)['images'][0])); print('banner', seed, round(time.time() - t), flush=True)
