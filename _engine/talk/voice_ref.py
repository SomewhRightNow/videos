# Kokoro sesinden >5 sn referans wav üretir (Chatterbox klonunun 'tını' kaynağı). kokoro venv ile çalışır.
# python voice_ref.py <kokoro_ses> <out.wav> [hız]
import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('/root/.cinecode/kokoro/kokoro-v1.0.onnx', '/root/.cinecode/kokoro/voices-v1.0.bin')
txt = ("Listen to me for a second. I have been in this game a long time, and I have seen players come and go. "
       "Some of them had talent, some of them had heart. The ones who made it had both, and they never stopped working.")
a, sr = k.create(txt, voice=sys.argv[1], speed=float(sys.argv[3]) if len(sys.argv) > 3 else 1.0, lang="en-us" if sys.argv[1][0] == "a" else "en-gb")
sf.write(sys.argv[2], a, sr)
print(sys.argv[2], round(len(a) / sr, 1))
