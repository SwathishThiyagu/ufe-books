# lesson_skin: status when paused (22 Nov 2026, 07:10 UTC)

**Paused at the user's request.** The pod `lesson-skin-test` (RTX A5000, $0.28/hr) is terminated and billing shows $0.000/hr.
- This session's GPU cost: about $0.13 (balance $8.28 → $8.15).
- The pod had no volume, so its SDXL outputs are gone. Rerunning them takes about 5 min of GPU.

## Done

- **plan.md:** the design changes, the predicted failures and their fixes.
- **`analyze.js`:** sorts every picture element into structure or overlay (text, leader, arrow, callout, tint, gas, glow, dash). It skips charts (scenes 9 and 11) and renders the structure plates, piece masks and overlay views.
  - Plates are clipped to the figure's own viewport, at 3× scale.
- **`prep.py`:** writes the SDXL inputs, silhouettes, piece partitions and prompts.
  - `--grow N` sets how thick the restyled parts are: 6 for the mild pass, 16 for the bold pass.
- **The hook:**
  - `skin_hook.js` plus `finish.py`, proven end to end with stand-in skins. The fake `_v5` build passes the `lesson_build` check, and frames line up exactly.
  - Images are stored as data and turned into blob URLs in the browser. This avoids base64 text that happens to spell "NaN" or "undefined", which fails the engine's check.
- **Pod runs** (SDXL base 1.0 + xinsir ControlNet Union canny, about 10 s per image on an A5000):
  - a/b (line plates, denoise .58/.70): output ≈ input, so no visible restyle.
  - c/d (denoise 1.0/.9): redraws the outline as line art and invents parts and dimension lines in the empty space.
  - e/f (metal-filled plates in `pod/in2`, denoise .70/.82, ControlNet .6/.5 ending at .6): pistons and heads come out as shaded metal. The walls stay thin, so the upgrade is mild.

## Next (planned)

1. Run the **bold pass**:
   - plates: `pod/in3` (thick solid parts, grow 16) with `pod/jobs_grow16.json`;
   - denoise about .9, ControlNet about .5, ending at .6;
   - prompt adds "rendered as solid three-dimensional metal parts", and the negative adds line-art, blueprint and dimension-line terms. This is the `pod_gen3` patch.
   The user allowed a completely different look, as long as the parts stay where the labels point.
2. Run `finish.py`. It picks, per scene, the passing variant with the strongest visible change. The gates:
   - recall ≥ 0.80;
   - every leader end lands on a part;
   - OCR has run and leaves 0 text;
   - mean change ≥ 15.
3. Then the remaining steps:
   - `lesson_build.py --reuse`;
   - `lesson_sheet.py --frames --play`;
   - copy `_v5.html` beside the original;
   - write the report and the before/after sheet.
