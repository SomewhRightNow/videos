# SHORT 1 teeth1 — VERTICAL 9:16 (1440x2560). Photoreal period film look. Style = style_period.txt (append to every prompt).
FARMER = ("the farmer: a 40-year-old American man from 1925 with a weathered sun-tanned face, short brown hair parted on the side, a thick brown moustache, "
          "kind grey eyes, wearing a collarless off-white cotton shirt with the sleeves rolled up and brown leather suspenders")
WIFE = ("the wife: a 35-year-old American woman from 1925 with dark brown hair in a low bun, a few loose strands, freckles, "
        "wearing a faded blue floral cotton house dress and a white apron")
V = "VERTICAL 9:16 PORTRAIT FRAME, subject centred, cinematic composition."
NEG = "no text, no readable letters, no logos, no watermark, no duplicate person, normal hands with five fingers"
S = {
 's01': f"{V} dawn in a 1925 farmhouse: {FARMER} standing at a wooden washstand looking into a small round mirror, a white enamel wash basin and water pitcher, no toothbrush anywhere, soft blue dawn light through a lace curtain, quiet mood. {NEG}",
 's02': f"{V} wide street view of a small American town main street in 1925, a Ford Model T, a horse cart, men in flat caps and women in cloche hats walking on the wooden sidewalk, brick shops, golden afternoon light, slight haze. {NEG}",
 's03': f"{V} extreme close-up of the face of {FARMER} chewing on the frayed end of a thin green twig like a brush, slight squint, morning backlight, farm yard blurred behind. {NEG}",
 's04': f"{V} macro close-up of a weathered man's hand holding a thin twig whose end has been chewed into a soft frayed brush of fibres, a folding pocket knife and fresh wood shavings on a rough wooden table, warm side light. {NEG}",
 's05': f"{V} present day, a busy outdoor market stall in North Africa, a vendor's hands arranging bundles of miswak chewing sticks tied with string, colourful fabrics and spices blurred behind, bright sunlight, documentary photo. {NEG}",
 's06': f"{V} close-up of an open round antique metal tin filled with fine white tooth powder on a wooden washstand next to a white enamel cup and a folded linen cloth, the tin lid has no writing, soft morning window light. {NEG}",
 's07': f"{V} {WIFE} standing at a washstand mirror sprinkling white tooth powder from a round metal tin onto a damp folded cloth, concentrating, soft window light, 1925 farmhouse kitchen corner. {NEG}",
 's08': f"{V} macro still life of an antique 1920s toothbrush with a yellowed carved bone handle and coarse dark natural hog bristles lying on a white linen towel, next to a small round metal tin, raking warm light, museum detail. {NEG}",
 's09': f"{V} 1938 American drugstore counter, a smiling pharmacist in a white coat and bow tie holding up a brand new toothbrush with a clear amber plastic handle and white bristles, glass display cases and wooden shelves of bottles behind, warm light. {NEG}",
 's10': f"{V} 1943 military camp at dawn, a row of young American soldiers in olive drab undershirts and dog tags brushing their teeth over a long metal washing trough, wooden barracks and morning mist behind, cinematic war film. {NEG}",
 's11': f"{V} 1946 small home bathroom, a young father with short military haircut in a white undershirt brushing his teeth at the sink mirror while his 6-year-old son stands on a stool beside him copying him with a small toothbrush, both smiling, warm morning light. no text, no readable letters, no logos, no watermark, normal hands",
 's12': f"{V} {FARMER} standing on a wooden farmhouse porch at golden hour, smiling broadly showing natural slightly crooked teeth, wheat field behind, warm nostalgic light. {NEG}",
}
# moving shots (GPU Wan2.2, no turbo, full VAE, 20 steps). Max ~1.5 s used each.
M = {
 's03': "the farmer slowly chews and scrubs his teeth with the twig, subtle head movement, slow push in",
 's07': "the woman sprinkles the white powder onto the cloth, gentle hand movement, slow push in",
 's10': "the soldiers brush their teeth in rhythm, mist drifting, slow lateral camera move",
 's11': "father and son brush their teeth together and smile at each other in the mirror, slow push in",
}
