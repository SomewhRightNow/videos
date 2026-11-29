import torch, soundfile as sf
from chatterbox.tts import ChatterboxTTS
from transformers import pipeline
torch.set_num_threads(8)
L = ["Manuel Neuer expects this to be his final season.",
     "The Bayern captain says he will most likely retire next summer.",
     "He already ended his Germany career after the World Cup.",
     "Twelve years after winning it all in Brazil.",
     "What is Neuer's greatest moment? Tell us below."]
m = ChatterboxTTS.from_pretrained(device='cpu'); asr = pipeline('automatic-speech-recognition', model='openai/whisper-base.en', device='cpu')
for i, t in enumerate(L):
    torch.manual_seed(1100 + 10 * i)
    w = m.generate(t, exaggeration=0.6, cfg_weight=0.4, temperature=0.7).squeeze(0).numpy()
    sf.write(f'audio/s{i}.wav', w, m.sr); print('TAKE', i, round(len(w) / m.sr, 2), '|', asr(f'audio/s{i}.wav')['text'], flush=True)
