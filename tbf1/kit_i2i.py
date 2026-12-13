# Real-kit composites (out/kc/<k>.png) -> stylised 3D caricature that keeps the real face structure and the real kit.
# usage: python kit_i2i.py <strength> <suffix> [seed] [keys...]
import sys, os, subprocess, time
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
M = r'C:\Filmler\models'; SD = r'C:\Filmler\sdcpp\sd-cli.exe'
STYLE = ("High-end stylised 3D animated feature film render, CG caricature with the real person's recognisable facial structure "
         "(same face shape, nose, jaw, eyebrows, hairline and hairstyle as in the image), gently exaggerated proportions, slightly larger eyes, "
         "smooth CG skin shading with subtle subsurface scattering, sculpted clean hair strands, crisp fabric texture on the football shirt, "
         "cinematic stadium floodlights, warm key light and cool rim light, shallow depth of field with soft crowd bokeh, rich colour grade. "
         "Clearly an animated 3D character, not a photograph.")
ID = {
 't8': "Nico Paz, young Argentine midfielder, wavy light-brown mullet hair, narrow clean-shaven face, calm proud look",
 't7': "Neymar, Brazilian forward, short bleached blond hair, neatly trimmed beard, earrings, neck tattoos, confident smile",
 't6': "Julián Álvarez, Argentine striker, short curly brown hair, light stubble, hopeful look upwards",
 't5': "Michael Olise, slim French winger, dark skin, long thin dreadlocks tied up, thin moustache and goatee, cool calm look",
 't4': "Pau Cubarsí, Spanish teenage centre-back, dark brown hair with a messy fringe, youthful clean-shaven face",
 't3': "Erling Haaland, tall Norwegian striker, blond hair tied back in a small bun, light skin, fierce happy look",
 't2': "Vinícius Júnior, Brazilian winger, dark skin, short black curly hair, serious focused look",
 't1': "Lamine Yamal, Spanish teenage winger, curly dark hair with bleached blond tips and a thin headband, light brown skin, cool look",
}
KIT = {
 't8': "the real Manchester United 2025-26 home shirt: red, black-and-white V-neck collar and cuffs, white adidas logo, Manchester United crest, white Snapdragon sponsor",
 't7': "the real Inter Miami home shirt: pink vertical stripes, black adidas logo, Inter Miami crest, black Royal Caribbean crown sponsor logo",
 't6': "the real FC Barcelona 2025-26 home shirt: blue and garnet vertical stripes, yellow Nike swoosh, FC Barcelona crest, yellow Spotify sponsor logo",
 't5': "the real Paris Saint-Germain 2025-26 home shirt: midnight navy with a red-and-white lattice stripe down the centre, white Nike swoosh, PSG crest, white Qatar Airways sponsor",
 't4': "the real Liverpool 2025-26 home shirt: deep red with white trim, white adidas logo, white Liverpool liver bird crest, white Standard Chartered sponsor",
 't3': "the real Real Madrid 2025-26 home shirt: white with gold piping, black adidas logo, Real Madrid crest, Emirates Fly Better sponsor",
 't2': "the real Manchester City 2025-26 home shirt: sky blue with a white diagonal sash, navy Puma logo, Manchester City crest, navy Etihad Airways sponsor",
 't1': "the real Paris Saint-Germain 2025-26 home shirt: midnight navy with a red-and-white lattice stripe down the centre, white Nike swoosh, PSG crest, white Qatar Airways sponsor",
}
STYLE2 = ("3D animated movie character in the style of a modern feature animation studio: stylised caricature with oversized expressive eyes, "
          "smooth poreless stylised skin, simplified sculpted features and hair, soft toy-like CG shading, keeps this exact person's face shape, nose, "
          "jawline, skin tone, eyebrows and hairstyle so he is instantly recognisable, clearly a cartoon character and not a real photograph, "
          "the football shirt stays exactly as in the image with sharp correct logos, stadium floodlights and soft crowd bokeh.")
SRC = os.environ.get('KI_SRC', 'out/kc/{k}.png')
if os.environ.get('KI_STYLE') == '2': STYLE = STYLE2
strength, suf = sys.argv[1], sys.argv[2]; seed = sys.argv[3] if len(sys.argv) > 3 else '11'
keys = sys.argv[4:] or list(ID)
os.makedirs('out/kimg', exist_ok=True); os.makedirs('out/logs', exist_ok=True)
for k in keys:
    p = f"{STYLE} Vertical medium close-up portrait of {ID[k]}, wearing {KIT[k]}, the shirt logos and crest stay sharp and correct."
    out = f'out/kimg/{k}{suf}.png'; t0 = time.time()
    r = subprocess.run([SD, '--diffusion-model', rf'{M}\zimg\zimage-Q8_0.gguf', '--vae', rf'{M}\flux\ae.safetensors', '--llm', rf'{M}\zimg\qwen3-4b-Q4_K_M.gguf',
                        '-i', SRC.format(k=k), '--strength', strength, '-p', p, '-W', '736', '-H', '1280', '--steps', '20', '--cfg-scale', '1.0',
                        '--seed', seed, '-o', out], capture_output=True, text=True, errors='ignore')
    open(f'out/logs/ki_{k}{suf}.log', 'w', encoding='utf-8').write(r.stdout[-3000:] + r.stderr[-3000:])
    print(k, suf, 'ok' if os.path.exists(out) else 'FAIL', round(time.time() - t0), 's', flush=True)
