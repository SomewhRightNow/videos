"""Diyalog hattı (bulut, CPU): senaryo -> karakter sesleri -> çekim zaman çizelgesi -> GPU iş paketi.

python3 _engine/talk/dialogue.py <iş_klasörü> [--only t1,t2] [--redo t1:2]
Girdi  <iş>/dialog.json:
{
  "w": 480, "h": 832,                       # InfiniteTalk çözünürlüğü (16'nın katı; dikey 480x832, yatay 832x480)
  "voices": {                               # karakter -> ses
     "COACH": {"kokoro": "bm_george", "speed": 0.95},   # Kokoro tınısı Chatterbox Turbo ile doğal okunur
     "KID":   {"ref": "voices/kid.wav"},                # ya da kendi >5 sn referans wav (lisanslı/CC0/kendi sesimiz)
     "NARR":  {"default": true}                          # Chatterbox Turbo varsayılan sesi
  },
  "shots": [
    {"id": "t1", "image": "img/t1.png",                  # çekimin ilk karesi (Z-Image/GPU)
     "prompt": "Two men talk in a dim locker room. The old man gestures, the boy listens, then smiles.",
     "speakers": ["COACH", "KID"],                       # mask1 = 1. karakter, mask2 = 2. karakter
     "split": 0.5,                                       # mask sınırı (x oranı; soldaki = 1. karakter) ya da
     "boxes": [[0,0,0.5,1],[0.5,0,1,1]],                 #   kutu oranları [x0,y0,x1,y1]
     "lead": 0.3, "tail": 0.7,                           # baştaki/sondaki sessizlik (tepki payı)
     "lines": [["COACH", "You missed. So what?", 0.35], ["KID", "Everyone saw it.", 0.5]]}
  ]                                                      # satır = [karakter, metin, sonraki boşluk sn]
}
Çıktı: <iş>/aud/<shot>_{mix,s1,s2}.wav, masks/<shot>_m{1,2}.png, lines/*.wav, cues/<shot>_<KAR>.json (Rhubarb ağız
şekilleri: Blender shape key / 2D ağız için), timeline.json (altyazı: konuşmacı + kelime zamanları), talk.json (GPU için).
Whisper ile her satır kontrol edilir; tutmayan satır farklı tohumla 3 kez yeniden üretilir.
"""
import json, os, sys, subprocess, math, re, glob
import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TTSPY = "/home/user/.ttsvenv/bin/python"
KOKPY = os.path.expanduser("~/.cinecode/kokoro/venv/bin/python")
RHUBARB = os.path.join(ROOT, "_tools/rhubarb/rhubarb_bin")
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 24000
FPS, WIN, MOT = 25, 81, 9


def sh(*a):
    subprocess.run(a, check=True)


def load(p):
    a, sr = sf.read(p, dtype="float32", always_2d=True)
    a = a.mean(1)
    if sr != SR:
        import scipy.signal as S
        a = S.resample_poly(a, SR, sr).astype("float32")
    return a


def trim_silence(a, thr=0.012):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx):
        return a
    s, e = max(0, idx[0] - int(0.04 * SR)), min(len(a), idx[-1] + int(0.08 * SR))
    return a[s:e]


def norm_words(t):
    return re.findall(r"[a-z0-9']+", t.lower())


def wer_ok(text, heard):
    a, b = norm_words(text), norm_words(heard)
    if not a:
        return True
    # baş/son kelime yutma (Turbo hatası) + genel benzerlik
    import difflib
    r = difflib.SequenceMatcher(None, a, b).ratio()
    return r >= 0.8 and b[:1] == a[:1] and b[-1:] == a[-1:]


_wh = None


def whisper(p):
    global _wh
    if _wh is None:
        from faster_whisper import WhisperModel
        _wh = WhisperModel("small.en", device="cpu", compute_type="int8")
    # av sürüm uyumsuzluğu yüzünden dosya değil 16 kHz numpy veriyoruz
    a = load(p)
    import scipy.signal as S
    a16 = S.resample_poly(a, 2, 3).astype("float32")
    segs, _ = _wh.transcribe(a16, word_timestamps=True, language="en")
    words = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    return " ".join(w[0] for w in words), words


