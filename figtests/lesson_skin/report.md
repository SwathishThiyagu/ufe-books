# lesson_skin bake-off: report

Lesson: `me-ic-u1-L2_four-stroke-two-stroke-si-and-ci.html` (the original; no `_v2`/`_v3` used anywhere). Pod: 1× A40 48 GB at $0.61/hr, 86 min, **$0.89 in total** (budget $8).

## Summary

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


## 1. Section A: every method on every four-stroke and two-stroke scene

GPU seconds are ComfyUI's own execution time for that scene's jobs (both tries where two ran); $ = seconds × $0.61/hr. MB = added to the lesson page by that scene.

| scene | method | result | what went wrong | GPU s | $ | MB |
|---|---|---|---|---|---|---|
| scene 4, two-stroke near BDC | 1a mesh orbit | **FAILED** | settled view does not sit on the plate (edge IoU 0.747, need 0.80) | 129 | $0.022 | 0.43 |
| scene 4, two-stroke near BDC | 1b 3D-look → I2V | **FAILED** | piston off the recipe: within 3 px in 3 % of frames at worst (median error up to 107.0 px); the 3D-look picture does not keep the original view (outline kept 0.708, need 0.80), so the labels cannot be shown | 237 | $0.040 | 0.91 |
| scene 4, two-stroke near BDC | 2 flat → I2V | **FAILED** | piston off the recipe: within 3 px in 4 % of frames at worst (median error up to 113.0 px) | 238 | $0.040 | 0.80 |
| scene 4, two-stroke near BDC | 3a SVG recipe | PASS | original shapes moved by the recipe | 0 | $0.000 | 0.01 |
| scene 4, two-stroke near BDC | 3b recipe → VACE | PASS | — | 382 | $0.065 | 0.25 |
| scene 5, crankcase pump | 1a mesh orbit | **FAILED** | settled view does not sit on the plate (edge IoU 0.526, need 0.80); 1 word(s) read in the frames | 99 | $0.017 | 0.85 |
| scene 5, crankcase pump | 1b 3D-look → I2V | **FAILED** | piston off the recipe: within 3 px in 0 % of frames at worst (median error up to 26.0 px); the 3D-look picture does not keep the original view (outline kept 0.792, need 0.80), so the labels cannot be shown | 208 | $0.035 | 1.51 |
| scene 5, crankcase pump | 2 flat → I2V | **FAILED** | piston off the recipe: within 3 px in 6 % of frames at worst (median error up to 26.0 px) | 287 | $0.049 | 1.38 |
| scene 5, crankcase pump | 3a SVG recipe | PASS | original shapes moved by the recipe | 0 | $0.000 | 0.01 |
| scene 5, crankcase pump | 3b recipe → VACE | **FAILED** | draws parts that are not in the drawing: 4.6 % of the picture is unlike the still's own parts moved by the recipe (limit 3 %) | 215 | $0.036 | 0.75 |
| scene 6, four strokes (4 cells) | 1a mesh orbit | **FAILED** | settled view does not sit on the plate (edge IoU 0.673, need 0.80) | 82 | $0.014 | 0.61 |
| scene 6, four strokes (4 cells) | 1b 3D-look → I2V | **FAILED** | piston off the recipe: within 3 px in 6 % of frames at worst (median error up to 21.8 px) | 168 | $0.028 | 0.79 |
| scene 6, four strokes (4 cells) | 2 flat → I2V | **FAILED** | piston off the recipe: within 3 px in 6 % of frames at worst (median error up to 20.6 px) | 290 | $0.049 | 0.68 |
| scene 6, four strokes (4 cells) | 3a SVG recipe | PASS | original shapes moved by the recipe; no crank is drawn: stroke measured from the cells; rod length not drawn, l = 3.5 r assumed for the slider-crank law; the rod stub translates with the piston | 0 | $0.000 | 0.02 |
| scene 6, four strokes (4 cells) | 3b recipe → VACE | **FAILED** | piston off the control: within 3 px in 27 % of frames at worst (best of the canny and depth tries); 1 word(s) read in the frames | 414 | $0.070 | 0.95 |
| scene 20, answer 1 (two-stroke) | 1a mesh orbit | **FAILED** | settled view does not sit on the plate (edge IoU 0.706, need 0.80) | 64 | $0.011 | 0.31 |
| scene 20, answer 1 (two-stroke) | 1b 3D-look → I2V | **FAILED** | the 3D-look picture does not keep the original view (outline kept 0.714, need 0.80), so the labels cannot be shown | 118 | $0.020 | 0.59 |
| scene 20, answer 1 (two-stroke) | 2 flat → I2V | PASS | — | 118 | $0.020 | 0.43 |
| scene 20, answer 1 (two-stroke) | 3a SVG recipe | **FAILED** | recipe: cylinder 0: the drawn rod ends 20 units from the crank circle (rod end [300.0, 420.0], circle centre [300.0, 410.0], r 30): the rod does not reach the crankpin -> needs a hand-built rig | 0 | $0.000 | 0.00 |
| scene 20, answer 1 (two-stroke) | 3b recipe → VACE | **FAILED** | recipe: cylinder 0: the drawn rod ends 20 units from the crank circle (rod end [300.0, 420.0], circle centre [300.0, 410.0], r 30): the rod does not reach the crankpin -> no control video | 0 | $0.000 | 0.00 |
| scene 24, answer 3 (two-stroke) | 1a mesh orbit | **FAILED** | settled view does not sit on the plate (edge IoU 0.719, need 0.80) | 66 | $0.011 | 0.31 |
| scene 24, answer 3 (two-stroke) | 1b 3D-look → I2V | **FAILED** | the 3D-look picture does not keep the original view (outline kept 0.714, need 0.80), so the labels cannot be shown | 152 | $0.026 | 0.76 |
| scene 24, answer 3 (two-stroke) | 2 flat → I2V | PASS | — | 152 | $0.026 | 0.52 |
| scene 24, answer 3 (two-stroke) | 3a SVG recipe | **FAILED** | recipe: cylinder 0: the drawn rod ends 20 units from the crank circle (rod end [300.0, 420.0], circle centre [300.0, 410.0], r 30): the rod does not reach the crankpin -> needs a hand-built rig | 0 | $0.000 | 0.00 |
| scene 24, answer 3 (two-stroke) | 3b recipe → VACE | **FAILED** | recipe: cylinder 0: the drawn rod ends 20 units from the crank circle (rod end [300.0, 420.0], circle centre [300.0, 410.0], r 30): the rod does not reach the crankpin -> no control video | 0 | $0.000 | 0.00 |

