# scratch timing for layout probes: real wav length where it exists, else words/2.55
import json, os, subprocess
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(f'{P}/script.json'))
cur, segs = 0.8, []
for t in d['takes']:
    for i, l in enumerate(t['lines']):
        w = f"{P}/audio/lines/seg{l['id']:02d}.wav"
        if os.path.exists(w):
            dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',w]))
        else:
            dur = len(l['spoken'].split()) / 2.55
        segs.append({"id": l['id'], "scene": t['take'], "caption": l['text'], "vo": l['spoken'], "start": round(cur, 3), "end": round(cur + dur, 3), "duration": round(dur, 3)})
        cur += dur + (0.9 if i == len(t['lines']) - 1 else 0.38)
json.dump({"total_duration": round(cur + 2.5, 3), "lead_in": 0.8, "tail_out": 2.5, "segments": segs}, open(f'{P}/audio/timing.json', 'w'), indent=1)
print(round(cur / 60, 2), 'min')
