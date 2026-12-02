# Turkish dub lines (Chatterbox multilingual), same order as wif1/vo.py SCRIPT. Run with /home/user/.ttsvenv/bin/python
import os, torch, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TR = ["Aralık iki bin yirmi iki. Dünya Kupası finali. Skor üç-üç. Yüz yirmi üçüncü dakika.",
      "Kolo Muani kaleciyle karşı karşıya. Önünde sadece kaleci var.",
      "Ve vuruyor!",
      "Emi Martinez bir bacağını uzatıyor. Kurtardı!",
      "Arjantin penaltılarla kazanıyor. Messi sonunda Dünya Kupası'nı kaldırıyor.",
      "Peki ya o şut gol olsaydı?",
      "Fransa yine dünya şampiyonu. Bin dokuz yüz altmış ikideki Brezilya'dan bu yana üst üste kazanan ilk takım.",
      "Mbappe, yirmi dört yaşına girmeden iki Dünya Kupası kazanmış oluyor.",
      "Ya Messi? Otuz beş yaşında. Beş Dünya Kupası. Hâlâ kupa yok.",
      "En önemli kupa olmadan tüm zamanların en iyisi mi? Bu tartışma hiç bitmez.",
      "Gerçek hayatta yine de geri döndü. Otuz dokuz yaşında bir Dünya Kupası finaline daha çıktı.",
      "Bir bacak. Tek bir kurtarış. Futbol tarihi tamamen değişmenin bu kadar yakınındaydı.",
      "Söyle bakalım. O şut gol olsaydı tüm zamanların en iyisi kim olurdu?"]
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(4); m = ChatterboxMultilingualTTS.from_pretrained(device='cpu')
for i, s in enumerate(TR):
    if os.path.exists(f'vo_tr/{i}.wav'): continue
    torch.manual_seed(400 + i); w = m.generate(s, language_id='tr', exaggeration=0.5, cfg_weight=0.5, temperature=0.7).squeeze(0).numpy()
    sf.write(f'vo_tr/{i}.wav', w, m.sr); print(i, round(len(w) / m.sr, 1), flush=True)