### The numbers behind the verdicts

| scene | method | detail |
|---|---|---|
| scene 4, two-stroke near BDC | 1a mesh orbit | pixal: edge IoU 0.747, silhouette IoU 0.874, depth/width 0.351, 55 s; trellis: edge IoU 0.128, silhouette IoU 0.43, depth/width 0.555, 74 s; used pixal; orbit 0.36–3.36 s; 2 labels wait for the settle |
| scene 4, two-stroke near BDC | 1b 3D-look → I2V | 5 clips; end-state SSIM 0.99–0.99; outline kept 0.97 at worst; piston within 3 px of the recipe in 3–11 % of frames (median error up to 107.0 px); view kept 0.708; hidden: the 3D-look picture does not keep the original view (outline kept 0.708) |
| scene 4, two-stroke near BDC | 2 flat → I2V | 5 clips; end-state SSIM 0.99–0.99; outline kept 0.97 at worst; piston within 3 px of the recipe in 4–14 % of frames (median error up to 113.0 px) |
| scene 4, two-stroke near BDC | 3b recipe → VACE | loop (depth control): piston within 3 px in 100 % of frames (median 0.5 px, max 2.1 px), look kept 0.92, unlike the recipe picture 0.7 %, seam 0.48×, outline kept 0.958 |
| scene 5, crankcase pump | 1a mesh orbit | pixal: edge IoU 0.526, silhouette IoU 0.385, depth/width 1.27, 61 s; trellis: edge IoU 0.422, silhouette IoU 0.404, depth/width 0.185, 38 s; used pixal; orbit 2.93–5.93 s; 4 labels wait for the settle |
| scene 5, crankcase pump | 1b 3D-look → I2V | 5 clips; end-state SSIM 0.99–0.99; outline kept 0.99 at worst; piston within 3 px of the recipe in 0–50 % of frames (median error up to 26.0 px); view kept 0.792; hidden: the 3D-look picture does not keep the original view (outline kept 0.792) |
| scene 5, crankcase pump | 2 flat → I2V | 5 clips; end-state SSIM 0.98–0.99; outline kept 1.00 at worst; piston within 3 px of the recipe in 6–50 % of frames (median error up to 26.0 px) |
| scene 5, crankcase pump | 3b recipe → VACE | loop (depth control): piston within 3 px in 100 % of frames (median 1.2 px, max 2.5 px), look kept 0.6, unlike the recipe picture 4.6 %, seam 0.64×, outline kept 0.986 |
| scene 6, four strokes (4 cells) | 1a mesh orbit | pixal: edge IoU 0.673, silhouette IoU 0.819, depth/width 0.38, 38 s; trellis: edge IoU 0.38, silhouette IoU 0.71, depth/width 0.342, 44 s; used pixal; orbit 14.18–17.18 s; 33 labels wait for the settle |
| scene 6, four strokes (4 cells) | 1b 3D-look → I2V | 4 clips; end-state SSIM 0.99–0.99; outline kept 0.97 at worst; piston within 3 px of the recipe in 6–31 % of frames (median error up to 21.8 px); view kept 0.8; labels shown |
| scene 6, four strokes (4 cells) | 2 flat → I2V | 4 clips; end-state SSIM 0.99–1.00; outline kept 1.00 at worst; piston within 3 px of the recipe in 6–31 % of frames (median error up to 20.6 px) |
| scene 6, four strokes (4 cells) | 3b recipe → VACE | cell0 (depth control): piston within 3 px in 27 % of frames (median 26.0 px, max 71.6 px), look kept 0.95, unlike the recipe picture not measured, seam 3.77×, outline kept 0.947; cell1 (depth control): piston within 3 px in 48 % of frames (median 3.4 px, max 81.8 px), look kept 0.92, unlike the recipe picture not measured, seam 0.2×, outline kept 0.992; cell2 (canny control): piston within 3 px in 100 % of frames (median 0.6 px, max 2.8 px), look kept 0.95, unlike the recipe picture not measured, seam 0.13×, outline kept 0.992; cell3 (depth control): piston within 3 px in 73 % of frames (median 2.4 px, max 85.6 px), look kept 0.63, unlike the recipe picture not measured, seam 0.61×, outline kept 0.989 |
| scene 20, answer 1 (two-stroke) | 1a mesh orbit | pixal: edge IoU 0.706, silhouette IoU 0.862, depth/width 0.513, 33 s; trellis: edge IoU 0.335, silhouette IoU 0.728, depth/width 0.428, 32 s; used pixal; orbit 0–3.0 s; 11 labels wait for the settle |
| scene 20, answer 1 (two-stroke) | 1b 3D-look → I2V | 2 clips; end-state SSIM 0.99–0.99; outline kept 0.98 at worst; view kept 0.714; hidden: the 3D-look picture does not keep the original view (outline kept 0.714) |
| scene 20, answer 1 (two-stroke) | 2 flat → I2V | 2 clips; end-state SSIM 0.99–0.99; outline kept 1.00 at worst |
| scene 24, answer 3 (two-stroke) | 1a mesh orbit | pixal: edge IoU 0.719, silhouette IoU 0.862, depth/width 0.513, 34 s; trellis: edge IoU 0.334, silhouette IoU 0.728, depth/width 0.428, 31 s; used pixal; orbit 0–3.0 s; 26 labels wait for the settle |
| scene 24, answer 3 (two-stroke) | 1b 3D-look → I2V | 2 clips; end-state SSIM 0.99–0.99; outline kept 0.98 at worst; view kept 0.714; hidden: the 3D-look picture does not keep the original view (outline kept 0.714) |
| scene 24, answer 3 (two-stroke) | 2 flat → I2V | 2 clips; end-state SSIM 0.99–0.99; outline kept 1.00 at worst |

