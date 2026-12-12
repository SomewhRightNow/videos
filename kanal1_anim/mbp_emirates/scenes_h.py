# MBAPPÉ'S EMIRATES NIGHT — LONG HORIZONTAL 16:9 version (user 12.12: "yatay 2-3 dk'lık video", "o günü senaryolaştır", "formayı gerçekçi yap beyaz").
# Facts used ONLY from scenes.py header (cloud-verified, 2 sources): UCL 09.12.2026 Arsenal 2-4 Real Madrid at the Emirates.
# Mbappé 2', Diomande 4', Ødegaard 13', Mbappé 19' (run + shot while falling), Gyökeres 38' header, Bellingham 45+3' volley. All six goals in the first half.
# Kit: Real Madrid in realistic WHITE (user choice; the real away kit that night was dark green). Narration never mentions kit colour.
from scenes import MBAPPE, ODE, GYO, BELL, RMA, ARS

DIO = "a caricature of a young slim winger with short black hair and a bright smile"
H = "WIDE 16:9 CINEMATIC SHOT,"
S = {
 'ref': f"{H} full body {MBAPPE} {RMA}, standing small in the centre of the frame in a neutral A-pose facing the camera, arms slightly away from the body, whole body from head to boots visible with space above and below, plain soft grey studio background, even soft light, no ball",
 'h01': f"{H} {MBAPPE} {RMA} falling sideways onto the grass while striking a football with his right foot, the ball flying away, grass spraying, floodlights, crowd blur",
 'h02': f"{H} a huge modern football stadium at night seen from high above, packed red stands, bright floodlights, light mist, NO people in the foreground, no text",
 'h03': f"{H} crowds of football fans in red and white scarves walking towards a big modern stadium at night, street lights, excited faces, no text",
 'h04': f"{H} a white team coach bus arriving at a stadium entrance at night, players in white tracksuits stepping off, camera flashes, no text, no logo",
 'h05': f"{H} {MBAPPE} in a white training top sitting in a dressing room, tying his boot laces, focused eyes, warm light, white shirts hanging behind him, no text",
 'h06': f"{H} two lines of football players in a stadium tunnel, {ODE} {ARS} with a captain armband in front of the red line, {MBAPPE} {RMA} in front of the white line, tense calm faces, light from the pitch",
 'h07': f"{H} close-up of a football sitting on the white centre spot of a floodlit pitch at night, boots of two players either side, stands blurred behind, no text",
 'h08': f"{H} {MBAPPE} {RMA} striking a football with his right foot, full body, low angle from the grass, grass spraying, floodlights, crowd blur behind",
 'h09': f"{H} a football hitting the back of the net, the net bulging, a goalkeeper in a dark kit diving too late, floodlights, crowd blur",
 'h10': f"{H} several football fans in plain red shirts with no logo and plain red and white striped scarves in the stands with hands on their heads in shock, open mouths, night floodlights",
 'h11': f"{H} {DIO} {RMA} sliding on his knees on the grass celebrating a goal with both arms wide, joyful shout, floodlights, red crowd blur behind",
 'h12': f"{H} three football players {ARS} standing on the pitch with hands on their hips, looking at each other stunned, floodlights, quiet crowd blur",
 'h13': f"{H} {ODE} {ARS} striking a football from the edge of the penalty box, full body, ball leaving his boot, floodlights, crowd blur",
 'h14': f"{H} {ODE} {ARS} with a captain armband clenching his fist and shouting in celebration, chest up, crowd blur, floodlights",
 'h15': f"{H} a huge crowd of football fans in red jumping and roaring in the stands at night, scarves raised, confetti of light, no text, no flags with text",
 'h17': f"{H} {MBAPPE} {RMA} lying on his side on the grass after scoring, smiling and looking up, a football in the net in the background, floodlights",
 'h18': f"{H} four football players {RMA} piling onto each other in celebration on the grass, arms everywhere, floodlights, red crowd blur",
 'h19': f"{H} {GYO} {ARS} jumping very high to head a football, full body mid-air, time is frozen, everything hangs still in mid-air, floodlights, crowd blur",
 'h20': f"{H} {GYO} {ARS} running towards the camera celebrating with arms out, red crowd roaring behind, floodlights",
 'h21': f"{H} {BELL} {RMA} mid-air striking a volley, the football frozen just off his boot, time is frozen, everything hangs still in mid-air, floodlights, crowd blur",
 'h22': f"{H} {BELL} {RMA} standing with arms spread wide celebrating, big grin, floodlights, crowd blur behind",
 'h23': f"{H} football players in white and players in red walking off the pitch towards the tunnel at half-time, seen from behind, floodlights, mist",
 'h24': f"{H} football players {ARS} sitting quietly in a dressing room at half-time, heads down, towels around necks, warm dim light, no text",
 'h25': f"{H} a tense moment on the pitch at night, a defender {ARS} blocking a shot from a player {RMA}, light rain in the floodlights, crowd blur",
 'h26': f"{H} {MBAPPE} {RMA} raising both arms at the final whistle, proud smile, floodlights, mist, crowd blur",
 'h27': f"{H} {MBAPPE} {RMA} walking towards a small group of away fans dressed in white, waving to them, calm proud smile, floodlights, mist",
 'h28': f"{H} a huge empty football stadium at night after a match, red seats, floodlights dimming, a single football on the centre spot, NO people, no text",
 'h29': f"{H} close-up portrait of {MBAPPE} {RMA} looking straight into the camera with a confident half smile, floodlights bokeh behind",
}
# Wan i2v (GPU). 'big' = people/faces -> 1280x704 (face drift rule); 'small' = no faces -> 832x480.
M = {
 'h02': ('small', "slow drone push in over the stadium, floodlights flicker softly, mist drifts"),
 'h07': ('small', "the ball sits still, the boots shift slightly, mist drifts through the floodlights, camera slowly pushes in"),
 'h08': ('big', "he follows through the kick, the ball shoots forward out of frame, grass spray flies, slight camera shake"),
 'h13': ('big', "he strikes the ball, the ball flies away from the camera, his body leans back, camera slowly pushes in"),
 'h14': ('big', "he pumps his fist twice and shouts, camera slowly pushes in"),
 'h19': ('big', "frozen moment, the camera slowly orbits around him, only his shirt ripples slightly"),
 'h21': ('big', "frozen moment, the camera slowly dollies in towards the ball, tiny dust particles drift"),
 'h26': ('big', "he slowly raises his arms higher and smiles, camera slowly pushes in"),
 'h27': ('big', "he walks slowly towards the camera waving, camera slowly tracks back"),
}
# Wan2.2-Animate motion transfer (h16): Mbappé's real 19' run + shot (driving clip = motion only, never shown).
A = {'h16': {'ref': 'ref', 'drive': 'drive_slide_vertical.mp4', 'pose': 'pose_slide_vertical.mp4',
             'prompt': "cinematic 3D animated film, a caricature football star in a white football kit sprints across a night stadium pitch dribbling a single football that stays on the grass at his feet, then shoots it hard along the ground, floodlights, crowd blur"}}
