# pv.sh ciktiadi ad:sure ... : prova + ayri cikti + bitis isareti
O=$1; shift; rm -f /dev/shm/door/k/$O.png; cd /home/user/Filmler/kanal4/door1; mkdir -p /dev/shm/door/pvk; sed "s#/dev/shm/door/k/pr.png#/dev/shm/door/k/$O.png#" prova.sh > /dev/shm/door/pvk/$O.sh; bash /dev/shm/door/pvk/$O.sh "$@" > /dev/shm/door/k/$O.txt 2>&1; echo TAMAM >> /dev/shm/door/k/$O.txt
