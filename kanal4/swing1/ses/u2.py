import sys; sys.argv=['x']; sys.path.insert(0,'/home/user/Filmler/_engine/voice'); from zonos import oku
t="If you were on a swing on the Eiffel Tower, at what height would you close your eyes?"
for s in(7,21): oku(t,'Wyatt',f'/dev/shm/ses/e/d{s}_Wyatt.wav',16.,seed=s)
