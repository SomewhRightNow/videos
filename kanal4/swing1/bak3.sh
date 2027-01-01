# bak2.sh <klasör> <en> "cam:sn,sn ..." : hızlı bakış, yan yana -> /dev/shm/sal/m.png
cd /home/user/Filmler/kanal4/swing1; D=/dev/shm/sal/$1; rm -rf $D; n=0; for c in $3; do n=$((n+1)); FPS=24 ORN=${ORN:-4} BUL=0 EN=$2 CEK=${c%%:*} blender -b /dev/shm/sal/sahne.blend --python cek3.py -- $D/$n ${c##*:} 2>&1 | grep -a "rror:\|rror in\|line "; done
python3 -c "
import glob;from PIL import Image
F=sorted(glob.glob('$D/*/*.jpg'));w=max(300,min(620,2700//max(1,len(F))));c=Image.new('RGB',(w*len(F),w*16//9))
for i,f in enumerate(F): c.paste(Image.open(f).resize((w,w*16//9)),(w*i,0))
c.save('/dev/shm/sal/m.png');print(len(F))"
