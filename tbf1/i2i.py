# img2img caricatures from CC photos (ref/<k>.jpg) for likeness. usage: python i2i.py <strength> <suffix> [keys...]
import sys, os, subprocess, time, cv2
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
sys.path.insert(0, D); import scenes as S_
M = r'C:\Filmler\models'; SD = r'C:\Filmler\sdcpp\sd-cli.exe'
st = open('style.txt', encoding='utf-8').read().strip()
ID = {
 't8': "a Pixar-style 3D caricature of Nico Paz: slim young Argentine attacking midfielder, wavy light-brown mullet hair down to the neck, clean-shaven narrow face, calm proud look",
 't6': "a Pixar-style 3D caricature of Julián Álvarez: Argentine striker, short curly brown hair, boyish face with light stubble, cheerful hopeful smile",
 't5': "a Pixar-style 3D caricature of Michael Olise: slim French winger, dark skin, long thin dreadlocks tied up on top of his head, thin moustache and goatee, calm cool expression",
 't4': "a Pixar-style 3D caricature of Pau Cubarsí: tall slim Spanish teenage centre-back, dark brown hair with a messy fringe, clean-shaven youthful face, determined look",
 't2': "a Pixar-style 3D caricature of Vinícius Júnior: slim Brazilian winger, dark skin, short black curly afro on top, round face, wide joyful grin",
 't1': "a Pixar-style 3D caricature of Lamine Yamal: slim Spanish teenage winger, curly dark hair with bleached blond tips held by a thin headband, light brown skin, thin moustache, confident grin",
}
KIT = {'t8': S_.K_MUN, 't6': S_.K_BAR, 't5': S_.K_PSG2, 't4': S_.K_LIV, 't2': S_.K_MCI, 't1': S_.K_PSG2}
LIGHT = {'t8': 'red stadium floodlights and warm haze', 't6': 'blue and garnet stadium lights', 't5': 'navy and red Paris night lights',
         't4': 'deep red floodlights and drifting mist', 't2': 'sky-blue stadium lights and soft blue haze', 't1': 'navy and red Paris night lights, Eiffel Tower glowing far behind'}

import numpy as np
COL = {'mun': [(200, 20, 30)], 'liv': [(165, 15, 30)], 'mci': [(110, 175, 230)], 'bar': [(25, 60, 160), (140, 20, 50)], 'psg': [(15, 25, 62)]}
KITC = {'t8': 'mun', 't6': 'bar', 't5': 'psg', 't4': 'liv', 't2': 'mci', 't1': 'psg'}
CHIN = {'t8': 0.37, 't6': 0.44, 't5': 0.43, 't4': 0.37, 't2': 0.44, 't1': 0.42}
def repaint(im, k):
    """Paint a torso-shaped region below the chin in the new kit colours; folds kept from blurred luminance (logos/numbers vanish)."""
    h, w = im.shape[:2]; yc = (CHIN[k] + 0.035) * h
    pts = np.array([(0.40 * w, yc), (0.60 * w, yc), (0.93 * w, yc + 0.07 * h), (1.0 * w, yc + 0.16 * h), (w, h), (0, h), (0, yc + 0.16 * h), (0.07 * w, yc + 0.07 * h)], np.int32)
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [pts], 255)
    L = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 16) / 255.0
    Lm = L[m > 0].mean(); shade = np.clip(0.72 + 0.28 * L / max(Lm, 1e-3), 0.45, 1.35)[..., None]
    kc = KITC[k]; base = np.zeros_like(im, np.float32); xs = np.arange(w)
    if kc == 'bar':
        for j, c in enumerate(COL['bar']): base[:, ((xs // 64) % 2) == j] = c[::-1]
    else:
        base[:] = COL[kc][0][::-1]
    if kc == 'psg':
        cx = w // 2; base[:, cx - 82:cx + 82] = (255, 255, 255); base[:, cx - 70:cx + 70] = (40, 30, 200)
    new = np.clip(base * shade, 0, 255); a = cv2.GaussianBlur(m, (21, 21), 0)[..., None] / 255.0
    return (im * (1 - a) + new * a).astype(np.uint8)
strength, suf = sys.argv[1], sys.argv[2]; keys = sys.argv[3:] or list(ID)
os.makedirs('out/init', exist_ok=True); os.makedirs('out/img', exist_ok=True)
if strength == 'prep':
    t = []
    for k in keys:
        if os.path.exists(f'out/init/{k}.png'): os.remove(f'out/init/{k}.png')
        im = cv2.imread(f'ref/{k}.jpg'); H, W = im.shape[:2]; cw = min(W, round(H * 736 / 1280)); x = (W - cw) // 2
        ch = round(cw * 1280 / 736); r = repaint(cv2.resize(im[:ch, x:x + cw], (736, 1280), interpolation=cv2.INTER_AREA), k)
        cv2.imwrite(f'out/init/{k}.png', r); t.append(cv2.resize(r, (276, 480)))
    cv2.imwrite('qc_init.jpg', np.hstack(t)); print('prep ok'); sys.exit()
for k in keys:
    init = f'out/init/{k}.png'
    if not os.path.exists(init):
        im = cv2.imread(f'ref/{k}.jpg'); H, W = im.shape[:2]; cw = min(W, round(H * 736 / 1280)); x = (W - cw) // 2
        ch = round(cw * 1280 / 736); im = im[:ch, x:x + cw]; im = cv2.resize(im, (736, 1280), interpolation=cv2.INTER_AREA)
        cv2.imwrite(init, repaint(im, k))
    p = (f"Clearly animated 3D cartoon character, not a photo. {S_.V} {ID[k]} {KIT[k]}, {LIGHT[k]}, {S_.ONE}. {S_.NEG}, no numbers on the shirt, no brand logos. {st}")
    out = f'out/img/{k}{suf}.png'; t0 = time.time()
    r = subprocess.run([SD, '--diffusion-model', rf'{M}\zimg\zimage-Q8_0.gguf', '--vae', rf'{M}\flux\ae.safetensors', '--llm', rf'{M}\zimg\qwen3-4b-Q4_K_M.gguf',
                        '-i', init, '--strength', strength, '-p', p, '-W', '736', '-H', '1280', '--steps', '12', '--cfg-scale', '1.0', '--seed', '11', '-o', out],
                       capture_output=True, text=True, errors='ignore')
    open(f'out/logs/i2i_{k}{suf}.log', 'w', encoding='utf-8').write(r.stdout[-3000:] + r.stderr[-3000:])
    print(k, suf, 'ok' if os.path.exists(out) else 'FAIL', round(time.time() - t0), 's', flush=True)
