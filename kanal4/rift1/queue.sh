#!/bin/bash
# renders every own 3D scene; two workers; skips what exists. usage: queue.sh "name:sec name:sec ..."
export PYTHONPATH=/dev/shm/nb NUMBA_CACHE_DIR=/dev/shm/nbc NUMBA_NUM_THREADS=${NT:-2}; cd "$(dirname "$0")"; mkdir -p /dev/shm/rift/src
echo "$1" | tr ' ' '\n' | xargs -P ${J:-2} -I{} sh -c 'n=${0%%:*}; d=${0##*:}; [ -f /dev/shm/rift/src/b_$n.mp4 ] || nice -n 5 python3 scenes.py render $n $d 2>&1 | tail -2' {}
echo QUEUE_DONE
