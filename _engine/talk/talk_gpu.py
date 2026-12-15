"""Konuşan karakter klipleri (InfiniteTalk, ComfyUI API) — PC GPU işçisi çalıştırır.

Kullanım:  python talk_gpu.py <iş_klasörü> [shot_id ...]
  iş_klasörü/talk.json  (bulutta _engine/talk/dialogue.py üretir)
  çıktı: iş_klasörü/out/talk/<shot>.mp4  (+ times.txt)
Ortam: COMFY=http://127.0.0.1:8188 (varsayılan), TALK_UNET (gguf adı), TALK_STEPS (6)
Sadece standart kütüphane (Windows embedded python ile de çalışır).

Grafik = ComfyUI resmi 'video_wan2_1_infinitetalk' şablonu, iki farkla:
  * WanInfiniteTalkToVideoPara (custom_nodes/srn_talk): iki konuşmacının TAM UZUNLUKTA iki izi paralel
    hizalanır -> gerçek karşılıklı diyalog (çekirdek düğüm 1. kişiyi bitirip 2.'yi başlatır).
  * Uzun çekim: 81 karelik pencereler, 9 kare hareket bağlamıyla zincir (previous_frames), bindirme kesilir.
"""
import json, os, sys, time, uuid, urllib.request, urllib.parse, mimetypes

COMFY = os.environ.get("COMFY", "http://127.0.0.1:8188")
UNET = os.environ.get("TALK_UNET", "wan2.1-i2v-14b-480p-Q4_K_M.gguf")
LORA = os.environ.get("TALK_LORA", "lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors")
TE = os.environ.get("TALK_TE", "umt5_xxl_fp8_e4m3fn_scaled.safetensors")
VAE = os.environ.get("TALK_VAE", "wan_2.1_vae.safetensors")
AENC = os.environ.get("TALK_AENC", "wav2vec2-chinese-base_fp16.safetensors")
PATCH_MULTI = "wan2.1_infiniteTalk_multi_fp16.safetensors"
PATCH_SINGLE = "wan2.1_infiniteTalk_single_fp16.safetensors"
STEPS = int(os.environ.get("TALK_STEPS", "6"))
WIN, MOT = 81, 9           # pencere uzunluğu (4n+1) ve hareket bağlamı
FPS = 25                   # InfiniteTalk ses özellikleri 25 fps'e göre


def _req(path, data=None, headers=None):
    r = urllib.request.Request(COMFY + path, data=data, headers=headers or {})
    with urllib.request.urlopen(r, timeout=600) as f:
        return json.loads(f.read() or b"{}")


def upload(path, sub="srn_talk"):
    """Dosyayı ComfyUI input/ klasörüne yükler, LoadImage/LoadAudio adını döndürür."""
    b = uuid.uuid4().hex
    name = os.path.basename(path)
    ctype = mimetypes.guess_type(name)[0] or "application/octet-stream"
    body = (f'--{b}\r\nContent-Disposition: form-data; name="image"; filename="{name}"\r\n'
            f'Content-Type: {ctype}\r\n\r\n').encode() + open(path, "rb").read() + \
           (f'\r\n--{b}\r\nContent-Disposition: form-data; name="subfolder"\r\n\r\n{sub}'
            f'\r\n--{b}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n--{b}--\r\n').encode()
    r = _req("/upload/image", body, {"Content-Type": f"multipart/form-data; boundary={b}"})
    return f'{r.get("subfolder")}/{r["name"]}' if r.get("subfolder") else r["name"]


def n_windows(frames):
    k = 1
    while WIN + (WIN - MOT) * (k - 1) < frames:
        k += 1
    return k