## 2. The real test: mechanism figures animated automatically from the originals

**3 of 8 figures with a piston animate automatically** (3 of the 5 two-stroke and four-stroke scenes). The split step worked on all 8 (every shape with its id, box, fill and matrix); the failures are all in the drawings themselves.

| figure | cylinders | result | measured from the drawing | reasons and flags |
|---|---|---|---|---|
| scene 4, two-stroke near BDC | 1 | animates | r 32.0, l 169.0, drawn at 180.0° (crank circle and rod, as drawn) | crank circle taken from the sibling figure s04_fig (same drawing, same rod line) |
| scene 5, crankcase pump | 1 | animates | r 32.0, l 169.0, drawn at 180.0° (crank circle and rod, as drawn) | the bore runs out of the top of this view; bore top taken from the sibling figure s03_fig (same piston) |
| scene 6, four strokes (4 cells) | 4 | animates | r 44.0, l 154.0, drawn at 180.0° (sibling cylinders drawn at both ends of the stroke) | no crank is drawn: stroke measured from the cells; rod length not drawn, l = 3.5 r assumed for the slider-crank law; the rod stub translates with the piston |
| scene 20, answer 1 (two-stroke) | 1 | **needs a hand-built rig** | r 30.0, l 124.0, drawn at 180.0° (crank circle and rod, as drawn) | cylinder 0: the drawn rod ends 20 units from the crank circle (rod end [300.0, 420.0], circle centre [300.0, 410.0], r 30): the rod does not reach the crankpin |
| scene 24, answer 3 (two-stroke) | 1 | **needs a hand-built rig** | r 30.0, l 124.0, drawn at 180.0° (crank circle and rod, as drawn) | cylinder 0: the drawn rod ends 20 units from the crank circle (rod end [300.0, 420.0], circle centre [300.0, 410.0], r 30): the rod does not reach the crankpin |
| scene 13, spark or squeeze | 2 | **needs a hand-built rig** | — | no crank is drawn and the piston is shown at one position only: the stroke cannot be measured from the drawing |
| scene 17, trap (wrong side) | 1 | **needs a hand-built rig** | — | no crank is drawn and the piston is shown at one position only: the stroke cannot be measured from the drawing |
| scene 17, trap (right side) | 1 | **needs a hand-built rig** | — | no crank is drawn and the piston is shown at one position only: the stroke cannot be measured from the drawing |

