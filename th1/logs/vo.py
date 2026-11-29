import torch, soundfile as sf, sys
from chatterbox.tts import ChatterboxTTS
from transformers import pipeline
torch.set_num_threads(8)
L = ["Marcus Thuram scored twice as Inter beat Genoa four-nil.",
     "After his goal, he celebrated with an L.",
     "Then he posted Lucia on Instagram, and tagged Rockstar Games.",
     "Lucia is the main character in GTA Six.",
     "Which footballer would you put in GTA? Tell us below."]
m = ChatterboxTTS.from_pretrained(device='cpu'); asr = pipeline('automatic-speech-recognition', model='openai/whisper-base.en', device='cpu')
for i, t in enumerate(L):
    torch.manual_seed(900 + 10 * i)
    w = m.generate(t, exaggeration=0.65, cfg_weight=0.4, temperature=0.7).squeeze(0).numpy()
    sf.write(f'audio/s{i}.wav', w, m.sr); print('TAKE', i, round(len(w) / m.sr, 2), '|', asr(f'audio/s{i}.wav')['text'], flush=True)
