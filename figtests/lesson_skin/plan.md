# lesson_skin: plan

**Goal:** upgrade the figures of a built lesson with open-source image models. The voice, timing, text and facts stay exactly the same.

**First test:** `me-ic-u1-L2_four-stroke-two-stroke-si-and-ci.html` (the original) → `…_v5.html` in the same folder.

I read the lesson, the engine (`lesson_template.html`, `lesson_build.py`, `lesson_extract.py`, `lesson_sheet.py`) and `lesson_kinds.md` before writing this. The extract and `--reuse` rebuild already run in the workspace: 26 scenes, 6.0 min, 9.1 MB.

## What the lesson actually holds

| # | kind | picture | what it is | first-test decision |
|---|---|---|---|---|
| 0 | hookArt | `icScooter`, `icTruck` icons from `EXTRA` | small cartoon icons on a disc | keep: icons, not figures |
| 3 | bookfig | two-stroke near BDC (top view of a 720×462 figure, 29 items) | mechanical schematic | **upgrade** |
| 4 | bookfig | the same figure, bottom view (20 items: crankcase) | mechanical schematic | **upgrade** (same figure, own plate) |
| 5 | notebook `vis` | four cylinders: intake, compression, power, exhaust | hand-coded schematic | **upgrade** |
| 9 | trap2 `wv`/`rv` | two bar charts (3.75 kW vs 7.5 / 5.63 kW) | data chart | keep: restyling a chart can change the data |
| 11 | bookfig | T at end of compression vs r (axes, curve, points) | data chart | keep, same reason |
| 12 | notebook `vis` | SI cylinder vs CI cylinder | hand-coded schematic | **upgrade** |
| 16 | trap2 `wv`/`rv` | one cylinder each, mixture vs air + injector | hand-coded schematic | **upgrade** |
| 19, 23 | pa `vis` | the two-stroke with transfer arrows | hand-coded schematic | **upgrade** |

That makes 9 candidate pictures: 3 book-figure plates and 6 hand-coded panels (scene 16 counts twice, `wv` and `rv`).

## Changes to the design, and why

1. **Classify each figure first: mechanism, chart, or icon.**
   - Only mechanisms are restyled.
   - Charts are detected from the figure data: axis lines plus tick text plus a curve or bars. Restyling them is the one change that can quietly alter facts, so they are kept.
   - Icons are kept too.
2. **No depth ControlNet.**
   - These are flat line schematics, so a depth estimate on them is noise.
   - Instead the plate guides the model three ways:
     - a lineart/canny ControlNet from the flat plate (the structure lines);
     - img2img from the colour plate at denoise ≈ 0.55–0.65, so the layout and the meaning colours start in place;
     - IP-Adapter on the first approved skin, for style.
3. **Models.**
   - SDXL base 1.0 (CreativeML Open RAIL++-M, commercial use allowed).
   - xinsir ControlNet Union SDXL (Apache-2.0).
   - IP-Adapter Plus SDXL (Apache-2.0).
   - **Not FLUX.1-dev:** its licence is non-commercial. FLUX.1-schnell is Apache, but it has no mature ControlNet or IP-Adapter for this.
4. **The VLM is optional, off by default.**
   - Part names come from the figure's own label texts, and the scene title and narration add context.
   - A fixed template ("cutaway of a {title}: {parts}…") is reproducible and costs nothing.
   - Qwen2.5-VL 7B would add a ~16 GB download, about 5 minutes of pod time, and a chance of naming parts that are not there.
   - It stays as `--vlm` for later.
5. **Upgrade only the structure layer; the original keeps everything that carries meaning.**
   - The figure's own SVG elements are sorted into:
     - **overlay**, kept in the original: text, leader lines, arrows (marker-end, or a line plus polygon in one colour), callout boxes that hold text, sparks and flames (`glow`), gas-dot clouds, chips and stamps;
     - **structure**, replaced by the skin: walls, pistons, valves, rods, crankcase and the like.
   - The sorting happens in the browser on the real rendered DOM: tag, stroke colour and width, marker, and the overlap of the element's box with text boxes.
   - The result is stored as a list of element indices per scene.
6. **Reveals use the figure's own pieces.**
   - For a bookfig, piece k is the items with step k. For a `vis`, the pieces are the `g('pop'|…)` groups and their cue keys.
   - Each piece gets a soft mask: its structure pixels, minus earlier pieces, grown by 6 px.
   - The skin's alpha is the union of the piece masks, so the white panel around the figure stays the original page and only the drawing changes.
