# 'The Gold Boots' — wordless 25 s vertical short, SHORT-SHOT method (ref X @thecreativesys cat bed, 12.12).
# Every shot <= 1.5 s, every shot has camera motion, faces change expression inside the shot.
# k: (keyframe prompt, motion prompt, frames(4n+1 @16fps), end_key or None for first-last-frame)
KID = ("a 10-year-old boy with short curly black hair, round face, light freckles, big brown eyes, "
       "wearing an oversized plain red football shirt with a white number 7 and no logo, black shorts, white socks")
MOM = "a woman in her thirties with long straight auburn hair, soft green cardigan, warm smile"
CAT = "a fat grey tabby cat with a white chest"
NEG = ("duplicate person, clone, same face twice, extra limbs, extra fingers, two balls, floating ball, deformed hands, "
       "text, letters, logo, watermark, confetti, morphing face, face change, blurry")
S = {
 's01': (f"close-up of {KID} pressing his nose against a sports shop window at night, eyes wide with wonder, warm shop light on his face",
         "camera slowly pushes in on the boy's face, his eyes widen and his mouth opens in amazement", 17, None),
 's02': ("a pair of shiny gold football boots on a glowing display stand inside a shop window, sparkles, spotlight, a white price tag with dollar signs",
         "camera orbits slowly around the gold boots, light glints travel across the gold", 17, None),
 's03': (f"medium shot of {KID} outside the shop window, his face falls as he reads the price tag, cold blue street light",
         "the boy's excited smile slowly drops into a sad pout, camera gently pulls back", 17, None),
 's04': (f"close-up from above of {KID} shaking a pink piggy bank over his bed, only three coins fall out",
         "fast push-in, three coins tumble onto the blanket and bounce once", 17, None),
 's05': (f"{MOM} peeking through a half-open bedroom door, watching with a gentle knowing smile, warm hallway light",
         "camera slowly dollies toward her, she smiles softly and raises one eyebrow", 17, None),
 's06': (f"{KID} at a kitchen table with a birthday cake, a big wrapped gift box in front of him, {MOM} beside him, morning light",
         "camera pushes in fast as the boy rips the wrapping paper open", 21, None),
 's07': (f"extreme close-up of {KID} gasping, mouth wide open, eyes huge, gold light reflected on his face from an open box",
         "his eyes grow huge and his mouth opens wide in shock and joy, gold light flickers on his face", 17, None),
 's08': (f"{KID} hugging {MOM} tightly in the kitchen, a gold boot in one hand",
         "handheld camera, the boy jumps into his mother's arms and she laughs", 21, None),
 's09': (f"low angle on wet green grass of a small local football pitch on a grey rainy morning, {KID}'s feet in shiny gold boots stepping onto the grass, puddles",
         "low tracking camera follows the gold boots stepping proudly onto the wet grass, water splashes", 17, None),
 's10': (f"{KID} running with a football on a wet grassy pitch, rain, wearing shiny gold boots, determined face, other kids in blue shirts behind",
         "tracking camera runs alongside the boy, he dribbles the ball forward", 21, None),
 's11': (f"{KID} slipping on wet grass, legs flying up, ball rolling away, shiny gold boots in the air, rain",
         "the boy's gold boots slide out from under him and he falls backwards onto the grass, splash of water", 21, None),
 's12': ("two kids in plain blue football shirts laughing and pointing, rainy football pitch, one with blond hair, one with a shaved head and glasses",
         "the two kids laugh and point, camera whip-pans toward them", 17, None),
 's13': (f"{KID} sitting alone on a wooden bench at half-time, soaked, holding a muddy gold boot, head down, rain",
         "camera slowly pushes in, the boy sighs and his shoulders drop", 17, None),
 's14': ("close-up of an old worn pair of black football boots wrapped in silver tape, sticking out of a sports bag on a bench, a single soft ray of light",
         "camera slowly pushes in on the old taped boots, a ray of light moves across them", 17, None),
 's15': (f"close-up of {KID}'s face looking down at the old boots, a slow determined smile forming, rain drops on his cheeks",
         "the boy's sad face slowly turns into a determined smile", 17, None),
 's16': (f"close-up of hands quickly tying the laces of old black football boots wrapped in silver tape, wet grass",
         "fast hands pull the laces tight and tie a knot", 17, None),
 's17': (f"{KID} sprinting with the ball past a defender in a plain blue shirt on a wet pitch, wearing old taped black boots, rain spray",
         "low tracking camera, the boy cuts past the defender, water sprays from his boots", 21, None),
 's18': (f"low angle close-up of {KID}'s old taped black boot striking a football, droplets frozen in the air around the ball, time frozen",
         "time is frozen, rain drops hang still in the air, only the camera slowly arcs around the boot touching the ball", 17, None),
 's19': ("a football hitting the back of a wet goal net, spray of water from the net, a goalkeeper in a plain yellow shirt diving too late",
         "the ball smashes into the net and the net bulges, water sprays", 17, None),
 's20': (f"{KID} sliding on his knees on the wet grass in celebration, arms wide, joyful scream, teammates in red running in behind",
         "the boy slides on his knees toward the camera, water spraying, camera pulls back fast", 21, None),
 's21': (f"{MOM} on the sideline under an umbrella jumping and cheering, rain",
         "she jumps and cheers, umbrella shaking, camera handheld", 17, None),
 's22': (f"evening, a cozy bedroom, the old taped black boots hanging proudly on a hook above the bed, warm lamp light",
         "camera slowly pans up to the old boots on the hook", 17, None),
 's23': (f"the shiny gold football boot box on the bedroom floor with the lid open, {CAT} curled up asleep inside it on the tissue paper, the gold boots tossed beside the box",
         "camera slowly pushes in, the cat stretches, yawns and snuggles deeper into the box", 21, None),
 's24': (f"{KID} in pyjamas in the doorway looking at the cat in the gold boot box, shrugging and laughing",
         "the boy shrugs, laughs and shakes his head, camera holds", 17, None),
}
ORDER = list(S)
