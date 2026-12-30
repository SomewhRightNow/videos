# tasi.sh ad.. : incelenen yeni cekimi (s ya da d:ad) kalici yere tasir (eskisinin ustune)
for a in "$@"; do case $a in d:*) mv /dev/shm/door/sd/${a#d:}.mp4 /home/user/door_tmp/sd/;; *) mv /dev/shm/door/s/$a.mp4 /home/user/door_tmp/s/;; esac; echo $a >> /home/user/door_tmp/yeni.txt; done; df -h / | tail -1