7. **Lock meaning colours by hue, not by pasting.**
   - Pasting the flat colour regions back looks like stickers.
   - Inside each meaning region, the output's lightness (LAB L) is kept and a/b are pulled toward the map colour, 80 % at the centre fading to 0 at the edge.
   - The check is hue and chroma ΔE (ΔC and ΔH ≤ 10), not full ΔE76, because shading changes L on purpose.
8. **A structure check that can pass.**
   - Edge IoU ≥ 0.80 between a thin-line plate and a shaded render fails even when the render is perfect: the render adds shading edges, so precision falls.
   - Checks used instead:
     - **(a) recall** of plate structure edges in the output within 3 px, at least 0.80;
     - **(b) background cleanliness:** below 2 % of the pixels outside the dilated silhouette differ from the panel colour, so no invented parts;
     - **(c) leader endpoints:** every leader line's end on the drawing lands on a non-background pixel of the same piece in the output.
   - IoU is still computed and logged.
9. **Ambient motion is SVG plus CSS on the scene timeline, never JS.**
   - Gas-flow dashes: `stroke-dashoffset` keyframes on paths inside the gas masks.
   - Light sweep: a moving gradient rect masked by the silhouette.
   - Push-in: a 2 % scale on the skin group over the scene.
   - Spark glow: an opacity pulse on the existing spark, which stays in the original layer.
   - Every animation uses `--d` from the cue, the same mechanism as the engine. The player sets `currentTime` on every animation, so seeking and frame export stay in sync.
   - There is no mechanism motion: no scene in this lesson has a code-animated mechanism, so nothing is animated beyond the reveals and the ambient effects.
10. **No engine change is needed: the hook lives in the lesson source.**
    - The lesson already has an `EXTRA(R,ICON)` function. `lesson_skin.py` appends a `SKIN_EXTRA` that chains the existing `EXTRA`, then:
      - wraps `R.bookfig`: the skin markup (`<image>`s with masks and reveal classes) goes into the figure's own nested `<svg>`, through `fig.defs`, so it shares the figure's viewBox and lines up to the pixel. The structure items are hidden by index.
      - wraps each skinned scene's `vis` / `wv` / `rv` function: it returns the skin, followed by the original drawing with the structure elements hidden. It uses `DOMParser` on the function's output; the browser has it, and so does Playwright.
    - Text, leaders, arrows, glows, dial and stamps keep their own animations and cues unchanged.
11. **Size.**
    - WebP skins at the figure's display size: about 1440 px wide for a bookfig, 640 for a vis panel. Quality 82 is about 60–150 KB each.
    - Masks are 8-bit WebP at half resolution, blurred.
    - Estimate +1.5 MB, inside the +6 MB cap. The build fails if the cap is exceeded.
12. **Where each step runs.**
    - In the workspace (free): extracting, sorting elements, plates and masks (Playwright and Chromium are already here), compositing, the checks that need no model, and the rebuild and sheet.
    - On the pod: only SDXL, ControlNet and IP-Adapter in ComfyUI, rapidocr (PaddleOCR models in ONNX, Apache-2.0) and LaMa for stray letters, and the CLIP style score.
    - The pod lives for about 25 min: an RTX 3090 or A40, no volume, container disk only.
    - Transfer:
      - to the pod: the plates go on branch `figtest/lesson_skin` and are fetched from `raw.githubusercontent`;
      - back from the pod: one zip through the browser.

## Predicted failures and fixes

| # | prediction | fix built in |
|---|---|---|
| 1 | SDXL draws letters and numbers on parts. That happened in every Qwen-Image vehicle test today. | Negative prompt; rapidocr on every output; LaMa on boxes under 6 % of the image; recheck; any OCR hit left → keep the original. |
| 2 | The model adds parts, such as a second cylinder or bolts. | Background-cleanliness check; the skin's alpha is the plate silhouette, so anything outside it is cut away anyway. |
| 3 | Thin schematic lines (2–3 px) are lost at 1024 px. | Render plates at 2× (stroke ≥ 4 px); ControlNet strength 0.85, end 0.8. |
| 4 | Hatching and dashed lines (e.g. the crank circle `stroke-dasharray`) read as texture. | The flat plate solidifies dashes, and hatch fills become flat. The dashed crank circle is overlay (it is a motion hint), not structure. |
| 5 | Sorting gets a few elements wrong, e.g. a valve stem thin enough to look like a leader. | A leader must be thin **and** end within 24 px of a text box; everything else is structure. Each scene gets a sort sheet for review. |
| 6 | Colours drift: the flame turns red-brown, and the "fresh charge" blue turns cyan. | Hue lock (change 7) plus the ΔC/ΔH check; most meaning colours are overlay anyway (gas dots, arrows, flames), so they never pass through the model. |
| 7 | The style differs between scenes. | IP-Adapter on the first approved skin, the same seed, the same prompt template; a CLIP image-similarity check against the reference (≥ 0.80), logged. |
| 8 | Reveal masks show slivers of later pieces early. | Masks = piece minus all earlier pieces; pieces drawn in cue order. |
| 9 | Skin and original drift apart. | The skin sits inside the same nested `<svg viewBox>` (bookfig) or the same `<g transform>` (vis). |
| 10 | Big data URIs break `lesson_build` or the size limit. | Measured after the build; budget 6 MB. |
| 11 | A wrapped `vis` throws for one scene. | try/catch in the hook falls back to the original drawing, logged once in the console; `lesson_sheet` reports page errors. |
| 12 | The light cone or glow lands in the skin. | Glows are overlay by rule (flame/spark paths, `IC_flame`, `IC_spark` shapes); the prompt carries no lamp or beam wording (learned in the anime test). |
| 13 | Pod setup eats the budget. | Template-free PyTorch pod, three model downloads in parallel. Today the anime setup took about 2 min to the first image. |

