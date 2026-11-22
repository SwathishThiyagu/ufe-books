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
| | **H3 (a), helper off** ×2 | 5 | 5 | 0 | 1.00 / 1.00 | 5 | Both tries are a clean nephron: nothing added or lost. |
| Cranial floor | **H3 (a)/(b)** | 1 | 5 | ~30 | 1.00 | 2 | Output is the input: every label and leader is still there, and (b) is not recoloured. |
| | **H3 (a), helper off** ×2 | 3 | 5 | 0 | 0.98 / 0.98 | 4 | All ~30 margin labels and every leader gone. The ~15 italic labels inside the bone stay, some slightly garbled (e.g. "Anterior Fasso"). The two tries match. |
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

**Edit (a), "remove labels"** (as first run, with the template's prompt helper on):

| Method | Usable | Which |
|---|---|---|
| H3 | 3 of 5 | heart, ear (restyled), liver |
| Qwen-Image-Edit | 1 of 5 | cranial floor |
| OCR + LaMa | 2 of 5 fully clean | nephron (nothing to remove), liver (needs leader-line cleanup) |

H3 is the only method that removed leader lines along with the words.

With the prompt helper turned off (see the next section), H3 also cleaned the nephron and did the margin half of the cranial floor. That makes **4 of 5 usable, plus a partial**:
- The ear is usable but restyled.
- The cranial floor is partial: its in-bone labels still need a fix, for example a second pass, or LaMa on those boxes.

**Edit (b), "recolour":** H3 gives the best atlas colouring of any method tried, but it invents anatomy in 4 of 5 plates. None of the recolours are safe to teach from without redrawing.

## Why H3 failed where it did

The template sends the instruction through a Qwen3.5-9B "prompt expander" before H3 sees it.

- **Nephron:** the expander described the reference as "the female reproductive system and vasculature". H3 then drew exactly that, so the invented uterus comes from the expander misreading the picture.
- **Cranial floor:** the expander returned an empty prompt for both edits, so H3 had no instruction and returned the input unchanged.

### Rerun with the prompt helper bypassed

- **Change:** the template's switch was turned off and the helper nodes removed, so the exact instruction for (a) goes straight to H3. Everything else in the graph is unchanged.
- **Runs:** two tries each, seeds 7 and 8. Graph: `workflow/workflow_api_bypass.json`; script: `workflow/run_bypass.py`.

| Run | Seconds | Result |
|---|---|---|
| Nephron, try 1 | 107 s (includes the model reload) | Clean; outline F 1.00; 0.2% of the drawing changed outside labels |
| Nephron, try 2 | 62 s | Clean; F 1.00; 0.24% changed |
| Cranial floor, try 1 | 55 s | Margin labels and leaders gone, in-bone labels left; F 0.98 |
| Cranial floor, try 2 | 57 s | Same as try 1 |

- **Diagnosis confirmed:** both failures came from the helper, not from H3.
- **Speed:** without the helper an image takes about 55–62 s instead of about 112 s, so about $0.010 instead of $0.019.
- **Takeaway:** for faithful label removal, run H3 with the helper off.

## Pixel change outside the label areas, edit (a)

**Method:** each H3 (a) output, scaled to 1024², is compared pixel by pixel with the reference input, which is the same image OCR+LaMa was given.
- **Protected areas:**
  - the OCR+LaMa label boxes, grown 8 px. On the heart, the detector's single 53% box held no text and was ignored.
  - leader lines, found automatically as straight thin lines that start at a label box or the image edge, followed into the drawing.
- **Changed pixel:** the RGB difference is above 40 (out of 255) after a 3×3 blur, even at the best of nine 1-pixel shifts.
- **Shares:**
  - **drawing**: changed pixels outside the protected areas, divided by the drawing (non-white reference pixels)
  - **image**: the same changed pixels, divided by the whole image outside the protected areas
- **Maps:** `diff_maps_h3_a.jpg` and `diff/*_diff.png` (red = changed outside the labels, green = protected).
- **Script:** `workflow/diffmap.py`.

| H3 (a) output | Drawing changed (>40) | Image changed (>40) | Drawing changed (>20) | Reading |
|---|---|---|---|---|
| Heart | 0.49% | 0.29% | 1.6% | Almost nothing. The red is the one right-hand leader and the callout ring the mask missed. |
| Nephron (helper on) | 26.2% | 22.1% | 32.1% | The added uterus. |
| Nephron, helper off, try 1 / 2 | 0.20% / 0.24% | 0.04% / 0.05% | 4.7% / 5.8% | Untouched. |
| Cranial floor (helper on) | 0.39% | 0.12% | 5.5% | Output = input, so this is the noise floor of H3's re-encode. |
| Cranial floor, helper off, try 1 / 2 | 1.51% / 1.79% | 0.45% / 0.53% | 7.4% / 7.4% | Mostly leader ends at the bone edge that the automatic mask missed, plus redrawn in-bone labels. The bone itself is unchanged. |
| Ear | 23.0% | 9.5% | 40.0% | The re-inking: the tone shading became solid black and white. |
| Liver lobule | 0.68% | 0.17% | 8.5% | Light re-inking of the cell outlines only. |

**Context:** OCR+LaMa changes 0% outside its own boxes on the four plates where its mask is sane. On the heart it changes 57%, because of the bad box.

**Reading the numbers:**
- A clean H3 edit stays under 1% at the >40 level; that is about what H3 changes when it does nothing.
- The ear's 23% is the restyle.
- The nephron's 26% with the helper on is the hallucination; with the helper off it is 0.2%.

## Speed and cost

| Method | Seconds per image | Cost per image |
|---|---|---|
| **H3** | **112 s avg** (87–138 s; (a) 117 s, (b) 107 s) | **≈ $0.019** |
| Qwen-Image-Edit-2511 | 195 s | $0.035 |
| OCR + LaMa | 11 s | $0.002 |

- H3 timings are on the A40 and include the prompt expander, which runs with thinking on.
- The first image after a cold start took 135 s.
- One-off setup: the ComfyUI upgrade plus about 50 GB of model downloads (21–102 s per file).
- **Pod spend:** the balance went from $9.26 to $8.71, so $0.55 for the whole pod session. That covers H3 setup, the 10 main H3 edits, the 4 helper-off reruns and the anime test that shared the pod.
  - H3 share: about $0.27.
  - Pod and storage are gone, and the spend rate is $0.000/hr.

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
  - `diff_maps_h3_a.jpg` and `diff/`: the pixel-change maps
  - `outputs/*_bypass_try*.png`: the helper-off reruns
- **Workflow:**
  - `workflow/image_minimax_h3_image_edit.json`: the official UI template
  - `workflow_api_base.json` and `api_*.json`: the exact graphs run
  - `build.py`: converts the UI template to an API graph and runs it
- **Logs and scores:**
  - `run_log.json`: seconds per image and the expander text
  - `run_log_bypass.json`: the helper-off reruns
  - `structure_scores.json`
  - `overlay.py`
- **Inputs:** `inputs/`
