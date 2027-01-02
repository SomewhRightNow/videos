import sys; sys.argv=['x']; sys.path.insert(0,'/home/user/Filmler/_engine/voice'); from zonos import oku
t="You're on a swing on the Eiffel Tower. At what height do you close your eyes?"
for s in(7,21): oku(t,'Wyatt',f'/dev/shm/ses/e/c{s}_Wyatt.wav',16.,seed=s)
