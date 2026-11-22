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
