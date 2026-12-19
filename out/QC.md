# flight1hd — B (clips) QC

**Engine:** Wan2.2 I2V-A14B, GGUF Q4_K_M high/low experts, with the Lightning LoRAs. Run in ComfyUI on an RX 9070 XT (ROCm).
- 4 steps: 2 on the high expert, then 2 on the low expert.
- shift 5, cfg 1, euler/simple, 81 frames.
- **Output frame rate: 16 fps raw. No RIFE or minterpolate was used.**

**Prompt:** `photorealistic cinematic footage, <motion>, smooth natural motion, consistent faces, each person appears once, stable`. The negative prompt is NEG from scenes.py.

**Upscale:** realesrgan-ncnn-vulkan with `-n realesrgan-x4plus`, saved as JPG q95 to `out/clips/<k>/f_001.jpg…`. A 960x544 source becomes 1920x1088.
- I did **not** use `-s 2`. In this ncnn build, x4plus with `-s 2` scrambles the output into misplaced tiles; I caught this on the first pass and threw that pass away.
- Each frame is upscaled at the native `-s 4` and then downscaled 2x with OpenCV INTER_AREA.
- For every clip, the first, middle and last frames are checked automatically against the source (`srcdiff` in times.txt; every clip is ≤ 8).

**How QC was done (dense, per clip):**
- I looked at every 3rd frame plus the last frame at 640 px, as 3x3 sheets of 28 frames per clip.
- A frame-to-frame difference spike detector ran alongside the sheets.
- Faces, hands, small figures, engines, stairs and so on were checked again in full-resolution zoom crops.
- I looked for:
  - face drift or identity change
  - finger or hand melt
  - a second or new person appearing
  - text or logos
  - landing gear down in flight
  - foreign objects
  - smearing in moving areas

**Reseed rule applied:** a bad clip got up to 2 more seeds (22, 23). If all 3 were bad, I used the longest clean head, cut before the break. Cut clips are shorter than 5 s: frames ÷ 16 = seconds.

## Final clips (in the GPU_JOB order)

| clip | used | res | frames (s) | verdict |
|---|---|---|---|---|
| a06 | seed 23 | 960x544 → 1920x1088 | 81 (5.06) | **OK.** Video opening. He pulls out the door lever, the door swings open and a clean carpeted staircase with warm light appears. The camera follows him. Same man throughout, epaulettes hold, nothing melts. The dark band on his head is in the start image. Seeds 21 and 22 (both at 1280x704) were rejected because the stairs smear or melt (s21 from about f46, s22 from f37) and his hand smears. 1280x704 now took 52 min per clip on this GPU, so the third try ran at 960x544 and is the best of the three. |
| a02 | seed 21 | 960x544 → 1920x1088 | 81 (5.06) | OK. The sleeping pilot breathes, the curtain sways, slow push-in. His face is identical from start to end and his hands stay intact. |
| a16 | seed 21 | 960x544 → 1920x1088 | 81 (5.06) | OK. The pilot lying in the bunk blinks and turns his head slightly, toward the camera rather than the handset. Same face, hands intact. |
| a17 | seed 21 | 960x544 → 1920x1088 | 81 (5.06) | OK. The pilot wearing an eye mask lowers his wrist after checking his watch and rests his head back. Same person, hands fine. |
| a07 | seed 21 | 960x544 → 1920x1088 | 81 (5.06) | OK. The camera glides along the crew-rest bunks. The standing attendant walks toward the camera with the same face and uniform; the sleepers stay still. The name badge is unreadable. |
| n02 | seed 23, f1-52 | 960x544 → 1920x1088 | 52 (3.25) | **Cut.** The hatch and ladder open and he starts climbing. Epaulettes stay. From f53 a white cloth-like blob appears in his left hand, so the clip is cut at f52. Rejected seeds: s21 (epaulettes vanish, logo on the bin) and s22 (epaulettes fade out around f28-37). |
| n03 | seed 22, f1-52 | 960x544 → 1920x1088 | 52 (3.25) | **Cut.** The hand pulls the curtain fully closed and the bunk goes dark, which is the scripted action. Both seeds then invent a stranger (s21 a man walks in; s22 a woman from f55), so the clip is cut at f52. |
| a03 | seed 22 | 960x544 → 1920x1088 | 81 (5.06) | OK. The two pilots eat in the cockpit. The left pilot takes a bite and the fork stays in his hand; from f58 both turn to talk. Faces are stable. s21 was rejected because the left pilot pinches his nose and the fork vanishes. The first s21 try also hit a ROCm NaN fault (gray frames) and was discarded. |
| a13 | seed 22, f1-42 | 960x544 → 1920x1088 | 42 (2.63) | **Cut.** Steam rises from the meal and the camera eases in. From f43 the camera tilts into a glowing porthole and a woman's face appears; s21 and s23 do the same or worse (s23 has no steam, and a face appears from f52). Cut at f42. |
| n01 | seed 23, f1-41 | 960x544 → 1920x1088 | 41 (2.56) | **Cut.** The attendant (the same woman throughout) lifts the two labelled trays, steam visible, and carries them toward the seats. All 3 seeds lift the trays instead of sliding them apart. In s23 a brown object flies through f42-50, so the clip is cut at f41. Rejected seeds: s21 (trays leave the frame) and s22 (the attendant turns into a man). |
| a05 | seed 21 | 960x544 → 1920x1088 | 81 (5.06) | OK. Same face throughout; the wind streaks on the map drift. The motion runs opposite to the prompt: he looks from the screen DOWN to the tablet. Play the frames backwards if the script needs tablet → screen. |
| a04 | seed 21 | 960x544 → 1920x1088 | 81 (5.06) | OK. Four crew walk toward the camera with their cases in a tracking shot. All four keep their faces and no extra people appear. The background jet shifts slightly; there is no readable livery. |
| a08 | seed 21 | 960x544 → 1920x1088 | 81 (5.06) | OK. Two pilots in the cockpit with a city skyline at dawn. Small head turns; both faces stable, no warping. |
| a11 | seed 22, f1-37 | 960x544 → 1920x1088 | 37 (2.31) | **Cut.** The view from above the fuselage over the clouds is steady. From f38 a dark blob covers the left engine, and the plane later flips to a nose-on view with the gear down. s21 also flips (around f34). s23 has a dark shadow arc sweeping along the fuselage from f29. Cut at f37. |
| a01 | seed 21 | 960x544 → 1920x1088 | 81 (5.06) | OK. Very little motion: a slight sideways drift and tiny passengers in the cut-away cabin shifting a little. No warping and no new objects; checked with a zoom on the cabin. |
| a09 | seed 22, f13-81 | 960x544 → 1920x1088 | 69 (4.31) | OK, start trimmed. Night cabin: the window passenger keeps the same face (head back, eyes closed) and the middle passenger's head droops slowly. f1-12 are dropped because the blue window glow from the start image fades out there. s21 was rejected because the passenger's face drifts and a new face appears. |

**Total:** 16 clips.
- 10 are full length at 81 frames.
- a09 is trimmed at the start (69 frames).
- 5 are cut at the end: n02, n03, a13, n01, a11.

**Incident:** one ROCm NaN fault turned 4 clips into flat gray frames (a03, a13, n01, a05, seed 21). ComfyUI was restarted, a gray-frame guard was added, and those clips were rerun. Full reseed notes are in out/logs/reseed.txt (not pushed). Timings are in times.txt.
