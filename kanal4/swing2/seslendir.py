import sys; A=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'/home/user/Filmler/_engine/voice'); from zonos import oku
t="If you were on a swing at the Burj Khalifa, at what height would you close your eyes?"
for s in map(int,A): oku(t,'Wyatt',f'/dev/shm/swing2/ses/v{s}.wav',16.,seed=s); print('OK',s,flush=True)