### Port timing: as drawn against as narrated

- scene 4, two-stroke near BDC, left wall port (top edge y 165.0, transfer port): opens 109.6° before BDC as drawn
- scene 4, two-stroke near BDC, right wall port (top edge y 150.0, exhaust port): opens 139.4° before BDC as drawn
- scene 20, answer 1 (two-stroke), left wall port (top edge y 160.0, no label): never covered: the crown at TDC is still below the port top edge
- scene 20, answer 1 (two-stroke), right wall port (top edge y 130.0, no label): never covered: the crown at TDC is still below the port top edge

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


### The clock

- scene 4, two-stroke near BDC: period 3.9436 s; 'exhaust port' opens on its cue at 6.06 s and 'transfer port' on its cue at 10.33 s
- scene 5, crankcase pump: period 3.9436 s; carries on the clock of s03_fig (same engine), so the cut between the scenes is seamless
- scene 6, four strokes (4 cells): each cell plays its own stroke on its cue: intake 5.05–7.25 s, compression 8.82–10.92 s, power 11.22–13.42 s, exhaust 14.18–16.38 s

### What the local VLM proposed (Qwen2.5-VL-7B-Instruct, Apache-2.0)

The VLM saw the original figure with a numbered tag on every shape, plus the table of shapes and label texts. Two asks were tried: all roles at once, then only piston, rod and crank circle. Its answers were scored against the drawing.

