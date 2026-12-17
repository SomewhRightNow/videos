# Christmas 1926 v3 — reference-channel system (Past Unlocked / Story Plug Studio): one recurring fictional family,
# photorealistic period-drama stills (Z-Image) + short Wan motion shots; REAL archival photos (Library of Congress,
# already in ../film/assets/prep/photos) only where the line states a real event/person (evidence must be real).
# One entry per narration line (same VO and timing as v1: ../film/audio/timing.json).
# S[k] = still prompt (16:9, 1536x864). ARCH[line] = archive photo id instead of a still. M[k] = motion prompt (Wan I2V).

FAMILY = {
    'FATHER': "Walter, a lean American farmer in his late thirties, short side-parted brown hair, thick brown mustache, "
              "weathered kind face, collarless off-white cotton shirt, brown wool vest, leather suspenders",
    'MOTHER': "Ruth, an American woman in her early thirties, dark brown hair pinned in a low bun, light freckles, "
              "plain blue cotton dress with a white apron",
    'GIRL': "Annie, a seven-year-old girl with blond hair in two braids, round face, red wool dress with a white collar",
    'BOY': "Tom, a nine-year-old boy with short sandy hair, freckles, grey knit sweater, wool knee pants and long socks",
}
HOME = "a modest wooden farmhouse parlor in rural Vermont on Christmas 1926, wallpaper, wood stove, braided rug, oil lamps"


def who(*k):
    return '; '.join(FAMILY[x] for x in k)


