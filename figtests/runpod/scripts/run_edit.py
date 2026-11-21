"""Qwen-Image-Edit-2511 on 5 references, two edits each.
(a) strip all text, keep drawing; (b) strip text + recolour as atlas art, run 'low strength'.
The model has no denoise-strength knob, so (b) uses true_cfg_scale 2.0 instead of 4.0 (weaker push away from the input).
Prompt embeddings (which need the image, Qwen2.5-VL) are computed first with the text encoder alone, then it is freed
and the 20B transformer runs in bf16. Fallback FP8=1 keeps both on the GPU with fp8 weight storage."""
import json, os, time, gc
import torch
from PIL import Image

ROOT = "/workspace/figtest"
REPO = "Qwen/Qwen-Image-Edit-2511"
STEPS = 40
FP8 = os.environ.get("FP8") == "1"
SUBJ = ["01_heart", "05_nephron", "04_cranial_floor", "07_ear", "10_liver_lobule"]
EDA = "Remove every text label, letter, number and leader line. Keep the drawing exactly the same otherwise."
EDB = EDA + " Colour it as a clean medical-atlas illustration: arteries red, veins blue, nerves yellow, muscle red-brown, bone ivory, soft shading, white background."
EDITS = [("a_detext", EDA, 4.0), ("b_detext_recolour", EDB, 2.0)]
os.makedirs(f"{ROOT}/out/qwen_edit", exist_ok=True)
log = {"repo": REPO, "steps": STEPS, "fp8_storage": FP8, "edits": {k: {"prompt": p, "true_cfg_scale": c} for k, p, c in EDITS}, "images": []}

from diffusers import QwenImageEditPlusPipeline, QwenImageTransformer2DModel
imgs = {s: Image.open(f"{ROOT}/work/ref_square/{s}.png").convert("RGB") for s in SUBJ}
cpu = lambda x: None if x is None else x.cpu()
gpu = lambda x: None if x is None else x.cuda()

t0 = time.time()
if not FP8:
    pte = QwenImageEditPlusPipeline.from_pretrained(REPO, transformer=None, vae=None, torch_dtype=torch.bfloat16)
    pte.text_encoder.to("cuda")
    emb = {}
    with torch.no_grad():
        for s in SUBJ:
            for k, p, c in EDITS:
                e, m = pte.encode_prompt(prompt=p, image=[imgs[s]], device="cuda"); emb[(s, k)] = (e.cpu(), cpu(m))
            e, m = pte.encode_prompt(prompt=" ", image=[imgs[s]], device="cuda"); emb[(s, "neg")] = (e.cpu(), cpu(m))
    log["te_s"] = round(time.time() - t0, 1)
    del pte; gc.collect(); torch.cuda.empty_cache()
    t1 = time.time()
    tr = QwenImageTransformer2DModel.from_pretrained(REPO, subfolder="transformer", torch_dtype=torch.bfloat16, device_map="cuda")
    pipe = QwenImageEditPlusPipeline.from_pretrained(REPO, transformer=tr, text_encoder=None, torch_dtype=torch.bfloat16)
    pipe.vae.to("cuda"); pipe.vae.enable_tiling()
else:
    t1 = time.time()
    tr = QwenImageTransformer2DModel.from_pretrained(REPO, subfolder="transformer", torch_dtype=torch.bfloat16, device_map="cuda")
    tr.enable_layerwise_casting(storage_dtype=torch.float8_e4m3fn, compute_dtype=torch.bfloat16)
    gc.collect(); torch.cuda.empty_cache()
    pipe = QwenImageEditPlusPipeline.from_pretrained(REPO, transformer=tr, torch_dtype=torch.bfloat16).to("cuda")
    pipe.vae.enable_tiling()
log["load_s"] = round(time.time() - t0, 1)
log["transformer_load_s"] = round(time.time() - t1, 1)
print("loaded", log, flush=True)

for s in SUBJ:
    for k, p, c in EDITS:
        out = f"{ROOT}/out/qwen_edit/{s}_{k}.png"
        if os.path.exists(out): continue
        torch.cuda.synchronize(); t = time.time()
        g = torch.Generator("cuda").manual_seed(7)
        with torch.no_grad():
            if FP8:
                im = pipe(image=[imgs[s]], prompt=p, negative_prompt=" ", true_cfg_scale=c, guidance_scale=1.0,
                          num_inference_steps=STEPS, generator=g).images[0]
            else:
                e, m = emb[(s, k)]; ne, nm = emb[(s, "neg")]
                im = pipe(image=[imgs[s]], prompt_embeds=e.cuda(), prompt_embeds_mask=gpu(m), negative_prompt_embeds=ne.cuda(),
                          negative_prompt_embeds_mask=gpu(nm), true_cfg_scale=c, guidance_scale=1.0,
                          num_inference_steps=STEPS, generator=g).images[0]
        torch.cuda.synchronize(); dt = round(time.time() - t, 1)
        im.save(out)
        log["images"].append({"id": s, "edit": k, "secs": dt, "size": im.size, "file": out})
        print(s, k, dt, flush=True)
        json.dump(log, open(f"{ROOT}/logs/qwen_edit_timing.json", "w"), indent=1)
log["peak_gpu_mem_gb"] = round(torch.cuda.max_memory_allocated() / 1e9, 1)
json.dump(log, open(f"{ROOT}/logs/qwen_edit_timing.json", "w"), indent=1)
print("EDIT DONE", flush=True)
