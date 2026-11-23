# MiniMax H3 cinematic test (23 Nov 2026): stopped at the user's request

Input: the ORIGINAL lesson figures only (me-ic-u1-L2), plus two openly licensed reference engines from Wikimedia Commons.
Pod: 1x A40 (48 GB), $0.61/hr, 68 minutes, **$0.68** (balance $7.26 -> $6.58). Pod deleted, billing $0.000/hr.

## What ran

| Job | Count | Mean GPU s | About |
|---|---|---|---|
| H3 Image edit, 1 picture (keyframe 1920x1088, 6 steps) | 16 | 29 | $0.005 each |
| H3 Image edit, 2 pictures (stroke stills) | 4 | 49 | $0.008 each |
| H3 FL2VA, 8-step turbo LoRA (960x544, 124 frames) | 7 | 114 | $0.02 per 5 s clip |
| H3 Ref2VA + ControlNet, 8-step turbo (960x544, 124 frames) | 7 | 150 | $0.026 per 5 s clip |

Setup and the 95 GB of weights took about 2 minutes on this pod.

## What the three methods did (two-stroke, round 1, workshop look)

| Method | Clip | Result |
|---|---|---|
| 1. perspective keyframe -> video | 2S_m1_asm | Parts fly in and assemble on a timeline prompt. Looks close to the reference scene. Mechanism not checked (free camera). |
| 2. flat keyframe -> image-to-video, no control | 2S_m2_run | FAILED: invents a second rod and crank. Piston position error mean 24 px, max 69 px (stroke 70 px). |
| 3. lesson SVG motion as control video | 2S_m3_run | PASSED: one rod, piston follows the recipe. Error mean 3 px, max 9 px. |

## Round 2 (real references, no scenery, strokes)

- Keyframes from a 1928 side-valve single (public-domain drawing) and a two-stroke cutaway photo (CC BY 3.0, Markus Esper): photoreal on a plain navy backdrop, no text or logos read by OCR.
- `real_engine_blueprint_to_metal.mp4`: the 1928 engine builds itself from lines of light (FL2VA, last frame = keyframe).
- Four-stroke strokes (Ref2VA + control, one clip per stroke): piston error mean 5 to 8 px, 90th percentile 13 to 15 px, of a 110 px stroke. Gas colours right after the prompt fix (cool mist for intake and compression, flame only in power, smoke in exhaust). Valve stems poke above the head in three clips.
- A two-picture still edit (stroke plate + look reference) copied the look reference's pose: pistons at the same height in all four panels. Stills must be cut from the control-guided clips instead.
- `four_stroke_panel_realistic.jpg/.mp4`: the four strokes side by side, cut from those clips, backdrop keyed to the lesson ink colour.

## Not done (stopped)

Two-stroke stroke stills and clips, the blueprint-to-metal "forge" clips on the lesson layout, the two-stroke and six-cylinder showpieces, a lesson page with the clips, the three-method comparison video.

## References used (out/ref/refs.json)

- Side-valve motor-cycle engine, cut-away (Montagu, Cars and Motor-Cycles, 1928): public domain.
- Motorschnittmodel Zuendapp DB 203, Markus Esper: CC BY 3.0 (credit required if any output from it is published).
- IHC Red 450 cutaway, US Army: public domain (keyframe only).

## Licence note (not legal advice)

The H3 open weights come under the MiniMax H3 Community License: the licensed territory excludes the US, EU, UK and South Korea, outputs may not be used or shown outside the territory, and commercial use above US$20M yearly revenue needs written authorisation. Read the licence before publishing H3 clips on YouTube.
