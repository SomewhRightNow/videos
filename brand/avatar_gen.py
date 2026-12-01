import json, base64, time, urllib.request, sys
P = ("Three young football stars seen from behind, standing shoulder to shoulder with arms around each other, looking at a glowing golden sunset "
     "over a giant football stadium and a coastal city skyline with mountains. Left: a slim player with bleached blonde hair and a white headband "
     "in a yellow shirt with green trim and the number 10. Middle: a tall player in a white shirt with the number 9. Right: a slim teenager with dark "
     "curly hair in a blue and dark red vertical striped shirt with the number 19. Vibrant anime illustration, painterly detailed background, warm "
     "golden rim light on the players, epic hopeful mood, centred square composition, lots of sky space at the top, no logos, no watermark")
for seed in map(int, sys.argv[1:]):
    t = time.time(); body = json.dumps({'prompt': P, 'width': 768, 'height': 768, 'steps': 8, 'cfg_scale': 1.0, 'seed': seed}).encode()
    r = urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:1234/sdapi/v1/txt2img', body, {'Content-Type': 'application/json'}), timeout=3600)
    open(f'av_{seed}.png', 'wb').write(base64.b64decode(json.load(r)['images'][0])); print(seed, round(time.time() - t), flush=True)
