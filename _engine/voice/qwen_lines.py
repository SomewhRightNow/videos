# q.py jobs.json : [{"id","speaker","instruct","text","seed"}] -> out/<id>.wav
import sys, json, time, os; sys.path.insert(0, '/dev/shm/qw/pkgs')
import torch, soundfile as sf; torch.set_num_threads(int(os.environ.get('TH', '2')))
t = time.time(); from qwen_tts import Qwen3TTSModel
m = Qwen3TTSModel.from_pretrained('/dev/shm/qw/model', device_map='cpu', dtype=torch.bfloat16, attn_implementation='sdpa', low_cpu_mem_usage=True); print('load', round(time.time() - t), m.get_supported_speakers(), flush=True)
for j in json.load(open(sys.argv[1])):
    t = time.time(); torch.manual_seed(j.get('seed', 1)); w, sr = m.generate_custom_voice(text=j['text'], language=j.get('lang', 'English'), speaker=j['speaker'], instruct=j.get('instruct', ''), max_new_tokens=int(j.get('max', 420)))
    sf.write(f"out/{j['id']}.wav", w[0], sr); d = len(w[0]) / sr; print(j['id'], 'dur', round(d, 1), 'sec', round(time.time() - t), 'rtf', round((time.time() - t) / d, 1), 'wps', round(len(j['text'].split()) / d, 2), flush=True)
