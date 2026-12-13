#!/bin/bash
# l*.wav (Chatterbox Turbo) -> a*.wav: trim leading/trailing silence, atempo 1.08
cd "$(dirname "$0")"
for f in vo/l*.wav; do
  b=$(basename $f); o=vo/a${b#l}
  ffmpeg -y -v error -i $f -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,atempo=1.08" $o
done
echo prep ok
