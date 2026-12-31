#!/bin/bash
cd /home/user/Filmler/kanal4/nhfilm; for a in $@; do blender -b -P cek.py -- $a yap 2>&1 | grep -E "KARE|Error|line [0-9]"; done; echo HAT_BITTI $@
