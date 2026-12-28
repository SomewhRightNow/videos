# leke.py : silüetten kopan tek tuk nokta pikselleri siler (yalniz 3D sahne kareleri, 720p, bgr uint8). sil(kare) -> kare
import ctypes,numpy as np
C=ctypes.CDLL('/dev/shm/ball/splat5.so'); fp=ctypes.POINTER(ctypes.c_float); up=ctypes.POINTER(ctypes.c_ubyte); C.leke.restype=ctypes.c_int; _b={}
def sil(k,esik=26,az=1,tur=3):
    H,W=k.shape[:2]; b=_b.setdefault((H,W),np.ones((H,W),np.uint8)); x=np.ascontiguousarray(k,np.float32).copy(); sil.n=C.leke(x.ctypes.data_as(fp),b.ctypes.data_as(up),H,W,ctypes.c_float(esik),az,tur); return x.astype(np.uint8)
