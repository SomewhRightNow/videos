import torch, soundfile as sf
from chatterbox.tts import ChatterboxTTS
from transformers import pipeline
torch.set_num_threads(8)
L = {0: "Ninety seconds. That's all Lamin Yamal needed against Deportivo.", 1: "Danny Olmo let the ball run through his legs, and Yamal finished it."}
m = ChatterboxTTS.from_pretrained(device='cpu'); asr = pipeline('automatic-speech-recognition', model='openai/whisper-base.en', device='cpu')
for i, t in L.items():
  for s in (1, 2, 3):
    torch.manual_seed(1500 + 10 * i + s)
    w = m.generate(t, exaggeration=0.55, cfg_weight=0.45, temperature=0.65).squeeze(0).numpy()
    sf.write(f'audio/t{i}_{s}.wav', w, m.sr); print('TAKE', i, s, round(len(w) / m.sr, 2), '|', asr(f'audio/t{i}_{s}.wav')['text'], flush=True)
