# tbf1 "Transfers That Would Break Football" — VERTICAL 9:16 Short, countdown #8 -> #1 (idea: X @433 2132072435688275983 carousel, 13.12;
# their graphics are NOT used — own 3D caricatures, plain kits in the new club's colours, real ESPN crests overlaid in the edit).
# XQ_LESSONS structure: tone + identity block + kit + single pose + camera + light/palette + negatives. Real players = clearly drawn caricatures.
V = "VERTICAL 9:16 PORTRAIT SHOT, 50mm lens, slightly low camera, medium shot from the waist up, one single player centred,"
ONE = "only one person in the frame, the crowd behind is a soft colourful blur of bokeh lights"
NEG = "no text, no letters, no numbers, no logos, no crests, no sponsor, no watermark, no extra limbs, no duplicate person, no second face"
PLAIN = "no crest, no logo, no sponsor and no text"
YAMAL = "a Pixar-style 3D caricature of Lamine Yamal: slim Spanish teenage winger, curly dark brown hair, light brown skin, faint thin moustache, boyish face, big confident grin"
HAAL = "a Pixar-style 3D caricature of Erling Haaland: very tall muscular Norwegian striker, long blond hair tied in a small bun, clean-shaven, intense blue eyes, strong jaw"
ALVA = "a Pixar-style 3D caricature of Julián Álvarez: Argentine striker, short dark brown hair, clean-shaven boyish face, slim build, cheerful smile"
OLISE = "a Pixar-style 3D caricature of Michael Olise: slim French winger, dark skin, long thin dreadlocks tied back, calm cool expression"
VINI = "a Pixar-style 3D caricature of Vinícius Júnior: slim Brazilian winger, dark skin, short black hair, thin moustache and small goatee, huge joyful grin"
NEY = "a Pixar-style 3D caricature of Neymar: Brazilian forward, short bleached-blond curly hair, thin beard, tattooed forearms, playful cheeky grin"
CUBA = "a Pixar-style 3D caricature of Pau Cubarsí: tall slim Spanish teenage centre-back, short dark brown hair, clean-shaven youthful face, calm smile"
PAZ = "a Pixar-style 3D caricature of Nico Paz: slim young attacking midfielder, shoulder-length wavy light-brown hair held by a thin black headband, clean-shaven"
K_PSG = f"wearing a dark navy football shirt with one wide red vertical band down the centre edged by thin white lines, {PLAIN}"
K_RMA = f"wearing a plain all-white football shirt, {PLAIN}"
K_BAR = "wearing a completely unbranded football shirt with vertical blue and deep garnet-red stripes and a blank chest, no crest, no badge, no swoosh, no brand mark, no sponsor and no text"
K_MCI = f"wearing a plain sky-blue football shirt, {PLAIN}"
K_MIA = f"wearing a plain soft pink football shirt with black trim, {PLAIN}"
K_LIV = f"wearing a plain deep red football shirt, {PLAIN}"
K_PSG2 = "wearing a completely unbranded dark navy football shirt with one wide red vertical band down the centre and a blank chest, no crest, no badge, no brand mark, no sponsor and no text"
K_MUN = f"wearing a plain bright red football shirt with a white collar, {PLAIN}"
S = {
 't8': f"Proud new-signing mood. {V} {PAZ} {K_MUN}, arms crossed, chin up, small smile, red stadium floodlights and warm haze, {ONE}. {NEG}",
 't7': f"Playful party mood. {V} {NEY} {K_MIA}, both hands making a heart shape over his chest, cheeky grin, pink and teal night lights, palm-tree silhouettes far behind, {ONE}. {NEG}",
 't6': f"Electric joyful mood. {V} {ALVA} {K_BAR}, pointing one finger up to the sky, mouth open in celebration, blue and garnet stadium lights, {ONE}. {NEG}",
 't5': f"Cool confident mood. {V} {OLISE} {K_PSG2}, one finger raised to his lips in a calm shush gesture, navy and red night lights, Paris stadium glow, {ONE}. {NEG}",
 't4': f"Calm determined mood. {V} {CUBA} {K_LIV}, clapping his hands above his head toward the crowd, deep red floodlights and drifting mist, {ONE}. {NEG}",
 't3': f"Triumphant epic mood. {V} {HAAL} {K_RMA}, both fists clenched at his chest, roaring with joy, bright white floodlights with golden haze, {ONE}. {NEG}",
 't2': f"Shocking bold mood. {V} {VINI} {K_MCI}, dancing with one arm raised and a huge grin, sky-blue stadium lights and soft blue haze, {ONE}. {NEG}",
 't1': f"Unthinkable dramatic mood. {V} {YAMAL} {K_PSG}, arms spread wide open, confident grin, navy and red Paris night lights, Eiffel Tower silhouette glowing far behind, {ONE}. {NEG}",
}
M = {
 't8': "Proud calm mood. Slow camera push-in. The player keeps his arms crossed and slowly lifts his chin with a growing smile, he stays in place",
 't7': "Playful mood. Slow camera push-in. The player keeps the heart-shaped hands on his chest and gives a cheeky wink and grin, he stays in place",
 't6': "Joyful mood. Slow camera push-in. The player keeps pointing up to the sky and shouts happily, he stays in place",
 't5': "Cool calm mood. Slow camera push-in. The player holds the finger at his lips and slowly turns his eyes to the camera, he stays in place",
 't4': "Determined mood. Slow camera push-in. The player claps his hands slowly above his head and nods, he stays in place",
 't3': "Epic mood. Slow camera push-in. The player roars with joy and shakes his clenched fists, he stays in place",
 't2': "Bold happy mood. Slow camera push-in. The player sways his raised arm side to side with a huge grin, he stays in place",
 't1': "Dramatic mood. Slow camera push-in. The player keeps his arms spread wide and slowly breaks into a confident grin, he stays in place",
}

# 13.12 likeness pass: t8 t6 t5 t4 t2 t1 = img2img from Wikimedia CC photos (i2i.py, kit repainted), crests pasted (crest_on.py) -> out/img/<k>_cr.png
CREST = ", the club crest on the shirt stays sharp and unchanged"
M.update({
 't8': "Proud calm mood. Slow camera push-in. The player slowly lifts his chin and breaks into a proud smile, he stays in place" + CREST,
 't7': "Playful mood. Slow camera push-in. The player keeps the heart-shaped hands on his chest and gives a cheeky wink and grin, he stays in place" + CREST,
 't6': "Joyful mood. Slow camera push-in. The player nods happily and laughs, he stays in place" + CREST,
 't5': "Cool calm mood. Slow camera push-in. The player slowly raises his eyebrows and gives a small confident smirk, he stays in place" + CREST,
 't4': "Determined mood. Slow camera push-in. The player slowly nods and gives a small confident smile, he stays in place" + CREST,
 't3': "Epic mood. Slow camera push-in. The player roars with joy and shakes his clenched fists, he stays in place" + CREST,
 't2': "Bold happy mood. Slow camera push-in. The player laughs with a huge grin and sways his shoulders, he stays in place" + CREST,
 't1': "Dramatic mood. Slow camera push-in. The player slowly breaks into a confident grin and lifts his chin, he stays in place" + CREST,
})
