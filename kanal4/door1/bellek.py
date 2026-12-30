# bellek.py : bellek kapisi. Ayni anda cok is baslayip cekirdek tarafindan oldurulmesin (30.12: 20 is OOM ile oldu).
import fcntl,time,threading,subprocess
def bos(): return int([l for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0].split()[1])/1048576
def calistir(cmd,gb,isinma=20,**k):
    """gb kadar bos bellek olana dek bekler, isi baslatir, bellegi dolana dek (isinma sn) kapiyi tutar; bitince returncode/stdout/stderr"""
    while True:                                                  # kilit bellek beklerken TUTULMAZ: buyuk is kucuk isleri durdurmasin
        f=open('/dev/shm/k/kapi.kilit','w'); fcntl.flock(f,fcntl.LOCK_EX)
        if bos()>=gb: break
        f.close(); time.sleep(2)
    p=subprocess.Popen(cmd,**k); threading.Timer(isinma,f.close).start(); o,e=p.communicate(); return subprocess.CompletedProcess(cmd,p.returncode,o,e)
