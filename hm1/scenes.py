# hm1 WHAT IF #3 Haaland & Mbappé — YATAY 16:9. Facts: SENARYO.md. Style: style.txt (Pixar-like emotional 3D). Fictional 'what if' kit = all-white (Madrid-like, NO crest/logo).
# XQ_LESSONS prompt structure: identity block (same words every scene) + camera + light/palette + first frame + negatives.
HAAL = "a Pixar-style 3D caricature of Erling Haaland: very tall muscular Norwegian striker, long blond hair tied in a small bun, clean-shaven, intense blue eyes, strong jaw"
MBAP = "a Pixar-style 3D caricature of Kylian Mbappé: athletic French forward, shaved head, short dark stubble, wide bright smile, slim and fast-looking"
PEREZ = "a Pixar-style 3D caricature of Florentino Pérez: elderly Spanish club president, short white hair, glasses, dark suit and tie, calm smile"
CITY = "in a sky-blue football shirt with no crest and no logo"
PSG = "in a dark navy football shirt with no crest and no logo"
WHITE = "in a plain all-white football kit with no crest, no logo, no sponsor"
NOR = "in a plain red football shirt with no crest, no logo and no badge"
FRA = "in a plain dark blue football shirt with no crest, no logo and no badge"
W = "WIDE CINEMATIC 16:9 SHOT, 35mm lens,"
NEG = "no text, no letters, no logos, no crests, no watermark, no extra limbs, no duplicate faces"
S = {
 # cold open (flash-forward) — also the cover frame
 'h01': f"{W} low angle, {HAAL} {WHITE} and {MBAP} {WHITE} standing back to back celebrating with arms raised in a packed white stadium at night, confetti, golden floodlight haze, warm key light, cool rim light. {NEG}",
 'h02': f"{W} extreme close-up split composition: left half {HAAL} face lit by cold blue light, right half {MBAP} face lit by warm orange light, both looking at camera, both clearly stylised Pixar-style cartoon characters with big glossy cartoon eyes (not realistic, not shirtless, both wearing football shirts), dark background. {NEG}",
 # the clash
 'c01': f"{W} {HAAL} {CITY} smashing a powerful shot, ball distorting, grass spray, night stadium, motion energy. {NEG}",
 'c02': f"{W} {MBAP} {PSG} sprinting at full speed past a defender, wind lines, crowd blur, night stadium. {NEG}",
 'c04': f"{W} {HAAL} as an 18-year-old {NOR} celebrating with both hands raised, a blank glowing stadium scoreboard behind him with no letters and no numbers, young adult teammates aged 19 around him, youth tournament atmosphere. {NEG}",
 'c05': f"{W} {MBAP} {FRA} kneeling on the grass in a World Cup final at night, staring at a golden trophy in the distance that is not his, devastated sad face, eyes glistening, lips pressed together, no smile, rain of blue and white confetti, heartbreak. {NEG}",
 'c03': f"{W} a golden football resting on a pedestal under a single spotlight in a dark museum hall, dust in the light beam, NO people. {NEG}",
 # the plan
 'p01': f"{W} {PEREZ} in a luxurious wood-panelled office at night, holding up two plain all-white football shirts side by side, the shirts have no crest, no logo, no stripes and no text, a big window with a lit stadium outside. {NEG}",
 'p02': f"{W} close-up of an old man's hands placing two small player figurines side by side on a tactics board, warm desk lamp, NO face visible. {NEG}",
 'p03': f"{W} {MBAP} {PSG} signing a contract at a long table with flashing cameras, stadium lights behind, slight smile. {NEG}",
 'p04': f"{W} a heavy white stadium door slowly closing in a long corridor, warm light leaking through the gap, NO people. {NEG}",
 'p05': f"{W} {HAAL} {CITY} walking out of a tunnel into a sky-blue lit stadium, determined face, mist. {NEG}",
 'p06': f"{W} {MBAP} {WHITE} lifting his arms in front of a huge packed white stadium on his presentation day, fireworks, confetti. {NEG}",
 'p07': f"{W} {HAAL} {CITY} signing a thick contract with a golden pen, serious face, camera flashes. {NEG}",
 # what if (violet alternate universe)
 'w01': f"{W} {HAAL} {WHITE} and {MBAP} {WHITE} walking side by side out of a dark tunnel toward a blinding white stadium light, violet haze, alternate universe mood. {NEG}",
 'w02': f"{W} {MBAP} {WHITE} sprinting down the right wing with the ball, a defender falling behind, violet stadium light. {NEG}",
 'w03': f"{W} {HAAL} {WHITE} leaping high in mid-air and heading the ball toward the goal, the ball flying into the bulging net, an adult goalkeeper in a plain green kit diving and stretching, both his feet off the ground, no children, violet light streaks. {NEG}",
 'w04': f"{W} {HAAL} {WHITE} and {MBAP} {WHITE} celebrating together, chest bump, huge crowd behind, violet and gold confetti. {NEG}",
 'w05': f"{W} three adult defenders in plain solid red shirts with no logo, no crest, no badge and no stars, looking terrified, sweating, wide eyes, night stadium, comedic but cinematic. {NEG}",
 'w06': f"{W} a glittering trophy room overflowing with golden cups, two blank plain white T-shirts with no crest, no logo and no badge hanging side by side, violet glow, NO people. {NEG}",
 # would it work
 'x01': f"{W} top-down drone view of a football pitch with two glowing paths: one zig-zag fast blue path on the wing and one straight red path in the box, tactical board feel, NO people. {NEG}",
 'x02': f"{W} {HAAL} {WHITE} and {MBAP} {WHITE} both running for the same ball and almost colliding, comedic tension, violet light. {NEG}",
 # twist + reality
 'r01': f"{W} {HAAL} {CITY} and {MBAP} {WHITE} walking past each other in a stadium corridor, a glance over the shoulder, cold blue vs warm white light. {NEG}",
 'r02': f"{W} {PEREZ} standing alone at a window at night looking at a lit stadium, holding a phone, faint smile, rain on the glass. {NEG}",
 'e01': f"{W} {HAAL} {WHITE} and {MBAP} {WHITE} standing side by side seen from behind, looking at a huge empty stadium at golden sunset, epic mood. {NEG}",
}
M = {  # slow
 'c05': "confetti falls slowly, the player lowers his head, slow push-in",
# single motions only (GPU: no turbo, 20 steps, 1280x704 + --vae-tiling for faces)
 'h01': "confetti falls, both players slowly turn their heads toward each other and smile, slow push-in",
 'c01': "the striker follows through his shot, grass spray flies, slow camera push",
 'c02': "the forward sprints past the defender, camera tracks sideways",
 'p01': "the old man slowly raises the two shirts and looks at them, warm light flickers",
 'p04': "the heavy door slowly closes, the light gap narrows",
 'w01': "the two players walk forward toward the light, slow camera dolly back",
 'w03': "the striker heads the ball into the net, net bulges, slow motion",
 'w04': "the two players celebrate, confetti falls, camera orbits slightly",
 'r01': "the two players walk past each other, one glances back over his shoulder",
 'e01': "the two players stand still, sunset light shifts, slow push-in",
}

