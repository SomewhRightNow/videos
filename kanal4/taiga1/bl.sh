#!/bin/bash
# bl.sh <betik.py> [arg...] : Blender'i sessiz calistir, yalniz onemli satirlar
f=$1; shift; BLENDER_USER_RESOURCES=/dev/shm/film12/bl nice -n 5 blender -b --python $f -- "$@" 2>&1 | grep -vE "^(Info|Read|Fra|Saved|Time|Blender|[0-9:]+ .*(INFO|WARNING))|^$|Sample|glTF"
