# dene.sh <ad> <saniyeler> : önizleme + yan yana
rm -f /dev/shm/sal/$1/*.jpg; EN=${EN:-540} ORN=${ORN:-8} BUL=${BUL:-0} blender -b /dev/shm/sal/sahne.blend --python cek.py -- /dev/shm/sal/$1 $2 2>&1 | grep --line-buffered "KARE\|rror"
python3 -c "
import glob;from PIL import Image
F=sorted(glob.glob('/dev/shm/sal/$1/*.jpg'));c=Image.new('RGB',(450*len(F),800))
for i,f in enumerate(F): c.paste(Image.open(f).resize((450,800)),(450*i,0))
c.save('/dev/shm/sal/$1.png')"
