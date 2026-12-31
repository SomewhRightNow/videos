#!/bin/bash
# indir.sh : plandaki Mixkit klipleri (Mixkit Free License) 720p -> /dev/shm/taiga/mk/v
mkdir -p /dev/shm/taiga/mk/v; cd /dev/shm/taiga/mk/v
for i in $(python3 -c "import sys;sys.path.insert(0,'/home/user/Filmler/kanal4/taiga1');from plan import cekim;print(*sorted({str(c['ad']) for c in cekim() if c['tur']!='s'}))"); do [ -s $i.mp4 ] || echo $i; done | xargs -P 6 -I{} curl -s -f -m 60 -o {}.mp4 https://assets.mixkit.co/videos/{}/{}-720.mp4
ls | wc -l; du -sh .
