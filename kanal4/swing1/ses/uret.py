import sys; sys.argv=['x']; sys.path.insert(0,'/home/user/Filmler/_engine/voice'); from zonos import oku
T={'a':"You're on a swing. On the Eiffel Tower. And it won't stop going higher.",'b':"What if the Eiffel Tower had a swing... and every time, it went higher?"}
for v in('Rupert','Wyatt','Jett'):
    for k,t in T.items(): oku(t,v,f'/dev/shm/ses/e/{k}_{v}.wav',16.)
