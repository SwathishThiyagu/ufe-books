# RunPod figure test: open-source image generation for MBBS book figures

Run on 22 Nov 2026 (IST night; pod time 20:04–23:03 UTC on 21 Nov). One pod, models run one after another. Every image is on the contact sheet (`contact_sheet.jpg`); per-image scores are in `scores.json`.

**Bottom line:** none of the 120 generated images is usable without edits (0 of 120). OmniSVG cannot draw anatomy at all. Qwen-Image draws in a good atlas style, but text-only prompts give the wrong anatomy almost every time. Reference-guided Qwen-Image gets the anatomy roughly right but copies the reference's labels and leader lines, turning them into garbled pseudo-text. **Total spent: $1.85.**

---

## 1. Setup

| Item | Value |
|---|---|
| GPU | 1× NVIDIA A40, 48 GB (A6000 not available; A40 was the cheapest 48 GB card) |
| Price | $0.59/hr GPU + $0.007/hr container disk = **$0.597/hr** (on-demand, Secure Cloud, CA-MTL-1) |
| Template | RunPod PyTorch 2.13.0 (CUDA 13.2, Ubuntu 24.04), torch 2.13.0+cu132 |
| Network volume | 120 GB in CA-MTL-1. That data centre only offered high-performance storage at $0.14/GB/month, about $0.023/hr. |
| Host | 9 vCPU, 50 GB RAM (vtracer, PaddleOCR on CPU) |
| Weights download (HF → volume) | Qwen-Image 93 s, OmniSVG 1.1 8B 87 s, Qwen2.5-VL-7B 56 s, Qwen-Image-Edit-2511 ~64 s + partial |
| Software | diffusers 0.43.0, transformers 5.24.0 (Qwen); transformers 4.51.3 (OmniSVG); vtracer; PaddleOCR 3 + paddlepaddle CPU; simple-lama-inpainting |

Scripts, prompts and reference list: `scripts/` (also on branch `figtest/runpod`).

### Model load and speed

| Model | Load time | Seconds per image (generation only) | Notes |
|---|---|---|---|
| Qwen-Image (20B), text-to-image, 1024², 40 steps, true-CFG 4 | 162 s (text encoder 5 s, transformer 157 s from network volume) | **73.0 s** (1.8 s/step) | bf16 on GPU, 41 GB VRAM; text encoder run first, then freed |
| Qwen-Image text-only v2 | 142 s | **74.2 s** | same settings plus the negative prompt |
| Qwen-Image img2img, strength 0.6 (24 of 40 steps) | shared with text run | **44.7 s** | |
| vtracer (CPU) | – | **0.7–1.4 s** | colour, spline, filter_speckle 8 |
| OmniSVG 1.1 8B, text-to-SVG | 150 s | **29.6 s** per try (one call ≈ 59 s makes up to 2 candidates) | 3/20 tries gave no valid SVG |
| OmniSVG 1.1 8B, text-only v2 | 92 s | **30.3 s** | 8/20 tries gave no valid SVG |
| OmniSVG 1.1 8B, image-to-SVG | 70 s | **30.5 s** | 7/20 tries gave no valid SVG |
| Qwen-Image-Edit-2511 (20B), 40 steps | 138 s | **194.6 s** (4.8 s/step, image tokens double the sequence) | |
| PaddleOCR PP-OCRv5 server det (CPU) + big-lama (GPU) | 4 s | **11.0 s** (OCR 10.4 s on CPU, LaMa 0.1–1.3 s) | |

OmniSVG 8B fitted easily (17 GB weights), so the 4B was not needed.

---

## 2. Licences (commercial use)