S = {
    's01': f"night, a small fir Christmas tree in {HOME}, dozens of real lit wax candles clipped to the branches, warm candlelight, "
           "glass ornaments and silver tinsel, deep shadows, close-up of candle flames among the needles",
    's02': f"night, close-up of a burning candle on a Christmas tree branch, the flame leaning dangerously close to a dry fir twig and a paper ornament, "
           "a bucket of water and a wet sponge on a pole standing ready beside the tree, tense mood",
    's03': f"night, the whole family gathered beside the candle-lit Christmas tree in {HOME}, {who('FATHER', 'MOTHER', 'GIRL', 'BOY')}, "
           "everyone looking at the tree, the father lighting one more candle with a long taper, warm glow on their faces, wide shot",
    's04': f"early morning blue light through frosted windows, {who('GIRL')} running barefoot in a white nightgown across {HOME} toward the fireplace "
           "where four wool stockings hang from the mantel, joyful motion, medium shot",
    's05': f"close-up of small hands pulling a single bright orange out of a darned wool Christmas stocking, morning window light, "
           "the orange glowing against the grey wool, shallow depth of field",
    's06': f"close-up portrait of {who('GIRL')} holding a bright orange with both hands near her face, eyes wide with wonder, "
           "smelling it, soft morning window light, simple happiness",
    's07': None,                                    # ARCH P06 (Sunkist advertisement, 1924)
    's08': f"top-down still life on a worn wooden table: an open wool Christmas stocking spilling a handful of walnuts and hazelnuts in shells, "
           "a few pieces of striped ribbon candy and peppermint sticks, one small carved wooden horse toy, morning light",
    's09': f"daylight, wide shot of the Christmas tree in {HOME}, the unlit white wax candles clipped to its branches clearly visible, "
           "tinsel strands hanging straight, the camera slowly approaching the tree",
    's10': None,                                    # ARCH P08 (Christmas ornaments, c. 1925)
    's11': f"evening, a farmhouse kitchen with no electricity in rural Vermont, 1926, kerosene lamps and an iron wood-burning cookstove, "
           f"{who('MOTHER')} trimming the wick of an oil lamp, snow outside the window",
    's12': "extreme close-up of heavy silver lead tinsel strands hanging perfectly straight from a fir branch, a candle flame reflected in them, "
           "dark background, macro photography",
    's13': f"close-up of {who('GIRL')} carefully draping single strands of silver tinsel over a fir branch, concentrated expression, candlelight",
    's14': f"morning in {HOME}, wrapped presents in brown paper and red string under the Christmas tree, {who('BOY')} kneeling and reaching for a box, "
           "excited face, medium shot",
    's15': f"close-up of {who('BOY')} lifting the lid of a round cardboard canister of wooden building pieces (spools and sticks) "
           "and a box of notched toy logs, delighted surprise, warm light, no text or logos on the boxes",
    's16': "a department store window at dusk in 1926, an electric toy train running on a circle of track around a small Christmas village, "
           f"{who('BOY')} with his nose pressed against the cold glass from outside, snow falling, his breath fogging the window",
    's17': f"by the window in {HOME}, {who('MOTHER')} handing a new cloth-bound book wrapped with a red ribbon to {who('GIRL')}, soft daylight, no text visible",
    's18': f"close-up of {who('GIRL')} curled up in an armchair reading an illustrated children's book with a small teddy bear beside her, "
           "lamp light, the pages showing pencil sketches of a bear, no readable text",
    's19': f"close-up of {who('MOTHER')} and {who('GIRL')} reading the book together on the sofa, the mother pointing at a picture, both smiling",
    's20': f"afternoon, a steamy farmhouse kitchen in 1926, {who('MOTHER')} basting a roast bird in a cast-iron pan at the open oven of a wood cookstove, "
           "windows fogged with steam, pots on the stove, warm golden light",
    's21': f"Christmas dinner table in {HOME}: a roast goose on a platter, a bowl of oyster dressing, cranberry sauce in a glass dish, "
           "candied sweet potatoes, a white tablecloth, candlelight, overhead three-quarter view, no people",
    's22': f"a poorer family's simple Christmas table, 1926: a modest roast chicken on a chipped enamel plate, boiled potatoes, bread, "
           f"{who('FATHER')} carving the chicken, plain kitchen, dim lamp light",
    's23': f"a dark round plum pudding on a plate with a sprig of holly, steaming, {who('MOTHER')} pouring thick white hard sauce over it, "
           "candlelight, close-up",
    's24': "close-up of a small glass bowl of creamy hard sauce beside a butter dish, a sugar bowl and a small brown glass bottle of brandy "
           "on a wooden table, candlelight, no labels or text",
    's25': f"night, {who('FATHER')} standing alone at a frosted window in a dark room, looking out at the snow, face half-lit by a candle, uneasy mood",
    's26': None,                                    # ARCH P13 (raid, Washington, 1923)
    's27': None,                                    # ARCH P14 (agents pour liquor, New York, 1921)
    's28': f"night, a Christmas party in a small parlor, the father's brother, a stout man in his forties with a round face, slicked dark hair and "
           "a grey suit, ladling eggnog from a punch bowl and secretly pouring in rum from a flat unlabeled bottle hidden in his jacket, people laughing behind him",
    's29': "night, a dark back alley in New York, December 1926, snow, a man in a flat cap and long coat handing a paper-wrapped bottle to another man "
           "under a single gas lamp, suspicious glances, wet cobblestones",
    's30': None,                                    # ARCH P16 (poisonous liquors, 1924)
    's31': None,                                    # ARCH P17 (Bellevue Hospital gate)
    's32': "night, a 1920s hospital ward, a long row of iron beds with patients under white blankets, two nurses in white caps hurrying with lamps, "
           "a doctor bending over a bed, grim cold light, wide shot, no gore",
    's33': f"evening in {HOME}, the family settling into chairs by the wood stove, {who('FATHER', 'MOTHER', 'GIRL', 'BOY')}, calm and cozy, wide shot",
    's34': f"the family gathered around a large wooden 1920s cabinet radio set with a horn loudspeaker, {who('FATHER')} turning the tuning dial, "
           f"{who('GIRL', 'BOY')} leaning in, listening in amazement, lamp light",
    's35': "close-up of the glowing vacuum tubes and the wooden dial of a 1920s radio receiver, a hand slowly turning a knob, warm amber glow",
    's36': None,                                    # ARCH P22 (National Christmas Tree, 1923)
    's37': None,                                    # ARCH P23 (Coolidge and the community tree, 1923)
    's38': None,                                    # ARCH P24 (Coolidge lighting the tree, 1923)
    's39': None,                                    # montage of earlier shots (s05, s01, s12, ARCH P16)
    's40': f"night, the children asleep on the rug by the candle-lit tree under a quilt, {who('GIRL', 'BOY')}, the parents {who('FATHER', 'MOTHER')} "
           "watching them from the doorway, arm in arm, soft warm glow, peaceful",
    's41': "night, exterior of a small snow-covered Vermont farmhouse, warm candlelight glowing in one window, gentle snowfall, the camera pulling slowly away",
}

ARCH = {7: 'P06', 10: 'P08', 26: 'P13', 27: 'P14', 30: 'P16', 31: 'P17', 36: 'P22', 37: 'P23', 38: 'P24'}

# Wan I2V motion shots (start frame = the still). Keep each <= 2 s in the edit.
M = {
    's01': "candle flames flicker gently, light shimmering on the tinsel, very slow push in",
    's04': "the girl runs toward the fireplace, nightgown flowing, the camera tracking alongside",
    's05': "the hands slowly pull the orange out of the stocking",
    's12': "the tinsel strands sway slightly in warm air rising from the candle, reflections sparkling",
    's16': "the toy train moves along the track behind the glass, snow falling outside, the boy's breath fogs the glass",
    's20': "steam rises from the roasting pan, the woman spoons juices over the bird",
    's23': "thick white sauce slowly runs down the steaming pudding",
    's29': "the man hands over the bottle and glances over his shoulder, snow drifting through the lamp light",
    's34': "the father turns the radio dial, the children lean closer, smiling",
    's41': "gentle snowfall, the window light flickers, slow pull back",
}

NEG = ("cartoon, 3d render, illustration, painting, plastic skin, airbrushed, oversaturated, modern objects, electric wall outlets, "
       "plastic, text, letters, logo, watermark, deformed hands, extra fingers, duplicate person, clone, same face twice, Indian clothing, sari")
