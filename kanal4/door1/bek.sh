# bek.sh n sn : onay.log'da n satira ulasana ya da sure dolana dek bekler, ozet basar
B=$(date +%s); while [ $(( $(date +%s) - B )) -lt $2 ]; do [ $(cat /dev/shm/k/onay.log | wc -l) -ge $1 ] && break; sleep 3; done; date -u +%H:%M; cat /dev/shm/k/onay.log | tr '\n' ';'; echo; cat /dev/shm/k/pw[A-F].log 2>/dev/null | tr '\n' ';'; echo; free -m | sed -n 2p; dmesg | grep -c "Killed process"
