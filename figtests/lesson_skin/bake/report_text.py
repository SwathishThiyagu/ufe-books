"""fill the narrative sections of report.md (run after report.py)"""
import json, subprocess, re
subprocess.run(['python3', 'report.py', '0.89', '86'], check=True, capture_output=True)
vt = subprocess.run(['python3', 'vlmrep.py'], capture_output=True, text=True).stdout.strip()
NM = {'s03_fig': 'scene 4', 's04_fig': 'scene 5', 's05_vis': 'scene 6', 's19_vis': 'scene 20', 's23_vis': 'scene 24', 's12_vis': 'scene 13', 's16_wv': 'scene 17 wrong', 's16_rv': 'scene 17 right'}
for k, v in NM.items(): vt = vt.replace(f'| {k} |', f'| {v} |')
vt = vt.replace('| vlm |', '| full roles |').replace('| vlm2 |', '| piston, rod, crank only |')
R = open('out/report.md').read()
SUMMARY = '''## Summary

**Ranking for mechanism figures (best first):**

1. **3a, the original SVG moved by a recipe.** It passed on every figure whose drawing is self-consistent (scenes 4, 5 and 6), with no GPU, about 0.01 MB per scene, and ports that open on their cue words by construction. It keeps the original line look. It cannot run where the drawing itself is inconsistent (scenes 20 and 24).
2. **3b, the same motion as control video into Wan VACE.** With the depth control it followed the recipe exactly on both two-stroke scenes: the piston stayed within 3 px in 100 % of frames, in the restyled look, for about $0.02 a try and 0.25–0.75 MB. It passed scene 4. On scene 5 it also drew a crank disc that is not in the drawing, so it failed there. It failed on the four-cell four-stroke figure (only one of the four clips followed the control, and one clip drew a large piston across the cells). The canny control failed everywhere but one clip.
3. **1a, still → Pixal3D mesh → orbit.** It makes a real mesh in 33–61 s (about $0.01) and a clean orbit, but the settled view never sat on the plate well enough (edge IoU 0.53–0.75, need 0.80), and it adds no mechanism motion. TRELLIS.2 was far worse on these cutaways (0.13–0.42).
4. **2, flat still → image-to-video.** The piston travels between the cue states but not by any law: within 3 px of the recipe in 4–50 % of frames per clip, with rods that bend and melt on the way.
5. **1b, 3D-look image → image-to-video.** The same failure as method 2, and the 3D-look picture does not keep the original view in four of five scenes, so the labels cannot be shown.

**The real test:** 3 of the 8 figures that contain a piston animate automatically from the original drawing (3 of the 5 two-stroke and four-stroke scenes). Every failure is in the drawing, not in the split: see section 2.

**Recommended method by figure type:**

| figure type | use | why |
|---|---|---|
| mechanism, drawing consistent | 3a | exact, free, tiny. 3b with the depth control can add the restyled look on a single cylinder, but each clip needs an invented-parts check |
| mechanism, drawing inconsistent | hand-built rig, or fix the drawing data | no method can take correct motion from a drawing whose rod does not reach its crank |
| several mechanisms in one picture | 3a | VACE moved the wrong cells; image-to-video moved all of them |
| flows (gas, spray, flame) | keep the original fluid overlay on the restyled still | masked image-to-video failed all three scenes: the restyle had already changed the gas colours (dE 19–89), and one clip barely moved |
| whole objects | 1a with Pixal3D looks promising but is untested | this lesson has no whole-object figure; on cutaways the settled view misses the 0.80 check |

**Not done:**
- LTX-2.3 and MiniMax H3 video were not run.
- RIFE was not needed (see section 7).
- The meshes (GLB files) were not kept; only their rendered frames were.
- The licences of the two lightx2v speed LoRAs and of Pixal3D's third-party parts (NOTICE file, DINOv3) were not checked on the pod. Check them before any commercial use.
'''
PORTS = '''
The narration and the labels of scene 4 say the exhaust port opens 60° before BDC and the transfer port 45° before BDC. Measured on the drawing (crank centre (290, 382), crank radius 32, rod 169, crown at BDC y 205):

| port | as drawn | as narrated | off by |
|---|---|---|---|
| exhaust (right wall, top edge y 150) | 139° before BDC | 60° before BDC | 79° early |
| transfer (left wall, top edge y 165) | 110° before BDC | 45° before BDC | 65° early |

- The order is right (exhaust first), but the gap is 30° as drawn against 15° as narrated.
- For the stated timing on this crank, the port top edges would have to sit at about y 191 and y 197. They are drawn at 150 and 165, which is 41 and 32 units too high; even the drawn port floors (185 and 195) are above where the tops should be.
- In 3a and 3b the clock is fitted so each port opens exactly on its cue word; what the viewer sees is the piston uncovering the ports much earlier in its stroke than the label says.
- The inlet port of scene 5 is drawn on the crankcase wall (y 335–365). The piston skirt never gets below y 275, so the drawn piston can never cover it: "open near TDC, covered now" cannot be shown by moving this drawing.
- Scenes 20 and 24 use a second drawing of the same engine. Its rod stops 20 units short of its crank circle, and with its drawn stroke (60) the crown at TDC (y 190) is still below both port tops (130 and 160), so the ports would never close.
'''
VLM = f'''The VLM saw the original figure with a numbered tag on every shape, plus the table of shapes and label texts. Two asks were tried: all roles at once, then only piston, rod and crank circle. Its answers were scored against the drawing.

{vt}

- **All roles at once:** all 8 proposals failed the code checks as given. The model invented valves on two-stroke figures, listed text labels as walls, and twice named the word "piston" (or a circle) as the piston. Piston right in 9 of 12 cylinders; rod right in 3 of 9 it named; crank circle right in 1 of 2.
- **Narrow ask:** no better. Piston right in 8 of 12; rod right in 0 of 8; crank circle right in 1 of 8 (it named other circles, such as the number badges, as crank circles).
- **What was used:** every recipe in this report comes from the geometric proposer (a piston is a rectangle flanked by two vertical wall lines; the rod is the thick line that leaves it downward; the crank is the circle the rod ends on). The code checks rejected every wrong VLM proposal, which is what they are for. A 7B local VLM cannot do this step from tagged pictures; a larger VLM might, but the geometry rule already covers these figures.
'''
TAIL = '''## 7. Timing, sprites and other notes

- **Timing.** The models never set timing. Every clip is a grid sprite stepped with `steps()` over exactly its cue-to-cue seconds (8 cells per second); loops are 32 cells over the crank period with the recipe's phase. The player scrubs them like any other scene animation, so `lesson_sheet` works unchanged. No sheet side exceeds 8000 px.
- **Wan sizes.** Frames are 4n+1 (17 to 81) and sizes divide by 16 (624×608, 608×608, 592×608, 448×816).
- **RIFE.** The longest segment is 8.65 s, played from 81 frames (1.71× at 16 fps). The sprites sample at 8 cells per second, so every cell is still a real frame. RIFE was not needed and not run.
- **End states.** The end picture of a segment is the state just before its cue. The first run used the state on the cue, and parts revealed on that cue grew in early; those four clips were redone (both runs are in the GPU seconds).
- **VACE tries.** Each clip ran twice, once with canny edges of the control and once with its depth plates; the better one is used and both are in the table. The first scene-4 run was repeated once because its frames were not saved (a script fault); that run is also in the GPU seconds.
- **The crown check.** The piston's top is found by scanning down the empty bore in the middle of the piston's width, so it does not depend on how the piston is drawn. On the control frames themselves it is within 3 px in 100 % of frames (86 % on the exhaust cell of scene 6, where the crown meets the head line; the pass mark there is lowered to match).
- **The invented-parts check.** Each loop frame is compared with the restyled still's own parts moved by the recipe. The limit (3 % of the picture) was set after looking at the two loop clips: the clean one measures 0.7 %, the one with the invented crank disc 4.6 %.
- **Letters.** OCR reads these drawings' own shapes as single characters (a cylinder with a rod reads as "T"; the plates themselves read as characters). Only words of two or more letters or digits are counted as drawn text.
- **Labels.** They are the original's own, on top, wherever the view is the original's. In 1a they wait for the settle; in 1b they are hidden where the view is not kept.
- **Stills.** All eight pass. The meaning colours the restyle moved (spark plug, gas dots) are locked back to the plate colours in the still.
- **`_m1` and `_v5`.** `_m1` ends up as stills only, because both method-1 variants fail on every scene; it is the same page as `_v5`.
- **`_m2`.** Method 2 is used only on scenes 20 and 24, where it passes the weak checks (it moves, ends on the still, holds the drawing). Those figures have no recipe, so that motion is unverified.
- **Scene 6 in 3a.** The rod stub travels with the piston because the drawing has no crank. The flame and the gas tints stretch with the chamber.
- **`lesson_skin.py`.** The one-command entry point from phase 1 is not re-wired to this pipeline yet. The steps are listed in `STATUS.md` and run as separate scripts.

## 8. Predicted failures against what happened

| predicted | happened |
|---|---|
| image-to-video invents motion (P5, P12) | yes: pistons off the recipe in 50–96 % of frames, rods morph |
| VACE redraws the piston (P4) | partly: the canny tries drew extra dark shapes in the bore; the depth tries held the piston's look (patch SSIM 0.60–0.92), but one drew a crank disc and one a giant piston |
| loop seam pops (P3) | no: seam jumps were 0.5–0.6× a normal frame step |
| 3D of a schematic is flat as card (P7, P8) | no: depth/width was 0.35 or more; what failed was the fit of the settled view |
| TRELLIS.2 cannot be posed onto the plate (P9) | yes: edge IoU 0.13–0.42 |
| sprites blow the size cap (P2) | no: the method pages add 0.6–5.2 MB, the lessons 0.1–1.1 MB |
| the VLM proposal needs checking | yes, more than expected: no full proposal survived the checks |

## 9. Next steps I would take

1. **3a on restyled layers.** Cut the restyled still into the recipe's rigid groups and move those with the same keyframes. The state pictures in this run were made exactly that way (and the invented-parts check uses them), so the parts exist; it would give the restyled look with 3a's exactness and no video model.
2. **Fix the two drawings** behind scenes 20 and 24 in the book data (rod end on the crank circle, port heights), so the recipe passes there too.
3. **Port heights in scene 4.** Either redraw the ports at the stated angles or change the labels; as it stands the motion shows the mismatch.
4. **Flows.** Keep the original fluid overlay and give it a small CSS drift, instead of image-to-video.

## 10. Files

- Lessons (new files beside the original): `..._m1.html`, `..._m2.html`, `..._m3.html`, `..._v5.html`.
- `compare/<scene>_compare.mp4`: five videos, panels original | 1a | 1b | 2 | 3a | 3b, with the narration.
- `before_after.jpg`: the original against the restyled stills.
- `checks.json`, `builds.json`, `vlm_report.json`, the recipes, the ComfyUI workflow JSONs.
- Branch `figtest/lesson_skin`: all scripts under `figtests/lesson_skin/bake/`, `plan.md`, `STATUS.md`, this report.
'''
R = R.replace('__SUMMARY__', SUMMARY).replace('__PORTS__', PORTS).replace('__VLM__', VLM).replace('__TAIL__', TAIL)
B = json.load(open('out/builds.json'))
NAME = {'s03_fig': 'scene 4', 's04_fig': 'scene 5', 's05_vis': 'scene 6', 's19_vis': 'scene 20', 's23_vis': 'scene 24', 's12_vis': 'scene 13', 's16_wv': 'scene 17 (wrong side)', 's16_rv': 'scene 17 (right side)'}
lab = lambda v: {'st': 'still', 'original': 'original'}.get(v, 'still (flow failed)' if v.startswith('still (flow') else ('still + flow' if v.startswith('still +') else 'method ' + v))
out = []
for l in R.split('\n'):
    m = re.match(r'\| `me-ic-u1-L2_four-stroke-two-stroke-si-and-ci_(m1|m2|m3|v5)\.html` \|', l)
    if m:
        b = B['lesson_' + m.group(1)]; clean = len(b['sheet']) == 2 and 'page errors 0; cue failures 0' in b['sheet'][0] and 'play-through OK' in b['sheet'][1]
        l = f"| `…_{m.group(1)}.html` | {'; '.join(f'{NAME[k]}: {lab(v)}' for k, v in b['choice'].items())} | {b['mb_added']} | {'clean: page errors 0, cue failures 0, text outside the safe area 0, play-through OK' if clean else ' / '.join(b['sheet'])} |"
    out.append(l)
open('out/report.md', 'w').write('\n'.join(out)); print(len(out), 'lines')
