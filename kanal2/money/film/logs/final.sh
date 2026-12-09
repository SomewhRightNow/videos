set -e
cd /home/user/Filmler/kanal2/money/film
S=/root/.claude/skills/cinematic-film/scripts
while pgrep -x blender >/dev/null; do sleep 20; done
ls assets/prep/clips/gold3d | wc -l
python3 $S/render.py --project . --cues
python3 $S/build_sfx.py --project .
python3 $S/mix_soundtrack.py --project . --music audio/score.mp3 --music-db -4 --sfx-db -4 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4 --lufs -14
rm -rf out/chunks
python3 $S/render.py --project . --size 2560x1440 --out out/money_2560.mp4 --audio audio/mix.m4a --workers 4 --crf 16
echo DONE
