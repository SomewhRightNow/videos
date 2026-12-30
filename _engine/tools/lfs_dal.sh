#!/bin/bash
# dal.sh <dal> <eski-ref|-> <mesaj> <depo-yolu=dosya>... : tek commit'lik LFS dali (mp4 LFS, digerleri duz); calisma agacina dokunmaz
set -e; cd /home/user/Filmler; B=$1; E=$2; M=$3; shift 3; export GIT_INDEX_FILE=/dev/shm/k/idx.$$; rm -f $GIT_INDEX_FILE
[ "$E" = - ] || git read-tree $E
for x in "$@"; do y=${x%%=*}; f=${x#*=}
 if [[ $y == *.mp4 ]]; then o=$(sha256sum "$f" | cut -d' ' -f1); z=$(stat -c %s "$f"); d=.git/lfs/objects/${o:0:2}/${o:2:2}; mkdir -p $d; [ -f $d/$o ] || ln "$f" $d/$o 2>/dev/null || cp "$f" $d/$o; h=$(printf 'version https://git-lfs.github.com/spec/v1\noid sha256:%s\nsize %s\n' $o $z | git hash-object -w --no-filters --stdin); echo "$y $o $z"
 else h=$(git hash-object -w --no-filters "$f"); fi
 git update-index --add --cacheinfo 100644,$h,"$y"; done
t=$(git write-tree); c=$(printf '%s\n' "$M" | git commit-tree $t); git branch -f $B $c; rm -f $GIT_INDEX_FILE; echo "$B $c"
