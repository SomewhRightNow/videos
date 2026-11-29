import torch, soundfile as sf
from chatterbox.tts import ChatterboxTTS
from transformers import pipeline
torch.set_num_threads(8)
L = ["Ninety seconds. That's all Lamine Yamal needed against Deportivo.",
     "Dani Olmo let the ball run through his legs, and Yamal finished it.",
     "It's his sixty-third goal for Barcelona, a place in the club's all-time top fifty.",
     "Manchester United have scored only fourteen Premier League goals all season. Yamal has already matched that.",
     "How many will he score this season? Tell us below."]
m = ChatterboxTTS.from_pretrained(device='cpu'); asr = pipeline('automatic-speech-recognition', model='openai/whisper-base.en', device='cpu')
for i, t in enumerate(L):
    torch.manual_seed(1300 + 10 * i)
    w = m.generate(t, exaggeration=0.6, cfg_weight=0.4, temperature=0.7).squeeze(0).numpy()
    sf.write(f'audio/s{i}.wav', w, m.sr); print('TAKE', i, round(len(w) / m.sr, 2), '|', asr(f'audio/s{i}.wav')['text'], flush=True)
