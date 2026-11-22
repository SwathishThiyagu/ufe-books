# MiniMax H3 Image edit test: label removal and atlas recolour

Test only. The licence does not allow commercial use for this project (see the last section). Run on 22 Nov 2026.

## Setup

- **Route:** RunPod ComfyUI template on one A40 48 GB pod at $0.61/hr. No Comfy account was signed in, so the Partner Node was not an option.
- **Software:** ComfyUI v0.46.2. The official template `image_minimax_h3_image_edit` was used unchanged: 6 steps, CFG 1, euler/simple, seed 7, output scaled to 4 MP (2048×2048).
- **Models (int8):** `minimax_h3_image_pruned_int8_convrot`, the Qwen3-VL-32B int8 text encoder, the H3 VAE, and the template's Qwen3.5-9B prompt expander.
- **Inputs:** the same 5 references as the earlier tests, padded to 1024², with the reference image connected.
  - (a) "Remove every text label, letter, number and leader line. Change nothing else."
  - (b) (a) plus the soft medical-atlas recolour line.
- **Structure check:** Canny edges of the reference overlaid on the output (magenta = reference only, cyan = output only). F is the match of edges within 3 px, where 1.0 means the outlines are identical. On the Gray plates the label areas are masked out, so F measures only the drawing.

## Scores

- **Text clean:** 5 = no text left.
- **Drawing kept:** 5 = unchanged; 1 = structures invented or lost.
- **Leaders left:** count of leader lines remaining.
- **Looks:** 1–5.

| Subject | Method | Text clean | Drawing kept | Leaders left | Outline F | Looks | Note |
|---|---|---|---|---|---|---|---|
| Heart | **H3 (a)** | 5 | 5 | 0 | 0.96 | 5 | Clean. Both stray leader lines gone, nothing else touched. |
| | **H3 (b)** | 5 | 3 | 0 | 0.78 | 3 | Good atlas colours, but invents a yellow conduction "nerve" tree. |
| | Qwen-Edit (a)/(b) | 5 | 1 | 0 | 0.34 / 0.35 | 2 | Redrawn as an outside view. |
| | OCR + LaMa | 5 | 1 | 2 | 0.41 | 1 | Detector boxed 53% of the image; heart painted out. |
| Nephron | **H3 (a)** | 5 | 1 | 0 | 0.67 | 1 | Adds a uterus, ovaries and tubes. |
| | **H3 (b)** | 5 | 2 | 0 | 0.90 | 2 | Recoloured, but a brown uterine body sits behind the loops. |
| | Qwen-Edit (a)/(b) | 5 | 1 | 0 | 0.17 / 0.18 | 1 | Broken into fragments. |
| | OCR + LaMa | 5 | 5 | 0 | 1.00 | 5 | No text to find, so unchanged. |
| Cranial floor | **H3 (a)/(b)** | 1 | 5 | ~30 | 1.00 | 2 | Output is the input: every label and leader is still there, and (b) is not recoloured. |
| | Qwen-Edit (a) | 5 | 4 | 0 | 0.97 | 4 | Best result on this plate. |
| | Qwen-Edit (b) | 1 | 4 | 12 | 0.94 | 2 | Invents fake labels. |
| | OCR + LaMa | 2 | 5 | 30 | 1.00 | 3 | Labels inside the bone missed. |
| Ear | **H3 (a)** | 5 | 3 | 0 | 0.93 | 4 | All text and leaders gone, but re-inked as bold black line art; the soft tone shading is lost. |
| | **H3 (b)** | 5 | 2 | 0 | 0.61 | 3 | Nice atlas look, but simplified, with invented vessels and nerve. |
| | Qwen-Edit (a)/(b) | 1 | 3 | 20 | 0.94 / 0.82 | 2 | Labels kept. |
| | OCR + LaMa | 3 | 5 | 10 | 1.00 | 3 | "Auricula" missed. |
| Liver lobule | **H3 (a)** | 5 | 4 | 0 | 0.99 | 4 | Clean. Lightly re-inked; cell cords and veins kept. |
| | **H3 (b)** | 5 | 2 | 0 | 0.91 | 2 | Invents a red/blue split border and a brown fill; histology meaning lost. |
| | Qwen-Edit (a)/(b) | 1 | 2 / 4 | 6 / 5 | 0.79 / 1.00 | 2 | Writes garbled new labels. |
| | OCR + LaMa | 5 | 5 | 5 | 1.00 | 4 | Five leader lines left. |

**Edit (a), "remove labels":**

| Method | Usable | Which |
|---|---|---|
| H3 | 3 of 5 | heart, ear (restyled), liver |
| Qwen-Image-Edit | 1 of 5 | cranial floor |
| OCR + LaMa | 2 of 5 fully clean | nephron (nothing to remove), liver (needs leader-line cleanup) |

H3 is the only method that removed leader lines along with the words.

**Edit (b), "recolour":** H3 gives the best atlas colouring of any method tried, but it invents anatomy in 4 of 5 plates. None of the recolours are safe to teach from without redrawing.

## Why H3 failed where it did

The template sends the instruction through a Qwen3.5-9B "prompt expander" before H3 sees it.

- **Nephron:** the expander described the reference as "the female reproductive system and vasculature". H3 then drew exactly that, so the invented uterus comes from the expander misreading the picture.
- **Cranial floor:** the expander returned an empty prompt for both edits, so H3 had no instruction and returned the input unchanged.

Both failures are fixable by bypassing the expander and feeding the instruction directly. That is untested here.

## Speed and cost

| Method | Seconds per image | Cost per image |
|---|---|---|
| **H3** | **112 s avg** (87–138 s; (a) 117 s, (b) 107 s) | **≈ $0.019** |
| Qwen-Image-Edit-2511 | 195 s | $0.035 |
| OCR + LaMa | 11 s | $0.002 |

- H3 timings are on the A40 and include the prompt expander, which runs with thinking on.
- The first image after a cold start took 135 s.
- One-off setup: the ComfyUI upgrade plus about 50 GB of model downloads (21–102 s per file).
- The total pod spend is in the shutdown note in the folder.

## Licence

This is the MiniMax-H3-Image Community License.

- **Territory:** the Applicable Territory excludes the EU, UK, South Korea and the USA, and Sec. V.4 bans distributing or displaying outputs there. YouTube viewers are in those places.
- **Commercial terms:** commercial products must show "MiniMax-H3-Image" in the UI. Authorisation is needed above $1M annual revenue or for hosted services.
- **Other limits:** outputs may not be used to improve other models. Governing law is Hong Kong.
- **API route:** MiniMax's paid API runs under different terms, which let you keep the output, but none was used here.

**Verdict:** use as a test only, not for published figures.

## Files

- **Images:**
  - `outputs/`: the 10 H3 PNGs (2048²)
  - `overlays/`: the outline overlays
  - `compare_all_methods.jpg`: H3 beside OCR+LaMa and Qwen-Edit
  - `review_h3.jpg`: each output beside its overlay
- **Workflow:**
  - `workflow/image_minimax_h3_image_edit.json`: the official UI template
  - `workflow_api_base.json` and `api_*.json`: the exact graphs run
  - `build.py`: converts the UI template to an API graph and runs it
- **Logs and scores:**
  - `run_log.json`: seconds per image and the expander text
  - `structure_scores.json`
  - `overlay.py`
- **Inputs:** `inputs/`
