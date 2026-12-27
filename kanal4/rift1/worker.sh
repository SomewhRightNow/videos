#!/bin/bash
# one render worker: takes the next free scene (lock dir), several workers can run side by side
export PYTHONPATH=/dev/shm/nb NUMBA_CACHE_DIR=/dev/shm/nbc NUMBA_NUM_THREADS=${NT:-2} MALLOC_ARENA_MAX=2 OPENBLAS_NUM_THREADS=1; cd "$(dirname "$0")"; mkdir -p /dev/shm/rift/lock
for x in $1; do n=${x%%:*}; d=${x##*:}; [ -f /dev/shm/rift/src/b_$n.mp4 ] && continue; mkdir /dev/shm/rift/lock/$n 2>/dev/null || continue
  nice -n 6 python3 scenes.py render $n $d 2>&1 | tail -2; [ -f /dev/shm/rift/src/b_$n.mp4 ] || rmdir /dev/shm/rift/lock/$n; done; echo WORKER_DONE
