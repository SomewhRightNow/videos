# bek.sh cikti sn : isaret gelene kadar en cok sn bekle
for i in $(seq 1 $2); do grep -q TAMAM /dev/shm/door/k/$1.txt 2>/dev/null && break; sleep 1; done; cat /dev/shm/door/k/$1.txt
