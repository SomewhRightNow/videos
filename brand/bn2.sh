#!/bin/bash
cd /home/user/Filmler/brand
P="Ultra wide panoramic illustration of a huge football stadium at golden sunset seen from the pitch, a full colourful crowd in the stands, floodlights glowing, a few balloons and confetti in the pink sky. In the middle of the image at mid height, on the left side a caricature of Lionel Messi with a brown beard in a blue and dark red striped football shirt number 10, on the right side a caricature of Cristiano Ronaldo with short dark styled hair in a pure white football shirt number 7, both shown from the waist up facing each other with confident smiles, a football floating between them, the centre between them left fairly empty. Hand-drawn 2D animation still in the style of a modern indie animated short film: bold clean black ink outlines, flat cel-shaded colours, limited pastel palette of dusty pink, cobalt blue and warm cream, subtle risograph paper grain, expressive caricature proportions with large hands and exaggerated facial features, simple graphic shapes, cinematic widescreen composition, dramatic directional light with warm highlights and cool shadows, very expressive faces, no text, no letters, no logos, no watermark, no signature"
for s in 4 8; do
/home/user/sdcpp/build/bin/sd-cli --diffusion-model /home/user/models/zimg/zimage-Q4_K.gguf --vae /home/user/models/flux/ae.safetensors --llm /home/user/models/zimg/qwen3-4b-Q4_K_M.gguf -t 4 -p "$P" -W 1344 -H 768 --steps 8 --cfg-scale 1.0 --seed $s -o bn2_$s.png > bn2_$s.log 2>&1
echo done $s $(date +%H:%M)
done
echo BNDONE
