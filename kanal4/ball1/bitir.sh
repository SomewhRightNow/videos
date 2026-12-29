#!/bin/bash
# bitir.sh parca | mux | denet [video] : film parcalari (2'ser), ses birlestirme, paralel teslim denetimleri
D=/home/user/Filmler/kanal4/ball1; T=/home/user/Filmler/_engine/tools; O=/dev/shm/ball/cikti; V=${2:-$O/ball1.mp4}; N=8; cd $D; mkdir -p $O
case $1 in
 parca) rm -f /dev/shm/ball/f/p*.mp4; seq 0 $((N-1)) | xargs -P2 -I{} sh -c "python3 film.py parca {} $N > /dev/shm/ball/f/p{}.log 2>&1 || echo HATA parca {}"; ls /dev/shm/ball/f/p?.mp4 | wc -l;;
 mux) python3 film.py birlestir $N && ffmpeg -y -v error -i /dev/shm/ball/f/v.mp4 -i /dev/shm/ball/mix_k2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -ac 2 -movflags +faststart -t $(python3 -c 'from kurgu import SON;print(SON)') $V && ls -la $V;;
 denet) P=${3:-youtube}
  python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py $V --platform $P > $O/check.txt 2>&1 &
  python3 $T/motion_audit.py $V > $O/motion.txt 2>&1 &
  ffmpeg -v info -i $V -vf "scale=640:-2,blackdetect=d=0.25:pix_th=0.06,freezedetect=n=0.0008:d=1.2" -an -f null - 2>&1 | grep -E "black_start|freeze_" > $O/black.txt &
  wait; tail -20 $O/check.txt; echo --- hareket; cat $O/motion.txt; echo --- siyah/donuk; cat $O/black.txt; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of csv=p=0 $V;;
esac
