#!/bin/bash
# full-res render queue; resumable. W H spp
cd /home/user/Filmler/kanal4/iron1/bl
r(){ TH=${TH:-3} nice -n 8 blender -b -P iron.py -- $1 /dev/shm/iron/bl/$1 1280 720 10 $2 $3 $4 > /dev/shm/iron/bl/$1.log 2>&1; echo "$1 $(ls /dev/shm/iron/bl/$1 | wc -l) $(date +%T)" >> /dev/shm/iron/bl/queue.log; }
r heat 0 301 2; r melt 0 203 2; r magnet 22 118 1; r cold 0 121 2; r boil 0 121 1; r nucleus 20 131 1; r lattice 0 151 2; r blood 0 141 1
echo ALL_DONE >> /dev/shm/iron/bl/queue.log
