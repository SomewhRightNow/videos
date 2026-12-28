cd /home/user/Filmler/live/pas8; W=/dev/shm/pas8
python3 build.py coverseg
(python3 build.py seg A 7,6,5,4; echo A1 $?) & (python3 build.py seg A 3,2,1; echo A2 $?) & (python3 build.py seg B 8,7,6,5; echo B1 $?) & (python3 build.py seg B 4,3,2,1; echo B2 $?) & wait
for v in A B; do
  r="7 6 5 4 3 2 1"; [ $v = B ] && r="8 $r"; echo "file '$W/seg_cover.mp4'" > $W/l_$v.txt
  for k in $r; do for f in $W/seg_${v}_${k}_*.mp4; do echo "file '$f'" >> $W/l_$v.txt; done; done
  D=$(python3 build.py dur | python3 -c "import sys,ast; print('%.3f'%ast.literal_eval(sys.stdin.read())['$v'])"); FO=$(python3 -c "print($D-1.5)")
  ffmpeg -y -v error -ss 120.23 -t $D -i /home/user/Filmler/_music/cand/Clash_Defiant.mp3 -af "afade=t=in:d=0.04,afade=t=out:st=$FO:d=1.5" -ar 48000 $W/a_$v.wav
  I=$(ffmpeg -i $W/a_$v.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | grep -o "\-[0-9.]*"); G=$(python3 -c "print(-14-($I))")
  ffmpeg -y -v error -f concat -safe 0 -i $W/l_$v.txt -i $W/a_$v.wav -map 0:v -map 1:a -c:v copy -af "volume=${G}dB,alimiter=limit=0.82:level=false,aresample=48000" -c:a aac -b:a 320k -t $D -movflags +faststart $W/out_$v.mp4; echo $v $D gain $G; done
echo BITTI
