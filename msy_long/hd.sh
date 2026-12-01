#!/bin/bash
# HD pass (user 01.12 'başlar bulanık'): ESRGAN animevideov3 x4 on all stills (-> up/) and on raw Wan clip frames (-> clips HD), then re-render.
cd /home/user/Filmler/msy_long; PY=/home/user/.ttsvenv/bin/python; E=/home/user/models/esrgan/upscale.py; L=logs/hd.log; echo start $(date +%H:%M) > $L
rm -rf /tmp/claude-0/st && mkdir -p /tmp/claude-0/st up && cp img/*.png /tmp/claude-0/st/
$PY $E /tmp/claude-0/st /tmp/claude-0/st_out 2970 1708 >> $L 2>&1
i=0; for f in $(ls /tmp/claude-0/st/*.png | sort); do i=$((i+1)); k=$(basename $f .png); mv /tmp/claude-0/st_out/$(printf 'f_%04d.png' $i) up/$k.png; done; echo stills $(date +%H:%M) >> $L
for k in $(ls -d clips/*/ | xargs -n1 basename); do
  T=/tmp/claude-0/c_$k; rm -rf $T ${T}_o; mkdir -p $T
  tr=""; [ $k = s25 ] && tr="trim=end_frame=26,setpts=PTS-STARTPTS,"
  ffmpeg -v error -y -i mot/$k.avi -vf "${tr}null" $T/f_%04d.png
  $PY $E $T ${T}_o 1484 854 >> $L 2>&1
  mkdir -p clips_hd/$k; rm -f clips_hd/$k/*.png
  ffmpeg -v error -y -framerate 16 -i ${T}_o/f_%04d.png -vf "minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" clips_hd/$k/f_%03d.png
  rm -rf $T ${T}_o; echo clip $k $(ls clips_hd/$k | wc -l) $(date +%H:%M) >> $L
done
mv clips clips_sd && mv clips_hd clips
for i in 0 1 2 3; do python3 film.py part $i 4 >> logs/film.log 2>&1 & done; wait
python3 film.py concat 4 en >> logs/film.log 2>&1
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py "out/Messi Yamal - The Baby Messi Bathed.mp4" --platform youtube >> logs/film.log 2>&1
echo HDDONE $(date +%H:%M) >> $L
