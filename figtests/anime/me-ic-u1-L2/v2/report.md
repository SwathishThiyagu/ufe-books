# Anime layers v2: me-ic-u1-L2 (IC engines)

Run on 22 Nov 2026 on a fresh RunPod PyTorch 2.13 pod (RTX 3090, $0.51/hr, no volume). The pod is deleted and billing shows $0.000/hr.

## Setup

- **Generation:** Qwen-Image fp8 (Apache-2.0) in ComfyUI, built from the git source. 1664×928, 20 steps, CFG 4, shift 3.1, euler/simple.
- **Seeds:** 101 (main) and 202 (try 2). Regenerations use new seeds.
- **Cut-outs:** rembg with BiRefNet-general (MIT), then scaled to 1937×1080 and centre-cropped to 1920×1080.
- **Positive prompt:** the house style line plus the layer, ending with "no people, empty scene, no text, no logos."
- **Negative prompt:** exactly as specified.
- **Banned words:** no prompt mentions faces, helmets or riders. A script checks this before every run.
- **Cut-out wording:** cut-out layers carry an "isolated object on flat light grey" line, and a lighting line matched to the backdrop.
- **Prompts:** all in `scripts/anime_prompts_v2.json`. `prompt` is the first try; `prompt_v2` is the regeneration prompt where one was needed.

## Cost and time

| Item | Value |
|---|---|
| Pod time | about 52 min (05:46–06:39 UTC) |
| Balance | $8.72 → $8.28 = **$0.44** |
| Images generated | 35: 22 layers + 13 regenerations |
| Seconds per image | 78–83 s of GPU time (first image cold: 89.5 s) |
| Cut-out | about 25 s per layer, on CPU while the GPU kept generating |
| Setup | ComfyUI install plus 29 GB of models: 4 min to the first image |

## By-eye check of every layer

Every layer was checked at full resolution, with zoomed crops of any signboard, plate or badge.

**No layer contains a person, helmet or figure.** The v1 problem is gone.

| Layer | Main | Try 2 | Regenerated (why) |
|---|---|---|---|
| hook_bg | ✅ clean (residential street) | ⚠️ a paper notice on a pole shows faint lines that may read as print | ×2 each: the first prompt drew Devanagari shop signboards, and the "no boards" wording did not stop them. Moved to a residential street with no shops. |
| hook_mid (truck + stall) | ❌ tiny lettering on the door stripe | ❌ Tata-like grille emblem and badge lettering | ×3 / ×1: "dhaba" brought a painted "Dhaba" sign and a cook, menu boards came back, and the grille emblem stayed even in strict side view. |
| hook_fg (scooter) | ❌ script badge and stickers on the leg shield | ❌ script badge and plate lettering | ×1 / ×2: the plate and badges come back whatever the wording; "no badges or stickers" made them worse. |
| garage_bg | ✅ | ✅ | none |
| garage_mid (engine) | ✅ silhouette on a red stand | ❌ lamp and light cone baked into the cut-out | ×1: "lit from above by lamp light" drew the lamp and its cone. Reworded to "warm highlights on its top edges". |
| garage_fg (lamp) | ✅ (the floor pool is cut away) | ✅ | none |
| fuel_bg | ✅ (this is the old try 2, now the main layer) | ⚠️ the reseeded old main shows small round orange badges on the pump posts | ×1: the first main drew a Shell-like emblem on the canopy end. |
| fuel_mid (petrol pump) | ✅ blank orange panel | ✅ | none |
| fuel_fg (diesel pump) | ✅ blank blue-green panel | ✅ | none |
| outro_bg | ✅ | ✅ | none |
| outro_mid (car) | ❌ brand-like emblem and badge lettering on the boot | ❌ same, Mazda-like emblem | none: over budget |

- **Light cones and glows** sit only in the backgrounds (the garage pool and cone, the forecourt glows), except garage_mid try 2 as noted.
- **Smoke:** the hook background has the blue smoke trail. In the residential version it rises more than it drifts.

## Verdict

- **Clean and ready:** 15 of 22 files. These are every background (hook main, garage ×2, fuel main, outro ×2), the engine (main), both lamps, and all four pumps.
- **Not clean:**
  - the truck, scooter and car, all 6 files: Qwen-Image puts a badge, emblem or plate text on every vehicle it draws, whatever the wording;
  - the garage engine try 2 (cone);
  - two "⚠️" backgrounds with tiny marks.

  I stopped regenerating at the $0.50 cap.
- **Cheapest fix for the vehicles:** a LaMa paint-out of the badge, plate and emblem boxes on the six vehicle layers. It is a few seconds each, on CPU or the next pod. The alternative is drawing the three vehicles as simple vector art. More seeds would most likely repeat the problem.

## Files

- `layers/<scene>_<bg|mid|fg>.png`: the main layer (`fuel_bg.png` is the old try 2, see above). `…_try2.png` is the second try. All are 1920×1080; cut-outs are RGBA.
- `raw/`: the un-cut 1664×928 images. `rejected/`: every image that was regenerated.
- `contact_sheet.jpg`: bg | mid | fg | composite for each scene, main and try 2.
- `scripts/`:
  - `setup_and_run.sh`, `run_anime_v2.py`, `cutout_v2.py`;
  - `make_prompts.py`, which checks the prompt rules;
  - `patch_prompt.py`, `qctl.py`, `prev.py`;
  - `workflow_api_qwen_image_v2.json`.
- `logs/`: the run, regeneration and rembg logs, plus ComfyUI's history (exact GPU seconds for all 35 images).
