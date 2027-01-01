#!/bin/bash
# ciz.sh i/n : butun sahneler, isci payi
while read a t; do ISCI=$1 TH=2 SPP=5 EN=720 nice -n 5 blender -b --python /home/user/Filmler/kanal4/gun01/sahne.py -- $a $t 2>&1 | grep -a "BITTI\|Error"; done <<L
c2 2.3
p1 2.42
p0 2.06
c3 2.8
p2 2.13
c1 1.77
L
echo HEPSI $1