# Narration (English, Chatterbox Turbo in the cloud). scenes = which visuals play under the line. ~230 words -> ~2:15 with pauses.
VO = [
 (1, ['h01'], "Kylian Mbappé scored this goal while falling to the ground."),
 (2, ['h02'], "And it wasn't even the craziest thing that happened at the Emirates that night."),
 (3, ['h03'], "December the ninth. Champions League. Arsenal against Real Madrid in North London."),
 (4, ['h04', 'h05'], "Real Madrid arrived with Mbappé and Jude Bellingham."),
 (5, ['h06'], "Martin Ødegaard led Arsenal out. Nobody in the stadium was ready for what came next."),
 (6, ['h07'], "The ball had been rolling for barely two minutes."),
 (7, ['h08', 'h09', 'h10'], "Mbappé. One strike. One-nil Real Madrid."),
 (8, ['h11', 'h12'], "Two minutes later, Diomande made it two-nil. The Emirates went silent."),
 (9, ['h13', 'h14', 'h15'], "But Arsenal hit back. Thirteen minutes in, their captain Ødegaard scored. Two-one, and the noise came back."),
 (10, ['h16'], "Then came minute nineteen. Mbappé ran at the defence, lost his balance, and shot while falling."),
 (11, ['h17', 'h18'], "It went in. Three-one. He finished the move lying on the grass, smiling."),
 (12, ['h19', 'h20'], "Arsenal still would not stop. On thirty-eight minutes, Viktor Gyökeres rose highest. Three-two."),
 (13, ['h21', 'h22'], "Then, deep in first-half stoppage time, Jude Bellingham hit a volley. Four-two."),
 (14, ['h23'], "Six goals. All of them before half-time."),
 (15, ['h24', 'h25'], "The second half had none. Forty-five minutes of nerves, and the score never moved."),
 (16, ['h26', 'h27'], "Full time. Arsenal two, Real Madrid four. Mbappé walked over to the away fans and waved."),
 (17, ['h28'], "One night at the Emirates. Six goals in a single half."),
 (18, ['h29'], "So which goal was the best: the falling shot, the header, or the volley?"),
]
