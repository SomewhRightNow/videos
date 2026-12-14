# THE JANITOR — 30 s VERTICAL 9:16 (1440x2560). Original fiction. Style = ../../wif2/style_3d.txt (cinematic 3D animated film).
# Prompt structure (XQ_LESSONS): mood + IDENTITY block (same every scene) + camera + light/palette + first frame + negatives.
JAN = ("the old janitor: a thin 70-year-old man with short white hair, a neat short white beard, kind tired blue eyes, deep smile lines, "
       "wearing a faded grey janitor overall with rolled sleeves over a white t-shirt")
MAN = ("the manager: an arrogant 45-year-old man with slicked-back black hair, a thin black moustache, a sharp navy suit, white shirt and a red tie, "
       "clearly younger and darker-haired than the janitor")
INT = ("the intern: a 23-year-old woman with dark curly hair in a messy bun, round glasses, a beige cardigan over a white blouse and a blue lanyard ID badge")
V = "VERTICAL 9:16 PORTRAIT FRAME, subject centred, cinematic composition."
NEG = "no text, no readable letters, no logos, no watermark, no duplicate person, only one janitor in the frame"
TOWER = "a huge modern glass skyscraper lobby with a marble floor, tall windows and cold morning light"
S = {
 's01': f"{V} low angle from the marble floor: {JAN} mopping alone in {TOWER}, many businesspeople in dark suits striding past him without looking, he is small in the frame, reflections in the wet floor, lonely mood. {NEG}",
 's02': f"{V} {MAN} standing tall pointing down at his own shiny black shoe with a smug sneer, while {JAN} kneels in front of him wiping the shoe with a cloth, office workers in the background watching, {TOWER}. {NEG}",
 's03': f"{V} extreme close-up of the face of {JAN}, eyes lowered, quiet humiliation, a single soft rim light, blurred lobby behind. {NEG}",
 's04': f"{V} warm morning light: {INT} smiling and handing a paper coffee cup to {JAN} who looks surprised, both standing by his cleaning cart in {TOWER}, gentle kind moment. {NEG}",
 's05': f"{V} medium close-up: {JAN} holding the paper coffee cup with both hands, a small grateful smile, steam rising, warm golden light. {NEG}",
 's06': f"{V} a long dark wooden boardroom table seen from the end, twelve executives in suits sitting and waiting, tall city windows behind, the head chair at the far end is empty, tense mood, cool light. {NEG}",
 's07': f"{V} {JAN} walking calmly through the open boardroom double doors still holding his mop, seen from inside the room, executives turning their heads in shock, dramatic backlight from the corridor. {NEG}",
 's08': f"{V} {JAN} sitting at the head of the long boardroom table in the big leather chair, the mop leaning against the chair, calm powerful expression, hands folded, executives on both sides staring at him, low angle, golden light from the window. {NEG}",
 's09': f"{V} close-up of {MAN} sitting at the boardroom table, face pale, eyes wide in shock, sweat on his forehead, cool blue light. {NEG}",
 's10': f"{V} an old framed black and white photograph on a dark office wall showing a young man with dark hair and the same kind eyes standing proudly in front of a tiny workshop garage, warm spotlight on the frame, no people in the room. no text, no readable letters, no logos",
 's11': f"{V} {MAN} walking out of the glass skyscraper entrance carrying a cardboard box with his things, head down, rainy grey street, seen from behind at a slight angle. {NEG}",
 's12': f"{V} {INT} standing amazed in a bright corner office with a huge city view, holding her lanyard, while {JAN} in his grey overall smiles warmly at her from the doorway, golden sunset light. {NEG}",
}
# moving shots (GPU, Wan, no turbo, full VAE, 20 steps). Each max ~1.5 s used.
M = {
 's01': "businesspeople walking past quickly, the janitor slowly mopping, camera slowly pushing in along the floor",
 's02': "the manager sneers and points, the janitor wipes the shoe, slow push in",
 's04': "the intern reaches out and hands over the coffee cup, the janitor takes it, slow push in",
 's07': "the janitor walks forward through the doors, executives turn their heads, camera slowly dollies back",
 's09': "the manager's eyes widen in shock, he swallows, slow push in on his face",
 's11': "the manager walks away carrying the box, rain falling, camera static",
}
