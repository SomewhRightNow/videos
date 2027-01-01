# hizlica.sh "kamera:an kamera:an ..." -> /dev/shm/sal/h.png
cd /home/user/Filmler/kanal4/swing1; rm -rf /dev/shm/sal/h; mkdir -p /dev/shm/sal/h
for q in $1; do CEK=${q%%:*} T0=$(python3 -c "print(float('${q##*:}'.split(',')[0])-1)") ORN=4 EN=${2:-360} BUL=${BUL:-0} blender -b /dev/shm/sal/sahne.blend --python cek.py -- /dev/shm/sal/h/${q%%:*} ${q##*:} 2>&1 | grep -a "rror:"; done
python3 -c "
import glob;from PIL import Image
F=sorted(glob.glob('/dev/shm/sal/h/*/*.jpg'));c=Image.new('RGB',(450*len(F),800))
for i,f in enumerate(F): c.paste(Image.open(f).resize((450,800)),(450*i,0))
c.save('/dev/shm/sal/h.png');print(F)"