| Component | Licence | Commercial use |
|---|---|---|
| OmniSVG 1.1 (code + 8B weights) | Apache-2.0 | Yes. Caveat: it was trained on the MMSVG dataset, which is CC BY-NC-SA 4.0. That licence covers the dataset, not model outputs, but note it. |
| Qwen-Image | Apache-2.0 | Yes |
| Qwen-Image-Edit-2511 | Apache-2.0 | Yes |
| Qwen2.5-VL-7B (OmniSVG base / Qwen text encoder) | Apache-2.0 | Yes |
| vtracer | MIT | Yes |
| PaddleOCR | Apache-2.0 | Yes |
| LaMa / big-lama | Apache-2.0 | Yes |
| FLUX.1-dev | non-commercial | **Not used** |
| FLUX.1-schnell | Apache-2.0 | Not used: gated download needing a HF login; Qwen-Image chosen instead |

---

## 3. Reference set (step 3)

No NC, no SA, nothing copyrighted. All 10 subjects found an allowed image. Files are in `reference/`.

| Subject | File | Source | Licence / author |
|---|---|---|---|
| Heart, frontal section | 01_heart_servier_Coeur_A.png (top 62% used: inset magnifier cropped off) | https://smart.servier.com/smart_image/smart-heart/ (image: https://smart.servier.com/wp-content/uploads/2016/10/Coeur_A.png) | CC BY 4.0, Servier Medical Art |
| Brachial plexus | 02_brachial_plexus_Gray808.png | https://commons.wikimedia.org/wiki/File:Gray808.png | Public domain, Gray's Anatomy 1918 Fig. 808 |
| Right knee opened from front | 03_knee_Gray347.png | https://commons.wikimedia.org/wiki/File:Gray347.png | Public domain, Gray 1918 Fig. 347 |
| Cranial cavity floor | 04_cranial_floor_Gray193.png | https://commons.wikimedia.org/wiki/File:Gray193.png | Public domain, Gray 1918 Fig. 193 |
| Nephron + blood supply | 05_nephron_servier_nephron_02.png | https://smart.servier.com/smart_image/smart-nephron/ (image: https://smart.servier.com/wp-content/uploads/2016/10/nephron_02.png) | CC BY 4.0, Servier Medical Art |
| Eyeball, horizontal section | 06_eyeball_Gray869.png | https://commons.wikimedia.org/wiki/File:Gray869.png | Public domain, Gray 1918 Fig. 869 |
| Middle and inner ear | 07_ear_Gray907.png | https://commons.wikimedia.org/wiki/File:Gray907.png | Public domain, Gray 1918 Fig. 907 (external and middle ear opened from the front; inner ear only partly shown) |
| Lung histology | 08_lung_Gray974.png | https://commons.wikimedia.org/wiki/File:Gray974.png | Public domain, Gray 1918 Fig. 974 (a drawing of a lung lobule, **not** an H&E photo: no PD/CC BY normal-lung H&E photo was found; the Wikimedia ones are CC BY-SA) |
| Trilaminar disc, week 3 | 09_embryo_Gray21.png | https://commons.wikimedia.org/wiki/File:Gray21.png | Public domain, Gray 1918 Fig. 21 (Graf Spee embryo: ectoderm/mesoderm/entoderm, amnion, yolk sac) |
| Liver lobule | 10_liver_Gray1092.png | https://commons.wikimedia.org/wiki/File:Gray1092.png | Public domain, Gray 1918 Fig. 1092 (pig liver lobule) |

CC BY 4.0 credit line for the two Servier images: "Servier Medical Art by Servier, licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)". Any figure derived from them must carry this credit.

---

## 4. Scoring (strict)

Every image was scored 1–5 on four criteria:

- **A, anatomical correctness.** Wrong or extra structures = 1.
- **S, shape quality.**
- **T, no stray text.** 5 = none.
- **V, usable as SVG.**
  - For Qwen-Image, V comes from its vtracer SVG: ≤600 paths = 4, ≤1500 = 3, ≤3000 = 2, more = 1. Flat, Servier-like art traces cleanly (~450 paths, about 370 KB). Soft atlas shading posterises into blotches.
  - For OmniSVG, V is judged on the SVG itself.