A scene that fails any check keeps its original drawing, and the reason goes in `report.md`.

## Deliverables

- **The lesson:** `B.Tech\Auto\Internal Combustion Engines\html\me-ic-u1-L2_four-stroke-two-stroke-si-and-ci_v5.html`, a new file next to the original; nothing is overwritten.
- **`report.md`:** per scene, upgraded or kept, the scores, the reason, GPU minutes and cost.
- **`before_after.jpg`:** the end frame of each picture scene, original next to v5.
- **On branch `figtest/lesson_skin`:**
  - `lesson_skin.py`, runnable for any lesson: `python3 lesson_skin.py <lesson.html> --style engine|bio|circuit|anatomy`;
  - the ComfyUI workflow JSONs, the pod script, `plan.md` and the report.

---

# Phase 2: motion bake-off (rethought before building)

Phase 2 starts only when phase 1 works. "Works" means three things: the bold stills pass leaves at least one upgraded scene of u1-L2 passing every check; `_v5.html` builds with `--reuse`; and `lesson_sheet --frames --play` ends clean. If no still passes, phase 2 does not start and none of the $5 is spent, because every lane needs a restyled still to begin from.

## What I found before designing

- **The v2 rig is a different drawing from the original bookfig.** v2's `twoStroke` is its own geometry (TS: r 60, l 252, origin 170/149, scale 1.12), drawn from the slider-crank law. Phase 1's restyle of the original bookfig cannot be the first frame of a rig-driven clip, because the parts would sit in different places.
  → **Lane B restyles the rig itself.** Rig frame 0 has its text, labels, glows, dial and gas hidden. That frame goes through the phase-1 still pipeline, and the result is the first and last frame for VACE.
- **v2 has its own narration**, different from the original's mp3 and words.json. Its labels are drawn for the rig geometry. A clip timed to v2's crank phase therefore only fits v2's audio.
  → **Lane B is built on the v2 source** as a new page, `..._v6.html`: v2 plus the stills hook plus the sprite. `_v5.html` stays the original plus the stills. Nothing is overwritten.
- **The rig is already cue-locked.** `tsClock` derives the period P (3.0–4.6 s, about 3.9 s here) and the phase from the cues "uncovers the exhaust" and "Next, the transfer". The exhaust port opens on its word, and the second scene carries the phase on, so the cut between scenes is seamless.
  → **The sprite reuses the rig's own `--P` and `--D`.** No new timing is computed for lane B, so the ports open on the cue words by construction.
- **The rig's gas is meaning-coloured overlay** (fresh charge blue, burnt orange, exhaust grey; scale and opacity keyframes).
  → **The video model animates only the metal.** Gas, lamps, arrows and labels stay live code drawn over the sprite, so the colours stay locked. This is the same split as phase 1's structure and overlay.

## Figures chosen (all from Internal Combustion Engines)

| lane | lesson · scene | why |
|---|---|---|
| A whole object | u2-L4 #10 "The centrifugal governor: the flyballs" | a real 3D object (spindle, arms, two balls, sleeve). The turbo layout (u4-L3 #3) and the dynamometer (u5-L2 #9) are flat schematics with an engine box and boxes; in 3D they would be pancakes. |
| A cutaway | u1-L2 #3 two-stroke bookfig (phase-1 still) | expected to fail: a section plane has no back. |
| B mechanism | u1-L2 v2 #3 and #4 `twoStroke` (cyl and case focus) | the rig gives the exact crank angle every frame. |
| C flow | u2-L4 #7 "Five jets in the bowl, half a millisecond in" | spray jets grow from the nozzle to the wall on the cue "at 0.5 ms": a state change, so FLF2V. |
| C fallback | u4-L3 #16 "Three scavenging layouts" (loop cylinder) | a looping gas flow (I2V with first = last). |

