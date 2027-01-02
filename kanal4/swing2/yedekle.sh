#!/bin/bash
# yedekle.sh : biten kareleri diske kopyalar (disk 80 MB altına inmez)
cd /home/user/Filmler/kanal4/swing2
while [ ! -e /dev/shm/swing2/dur ]; do for f in $(find /dev/shm/swing2/son -name '*.jpg' -mmin +1 | sort); do b=yedek/son/$(basename $f); [ -e $b ] && continue; [ $(df --output=avail -m / | tail -1) -gt 80 ] && cp $f $b; done; sleep 120; done