| ask | figure | cylinders found | piston right | rod right | crank circle right | full proposal passes the checks | VLM roles + geometry | s |
|---|---|---|---|---|---|---|---|---|
| full roles | scene 4 | 1/1 | 0/1 | 0/0 | 0/0 | no | ok | 11.6 |
| full roles | scene 5 | 1/1 | 1/1 | 1/1 | 1/1 | no | ok | 9.9 |
| full roles | scene 6 | 4/4 | 4/4 | 0/4 | 0/0 | no | ok | 34.7 |
| full roles | scene 20 | 1/1 | 0/1 | 0/0 | 0/0 | no | fail | 15.2 |
| full roles | scene 24 | 1/1 | 1/1 | 0/1 | 0/1 | no | fail | 15.1 |
| full roles | scene 13 | 2/2 | 1/2 | 0/1 | 0/0 | no | fail | 14.3 |
| full roles | scene 17 wrong | 1/1 | 1/1 | 1/1 | 0/0 | no | fail | 12.9 |
| full roles | scene 17 right | 1/1 | 1/1 | 1/1 | 0/0 | no | fail | 13.6 |
| piston, rod, crank only | scene 4 | 1/1 | 0/1 | 0/0 | 0/0 | — | ok | 2.6 |
| piston, rod, crank only | scene 5 | 1/1 | 1/1 | 0/1 | 1/1 | — | ok | 2.0 |
| piston, rod, crank only | scene 6 | 4/4 | 2/4 | 0/2 | 0/2 | — | ok | 5.8 |
| piston, rod, crank only | scene 20 | 1/1 | 0/1 | 0/0 | 0/0 | — | fail | 2.2 |
| piston, rod, crank only | scene 24 | 2/1 | 1/1 | 0/1 | 0/1 | — | fail | 3.3 |
| piston, rod, crank only | scene 13 | 2/2 | 2/2 | 0/2 | 0/2 | — | fail | 3.4 |
| piston, rod, crank only | scene 17 wrong | 2/1 | 1/1 | 0/1 | 0/1 | — | fail | 3.2 |
| piston, rod, crank only | scene 17 right | 2/1 | 1/1 | 0/1 | 0/1 | — | fail | 3.2 |

- **All roles at once:** all 8 proposals failed the code checks as given. The model invented valves on two-stroke figures, listed text labels as walls, and twice named the word "piston" (or a circle) as the piston. Piston right in 9 of 12 cylinders; rod right in 3 of 9 it named; crank circle right in 1 of 2.
- **Narrow ask:** no better. Piston right in 8 of 12; rod right in 0 of 8; crank circle right in 1 of 8 (it named other circles, such as the number badges, as crank circles).
- **What was used:** every recipe in this report comes from the geometric proposer (a piston is a rectangle flanked by two vertical wall lines; the rod is the thick line that leaves it downward; the crank is the circle the rod ends on). The code checks rejected every wrong VLM proposal, which is what they are for. A 7B local VLM cannot do this step from tagged pictures; a larger VLM might, but the geometry rule already covers these figures.


## 3. Section B: flows as masked image-to-video

