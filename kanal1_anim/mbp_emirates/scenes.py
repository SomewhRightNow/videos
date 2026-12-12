# MBAPPÉ'S EMIRATES NIGHT (12.12) — VERTICAL 9:16 animated Short (~45 s) + hook. UCL 09.12.2026 Arsenal 2-4 Real Madrid (ESPN 401915367 + CBS/Goal/Trari):
# Mbappé 2', Diomande 4', Ødegaard 13', Mbappé 19' (run + shot while falling/sliding), Gyökeres 38' header, Bellingham 45+3' volley. All six goals in the first half.
# Real Madrid wore DARK GREEN away kits that night, BUT user 12.12: "formayı gerçekçi yap beyaz" -> realistic WHITE Real Madrid-style kit (no readable crest/sponsor text).
MBAPPE = "a caricature of Kylian Mbappé, fast French football star with a shaved head, a thin short black beard along the jawline and a thin moustache, wide confident smile and athletic build"
ODE = "a caricature of Martin Ødegaard, slim Norwegian playmaker with short light-brown hair and a calm focused face"
GYO = "a caricature of Viktor Gyökeres, tall powerful Swedish striker with short dark hair and a strong jaw"
BELL = "a caricature of Jude Bellingham, tall English midfielder with short black curly hair and a big grin"
RMA = "in a realistic all-white football kit: white shirt with a thin navy-blue and gold collar and cuffs, fine breathable jersey fabric texture, white shorts and white socks, no readable text, no sponsor, no letters"
ARS = "in a realistic bright red football shirt with white sleeves, fine jersey fabric texture, white shorts, no readable text, no sponsor, no letters"
V = "VERTICAL 9:16 PORTRAIT SHOT, subject centred, full height composition."
S = {
 'ref': f"{V} full body {MBAPPE} {RMA}, number 10 on the back is not visible, standing in a neutral A-pose facing the camera, arms slightly away from the body, plain soft grey studio background, even soft light, sharp details, no ball",
 's01': f"{V} a huge modern football stadium at night seen from high above the pitch, packed red stands, bright floodlights, light mist, NO people in the foreground, no text",
 's02': f"{V} {MBAPPE} {RMA} standing in a dark stadium tunnel, focused eyes looking forward, light from the pitch behind him, close-up chest up",
 's03': f"{V} {MBAPPE} {RMA} striking a football with his right foot, full body, low angle from the grass, grass spraying, floodlights, crowd blur behind",
 's04': f"{V} several football fans in red and white scarves in the stands with hands on their heads in shock, open mouths, night floodlights, close group",
 's04b': f"{V} a caricature of a young slim winger {RMA} sliding on his knees on the grass celebrating a goal with both arms wide, joyful shout, floodlights, red crowd blur behind",
 's05': f"{V} three football players {RMA} running together to celebrate seen from behind, arms raised, a blurred red crowd ahead, floodlights",
 's06': f"{V} {ODE} {ARS} with a captain armband clenching his fist and shouting in celebration, chest up, crowd blur, floodlights",
 's08': f"{V} {MBAPPE} {RMA} lying on his side on the grass after a goal, smiling and looking up, a football in the net in the background, floodlights",
 's09': f"{V} {GYO} {ARS} jumping very high to head a football, full body mid-air, time is frozen, everything hangs still in mid-air, floodlights, crowd blur",
 's10': f"{V} {BELL} {RMA} mid-air striking a volley, the football frozen just off his boot, time is frozen, everything hangs still in mid-air, floodlights",
 's11': f"{V} a huge empty football stadium at night after a match, red seats, floodlights dimming, a single football on the centre spot, NO people, no text",
 's12': f"{V} {MBAPPE} {RMA} walking off the pitch at night waving to a small group of away fans in white, calm proud smile, floodlights, mist",
}
# Wan i2v motion prompts (9:16, 480x832). Slow single-person motion only (GPU_WORKER cloud/GPU rule).
M = {
 's01': "slow drone push in over the stadium, floodlights flicker softly, mist drifts",
 's02': "he slowly raises his eyes and steps forward towards the light, camera slowly dollies back",
 's03': "he follows through the kick, the ball shoots forward out of frame, grass spray flies, slight camera shake",
 's06': "he pumps his fist twice and shouts, camera slowly pushes in",
 's09': "frozen moment, the camera slowly orbits around him, only his shirt ripples slightly",
 's10': "frozen moment, the camera slowly dollies in towards the ball, tiny dust particles drift",
 's12': "he walks slowly towards the camera waving, camera slowly tracks back",
}
# Wan2.2-Animate (motion transfer): reference image out/img/ref.png + driving video in/drive_slide_vertical.mp4 (Mbappé's real 19' run, shot and slide, 2.37 s, 540x960).
A = {'s07': {'ref': 'ref', 'drive': 'drive_slide_vertical.mp4', 'pose': 'pose_slide_vertical.mp4',
             'prompt': "cinematic 3D animated film, a caricature football star in a white football kit sprints across a night stadium pitch dribbling a single football that stays on the grass at his feet, then shoots it hard along the ground, floodlights, crowd blur"}}
