cd /home/user/Filmler/kanal2/money/film
BAD="7 20 23 34 40 46 51 58 61 67"
for k in 1 2 3 4; do
  [ -z "$BAD" ] && break
  SEEDOFF=$((1000*k+37)) /home/user/.ttsvenv/bin/python logs/vo_turbo.py $BAD 2>&1 | grep -v -i "warn\|it/s\|Inference" | tail -2
  BAD=$(python3 logs/check_vo.py $BAD 2>/dev/null | grep "^BAD:" | sed 's/BAD: //; s/,/ /g; s/\b66\b//')
  echo "round $k bad: $BAD"
done
