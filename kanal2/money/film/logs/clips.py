# extract archive segments to 24 fps jpg frames: assets/prep/clips/<key>/f_00001.jpg
import subprocess, pathlib, sys
P = pathlib.Path(__file__).resolve().parent.parent
SRC = P / "assets" / "clips_src"
CLIPS = {
    "dollars":  ("gov.frb.stlouis.fr-36-f.mpeg", 11.0, 3.6),
    "treasury": ("1933-03-20_Money_Stream_Flow_From_Treasury.mp4", 13.0, 8),
    "goldpour": ("gov.frb.stlouis.fr-36-f.mpeg", 72.6, 1.3),
    "vaultdoor": ("Usingthe1947.mp4", 149.5, 7.5),
    "papernote": ("gov.usmint.money.story.mpeg", 307.0, 4),
    "loan":     ("Usingthe1947.mp4", 222.0, 10),
    "teller":   ("WhatIsMo1947.mp4", 528.0, 8),
    "ledger":   ("Usingthe1947.mp4", 68.0, 9),
    "cashmachines": ("gov.frb.stlouis.fr-36-f.mpeg", 208.0, 6.5),
    "computers": ("gov.frb.stlouis.fr-36-f.mpeg", 352.0, 6),
    "bankrun":  ("1933-03-09_President_Roosevelts_Emergency_Bank_Bill.mp4", 56.5, 6),
    "nomoney":  ("1933-03-09_President_Roosevelts_Emergency_Bank_Bill.mp4", 30.0, 3),
    "shred":    ("gov.frb.stlouis.fr-36-f.mpeg", 278.0, 3.5),
    "counting": ("gov.frb.stlouis.fr-36-f.mpeg", 282.5, 4),
}
only = sys.argv[1:]
for k, (f, ss, d) in CLIPS.items():
    if only and k not in only:
        continue
    out = P / "assets" / "prep" / "clips" / k
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("f_*.jpg"):
        old.unlink()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", str(SRC / f), "-t", str(d),
                    "-vf", "yadif,scale=1280:960,setsar=1,fps=24", "-q:v", "3", str(out / "f_%05d.jpg")], check=True)
    n = len(list(out.glob("f_*.jpg")))
    # strip of 8 frames for review
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out / "f_%05d.jpg"), "-vf", f"select='not(mod(n\\,{max(1, n // 8)}))',scale=200:-1,tile=8x1",
                    "-frames:v", "1", f"/tmp/claude-0/s/785881050587/scratchpad/clip_{k}.jpg"], check=True)
    print(k, n)
