"""Label removal without a generative redraw: PaddleOCR text detection -> grow boxes -> big-lama inpaint.
Same 5 references as the Qwen-Image-Edit test. Pixels outside the mask are copied back from the input,
so nothing outside the boxes can change (checked and logged)."""
import json, os, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = "/workspace/figtest"
SUBJ = ["01_heart", "05_nephron", "04_cranial_floor", "07_ear", "10_liver_lobule"]
GROW = 6  # px added on every side of each detected box
os.makedirs(f"{ROOT}/out/ocr_lama", exist_ok=True)
log = {"detector": "PaddleOCR PP-OCRv5_server_det", "inpainter": "big-lama (simple-lama-inpainting TorchScript)", "grow_px": GROW, "images": []}

t0 = time.time()
from paddleocr import TextDetection
det = TextDetection(model_name="PP-OCRv5_server_det")
log["ocr_load_s"] = round(time.time() - t0, 1)
t0 = time.time()
from simple_lama_inpainting import SimpleLama
lama = SimpleLama()
log["lama_load_s"] = round(time.time() - t0, 1)
log["lama_device"] = str(getattr(lama, "device", "?"))

for s in SUBJ:
    src = f"{ROOT}/work/ref_square/{s}.png"
    img = Image.open(src).convert("RGB")
    t = time.time()
    res = list(det.predict(src, batch_size=1))[0]
    polys = np.array(res["dt_polys"]).tolist() if len(res["dt_polys"]) else []
    t_ocr = time.time() - t
    mask = Image.new("L", img.size, 0); d = ImageDraw.Draw(mask)
    for p in polys:
        d.polygon([tuple(map(float, q)) for q in p], fill=255)
    mask = mask.filter(ImageFilter.MaxFilter(2 * GROW + 1))
    t = time.time()
    out = lama(img, mask) if polys else img.copy()
    out = out.resize(img.size) if out.size != img.size else out
    t_lama = time.time() - t
    m = np.array(mask) > 0
    o = np.array(out.convert("RGB")); i = np.array(img)
    o[~m] = i[~m]  # hard guarantee: outside the boxes stays the input
    Image.fromarray(o).save(f"{ROOT}/out/ocr_lama/{s}_ocr_lama.png")
    mask.save(f"{ROOT}/out/ocr_lama/{s}_mask.png")
    vis = img.copy(); dv = ImageDraw.Draw(vis)
    for p in polys: dv.polygon([tuple(map(float, q)) for q in p], outline=(255, 0, 0))
    vis.save(f"{ROOT}/out/ocr_lama/{s}_boxes.png")
    row = {"id": s, "boxes": len(polys), "mask_pct": round(100 * m.mean(), 2), "ocr_s": round(t_ocr, 2), "lama_s": round(t_lama, 2),
           "secs": round(t_ocr + t_lama, 2), "max_change_outside_mask": int(np.abs(o.astype(int) - i.astype(int))[~m].max()) if (~m).any() else 0}
    log["images"].append(row); print(row, flush=True)
json.dump(log, open(f"{ROOT}/logs/ocr_lama.json", "w"), indent=1)
print("OCR_LAMA DONE", flush=True)
