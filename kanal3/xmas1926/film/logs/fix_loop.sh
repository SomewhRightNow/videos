#!/bin/bash
# regenerate bad lines with new seeds until whisper passes (max 4 tries)
cd /home/user/Filmler/kanal3/xmas1926/film
todo="$*"
for off in 1000 2000 3000 4000; do
  [ -z "$todo" ] && break
  echo "== try SEEDOFF=$off lines: $todo"
  SEEDOFF=$off HF_HOME=/dev/shm/hf HF_XET_CACHE=/dev/shm/hf/xet /home/user/.ttsvenv/bin/python logs/vo_turbo.py $todo > /dev/shm/fix_$off.log 2>&1
  HF_HOME=/dev/shm/hf python3 logs/vo_check.py $todo 2>&1 | grep -v -i "warning" | grep -E "^[0-9]{2} |^BAD"
  todo=$(HF_HOME=/dev/shm/hf python3 logs/vo_check.py $todo 2>/dev/null | grep "^BAD" | cut -c5-)
done
echo "LEFT: $todo"
