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
ffmpeg -v error -y -i out/money_2560.mp4 -c copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 -movflags +faststart out/money_final_1440p.mp4 && rm out/money_2560.mp4
python3 $S/burn_captions.py --project . --srt-only --out out/captions_en.srt
ffmpeg -v error -y -i out/money_final_1440p.mp4 -vf scale=1920:1080 -c:v libx264 -preset fast -crf 21 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart out/money_izle_1080p.mp4
python3 /home/user/Filmler/_refs/ffmpeg-skill/scripts/check.py out/money_final_1440p.mp4 --platform youtube
echo ALLDONE
