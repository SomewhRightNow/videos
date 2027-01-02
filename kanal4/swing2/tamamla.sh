#!/bin/bash
# tamamla.sh : ilk tur bitince eksik kareleri bitene kadar çizer
until grep -q HEPSI /dev/shm/swing2/son.log; do sleep 15; done
for i in 1 2 3 4; do [ $(ls /dev/shm/swing2/son | wc -l) -ge 900 ] && break; bash /home/user/Filmler/kanal4/swing2/ciz2.sh son 1440 >> /dev/shm/swing2/son_ek.log 2>&1; done; echo TAMAM $(ls /dev/shm/swing2/son | wc -l) > /dev/shm/swing2/tamam.txt
