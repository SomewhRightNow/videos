import json, subprocess, sys, os
from PIL import Image
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(f'{P}/audio/timing.json'))
ids = [int(x) for x in sys.argv[1].split(',')]
frac = float(sys.argv[2]) if len(sys.argv) > 2 else 0.6
ts = [round(s['start'] + (s['end'] - s['start']) * frac, 2) for s in d['segments'] if s['id'] in ids]
subprocess.run(['python3', '/root/.claude/skills/cinematic-film/scripts/render.py', '--project', P, '--probe', ','.join(map(str, ts)), '--size', '960x540'], check=True, capture_output=True)
fs = [f'{P}/out/probe/t{t:07.2f}.png' for t in ts]
N = 20
for k in range(0, len(fs), N):
    ims = [Image.open(f).resize((320, 180)) for f in fs[k:k + N]]
    c = Image.new('RGB', (1280, 180 * ((len(ims) + 3) // 4)))
    for i, im in enumerate(ims): c.paste(im, ((i % 4) * 320, (i // 4) * 180))
    c.save(f"/tmp/claude-0/s/785881050587/scratchpad/pr{k // N}.jpg")
print(len(fs), 'probes')
