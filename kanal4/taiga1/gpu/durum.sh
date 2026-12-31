#!/bin/bash
# durum.sh (bulut, arka planda): 45 sn'de bir PC'nin gonderdigi mp4'leri alir, bulutun bitirdiklerini/cizdiklerini taiga1-durum dalina yazar
S=/dev/shm/taiga/s; SD=/dev/shm/taiga/sd; Y=/home/user/taiga_tmp; R=$Y/gpu/depo; T=$Y/gpu/durum; mkdir -p $SD $Y/s $Y/sd; touch $Y/gpu/yeniden.txt $Y/gpu/alinan.txt $Y/gpu/koru.txt
while [ ! -e /dev/shm/taiga/durum_dur ]; do
  if git -C $R fetch -q origin +gpu-taiga1:refs/remotes/origin/gpu-taiga1 2>/dev/null; then
    git -C $R ls-tree -r origin/gpu-taiga1 | awk '$4 ~ /\.mp4$/ {print $3,$4}' | while read h f; do grep -q "$h" $Y/gpu/alinan.txt && continue; grep -qx "$f" $Y/gpu/koru.txt && { echo "$h $f" >> $Y/gpu/alinan.txt; echo "KORUNDU $f"; continue; }; git -C $R show origin/gpu-taiga1:$f > $Y/gpu/al.tmp && mv $Y/gpu/al.tmp $Y/$f && cp $Y/$f /dev/shm/taiga/$f.al && mv /dev/shm/taiga/$f.al /dev/shm/taiga/$f && echo "$h $f" >> $Y/gpu/alinan.txt && rmdir /dev/shm/taiga/${f%.mp4}.kilit.pc 2>/dev/null; echo "ALINDI $f"; done
    n=$(git -C $R show origin/gpu-taiga1:pc.txt 2>/dev/null | tr -d '\r\n '); for k in $S/*.kilit $SD/*.kilit; do [ -e $k/pc ] && [ "$k" != "/dev/shm/taiga/$n.kilit" ] && rm -f $k/pc && rmdir $k; done; [ -n "$n" ] && [ "$n" != "-" ] && [ ! -e /dev/shm/taiga/$n.mp4 ] && mkdir /dev/shm/taiga/$n.kilit 2>/dev/null && touch /dev/shm/taiga/$n.kilit/pc
  fi
  (cd /dev/shm/taiga; ls s/*.mp4 sd/*.mp4 2>/dev/null | grep -v tmp | sed 's/\.mp4$//') > $T/biten.txt; (cd /dev/shm/taiga; for k in s/*.kilit sd/*.kilit; do [ -d $k ] && [ ! -e $k/pc ] && echo ${k%.kilit}; done) > $T/simdi.txt; cp $Y/gpu/yeniden.txt $T/yeniden.txt
  if [ -n "$(git -C $T status --porcelain)" ]; then git -C $T add -A && git -C $T commit -q --amend -m durum && git -C $T push -q -f origin HEAD:taiga1-durum || echo "durum gonderilemedi"; fi
  sleep 45
done
