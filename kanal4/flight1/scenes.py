S = {
 'a01': "Cutaway cross-section view of a modern twin-engine wide-body airliner flying at night above a dark ocean, the fuselage cut open like an architectural model: rows of sleeping passengers in a dimly lit cabin, and directly above the cabin ceiling behind the cockpit a tiny hidden compartment with two narrow bunks where one pilot in a white uniform shirt sleeps under a blanket, warm reading light, moonlight on clouds",
 'a02': "Close-up inside a tiny windowless aircraft crew rest bunk, a male airline pilot in his forties in a white uniform shirt asleep on his side under a grey blanket, privacy curtain half open, a small wall telephone handset and a reading lamp beside his head, low curved ceiling inches above him, soft warm light",
 'a03': "Airliner cockpit at night over the ocean, two pilots in white uniform shirts with epaulettes eating dinner from trays on their laps, the captain has pasta and the first officer has grilled chicken with rice, glowing instrument displays, dark sky with stars through the windshield, view from behind between the seats",
 'a04': "Four airline pilots, two captains with four stripes and two first officers with three stripes, walking together through a modern glass airport terminal at night pulling black flight cases, wearing dark uniforms and caps, reflections on polished floor, Singapore skyline lights outside",
 'a05': "Airline pilot in a briefing room studying a large screen showing a weather chart with jet stream wind arrows over the Pacific Ocean, holding a tablet, serious expression, night, cool blue screen light on his face",
 'a06': "Inside an airliner forward galley at night, a pilot in a white uniform shirt opening a small unmarked door in the wall that reveals a narrow steep staircase leading up into a hidden compartment above the ceiling, dim amber light",
 'a07': "Hidden cabin crew rest compartment above the rear passenger cabin of a wide-body airliner, a narrow corridor lined with eight stacked bunks with blue curtains, one flight attendant asleep, a ladder at the end, dim blue night lighting",
 'a08': "Airliner cockpit at dawn on approach to New York, Manhattan skyline glowing on the horizon in orange light, two pilots in the front seats and two more pilots sitting on jump seats behind them, all alert, view from the back of the cockpit",
 'a09': "Dark passenger cabin of a long-haul airliner in the middle of the night, passengers sleeping under blankets, window shades down, blue mood lighting, one passenger awake looking up at the ceiling",
 'a10': "Modern four-door wide-body twin-engine airliner in plain white livery taking off at sunrise over a harbour city with an opera house shaped like sails, golden light, long lens, heat haze",
 'a11': "High aerial view looking down from above and behind onto the top of a white twin-engine wide-body airliner flying over a vast moonlit sea of clouds at night, we see the roof of the fuselage, the top surfaces of both wings and the tail fin, red and green wingtip lights glowing, deep blue night, moonlight reflecting on the clouds below, vast and lonely",
 'a12': "Extreme close-up of a tired airline pilot's eyes in a dark cockpit, the glow of instrument displays reflected in his eyes, slight stubble, he rubs the bridge of his nose",
 'a13': "Close-up from above of two separate aluminium airline meal trays side by side on a small pull-out tray table, left tray penne pasta in tomato sauce, right tray grilled chicken breast on white rice, one fork and a folded napkin, only food and trays in frame, softly blurred amber glow of cockpit instrument lights in the far background, warm low night lighting, shallow depth of field",
 'a14': "Wide-body airliner at a gate of a modern tropical airport at night, jet bridge attached, ground crew in high-visibility vests loading cargo, fuel truck beside the wing, wet tarmac reflecting lights",
 'a15': "Airliner main landing gear touching down on a runway at sunrise, puff of white tyre smoke, motion blur, low angle from the runway edge, golden light",
 'a16': "A pilot in a white uniform shirt lying on his back in a narrow crew bunk, eyes open, both hands resting on his chest, a single grey interphone handset mounted in a cradle on the bunk wall beside his head, dim warm reading light, low ceiling, claustrophobic",
 'a17': "Inside a cramped windowless aircraft crew rest compartment, a female airline pilot in a white uniform shirt reclining in a single padded seat with an eye mask pushed up on her forehead, wide awake, checking her watch, low curved ceiling, dim warm light, curtain beside her",
}

# ---- 19.12 GPU (flight1hd): new stills for card replacements + motion prompts for Wan2.2 I2V-A14B ----
S.update({
 'n01': "Inside an airliner galley at night, a flight attendant in a dark uniform carefully places two different covered meal trays on a small counter, one labelled with a red sticker and one with a blue sticker, warm galley light, steam rising, realistic, shallow depth of field",
 'n02': "View from behind and below of an airline pilot in a white uniform shirt climbing a narrow steep staircase up into a dim hidden compartment above an airliner cabin ceiling, amber light from above, cramped space, realistic",
 'n03': "Inside a tiny windowless aircraft crew rest bunk, a pilot's hand pulling a dark privacy curtain closed, dim warm reading light, blanket and pillow visible, realistic close-up",
})
# M[k] = (motion prompt, frames). Start frame = img/<k>.jpg (1280x720). 81 frames = 5 s @16 fps.
M = {
 'a06': ("the pilot slowly pulls the small unmarked door fully open, revealing the narrow staircase behind it, the camera slowly pushes in toward the dark stairs, amber light spills out", 81),
 'a02': ("the sleeping pilot breathes slowly, the curtain sways very gently, the camera slowly pushes in, he stays asleep and still", 81),
 'a16': ("the pilot blinks slowly and turns his head toward the handset on the wall, the camera slowly pushes in, small natural movement", 81),
 'a17': ("she lowers her wrist after checking her watch, exhales and rests her head back against the seat, the camera slowly pushes in", 81),
 'a07': ("the camera slowly glides forward along the narrow corridor of bunks, the blue curtains move very slightly, the sleeping flight attendant stays still", 81),
 'a03': ("the two pilots keep eating slowly with small natural movements, the instrument displays glow, the camera slowly pushes in from behind", 81),
 'a13': ("thin steam rises from both meals, the camera slowly rotates above the two trays", 81),
 'a05': ("the pilot slowly looks from the tablet up to the weather screen, the wind arrows on the screen shift slightly, the camera slowly pushes in", 81),
 'a04': ("the four pilots walk toward the camera pulling their cases, the camera tracks backward at the same speed, reflections slide across the glass floor", 81),
 'a08': ("the orange dawn light slowly grows on the horizon, the pilots make small movements, the camera slowly moves forward toward the windscreen", 81),
 'a11': ("the airliner flies steadily forward over the moonlit clouds, the clouds drift slowly backward beneath it, the camera follows smoothly from above", 81),
 'a01': ("the camera very slowly glides sideways along the cut-open airliner, the cabin lights glow softly, the clouds and ocean below drift past", 81),
 'a09': ("the camera slowly dollies down the dark aisle, passengers stay asleep, the awake passenger slowly turns his head", 81),
 'n01': ("the flight attendant slides the two trays apart on the counter, steam rises, the camera slowly pushes in", 81),
 'n02': ("the pilot climbs two steps up the narrow staircase into the light, the camera slowly follows from below", 81),
 'n03': ("the hand slowly pulls the curtain closed and the light dims, the camera stays close", 81),
}
NEG = "face morphing, distorted face, extra fingers, extra limbs, two heads, duplicate person, new person appearing, phone in hands, text, watermark, logo, airline logo, flicker, sudden camera cut, landing gear down in flight"
