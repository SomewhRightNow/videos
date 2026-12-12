# Reproduce the final 23-line VO set (deterministic seeds) into /dev/shm/mbvoh/final.
set -e; cd /home/user/Filmler/kanal1_anim/mbp_emirates; B=/dev/shm/mbvoh; F=$B/final; mkdir -p $B $F
PY=/home/user/.ttsvenv/bin/python; export HF_HOME=/dev/shm/hf
run() { mkdir -p $B/$1; VOJSON=$2 VOOUT=$B/$1 SEEDOFF=$3 $PY vo_h.py ${@:4} > $B/$1.log 2>&1; }
run s0 vo_lines_h.json 0 1 2 4 5 8 9 11 12 13 14 15 17 18 21
run s300 vo_lines_h2.json 300 3 6 10 16 23 24 25
run s700 vo_lines_h2.json 700 7 22
cp $B/s0/*.wav $F/; cp $B/s300/*.wav $F/; cp $B/s700/*.wav $F/; ls $F | wc -l
