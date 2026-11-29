#!/bin/bash
# FLUX.1-schnell illustrations for Soulé 36' (Roma 3-0 Monza). Own images; clip only as reference for the sequence.
M=/home/user/models/flux; S="Stylised digital illustration, clean vector-like art style, vivid colours, packed stadium at night under floodlights, crowd in dark red and yellow, single football, blank advertising boards, no text, no logos, no numbers"
P[1]="A footballer in a dark burgundy red shirt with orange-yellow trim and burgundy shorts dribbling the ball forward on the right wing, chased by defenders in all-white kits, wide high broadcast angle. $S"
P[2]="A footballer in a dark burgundy red kit cutting inside with the ball at the right edge of the penalty area, defenders in white kits backing off, goalkeeper in a bright yellow kit waiting in goal in the distance. $S"
P[3]="Dramatic low angle: a footballer in a dark burgundy red kit strikes the ball with his left foot from outside the penalty box, the ball curling with a glowing yellow light trail towards the far top corner, goalkeeper in a bright yellow kit diving at full stretch. $S"
P[4]="Close-up of the football bulging the back of the net in the top corner, goalkeeper in a bright yellow kit lying on the grass, net ripples, sparks of light. $S"
P[5]="Footballers in dark burgundy red kits celebrating a goal, one sliding on his knees with arms spread wide, teammates running to hug him, ecstatic crowd behind, light flares. $S"
for i in 1 2 3 4 5; do
  [ -f img/$i.png ] && continue
  $HOME_BIN/sd-cli --diffusion-model $M/flux1-schnell-Q4_0.gguf --vae $M/ae.safetensors --clip_l $M/clip_l-Q8_0.gguf --t5xxl $M/t5xxl-Q4_0.gguf \
    --cfg-scale 1.0 --sampling-method euler --steps 4 -W 576 -H 1024 -t 4 --seed $((100+i)) -o img/$i.png -p "${P[$i]}" > logs/gen_$i.log 2>&1
  echo "done $i $(date +%H:%M)"
done
