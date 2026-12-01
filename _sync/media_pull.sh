#!/bin/bash
# Bring a project's media from branch media-<proj> into /home/user/Filmler/<proj>/ (does not overwrite newer local files)
set -e; P=$1; T=$(mktemp -d)
git clone -q --depth 1 -b media-$P $(git -C /home/user/Filmler remote get-url origin) $T && cp -rn $T/. /home/user/Filmler/$P/ && rm -rf $T /home/user/Filmler/$P/.git && echo "pulled media-$P"