The pages built are therefore:

- u1-L2 `_v5` (original + stills + lane A cutaway, if it passes);
- u1-L2 `_v6` (v2 + lane B);
- u2-L4 `_v5` (stills + lanes A and C).

All three are new files.

## Timing contract (all lanes)

1. `lesson_extract` gives `words.json`. A scene's cues give its segment boundaries: [scene start, cue 1, cue 2, …, scene end].
2. **Segment clip.** A segment of S seconds plays one clip over exactly S seconds:
   - frames generated F = 4n+1 at the model's native fps (Wan 16, LTX 24);
   - the clip is played over S seconds through a sprite with `steps(F′)`, where F′ is the number of sprite frames kept;
   - if S > 1.5 × (F−1)/fps, RIFE interpolates the clip first (Practical-RIFE, MIT), so playback never stretches more than 1.5×.
   - The models never set the timing.
3. **Loop clip** (lane B, and lane C's fallback):
   - one period plays with `animation-iteration-count: infinite`, duration = the period, delay = the phase;
   - the last frame is dropped, because it equals frame 0.
   - One sprite then serves any number of segments, which is the main saving in MB.
4. **Sprite sheets:**
   - a grid with cols = floor(8000 / w) and rows = ceil(F′ / cols), so no image exceeds 8000 px on either side;
   - WebP, q 72–80, cropped to the moving part's bounding box (not the whole figure), at 1× page size;
   - two nested `<g>`s: the outer one runs `translateY` with `steps(rows)` over the duration; the inner one runs `translateX` with `steps(cols)` over duration/rows, repeated `rows` times;
   - a `clipPath` cuts out one cell.
   - These are ordinary CSS animations on `--d`, so the player's `currentTime` scrub, `lesson_sheet --frames` and `STATIC` all work unchanged. In `STATIC` the still shows.
5. **Holds:** the still shows until its segment starts, and the sprite holds its last frame after (`fill-mode: both`). Labels stay overlay and keep their original cues.

## Lane designs (improvements over the brief)

**A, 3D.**

- Pixal3D first. It is pixel-aligned, so its input view is known and the settled frame needs no pose search. TRELLIS.2 is canonical-space, so it needs a pose search: render a yaw/pitch/roll/scale grid against the plate silhouette, keep the best edge IoU, then refine.
- Mesh → transparent PNG frames with pyrender (EGL) on the pod. nvdiffrast is not used because it is non-commercial.
- **Camera path:** start 25° off in yaw, ease-out to the plate view over min(3 s, time before the first label cue − 0.3 s), then hold. If less than 1.5 s is available before the first label, there is no orbit and the scene keeps its still.
- Labels fade in only after the settle: the hook delays any label whose cue falls before the settle to the settle time + 0.2 s. This is logged.
- **Check:** settled-frame edge IoU ≥ 0.80 against the plate, and the leader ends land on the mesh.
- **Added check:** thickness ratio (mesh depth / width) ≥ 0.15. Below that it is a cardboard cut-out, and that fails.

**B, rig → VACE.**

- **Control video:** one crank turn rendered from the v2 page with Playwright, every 1/16 s, at the rig's own keyframes:
  - text, labels, leaders, lamps, dial and gas hidden by role (the `analyze.js` sorter);
  - lineart = the rig's strokes, thickened;
  - pseudo-depth from layer order (casting far, crank, rod, piston near), because a 2D rig has no real depth. Union control uses lineart first and depth as a weak second.
- **VACE 14B:** reference image = the restyled rig frame 0; first and last frames given with mask 0, everything between mask 1; F = 4n+1 nearest to P × 16 (P ≈ 3.9 s → 61 or 65); 480 × 704 portrait (both divisible by 16) for the cylinder crop.
- **Baseline:** Wan 2.2 I2V A14B from the same still with the prompt "the crank turns one revolution", and no control.
- **Checks:**
  - **piston crown:** each frame, track the crown with NCC template matching of the frame-0 crown patch in the piston column; compare with `TS.cy − tsPin(θ) − a`, mapped to page px; |Δ| ≤ 3 px in at least 95 % of frames.
  - **seam:** the first and last frames have SSIM ≥ 0.97 and edge IoU ≥ 0.9.
  - **drift:** outside the moving parts' rig mask, the mean |Δ| from frame 0 is < 6. Anything outside is composited back from the still anyway.

**C, masked flow.**

- **Fluid mask:** the union of the jets' rendered areas at the end state (the analyzer's tint/gas roles), dilated 8 px and feathered 6 px.
- The start-state still (jets hidden) and the end-state still (jets shown) both come from the phase-1 pieces, so they share one restyle. FLF2V runs between them.
- Each output frame is the still outside the mask plus the generated frame inside it.
- **Checks:**
  - motion inside the mask is real: mean Farnebäck flow ≥ 0.5 px/frame;
  - the end frame matches the end still: ΔE ≤ 10 in the mask;
  - the jet tip reaches the wall circle at the cue time ±2 frames.

