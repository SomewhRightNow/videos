#!/bin/bash
# kur.sh : konteyner yeniden baslayinca door1 ortamini /dev/shm'ye geri kurar (~1-2 dk)
P=/home/user/Filmler/kanal4/door1; D=/dev/shm/door; mkdir -p $D/k $D/ph $D/hr $D/muz $D/cikti $D/s $D/sd $D/p $D/pd /dev/shm/k /dev/shm/su_hd; cd $P
gcc -w -O3 -march=native -ffast-math -fopenmp -shared -fPIC su.c -o $D/su2.so -lm; gcc -w -O3 -march=native -fopenmp -shared -fPIC ../ball1/splat.c -o $D/splat.so -lm; cp $D/splat.so $D/splat5.so; gcc -Ofast -march=native -fopenmp -shared -fPIC hizli.c -o $D/hizli2.so -lm
mkdir -p $D/mk; ln -sfn /home/user/door_tmp/ham/mk/v $D/mk/v; ln -sfn /home/user/door_tmp/yazi $D/yazi; ln -sfn /home/user/door_tmp/kv $D/kv
cp /home/user/door_tmp/ek/poster.png /home/user/door_tmp/ek/post_dikey.png $D/k/ 2>/dev/null; cp /home/user/door_tmp/ek/kurgu.json /home/user/door_tmp/ek/zaman.json $D/
bash /home/user/Filmler/setup_film12.sh insan >/dev/null 2>&1 &
python3 ../../_engine/tools/polyhaven.py $D/ph $(cat $P/varlik.txt) > $D/ph.log 2>&1 &
# gercek deniz klipleri (Mixkit Free License)
(cd /dev/shm/su_hd; tr ' ' '\n' < $P/deniz_klip.txt | xargs -P 8 -I{} sh -c '[ -s {}.mp4 ] || curl -sf -m 90 -A "Mozilla/5.0" -o {}.mp4 https://assets.mixkit.co/videos/{}/{}-720.mp4 || echo yok {}') &
wait
python3 heli_boya.py >/dev/null 2>&1; python3 ../../_engine/tools/polyhaven.py $D/ph tex:knitted_fleece tex:denim_fabric_06 >/dev/null 2>&1      # helikopter boyasi + bekci kumaslari
cp toplu.sh bak.sh onay.py bek.sh tasi.sh /dev/shm/k/; chmod +x /dev/shm/k/*.sh
[ -s $D/kisi.blend ] || cp /home/user/door_tmp/ek/kisi.blend $D/ 2>/dev/null
echo KURULDU $(ls $D/ph | wc -l) varlik $(ls /dev/shm/su_hd | wc -l) klip
