# lesson_skin bake-off: live status (22 Nov 2026, 13:10 UTC)

**Spec:** `plan.md`, section "Phase 2, revision B" (original lesson only; six-way comparison; budget $8 hard).

## Pod (RUNNING, must be terminated at the end)

- RunPod pod `cdntieew22js17` ("vitreous_magenta_marsupial"), 1× A40, $0.61/hr, 160 GB container disk, no volume. Started 12:47 UTC. Balance before: $8.15.
- Jupyter in the browser pane (tab-1). ComfyUI on 127.0.0.1:18188 (not exposed). Work folder `/workspace/bake`.
- `runall.sh` chain (background): stills → wan m2 s03 → vace s03 → 3D pixal → 3D trellis → wan m2 (all) → vace canny → wan m1b → wan flow → vace depth → vlm2 → ocr2 → `alldone.txt`.
- Results: zip `/workspace/bake/out` (stills, states, clips, glb inputs, `*.json`, `../log.jsonl`) and download through the pane (link injected with `DL('name.zip')`, real click at (150,80)); the file lands in `C:\Users\swath\Downloads` as a random `.tmp`; stage it and unzip into `/home/claude/ls/p2/res/`.
- **At the end: Stop → Terminate the pod, confirm $0.000/hr on the billing page, report the balance.**

## Local pipeline (`/home/claude/ls/p2`, mirrored in `bake/` on this branch)

1. `mech/split.js` → `mech/fig/<sid>/elements.json` (each shape of the original figure, in its own frame).
2. `mech/recipe.py` → `recipe.json` (geometric proposer, or `--hybrid <vlm.json>`); checks: rod reaches the crankpin, piston stays in the bore.
3. `mech/mech.py clock|css|render` → clock (period, phase from the port cues), 3a keyframes, any-pose renders.
4. `bake/plan.py` → `bake/pod/plan.json` + assets (bold plates, masks, control frames, VLM sheets).
5. Pod scripts in `bake/pod/`: `stills.py`, `wan.py`, `vace.py`, `tri.py`, `vlm.py`, `vlm2.py`, `ocr2.py`.
6. `bake/assemble.py [st 3a 2 1b 3b 1a]` → `out/motion_<m>.json` + `out/checks.json`.
7. `bake/finalize.py` → method pages `out/m<m>/` and the lessons `..._m1/_m2/_m3` (with sheet check) → `out/builds.json`.
8. `bake/compare.py` → `out/compare/<sid>_compare.mp4` (original | 1a | 1b | 2 | 3a | 3b + narration).
9. Then: report.md, copy the three lessons + videos + report to the PC (`...\Internal Combustion Engines\html\` for lessons, `06_Figure_Tests\lesson_skin\` for the rest), commit, terminate the pod.

## Findings so far

- Recipe from the original drawing: passes for s03, s04 (crank from the sibling view), s05 (stroke from the cells; no crank drawn). Fails for s19, s23 (rod 20 units short of the crank circle; ports never covered) and for s12, s16 (one piston position, no crank).
- Ports as drawn (s03): exhaust opens 139° before BDC, transfer 110° before BDC; narration: 60° and 45°.
- VLM (Qwen2.5-VL-7B) full proposals: all failed the code checks; piston right in 5 of 7 cylinders.
- Method 2 first clips: piston off the recipe in over 90 % of frames. 1a (Pixal3D) s03: edge IoU 0.75 (need 0.80).