def n_windows(frames):
    k = 1
    while WIN + (WIN - MOT) * (k - 1) < frames:
        k += 1
    return k


def main():
    job = os.path.abspath(sys.argv[1])
    only = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
    redo = {}
    if "--redo" in sys.argv:  # t1:2 -> t1 çekiminin 2. satırını yeniden üret
        for x in sys.argv[sys.argv.index("--redo") + 1].split(","):
            s, i = x.split(":"); redo.setdefault(s, set()).add(int(i))
    D = json.load(open(f"{job}/dialog.json"))
    W, H = D.get("w", 480), D.get("h", 832)
    for d in ("aud", "masks", "lines", "cues", "voices"):
        os.makedirs(f"{job}/{d}", exist_ok=True)

    # 1) karakter referans sesleri
    refs = {}
    for ch, v in D["voices"].items():
        if v.get("default"):
            refs[ch] = None
        elif v.get("ref"):
            refs[ch] = os.path.join(job, v["ref"])
        else:
            p = f"{job}/voices/{ch}_{v['kokoro']}.wav"
            if not os.path.exists(p):
                sh(KOKPY, f"{HERE}/voice_ref.py", v["kokoro"], p, str(v.get("speed", 1.0)))
            refs[ch] = p

    shots = [s for s in D["shots"] if not only or s["id"] in only]
    # 2) satır sesleri (eksik olanlar + --redo), whisper kontrolü, en fazla 3 deneme
    def line_path(s, i):
        return f"{job}/lines/{s['id']}_{i+1:02d}.wav"

    todo = {(s["id"], i) for s in shots for i, _ in enumerate(s["lines"])
            if not os.path.exists(line_path(s, i)) or i + 1 in redo.get(s["id"], ())}
    byid = {s["id"]: s for s in shots}
    for attempt in range(3):
        if not todo:
            break
        jobs = []
        for sid, i in sorted(todo, key=lambda x: (str(refs[byid[x[0]]["lines"][x[1]][0]]), x)):
            ch, text = byid[sid]["lines"][i][:2]
            v = D["voices"][ch]
            jobs.append({"text": text, "out": line_path(byid[sid], i), "ref": refs[ch],
                         "seed": 11 + 97 * attempt + 7 * i + sum(map(ord, sid)), "exaggeration": v.get("exaggeration", 0.5)})
        json.dump(jobs, open(f"{job}/lines/_jobs.json", "w"))
        sh(TTSPY, f"{HERE}/tts_lines.py", f"{job}/lines/_jobs.json")
        bad = set()
        for sid, i in todo:
            text = byid[sid]["lines"][i][1]
            heard, _ = whisper(line_path(byid[sid], i))
            ok = wer_ok(text, heard)
            print(f"  {sid}:{i+1} {'OK ' if ok else 'BAD'} | {text} | duydum: {heard}")
            if not ok:
                bad.add((sid, i))
        todo = bad
    if todo:
        print("UYARI: kontrolden geçmeyen satırlar (elle dinle / metni fonetik yaz):", sorted(todo))

    # 3) çekim başına zaman çizelgesi, iki konuşmacı izi, maske, Rhubarb ağız izi
    TL = json.load(open(f"{job}/timeline.json")) if os.path.exists(f"{job}/timeline.json") else {}
    talk = json.load(open(f"{job}/talk.json")) if os.path.exists(f"{job}/talk.json") else {"w": W, "h": H, "shots": []}
    talk["w"], talk["h"] = W, H
    for s in shots:
        spk = s.get("speakers") or list(dict.fromkeys(l[0] for l in s["lines"]))
        two = len(spk) > 1
        t = float(s.get("lead", 0.3))
        segs, entries = [], []
        for i, l in enumerate(s["lines"]):
            a = trim_silence(load(line_path(s, i)))
            _, words = whisper(line_path(s, i))
            segs.append((l[0], t, a))
            entries.append({"who": l[0], "text": l[1], "start": round(t, 3), "end": round(t + len(a) / SR, 3)})
            t += len(a) / SR + (l[2] if len(l) > 2 else 0.4)
        dur = t - (s["lines"][-1][2] if len(s["lines"][-1]) > 2 else 0.4) + float(s.get("tail", 0.7))
        frames = int(math.ceil(dur * FPS))
        frames += (4 - (frames - 1) % 4) % 4            # 4n+1
        k = n_windows(frames)
        if k > 1:  # pencere sınırını birkaç kareyle aşıyorsa sondaki sessizliği kısalt (GPU'da 1 pencere = ~15 dk)
            prev = WIN + (WIN - MOT) * (k - 2)
            if frames - prev <= 12 and entries[-1]["end"] + 0.25 <= prev / FPS:
                frames = prev
        cover = WIN + (WIN - MOT) * (n_windows(frames) - 1)
        n_all = int(math.ceil(cover / FPS * SR)) + SR // 2
        tracks = {c: np.zeros(n_all, "float32") for c in spk}
        for ch, st, a in segs:
            k = int(st * SR)
            tracks[ch][k:k + len(a)] += a
        mix = sum(tracks.values())[: int(frames / FPS * SR)]
        mix = mix / max(1e-6, np.abs(mix).max()) * 0.89
        sf.write(f"{job}/aud/{s['id']}_mix.wav", mix, SR)
        for j, c in enumerate(spk[:2]):
            sf.write(f"{job}/aud/{s['id']}_s{j+1}.wav", tracks[c], SR)
        if two:
            from PIL import Image
            boxes = s.get("boxes") or [[0, 0, s.get("split", 0.5), 1], [s.get("split", 0.5), 0, 1, 1]]
            for j, b in enumerate(boxes[:2]):
                m = np.zeros((H, W, 3), "uint8")
                m[int(b[1] * H):int(b[3] * H), int(b[0] * W):int(b[2] * W)] = 255
                Image.fromarray(m).save(f"{job}/masks/{s['id']}_m{j+1}.png")
        # Rhubarb: konuşmacı başına ağız şekli zaman çizelgesi (A-H, X) — Blender/2D ağız için
        for c in spk:
            cues = []
            for (ch, st, a), e in zip(segs, entries):
                if ch != c:
                    continue
                tmp = f"{job}/lines/_rh.wav"
                sf.write(tmp, a, SR)
                open(f"{job}/lines/_rh.txt", "w").write(e["text"])
                r = subprocess.run([RHUBARB, "-f", "json", "-r", "phonetic", "--dialogFile", f"{job}/lines/_rh.txt", tmp],
                                   capture_output=True, text=True)
                if r.returncode == 0:
                    cues += [{"start": round(st + q["start"], 3), "end": round(st + q["end"], 3), "shape": q["value"]}
                             for q in json.loads(r.stdout)["mouthCues"]]
            json.dump({"fps": FPS, "mouthCues": cues}, open(f"{job}/cues/{s['id']}_{c}.json", "w"))
        TL[s["id"]] = {"duration": round(frames / FPS, 3), "frames": frames, "speakers": spk, "lines": entries}
        sh_ = {"id": s["id"], "image": s["image"], "prompt": s["prompt"], "frames": frames, "seed": s.get("seed", 7),
               "mix": f"aud/{s['id']}_mix.wav", "spk1": f"aud/{s['id']}_s1.wav", "audio_scale": s.get("audio_scale", 1.0)}
        if two:
            sh_.update({"spk2": f"aud/{s['id']}_s2.wav", "mask1": f"masks/{s['id']}_m1.png", "mask2": f"masks/{s['id']}_m2.png"})
        talk["shots"] = [x for x in talk["shots"] if x["id"] != s["id"]] + [sh_]
        print(f"{s['id']}: {frames} kare ({frames/FPS:.1f} sn), {n_windows(frames)} pencere, konuşmacılar {spk}")
    order = [s["id"] for s in D["shots"]]
    talk["shots"].sort(key=lambda x: order.index(x["id"]) if x["id"] in order else 99)
    json.dump(TL, open(f"{job}/timeline.json", "w"), indent=1)
    json.dump(talk, open(f"{job}/talk.json", "w"), indent=1)
    tot = sum(n_windows(x["frames"]) for x in talk["shots"])
    print(f"talk.json hazır: {len(talk['shots'])} çekim, {tot} pencere (~{tot*15} dk GPU tahmini, 9070 XT Q4 6 adım)")


if __name__ == "__main__":
    main()
