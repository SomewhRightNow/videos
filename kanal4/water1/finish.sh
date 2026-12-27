#!/bin/bash
# voice polish + mix + mux + all delivery checks in parallel. usage: finish.sh  (after film.py full render and sfx.py)
B=/dev/shm/water1/L; O=/dev/shm/water1/out; mkdir -p $O; V=$O/water1.mp4; T=/home/user/Filmler/_engine/tools; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $B/ov.mp4)
[ -f $B/room.wav ] || python3 - <<'PY'
import numpy as np, soundfile as sf
sr=48000; n=int(.32*sr); r=np.random.default_rng(4); x=r.standard_normal(n)*np.exp(-np.arange(n)/(.055*sr)); x[:int(.004*sr)]=0
F=np.fft.rfft(x); fr=np.fft.rfftfreq(n,1/sr); F*=1/(1+(fr/5200)**2)/(1+(180/np.maximum(fr,1))**2); x=np.fft.irfft(F,n); x/=np.sqrt((x**2).sum()); sf.write('/dev/shm/water1/L/room.wav',x.astype(np.float32)*.9,sr)
PY
if [ -z "$SKIPMIX" ]; then
ffmpeg -y -v error -i $B/vo_full.wav -i $B/room.wav -filter_complex "[0:a]highpass=f=70,equalizer=f=190:t=q:w=1:g=1.8,equalizer=f=3400:t=q:w=1.2:g=-1.5,equalizer=f=10500:t=q:w=.8:g=1.5,acompressor=threshold=-22dB:ratio=2.5:attack=12:release=140:makeup=1.6,asplit[d][w];[w][1:a]afir=dry=0:wet=1,volume=-19dB[r];[d][r]amix=inputs=2:normalize=0:duration=first[o]" -map "[o]" -ar 48000 $B/vo_pol.wav || exit 1
python3 $T/vo_mix.py --vo $B/vo_pol.wav --music $B/bed.wav --dur $D --out $B/mix14.wav --gap ${GAP:-14} || exit 2
fi
ffmpeg -y -v error -i $B/ov.mp4 -i $B/mix14.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -ac 2 -movflags +faststart -t $D $V || exit 1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py $V --platform youtube > $O/check.txt 2>&1 &
python3 $T/motion_audit.py $V > $O/motion.txt 2>&1 &
ffmpeg -v info -i $V -vf "scale=640:-2,blackdetect=d=0.25:pix_th=0.06,freezedetect=n=0.0008:d=1.2" -an -f null - 2>&1 | grep -E "black_start|freeze_" > $O/black.txt &
wait
tail -24 $O/check.txt; echo ---; cat $O/motion.txt; echo --- black/freeze; cat $O/black.txt; ls -la $V | awk '{print $5}'; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 $V
