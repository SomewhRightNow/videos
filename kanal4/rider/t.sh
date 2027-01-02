#!/bin/bash
# t.sh: iki hızlı deneme karesi -> /dev/shm/swing2/k.jpg
cd /home/user/Filmler/kanal4/rider; rm -rf /dev/shm/swing2/e1 /dev/shm/swing2/e2; export ORN=4
DOL="(-.75,1.0,1.35);11" bash r.sh e1 600 600 8.5 "-.65,1.55,.95;.0,-.05,.50;48" "35,30,7" "2,-5,20"; DOL="(1.0,1.2,1.3);13" bash r.sh e2 600 600 8.5 "1.35,.75,.75;.0,-.15,.48;50" "60,30,7" "2,0,-42"
cd /dev/shm/swing2; python3 yan.py k.jpg e1/*.jpg e2/*.jpg