def build(shot, files, w, h, prefix):
    """API biçiminde grafik. files: yüklenmiş dosya adları."""
    g, nid = {}, [0]

    def add(cls, **inp):
        nid[0] += 1
        k = str(nid[0])
        g[k] = {"class_type": cls, "inputs": inp}
        return k

    two = bool(shot.get("spk2"))
    unet = add("UnetLoaderGGUF", unet_name=UNET)
    model = add("LoraLoaderModelOnly", model=[unet, 0], lora_name=LORA, strength_model=1.0)
    patch = add("ModelPatchLoader", name=PATCH_MULTI if two else PATCH_SINGLE)
    clip = add("CLIPLoader", clip_name=TE, type="wan", device="default")
    pos = add("CLIPTextEncode", clip=[clip, 0], text=shot["prompt"])
    neg = add("ConditioningZeroOut", conditioning=[pos, 0])
    vae = add("VAELoader", vae_name=VAE)
    aenc = add("AudioEncoderLoader", audio_encoder_name=AENC)
    img = add("LoadImage", image=files["image"])
    a1 = add("AudioEncoderEncode", audio_encoder=[aenc, 0], audio=[add("LoadAudio", audio=files["spk1"]), 0])
    if two:
        a2 = add("AudioEncoderEncode", audio_encoder=[aenc, 0], audio=[add("LoadAudio", audio=files["spk2"]), 0])
        m1 = add("LoadImageMask", image=files["mask1"], channel="red")
        m2 = add("LoadImageMask", image=files["mask2"], channel="red")
    sel = add("KSamplerSelect", sampler_name="euler")

    allimg = None
    for i in range(n_windows(shot["frames"])):
        t = dict(model=[model, 0], model_patch=[patch, 0], positive=[pos, 0], negative=[neg, 0], vae=[vae, 0],
                 width=w, height=h, length=WIN, start_image=[img, 0], audio_encoder_output_1=[a1, 0],
                 motion_frame_count=MOT, audio_scale=float(shot.get("audio_scale", 1.0)))
        if two:
            t.update({"mode": "two_speakers", "mode.audio_encoder_output_2": [a2, 0],
                      "mode.mask_1": [m1, 0], "mode.mask_2": [m2, 0]})
        else:
            t["mode"] = "single_speaker"
        if allimg:
            t["previous_frames"] = [allimg, 0]
        it = add("WanInfiniteTalkToVideoPara", **t)
        guide = add("CFGGuider", model=[it, 0], positive=[it, 1], negative=[it, 2], cfg=1.0)
        sig = add("BasicScheduler", model=[it, 0], scheduler="normal", steps=STEPS, denoise=1.0)
        noise = add("RandomNoise", noise_seed=int(shot.get("seed", 7)) + i)
        smp = add("SamplerCustomAdvanced", noise=[noise, 0], guider=[guide, 0], sampler=[sel, 0],
                  sigmas=[sig, 0], latent_image=[it, 3])
        dec = add("VAEDecode", samples=[smp, 0], vae=[vae, 0])
        if allimg is None:
            allimg = dec
        else:
            new = add("ImageFromBatch", image=[dec, 0], batch_index=MOT, length=4096)
            allimg = add("ImageBatch", image1=[allimg, 0], image2=[new, 0])
    final = add("ImageFromBatch", image=[allimg, 0], batch_index=0, length=int(shot["frames"]))
    vid = add("CreateVideo", images=[final, 0], fps=float(FPS), audio=[add("LoadAudio", audio=files["mix"]), 0])
    add("SaveVideo", video=[vid, 0], filename_prefix=prefix, format="mp4", codec="h264")
    return g


def run(job, ids):
    spec = json.load(open(os.path.join(job, "talk.json"), encoding="utf-8"))
    w, h = spec.get("w", 832), spec.get("h", 480)
    outd = os.path.join(job, "out", "talk")
    os.makedirs(outd, exist_ok=True)
    log = open(os.path.join(job, "out", "times.txt"), "a", encoding="utf-8")
    for shot in spec["shots"]:
        if ids and shot["id"] not in ids:
            continue
        t0 = time.time()
        files = {k: upload(os.path.join(job, shot[k])) for k in ("image", "spk1", "spk2", "mask1", "mask2", "mix") if shot.get(k)}
        prefix = f"srn_talk/{os.path.basename(os.path.abspath(job))}_{shot['id']}"
        g = build(shot, files, w, h, prefix)
        if os.environ.get("TALK_DRY"):
            json.dump(g, open(os.path.join(outd, shot["id"] + ".api.json"), "w"), indent=1)
        r = _req("/prompt", json.dumps({"prompt": g, "client_id": "srn"}).encode(), {"Content-Type": "application/json"})
        if "prompt_id" not in r:
            sys.exit(f"HATA {shot['id']}: {r}")
        pid = r["prompt_id"]
        print(shot["id"], "kuyrukta", pid, f"{n_windows(shot['frames'])} pencere", flush=True)
        while True:
            time.sleep(10)
            hst = _req(f"/history/{pid}").get(pid)
            if not hst:
                continue
            st = hst.get("status", {})
            if st.get("status_str") == "error":
                sys.exit(f"HATA {shot['id']}: {json.dumps(st)[:1500]}")
            if st.get("completed"):
                break
        for node in hst["outputs"].values():
            for v in node.get("images", []) + node.get("videos", []):
                q = urllib.parse.urlencode({"filename": v["filename"], "subfolder": v.get("subfolder", ""), "type": v.get("type", "output")})
                with urllib.request.urlopen(f"{COMFY}/view?{q}") as f, open(os.path.join(outd, shot["id"] + ".mp4"), "wb") as o:
                    o.write(f.read())
        dt = time.time() - t0
        print(shot["id"], f"bitti {dt/60:.1f} dk", flush=True)
        log.write(f"talk {shot['id']} {shot['frames']} kare {dt/60:.1f} dk\n"); log.flush()


if __name__ == "__main__":
    run(sys.argv[1], set(sys.argv[2:]))
