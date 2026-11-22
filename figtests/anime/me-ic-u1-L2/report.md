# Anime layer test: me-ic-u1-L2 (IC engines)

Run on 22 Nov 2026, on the same A40 pod as the H3 test.

## Setup

- **Generation:** Qwen-Image fp8 (Apache-2.0) in ComfyUI. 1664×928, 20 steps, CFG 4, shift 3.1, euler/simple. Seeds 11 (try 1) and 22 (try 2).
- **Cut-outs:** rembg with BiRefNet-general (MIT) on every mid and fg layer.
- **Final size:** every layer scaled to 1937×1080 and centre-cropped to 1920×1080.
- **Prompts:** one shared style line plus the faceless line, then the scene. Mid and fg layers add an "isolated object on flat grey" line. All prompts are in `scripts/anime_prompts.json` and `logs/anime_log.json`.
- **File names:**
  - `layers/hook_bg.png` and the like = try 1; `*_try2.png` = try 2.
  - `raw/` holds the un-cut 1664×928 generations.
  - `contact_sheet.jpg` shows bg | mid | fg | composite for every scene and try.

## Speed and cost

| Step | Time | Cost |
|---|---|---|
| Generate one image | 58.6 s (first, cold: 74 s) | ≈ $0.010 |
| Cut out one layer (CPU, while the GPU idled) | 24–35 s | ≈ $0.005 |
| **All 24 images** | about 24 min generating + 8 min cutting | **≈ $0.28 of pod time**, inside the $2 budget |

## What came out

| Scene | Good | Problems |
|---|---|---|
| Hook | Dusk street with cables and lamps; a scooter seen from behind, rider in a helmet; a colourful truck at a dhaba. The look matches the brief. | A large helmeted figure stands facing the camera in the bg of both tries. Small helmeted figures sit beside the truck. The scooter's blue smoke is in the raw image but rembg dropped it from the cut-out. |
| Garage | Night garage, tool wall, moonlit window, hanging lamp, dark engine on a red stand. | A helmeted figure is in the bg and at the bottom of the lamp (fg) layer, and two small figures stand by the engine. The lamp's light cone was cut away. |
| Fuel station | Night canopy and highway; orange petrol pump and blue-green diesel pump as clean cut-outs. | **The canopy carries a Shell logo in both tries.** That breaks "no logos" and rules the bg out. A helmeted head sits on top of each pump, and a figure stands in the bg. |
| Outro | Sunrise road with mist; car from behind with red tail lights. | A helmeted figure is in the bg centre and on the car roof. The fg was meant to be roadside grass: the raw image has the grass, but it is a full scene rather than an isolated object, so rembg kept only the small person. |

**Faceless rule:** no faces are visible anywhere, but the rule is still broken in spirit.
- Cause: the line "Any people are small, seen from behind or wearing helmets with dark visors" was appended to every prompt. Qwen-Image read it as "add a helmeted person".
- Result: the same visor-faced figure appears in nearly every layer, often large and facing the camera. That is exactly the recurring character the brief ruled out.

**Isolated objects:** about half came out on the flat grey as asked: the truck, scooter, engine, lamp, pumps and car. The others came out as small scenes with sky and ground, so rembg kept the wrong part or dropped soft elements (smoke, light cone).

## Verdict

- **Style:** right. Soft cel shading, painterly skies and warm light are all there.
- **Usable as is:** the cut-outs of the truck, scooter, engine, lamp, both pumps and the car, after painting out the stray helmet figures on them; the garage and outro backgrounds after painting out their figures.
- **Not usable:** the fuel-station background, because of the logo.

**Fixes for a second pass (prompt only, same cost):**
- Use the faceless line only in the layers that should hold a person: the hook scooter rider and the tiny hook pedestrians. Add "no people, no figures, no characters" to every other layer, and put "person, figure, helmet, character" in their negative prompts.
- Add "Shell, brand logo, emblem" to the negative prompt and describe the canopy as "plain white canopy edge, no emblem".
- Leave smoke and light cones out of the cut-out layers and add them in the bg or as code-drawn overlays. BiRefNet removes semi-transparent effects.
- For grass and other edge elements, prompt them alone on flat grey ("only grass, nothing else") or draw them in the bg.

## Licences

- Qwen-Image: Apache-2.0. rembg and BiRefNet: MIT.
- The MiniMax H3 image model was not used: its licence bars outputs in the EU, UK, Korea and USA.
- The Shell logo is a third-party trademark, so the fuel bg must not be published as is.
