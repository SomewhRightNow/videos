#!/bin/bash
# Push a project's media (img/, clips/, mot/*.avi) to branch media-<proj> (orphan, force) so another account can continue.
# Usage: bash _sync/media_push.sh <proj>      Fetch on the other side: bash _sync/media_pull.sh <proj>
set -e; P=$1; SRC=/home/user/Filmler/$P; T=$(mktemp -d)
cd $T && git init -q && git checkout -q --orphan media-$P
for d in img clips mot up; do [ -d $SRC/$d ] && mkdir -p $d && cp -r $SRC/$d/. $d/; done
rm -f mot/*.log; git add -A && git -c user.name=srn -c user.email=srn@users.noreply.github.com commit -qm "media $P $(date -u +%FT%TZ)"
git remote add origin $(git -C /home/user/Filmler remote get-url origin) && git push -qf origin media-$P && echo "pushed media-$P"; rm -rf $T
