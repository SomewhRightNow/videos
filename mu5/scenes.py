# mu5 "Man United, how did it come to this?" VERTICAL 9:16 Short (+16:9 later). Style: style_pixar.txt (emotional 3D, one visual metaphor:
# glowing red CRACKS spread across the old stadium like the X ref (cracks -> flowers); ending depends on Man Utd v Coventry 05.12 15:00 UTC:
# WIN -> cracks fill with golden light (e_win), LOSS/DRAW -> rain on the cracked wall (e_loss).
# Facts (2+ sources): ESPN standings 05.12 = 19th, 8 pts after 13; Pochettino: 0-4 at Liverpool, 0-4 v Brentford, 2-1 loss at Newcastle (ESPN results,
# TimesLive/BusinessDay, The Star/Reuters); 'worst start of any United manager in about a century' (The Nightly, SoccerNews/LiveScore). NOT used: '49 minutes' (single source).
KID = "a small 8-year-old boy with messy brown hair, freckles and big brown eyes, wearing an oversized plain red football shirt with no crest and no text and a red-and-white knitted scarf"
POCH = "a caricature of Mauricio Pochettino, Argentine football manager in his fifties with short grey hair, tanned face and neat grey stubble, wearing a dark navy coat"
V = "VERTICAL 9:16 SHOT, subject centred, space above and below."
S = {
 's01': f"{V} {KID} sitting alone on the steps of a huge empty old red-brick football stadium at night, holding a glowing phone in both hands, its light on his worried face, floodlights off, mist",
 's02': f"{V} extreme close-up of {KID}'s face lit by a phone screen, eyes wide and glassy, lower lip trembling, red reflections in his eyes",
 's03': f"{V} a giant old red-brick stadium wall at night with thin glowing red CRACKS spreading across the bricks like veins of lava, embers floating, NO people, no text",
 's04': f"{V} {POCH} standing at the touchline in heavy rain at night, both hands on his head, stunned expression, blurred red stadium lights behind",
 's05': f"{V} a dusty glass trophy cabinet in a dark museum room, many golden cups and trophies inside slowly losing their shine, one small warm spotlight, cobwebs, NO people, no text",
 's06': f"{V} {KID} walking up to the cracked glowing red brick wall at night and gently pressing his small hand against a crack, red light glowing through his fingers, from behind",
 'e_win': f"{V} {KID} with arms raised in joy in front of the old red-brick stadium wall whose cracks are now filling with warm GOLDEN light, golden sparks rising, fireworks, warm dawn sky",
 'e_loss': f"{V} {KID} seen from behind standing in the rain in front of the cracked old red-brick stadium wall, red scarf soaked, red cracks dimming, cold blue night, puddles reflecting",
}
M = {
 's01': "the boy slowly lowers the phone and looks up at the dark stadium, gentle mist drifts, subtle camera push-in",
 's03': "the glowing red cracks slowly spread and branch across the bricks, embers drift upward, slow camera tilt up",
 's04': "rain falls steadily, the man slowly drags his hands down his face, slight camera push-in",
 's06': "the boy's hand presses on the wall and the red glow pulses under his fingers, slow push-in",
 'e_win': "golden light floods through the cracks, sparks rise, the boy jumps with joy, slow camera tilt up",
 'e_loss': "rain falls, the red glow in the cracks slowly fades, the boy lowers his head, slow pull-back",
}
# v2 (05.12, SENARYO_v2.md): phone scenes with a plain GREEN screen -> cloud composites the REAL ESPN table / result notifications.
GS = "the phone screen faces the camera and is completely flat solid bright pure green (#00FF00 chroma key green screen), no interface, no text, no icons"
S.update({
 'p01': f"{V} over-the-shoulder close-up of {KID}'s small hands holding a smartphone upright in front of him, {GS}, the screen fills the centre of the frame, his thumb resting at the bottom edge of the phone, blurred empty red stadium seats and floodlights behind, night",
 'p02': f"{V} {KID} sitting on stone steps at night holding a smartphone towards the camera, {GS}, he flinches with a worried face, behind him a huge old red-brick stadium wall with one thin glowing red crack",
 'p03': f"{V} {KID} standing in front of a cracked glowing red-brick stadium wall at dusk, holding a smartphone in both hands at chest height towards the camera, {GS}, anxious hopeful face, biting his lip",
})
M['p02'] = "the boy flinches as the phone vibrates, behind him a glowing red crack slowly spreads across the brick wall, the green phone screen stays still and flat, slow push-in"
M['e_win'] = "the boy keeps both arms raised and smiles warmly, standing still on the ground, warm golden light slowly flows through the cracks in the wall behind him, a few golden sparks drift gently upward, no jumping, very slow camera push-in"
# REVIZYON 1 (05.12): Ronaldo rumour scenes. Caricature (clearly drawn), 2022 look.
CR = "a caricature of Cristiano Ronaldo, Portuguese football star aged 37, athletic and lean (not fat), short dark hair styled up, sharp jawline, clean-shaven, tanned skin, intense dark eyes, wearing a plain dark hooded jacket with no logos"
S.update({
 'r01': f"{V} {CR} walking away from the open gate of a huge old red-brick football stadium at night, half-turned looking back over his shoulder with a cold serious face, one thin glowing red crack opening in the brick wall behind him, wet ground reflecting floodlights, mist",
 'r02': f"{V} close-up of a Pixar-style 3D cartoon caricature version of {CR}, with an oversized head, big glossy cartoon eyes and exaggerated stylised features, clearly an animated character and not a photo, sitting in a dark television interview studio, one warm key light on his face, sad hurt expression with eyebrows raised in the middle and lips pressed together, eyes looking down and slightly off camera, blurred studio lights behind",
})
M['r01'] = "the man slowly walks away from the stadium gate and looks back over his shoulder, behind him the glowing red crack slowly spreads across the brick wall, he stays the same person, very slow camera push-in"
M['r02'] = "the man sits still and slowly lowers his eyes, a subtle tightening of his jaw, the studio lights glow softly, very slow camera push-in"