# GPU 06.12 (kullanıcı: 'video kalitelerini içine gömdüğüm şeylerden örnek al') -> _skills/XQ_LESSONS.md yapısı:
# [ton] + [kamera: lens, yükseklik, hareket] + [ışık/palet] + [TEK yavaş eylem, 'stays in place'] (+ negatif liste mot_anim.ps1'de).
M.update({
 'h01': "Epic triumphant mood. Low-angle 35mm shot, slow dolly-in. Golden floodlight haze, warm key light and cool rim light, confetti drifting through the light beams with soft lens flare. The two players in white stay in place with arms raised and slowly turn their heads toward each other with proud smiles",
 'c01': "Explosive powerful mood. Ground-level 35mm shot, grass in sharp foreground focus, shallow depth of field. Night floodlights with lens flare and floating dust. The striker follows through his shot, the ball blasts away, grass spray flies, slow camera push-in",
 'c02': "Fast energetic mood. Side tracking shot at hip height, 35mm lens, crowd behind in motion blur. The forward sprints at full speed and the camera tracks smoothly beside him, his face stays the same, the defender falls behind",
 'c05': "Heartbreaking mood. Low 35mm shot at grass level, rain and blue and white confetti falling, the golden trophy glowing out of focus in the distance. The kneeling player slowly lowers his head in sadness and stays in place, very slow push-in",
 'p01': "Calm scheming mood. 35mm medium shot, warm desk-lamp light against cool blue night window, wood panels, lit stadium outside. The old man slowly raises the two plain white shirts and looks at them with a calm smile, very slow push-in",
 'p04': "Quiet tense mood. Static 35mm shot in a dim corridor, dust floating in a warm light beam. The heavy white door slowly swings closed and the warm light gap narrows to a thin line, nobody appears",
 'w01': "Dreamlike alternate-universe mood. Low frontal 35mm shot, slow dolly back. Violet haze, blinding white light at the tunnel end, soft lens flare. The two players in white walk forward side by side at a calm steady pace, same faces",
 'w03': "Dramatic slow-motion mood. Low 35mm shot beside the goal, violet light streaks. The blond striker heads the ball, the ball flies into the net and the net bulges, the goalkeeper dives, slow motion",
 'w04': "Joyful euphoric mood. 35mm medium shot, very slow push-in. Violet and gold confetti falls through the stadium light. The two players hug and laugh and stay in place, the crowd behind cheers out of focus",
 'r01': "Cold tense mood. Static 35mm medium shot in a stadium corridor, cold blue light on the left, warm white light on the right. The two players walk slowly past each other and the blond player glances back over his shoulder, same faces",
 'e01': "Epic hopeful mood. 35mm wide shot from behind at eye level, very slow push-in. Golden sunset light flares across the empty stadium, warm haze and dust in the air. The two players stand still side by side looking at the stadium as the light slowly turns warmer",
})

# GPU 06.12: h02 split frame kept rendering a realistic shirtless Haaland -> two separate cartoon close-ups; cloud composes the split screen.
S.update({
 'h02a': f"{W} extreme close-up portrait of {HAAL} {CITY}, big glossy cartoon eyes, lit by cold blue light from the left, looking straight at camera, dark background. {NEG}",
 'h02b': f"{W} extreme close-up portrait of {MBAP} {PSG}, big glossy cartoon eyes, lit by warm orange light from the right, looking straight at camera, dark background. {NEG}",
})