An OmniSVG try that produced no valid SVG scores 1 on all four criteria.

**Usable without edits** = all four scores ≥ 4 and no stray text. **Usable after light edits** (extra column) = A ≥ 3, S ≥ 3, V ≥ 3; text can be cleaned afterwards.

---

## 5. Results per model and mode

Cost per image = (generation seconds + that run's model-load time shared across its 20 images) × $0.597/hr. Failed OmniSVG tries still cost GPU time and are counted.

| Model | Mode | Cost / image | Sec / image (gen; all-in) | Avg score | Avg anatomy | Usable without edits | Usable after light edits | No valid output |
|---|---|---|---|---|---|---|---|---|
| Qwen-Image → vtracer | text-only | $0.0128 | 73.0; 77.1 | 3.11 | 1.15 | **0 / 20** | 0 / 20 | 0 |
| Qwen-Image → vtracer | text-only v2 | $0.0135 | 74.2; 81.3 | 3.10 | 1.30 | **0 / 20** | 0 / 20 | 0 |
| Qwen-Image → vtracer | reference-guided (img2img 0.6) | $0.0081 | 44.7; 48.8 | 2.56 | 2.20 | **0 / 20** | 2 / 20 | 0 |
| OmniSVG 1.1 8B | text-only | $0.0061 | 29.6; 37.1 | 2.39 | 1.00 | **0 / 20** | 0 / 20 | 3 |
| OmniSVG 1.1 8B | text-only v2 | $0.0058 | 30.3; 34.9 | 1.76 | 1.00 | **0 / 20** | 0 / 20 | 8 |
| OmniSVG 1.1 8B | reference-guided (image-to-SVG) | $0.0056 | 30.5; 34.0 | 1.77 | 1.00 | **0 / 20** | 0 / 20 | 7 |

The two "light edit" images are Qwen reference-guided heart try 1 and nephron try 2. The heart has a correct four-chamber section but keeps the reference's leader lines. The nephron is close to the Servier reference but has floating capillary fragments.

### Text-only vs text-only v2 vs reference-guided, side by side (Qwen-Image; anatomy score of try 1 / try 2, then mean of all four criteria)

| Subject | text-only | text-only v2 | reference-guided |
|---|---|---|---|
| Heart | A 1/1 · 3.25 (outside view) | A 1/2 · 3.38 (still outside view; extra vessel) | A 3/2 · 3.50 (real section; leader lines) |
| Brachial plexus | A 1/1 · 2.50 (spinal cord, no plexus) | A 1/1 · 2.25 (rib cage; try 2 printed the prompt as text) | A 2/2 · 1.75 (Gray layout; garbled labels) |
| Knee opened | A 1/1 · 3.38 (closed knee) | A 2/1 · 3.50 (cruciates drawn in front) | A 3/2 · 3.12 |
| Cranial floor | A 1/1 · 3.25 (skull from front) | A 1/1 · 3.50 (skull from front) | A 2/1 · 1.88 (garbled labels; invented jaw) |
| Nephron | A 1/1 · 3.25 | A 1/1 · 1.88 (garbled labels) | A 2/3 · 3.62 |
| Eyeball | A 1/1 · 3.38 (outside view inside section) | A 2/2 · 3.75 (section, iris face-on, no lens) | A 2/1 · 2.12 (garbled labels) |
| Middle/inner ear | A 1/2 · 3.25 | A 2/2 · 3.75 (auricle drawn although excluded) | A 2/2 · 2.00 (garbled labels) |
| Lung histology | A 1/1 · 2.50 (gland, no alveoli) | A 1/1 · 2.88 (cartoon whole lungs) | A 3/2 · 3.12 (alveolar network, not H&E) |
| Trilaminar disc | A 1/1 · 3.25 (whole fetus) | A 1/1 · 3.25 (embryo with a face) | A 2/2 · 2.25 (garbled labels) |
| Liver lobule | A 2/2 · 3.12 (round, no triads) | A 1/1 · 2.88 (cell clusters) | A 3/3 · 2.25 (correct lobule; garbled labels) |

What the comparison shows:

- **v2 prompts helped only a little.** Mean anatomy went from 1.15 to 1.30. They improved the eyeball (now a real section), the knee (cruciates appear) and the ear. They did not fix the heart, cranial floor, embryo or plexus: Qwen-Image still drew the familiar "textbook cover" view.
- **The long, list-like v2 prompts made things worse in two cases.** The plexus and the nephron each had the prompt printed into the image as fake paragraphs and labels. The negative prompt did not stop this.
- **Reference-guided is the only mode where the anatomy is mostly right** (mean A 2.2). It copies the reference's labels and leader lines and turns them into garbled pseudo-words (mean T 2.45). On the two label-free Servier references it scores best (heart 3.50, nephron 3.62).
- **OmniSVG scores A = 1 in every mode.** It outputs icons, black silhouettes or empty canvases, and fails outright on 18 of 60 tries.

### vtracer: does the SVG stay clean?

- **Flat colour (Servier-like nephron, reference-guided):** clean. 457–548 paths, 370–490 KB, edges smooth. A faint halo and a few ghost lines remain.
- **Soft atlas shading (all text-only Qwen images):** median 1,052 paths and ~960 KB (up to 4,775 paths). Gradients become posterised blotches, and fine muscle striation turns into noise. That is usable as a background image, not as an editable figure.
- **Engraving / hatching (Gray-guided outputs):** median 1,794 paths and ~2 MB (up to 3,935). Too heavy to edit.

---

## 6. Label-removal test (5 references)

Two methods, run on the same 1024² inputs:

- **Qwen-Image-Edit-2511.** It has no strength setting, so (b) "low strength" was run at true-CFG 2.0 instead of 4.0.
- **PaddleOCR + LaMa.** Detected boxes were grown 6 px. Pixels outside the mask are copied back from the input, so the logged maximum change outside the mask was 0 in every image.

Text left: 5 = none. Drawing changed: 5 = unchanged versus the reference. Leader lines left are counted by eye.

| Reference | Edit (a) de-text | Edit (b) de-text + recolour | OCR + LaMa |
|---|---|---|---|
| Heart (Servier, no text, 2 leader lines) | text 5 · **drawing 1** (redrew the section as an outside view, magenta) · lines 0 | text 5 · drawing 1 · lines 0 | text 5 · **drawing 1**: the detector drew one box over 53% of the image and LaMa painted out the heart · lines 2 |
| Nephron (Servier, no text) | text 4 · **drawing 1** (nephron broken into fragments) | text 4 · drawing 1 (fragments, odd test-tube object) | 0 boxes · text 5 · drawing 5 (unchanged) · lines 0 |
| Cranial floor (Gray 193, ~45 labels) | **text 5 · drawing 4** · lines 0: removed every label and line, kept the drawing; small labels inside the bone softened | text **1** (invented ~12 new fake labels) · drawing 4 · lines 12 | text 2 (46 boxes; margin labels gone, ~15 italic labels inside the bone missed) · drawing 5 · **lines ~30** |
| Ear (Gray 907, ~20 labels) | text **1** (kept every label) · drawing 3 (recoloured although told not to) · lines ~20 | text 1 · drawing 3 · lines ~20 | text 3 (29 boxes; margin labels gone, "Auricula" on the drawing missed) · drawing 5 · lines ~10 |
| Liver lobule (Gray 1092, 5 labels) | text **1** (replaced with garbled new labels) · drawing 2 (simplified, turned purple) · lines 6 | text 1 (garbled new labels) · drawing 4 · lines 5 | **text 5 · drawing 5** · lines 5 |
| **Success (text ≥4 and drawing ≥4)** | **1 / 5** | **0 / 5** | **2 / 5** (one of them had no text to remove) |
| Seconds per image | 194.6 | 194.8 | 11.0 (OCR 10.4 on CPU + LaMa ~0.5 on GPU) |
| Cost per image (incl. load share) | $0.0345 | $0.0346 | $0.0019 (runs on any CPU for free) |

What it shows:

- **Qwen-Image-Edit is unpredictable.** It did the job perfectly once (cranial floor (a)). Otherwise it ignored the instruction (ear), invented new fake labels (liver, cranial (b)), or redrew the anatomy completely (heart, nephron). The recolour in (b) never produced the atlas palette.
- **OCR + LaMa never changes the anatomy outside its boxes,** which makes it safe as a first pass. It misses text set inside the drawing and leaves every leader line: about 30 on the cranial floor, 10 on the ear and 5 on the liver. It can also misfire badly: one false 53% box on the label-free heart. In use, cap the box size and remove leader lines in a separate step.

---

## 7. Total spent

| | |
|---|---|
| RunPod balance before | $11.22 |
| RunPod balance after (pod and volume deleted, spend rate $0.000/hr) | $9.37 |
| **Total spent** | **$1.85** |
| Breakdown (metered) | A40 pod about 2.98 h × $0.597/hr ≈ $1.78; network volume about 3 h ≈ $0.07 |

The pod sat idle for about 24 minutes after the last GPU job (22:39–23:03 UTC) while results were packed and downloaded, about $0.24 of the total.

**Incidents that cost time but not results:**
- OmniSVG's first launch crashed because the `accelerate` package was missing; it was re-run.
- Removing Qwen-Image weights freed the volume's quota slowly ("Disk quota exceeded" for about 2 min), so vtracer and the Edit download were restarted.
- Wikimedia rate-limited the pod's IP (HTTP 429), so the Gray plates were fetched through the browser instead.
- PaddleOCR's CPU oneDNN path crashed; it was re-run with oneDNN off.

---

## 8. Files

All of these are saved on the PC in `University_Free_n_Easy\06_Figure_Tests\runpod\` and on the repo branch `figtest/runpod` under `figtests/runpod/`.

- `images/qwen_image/{text,text_v2,ref}/`: PNG, vtracer SVG and SVG render for each
- `svgs/omnisvg/{text,text_v2,ref}/`: SVG + PNG render
- `images/qwen_edit/`, `images/ocr_lama/`: the label-removal test (boxes, masks, results)
- `reference/`: the 10 reference images + `licences.csv`
- `contact_sheet.jpg`: every image with model, mode and score
- `scores.json`: per-image scores and notes; `logs/`: run logs and timings; `scripts/`: everything that ran on the pod

---

**Cost per USABLE image** (usable without edits; Recraft API list price is $0.035 standard and $0.21 Pro per SVG image):

| Route | Cost per usable image |
|---|---|
| Qwen-Image text-only | 0/20 usable, $0.26 spent → none |
| Qwen-Image text-only v2 | 0/20 usable, $0.27 spent → none |
| Qwen-Image reference-guided | 0/20 usable ($0.16 spent) → none; after light edits $0.081 each (2/20) |
| OmniSVG text-only | 0/20 usable, $0.12 spent → none |
| OmniSVG text-only v2 | 0/20 usable, $0.12 spent → none |
| OmniSVG image-to-SVG | 0/20 usable, $0.11 spent → none |

**Pick:** none of these as a figure generator. Every route costs less per image than Recraft standard, but none produced a usable figure, so the effective cost per usable figure is unbounded.

- **Drop OmniSVG.**
- **Keep Qwen-Image reference-guided only as a drafting aid,** fed with clean, label-free CC BY art (Servier-style) and followed by OCR + LaMa clean-up and hand editing.
- **Test Recraft next on these same 10 prompts** before paying for it: it was not tested here, so its usable rate is unknown.
