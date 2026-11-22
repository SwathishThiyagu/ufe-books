# lesson_skin: status (22 Nov 2026, 14:50 UTC)

**The bake-off (plan.md, "Phase 2, revision B") is finished.** The pod `cdntieew22js17` is terminated; billing shows $0.000/hr; balance $7.26 (this run: $0.89 of the $8 budget).

- Results: `report.md` (also `bake/results/`), five comparison videos in `bake/results/compare/`, `before_after.jpg`, `checks.json`, `builds.json`, the recipes and the ComfyUI workflow JSONs.
- Lessons (on the PC, beside the original): `..._m1.html`, `..._m2.html`, `..._m3.html`, `..._v5.html`. Sheet check clean for all four.

## How to re-run (local parts; `/home/claude/ls/p2` in the session, `bake/` here)

1. `node bake/mech/split.js <lesson.html> <analysis.json> <fig root>`: each figure's own shapes.
2. `python3 bake/mech/recipe.py <fig root> <sid>` then `python3 bake/mech/mech.py clock|css <fig root> <sid>`: recipe, clock, 3a keyframes.
3. `python3 bake/plan.py`: the pod package (`bake/pod/`). On a fresh RunPod PyTorch pod: `bash setup.sh <raw url> base|wan|vace`, then `stills.py`, `wan.py`, `vace.py`, `tri.py`, `vlm.py`, `vlm2.py`, `ocr2.py`.
4. `python3 bake/assemble.py st 3a 2 1b 3b 1a`, `bake/finalize.py`, `bake/compare.py`, `bake/report_text.py`.

## Not done

- `lesson_skin.py` (the one-command entry point of phase 1) is not re-wired to this pipeline.
- LTX-2.3 and MiniMax H3 video were not run. RIFE was not needed.
- Licences of the lightx2v speed LoRAs and of Pixal3D's third-party parts were not checked on the pod.