**LTX-2.3** (B and C, if they fit): IC-LoRA Union Control ref0.5 with the same control video (canny + depth). Its native fps is 24, so its frame count follows LTX's 8n+1 rule, not Wan's 4n+1.

**MiniMax H3 video:** test only, run last and only if budget is left. Its licence excludes some territories and needs a paid Comfy licence for local commercial output, and the earlier H3 test already ruled it out for this series. It can never be the recommended method.

## Licences checked today

| model | licence | use here |
|---|---|---|
| Wan 2.1 VACE 14B, Wan 2.2 I2V A14B, Wan FLF2V | Apache-2.0 | OK |
| TRELLIS.2-4B | MIT; ComfyUI's native port dropped nvdiffrast/nvdiffrec (NVIDIA non-commercial) | OK |
| Pixal3D | MIT on the repo, but EU-gated, a NOTICE of third-party terms, and DINOv3 conditioning (Meta's own DINOv3 licence) | check NOTICE and DINOv3 terms on the pod before use; log them in the report |
| LTX-2.3 + IC-LoRAs | LTX-2 Community Licence: free for commercial use under US$10 M annual revenue; Gemma 3 text encoder under Gemma terms | OK under the threshold |
| MiniMax H3 | H3 Community Licence, territory clause, paid local commercial licence | test only |
| Lightning / lightx2v step-distill LoRAs (optional speed-up) | to check on the pod | only if Apache/MIT |
| RIFE (Practical-RIFE) | MIT | OK |

## Pod and budget

- **GPU:** one A40 48 GB (about $0.44–0.59/hr). Wan 14B fp8, VACE and Pixal3D all fit in 48 GB; 24 GB would force offloading and double the time.
- **Container disk:** 160 GB, no volume. Weights:

  | weights | size |
  |---|---|
  | VACE 14B fp8 | about 17 |
  | Wan 2.2 I2V high + low fp8 | about 28 |
  | umt5 fp8 | 7 |
  | Wan VAE | — |
  | Pixal3D + TRELLIS.2 + DINOv3 | about 20 |
  | SDXL + Union | 10 |
  | LTX-2.3 fp8 + Gemma | about 40 |
  | **total** | **about 125 GB** |

- **Order:**
  1. phase-1 bold stills
  2. lane C
  3. lane B
  4. lane A
  5. LTX
  6. H3
- Each lane's zip is pulled as soon as it is done, so a crash loses at most one lane.
- **Estimate:** setup 25 min, phase 1 20 min, C 25, B 35, A 25, LTX 25. About 2.6 h, or **$1.2–1.6**. Stop at $5 total for phase 2 whatever is left.

## Predicted failures (phase 2) and the fix built in

| # | prediction | fix built in |
|---|---|---|
| P1 | Restyling the original bookfig and animating with the rig puts parts in two places. | Lane B restyles rig frame 0 (found above). |
| P2 | Sprite MB blows the +6 MB cap: 65 frames × 1440 px × 2 scenes is about 8 MB. | Crop to the moving bbox, 1× page size, one loop sprite reused across segments, q 72. Projected lane B about 1.2 MB, lane C about 0.8 MB, lane A about 1.5 MB. The build fails over the cap and drops the largest sprite first (that scene keeps its still). |
| P3 | VACE ignores first = last and the loop pops at the seam. | SSIM seam check; if it fails, an 8-frame crossfade of the tail into the head. If that still fails, the scene keeps its still. |
| P4 | VACE follows the lineart but redraws the piston with the wrong thickness, or as a "different" piston. | The crown check is on the tracked crown, not on appearance; the reference image is the restyled still; control strength 1.0 first, then 0.8. |
| P5 | The plain I2V baseline invents motion: the whole engine wobbles, the camera pans, the piston moves out of phase. | Expected; it is the control case. It is reported, never kept unless it passes the same crown check (it won't). |
| P6 | Gas overlay (live code) and the restyled bore disagree by a few px. | The crown check passing implies the bore and piston match the rig within 3 px; the gas uses the rig geometry. |
| P7 | 3D from a schematic gives a pancake or a hollow shell, and the governor balls fuse with the arms. | Thickness ratio check; Pixal3D's pixel alignment keeps the front right; the orbit is only 25°, so the back is never seen. |
| P8 | The cutaway's section face is filled in, or the back becomes the casting's outside. | Expected fail, kept as the reported case. The settled IoU may pass while the orbit looks wrong, so the orbit frames get an eye check with a written verdict. |
| P9 | TRELLIS.2's best pose never reaches IoU 0.80 because its canonical shape differs in proportions. | Pose plus anisotropic-scale search; if still below 0.80, fail and keep the still. Pixal3D is the one expected to pass. |
| P10 | Labels whose cue falls inside the orbit appear late and break "labels on cue". | The orbit is shortened to end before the first label cue (min 1.5 s, else no orbit). |
| P11 | Wan changes the restyled colours over 5 s (hue drift, darkening). | Outside the mask it is composited (C) or the rig mask is used (B); a ΔE ≤ 10 check per frame inside; the colour-lock step from phase 1 is applied per frame. |
| P12 | FLF2V "morphs" the jets (cross-fade) instead of growing them. | Jet-tip-reach check against the cue; prompt "the spray jets shoot outward from the nozzle"; second try with I2V from the start still plus last-frame guidance. |
| P13 | `steps()` on grid sprites flickers on seek (off-by-one row change). | Integer frame math: duration/rows exact to the ms, and a test that the frames at k × dt show cell k (checked by sampling pixels with Playwright). |
| P14 | The 4n+1 frame rule and segment lengths: a 0.6 s segment gives only about 10 frames. | Segments under 1 s merge into the next; loop sprites ignore segment lengths. |
| P15 | Model text on parts (as in the stills). | rapidocr on frames 0, mid and last; LaMa on all frames over the same boxes, or fail. |
| P16 | The disk fills or the downloads stall with 125 GB of weights. | 160 GB disk, `hf download` with xet; each lane's weights are downloaded just before it, and the previous lane's weights are deleted. |
| P17 | Rendering meshes needs EGL and fails headless. | pyrender with `PYOPENGL_PLATFORM=egl`; fallback: a 60-line torch z-buffer rasteriser for vertex-coloured meshes (no extra deps). |
| P18 | The workspace has no package network, so trimesh, pyrender and RIFE cannot run locally. | All of those run on the pod; the workspace does only Playwright, ffmpeg, OpenCV and the checks. |
| P19 | The side-by-side MP4 drifts from the audio. | Both halves are rendered with `__frame(t)` at exactly 1/30 s steps; audio is cut from the lesson mp3 at T[i] … T[i+1]; ffmpeg `-shortest`. |
| P20 | The budget is eaten by retries. | Two tries per method per scene, hard; a live $ log per job from ComfyUI history seconds × the pod rate. |

Any scene that fails a check keeps its original drawing (or its phase-1 still, if that passed), with the reason in `report.md`.

---

# Phase 2, revision B (user's update, 22 Nov 17:52–17:55 IST): this replaces the lane picks above

**Input is always the ORIGINAL lesson** `me-ic-u1-L2_four-stroke-two-stroke-si-and-ci.html`. No `_v2`/`_v3` anywhere: the v2 control frames and copies were deleted, and the other lessons (governor, jets, turbo) are out of scope. **Budget for the whole bake-off: $8, hard. Stop and report before going over.**

## A. Every four-stroke and two-stroke figure scene, in ALL methods, same narration and cue timing

Scenes: **s03** (two-stroke near BDC, bookfig), **s04** (crankcase pump, bookfig), **s05** (four strokes, four cells, notebook vis), **s19** (answer 1, two-stroke, pa vis), **s23** (answer 3, two-stroke, pa vis).

| method | what |
|---|---|
| 1a | restyled still → Pixal3D / TRELLIS.2 mesh → perspective render, slow orbit that settles on the original view |
| 1b | a perspective 3D-look image of the same figure (ControlNet from the original lines) → image-to-video, one clip per cue segment; start-state and end-state images (FLF2V) where the scene changes state on a cue |
| 2 | restyled flat still (same view as the original) → Wan 2.2 I2V / FLF2V, one clip per cue segment, start/end state images on the cues. No control video |
| 3a | split the original figure's SVG into its own parts → motion recipe (piston, rod, crank, centre, radius, rod length measured from the drawing) → move those original shapes with the slider-crank law. CSS on the scene timeline, no AI |
| 3b | the same motion as control video (lineart, depth) → Wan VACE, first frame = the restyled still |

- Four-stroke figure: also move the valves (open/close at the angles the lesson states).
- **Recipe (method 3):** Playwright splits the figure (each shape's id, bbox, fill). A local VLM proposes which elements are piston, rod, crank, fixed body, from the figure's own labels and leader ends. Code measures the geometry and checks it: the rod must reach from pin to crankpin; the piston must stay inside the bore over a full turn. If the figure can't be split or the recipe fails: the scene keeps restyled still + reveals + ambient motion, logged as "needs a hand-built rig".
- **Report honestly:** port opening angles as drawn against the angles the narration states; how many mechanism figures animate automatically from originals, with the failure reasons.
- **Timing:** clips play over exactly the cue-to-cue seconds; models never set timing.
- **Labels:** the original's labels, leaders and glows on top wherever the view matches the original; on perspective views only on the settled front view.
- **Checks** as before. A method that fails a check is still shown in the comparison, marked FAILED with the reason.

## B. All other figure scenes: method by type

- Whole objects → 3D orbit. (None in this lesson.)
- Flows (gas, spray, flame, coolant) → masked image-to-video: **s12** (SI against CI: gas dots, spark, flame, spray), **s16 wv/rv** (CI trap: gas, injector spray).
- Everything else → restyled still + reveals + ambient motion. Charts (s09, s11) are never restyled.

## Deliver

1. For each section-A scene, ONE comparison video with the narration audio, panels side by side: original | 1a | 1b | 2 | 3a | 3b.
2. The lesson built three times (`_m1`, `_m2`, `_m3`), each using one method for the section-A scenes and section B for the rest. `lesson_sheet` must end clean for each. (`_m1` takes 1a or 1b per scene, `_m3` takes 3b or 3a per scene: whichever passes its checks, 3a/1a first on a tie; the choice is logged.)
3. `report.md`: per method and scene: pass/fail, what went wrong, GPU seconds, $ per scene, MB added, and a ranking.

## Design decisions for revision B

- **One pose function serves everything.** The recipe gives, for a crank angle θ, an affine matrix per moving element in the figure's own frame. From it come: the CSS keyframes of 3a (every 5°), the control frames of 3b, and the start/end state plates of methods 1b and 2 (the original shapes moved to the angle at each cue, then restyled with the same seed).
- **Crank clock (3a/3b):** constant speed. Period P is fitted so the first port event lands on its cue word and the second on its word one turn later: P = Δt / (1 + Δθ/360), kept if 3 s ≤ P ≤ 5 s, else P = 4 s with the first event on its word.
- **As drawn against as narrated (s03/s04):** crank centre (290, 382), r = 32, rod l = 169, crown at BDC 205. The drawn exhaust edge (y 150) opens at about 40° after TDC (140° before BDC) and the transfer edge (y 165) at about 70° after TDC (110° before BDC); the narration says 60° and 45° before BDC. The inlet port sits on the crankcase wall where the drawn piston never covers it. These go in the report as measured.
- **s05 (four cells):** no crank is drawn. Stroke is measured from the cells themselves (pistons drawn at TDC in two cells and BDC in the other two); each cell plays its own stroke on its cue and ends in the drawn state; the open valve lifts at the start of its stroke (lesson: inlet open on intake, exhaust open on exhaust, both closed otherwise). Rod length is not drawn: l = 3.5 r is assumed and flagged.
- **s19/s23:** one cylinder, one piston position, no crank: the stroke cannot be measured. The recipe infers it from the port edges (the crown must cover the highest port at TDC) and is flagged "inferred", or fails to "needs a hand-built rig".
- **Sprites:** AI clips go in as grid sprites cropped to the figure, 8–12 fps; MB is reported per method. The +6 MB rule is a check: a method over it is marked FAILED (size) in the comparison.
- **Captures:** every panel of the comparison videos is captured from a built lesson page with `__frame(t)`, so timing, labels and cues are the real ones.

---

# Phase 3: MiniMax H3 cinematic test (user's ask, 23 Nov 11:24–11:37 IST)

**Ask:** use MiniMax H3; the clips can be made separately and added to the HTML; prompt to the level of the engine-assembly scene in the reference trailer; build pre-emptive steps into the workflow; try all 3 methods in H3. Any region, any GPU. Cap for this run: $2 (inside the $8 bake-off budget).

## The level to reach (what the reference scene does, 48–54 s)

- **Setting:** dark, gritty workshop; hard shafts of cold window light on the floor; haze.
- **Colour:** near-monochrome steel-grey; one warm accent (the bores glow red-orange as they fire).
- **Materials:** bare cast aluminium and machined steel, fine casting detail, crisp highlights, deep blacks.
- **Camera:** low and close, shallow focus, quick push-ins; each beat lasts under a second.
- **Motion:** parts fly in with motion blur and seat in mechanical order (driveline, crank and pistons, front cover and pulleys, head, exhaust manifold).

The trailer is the quality bar only. None of its frames, cars or logos go into a model; the prompts are original and name no brand.

## What changed from phase 2

- The clip is a **standalone video** placed in the lesson, not a layer that must sit under the figure's labels. So the white panel, the label alignment and the edge-IoU check no longer apply to it.
- The picture is **photoreal**, so each engine is drawn once as a complete machine. The two-stroke of scenes 4 and 5 is one drawing shown as two views: the two are merged (every shape is the original). The four-stroke is cell 1 of scene 6; its crank, full rod, crankcase and head block are **added** (the drawing has none) and are flagged.
- The recipe from phase 2 still gives the motion: a `run` control video (slider-crank law; valve lift for the four-stroke) and an `asm` control video (the original shapes fly in and seat in order, then one turn).

## The three methods in H3

| method | keyframe (H3 Image edit of the bold plate) | video (H3) |
|---|---|---|
| 1. 2D → perspective 3D → video | photoreal three-quarter view | first-frame clip (run); last-frame clip (assembly ends on the keyframe) |
| 2. 2D image → image-to-video | photoreal flat front view (same view as the figure) | first-frame clip (run); first+last-frame clip (BDC → TDC) |
| 3. SVG → animate | same flat keyframe as picture reference | reference-to-video with the recipe's control video as the motion reference (run and assembly) |
| baseline | none | prompt only (assembly) |

## Pre-emptive steps built into the workflow

1. **Keyframe gate.** No video starts until its keyframe passes: the plate's outline is still there (flat view), OCR finds no words, and a contact sheet is checked by eye for people, hands, logos and missing parts. Two tries per keyframe.
2. **Smoke test.** One short, small clip per node path (first frame, last frame, first+last, reference video) before the batch, so a wiring or shape error costs seconds.
3. **Sizes.** Canvas 960×544 (multiples of 32). Every input image is pre-sized to the canvas, because the node stretches the first frame and centre-crops the last.
4. **Frames.** 124 (17k+5) at 24 fps; reference videos are encoded at exactly 24 fps.
5. **Prompt hygiene.** Every prompt ends with the same guard line: no people, no hands, no text, no letters, no numbers, no logos, no brand names.
6. **Audio.** H3 writes sound with the picture; it is dropped. The lesson's narration is the only audio.
7. **Meter.** GPU seconds per job from ComfyUI; stop at the cap.
8. **Pull per stage.** Keyframes are downloaded before the videos start; clips after each batch.
9. **Motion check.** Where the view is the figure's (methods 2 and 3), the piston is tracked against the recipe. Other clips are judged from frame strips, and the report says so.
10. **Region.** The pod sits outside the four territories the H3 licence excludes.

## Predicted failures

| # | prediction | built-in answer |
|---|---|---|
| H1 | The keyframe edit redraws the engine (extra cylinders, a full car engine) instead of keeping this layout. | Outline check against the plate; instruction says "keep every part in the same place"; second try with the bold plate at higher contrast. |
| H2 | The edit paints part names, numbers or a maker's badge on the castings. | OCR gate; guard line; LaMa is not used here (it would smear photoreal metal): a failing keyframe is redone. |
| H3 | Image-to-video keeps the look but the piston drifts, stalls or the rod bends (as Wan did). | Expected for methods 1 and 2; measured against the recipe; not hidden. |
| H4 | Reference-to-video treats the control video as loose inspiration, not as motion to follow. | Prompt states each reference's role; tracked against the recipe; a second try uses the non-turbo schedule (references hold better). |
| H5 | The assembly clip morphs parts out of smoke instead of flying solid parts in. | Prompt asks for rigid parts and motion blur; the SVG-driven assembly (method 3) is the control case. |
| H6 | Turbo steps soften motion and detail below the level asked for. | One clip is repeated without turbo to show the difference and its cost. |
| H7 | A 33B model is slow on an A40. | Smoke tests give seconds per clip before the batch; switch to a faster GPU if a clip costs more there than on the fast one. |
| H8 | 50 GB of system RAM is short for a 27 GB text encoder plus a 21 GB model. | Encode text first, then free it; the smaller text-encoder file is the fallback. |
| H9 | The clips are dark; inside a white lesson panel they look like a black box. | They are placed as their own picture, full panel, with a short fade; this is a layout choice for the lesson and is shown in one sample page. |
| H10 | A photoreal clip cannot carry the figure's labels. | It plays before the first label cue; the labelled figure (method 3a) follows. |
