#!/bin/bash
cd /home/user/Filmler/kanal4/nhfilm; for a in $@; do D=cek.py; case $a in g?|kg) D=ek3d.py;; esac; blender -b -P $D -- $a yap </dev/null 2>&1 | grep --line-buffered -E "Error|line [0-9]"; echo "OLDU $a $(date +%T)"; done