| scene | result | what went wrong | fluid motion px/frame | fluid colour dE | GPU s | $ | MB |
|---|---|---|---|---|---|---|---|
| scene 13, spark or squeeze | **FAILED** | fluid barely moves (0.37 px/frame, need 0.5); fluid colour drifts (dE 18.8) | 0.37 | 18.8 | 81 | $0.014 | 0.29 |
| scene 17, trap (wrong side) | **FAILED** | fluid colour drifts (dE 60.9) | 2.22 | 60.9 | 77 | $0.013 | 0.14 |
| scene 17, trap (right side) | **FAILED** | fluid colour drifts (dE 89.3) | 2.62 | 89.3 | 75 | $0.013 | 0.17 |

Charts (scenes 10 and 12) are never restyled. There is no whole-object figure in this lesson, so no 3D orbit in section B.

## 4. The stills (phase 1)

| figure | variant | outline kept | words drawn | empty space clean | leader ends on a part | colour dE before lock | result |
|---|---|---|---|---|---|---|---|
| scene 4, two-stroke near BDC | a | 0.829 | 0 | 1.0 | 2/2 | [22.3] | PASS |
| scene 5, crankcase pump | b | 0.935 | 0 | 1.0 | 2/2 | [] | PASS |
| scene 6, four strokes (4 cells) | a | 0.991 | 0 | 1.0 | 2/2 | [] | PASS |
| scene 20, answer 1 (two-stroke) | a | 0.99 | 0 | 1.0 | 0/0 | [62.6] | PASS |
| scene 24, answer 3 (two-stroke) | a | 0.99 | 0 | 1.0 | 0/0 | [62.6] | PASS |
| scene 13, spark or squeeze | b | 0.88 | — | 0.993 | —/— | — | PASS |
| scene 17, trap (wrong side) | a | 0.999 | — | 1.0 | —/— | — | PASS |
| scene 17, trap (right side) | a | 0.942 | — | 1.0 | —/— | — | PASS |

## 5. The three lessons

| lesson | per scene | MB added | sheet check |
|---|---|---|---|
| `…_m1.html` | scene 4: still; scene 5: still; scene 6: still; scene 20: still; scene 24: still; scene 13: still (flow failed); scene 17 (wrong side): still (flow failed); scene 17 (right side): still (flow failed) | 0.1 | clean: page errors 0, cue failures 0, text outside the safe area 0, play-through OK |
| `…_m2.html` | scene 4: still; scene 5: still; scene 6: still; scene 20: method 2; scene 24: method 2; scene 13: still (flow failed); scene 17 (wrong side): still (flow failed); scene 17 (right side): still (flow failed) | 1.05 | clean: page errors 0, cue failures 0, text outside the safe area 0, play-through OK |
| `…_m3.html` | scene 4: method 3a; scene 5: method 3a; scene 6: method 3a; scene 20: still; scene 24: still; scene 13: still (flow failed); scene 17 (wrong side): still (flow failed); scene 17 (right side): still (flow failed) | 0.09 | clean: page errors 0, cue failures 0, text outside the safe area 0, play-through OK |
| `…_v5.html` | scene 4: still; scene 5: still; scene 6: still; scene 20: still; scene 24: still; scene 13: still (flow failed); scene 17 (wrong side): still (flow failed); scene 17 (right side): still (flow failed) | 0.1 | clean: page errors 0, cue failures 0, text outside the safe area 0, play-through OK |

Method pages built for the comparison (every section-A scene forced into one method, passing or not): 1a: +3.15 MB, 1b: +5.18 MB, 2: +4.43 MB, 3a: +0.64 MB, 3b: +2.56 MB.

## 6. Pod time by step

| step | jobs | GPU s | $ |
|---|---|---|---|
| sdxl | 21 | 286 | $0.048 |
| 3d_pixal | 5 | 221 | $0.037 |
| wan22_flf | 43 | 2199 | $0.373 |
| vace14b_canny | 7 | 571 | $0.097 |
| 3d_trellis | 5 | 219 | $0.037 |
| vace14b_depth | 6 | 440 | $0.075 |
| **all jobs** | 87 | 3936 | $0.667 |

## 7. Timing, sprites and other notes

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

