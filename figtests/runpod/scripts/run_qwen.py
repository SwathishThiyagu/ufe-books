"""Qwen-Image text-to-image and image-to-image runs, two seeds per subject.
Text encoder runs first and is freed; the transformer then runs in bf16 alone on the 48 GB card.
Writes PNGs to out/qwen_image/<mode>/ and timings to logs/qwen_timing_<modes>.json. MODES env picks text, ref, text_v2."""
import json, os, sys, time, gc
import torch
from PIL import Image

ROOT = "/workspace/figtest"
REPO = "Qwen/Qwen-Image"
STEPS, CFG, SIZE, STRENGTH = 40, 4.0, 1024, 0.6
P = json.load(open(f"{ROOT}/scripts/prompts.json"))
subs = P["subjects"]
MODES = os.environ.get("MODES", "text,ref").split(",")
def full(s): return s["text"] + ". " + (P["style_anat"] if s["style"] == "anat" else P["style_histo"])
log = {"steps": STEPS, "true_cfg_scale": CFG, "size": SIZE, "img2img_strength": STRENGTH, "images": []}
os.makedirs(f"{ROOT}/logs", exist_ok=True)
for m in ("text", "ref", "text_v2"): os.makedirs(f"{ROOT}/out/qwen_image/{m}", exist_ok=True)

from diffusers import QwenImagePipeline, QwenImageImg2ImgPipeline, QwenImageTransformer2DModel

# phase 1: prompts -> embeddings
t0 = time.time()
pte = QwenImagePipeline.from_pretrained(REPO, transformer=None, vae=None, torch_dtype=torch.bfloat16)
pte.text_encoder.to("cuda")
log["te_load_s"] = round(time.time() - t0, 1)
emb = {}
with torch.no_grad():
    c = lambda m: None if m is None else m.cpu()
    for s in subs:
        e, m = pte.encode_prompt(prompt=full(s), device="cuda"); emb[s["id"]] = (e.cpu(), c(m))
        e, m = pte.encode_prompt(prompt=s["v2"], device="cuda"); emb["v2:" + s["id"]] = (e.cpu(), c(m))
    ne, nm = pte.encode_prompt(prompt=P["negative"], device="cuda"); neg = (ne.cpu(), c(nm))
    ne, nm = pte.encode_prompt(prompt=P["v2_negative"], device="cuda"); neg2 = (ne.cpu(), c(nm))
log["te_total_s"] = round(time.time() - t0, 1)
del pte; gc.collect(); torch.cuda.empty_cache()

# phase 2: transformer + vae
t1 = time.time()
tr = QwenImageTransformer2DModel.from_pretrained(REPO, subfolder="transformer", torch_dtype=torch.bfloat16, device_map="cuda")
pipe = QwenImagePipeline.from_pretrained(REPO, transformer=tr, text_encoder=None, tokenizer=None, torch_dtype=torch.bfloat16)
pipe.vae.to("cuda"); pipe.vae.enable_tiling()
i2i = QwenImageImg2ImgPipeline(**pipe.components)
log["transformer_load_s"] = round(time.time() - t1, 1)
log["gpu_mem_after_load_gb"] = round(torch.cuda.memory_allocated() / 1e9, 1)
print("loaded", log, flush=True)

def kw(sid, seed, v2=False):
    e, m = emb[("v2:" + sid) if v2 else sid]; ng = neg2 if v2 else neg
    g = lambda x: None if x is None else x.cuda()
    return dict(prompt_embeds=e.cuda(), prompt_embeds_mask=g(m), negative_prompt_embeds=ng[0].cuda(),
                negative_prompt_embeds_mask=g(ng[1]), true_cfg_scale=CFG, num_inference_steps=STEPS,
                generator=torch.Generator("cuda").manual_seed(seed))

for mode in MODES:
    for s in subs:
        refp = f"{ROOT}/work/ref_square/{s['id']}.png"
        if mode == "ref" and not os.path.exists(refp): continue
        for tr_i, seed in ((1, 101), (2, 202)):
            out = f"{ROOT}/out/qwen_image/{mode}/{s['id']}_try{tr_i}.png"
            if os.path.exists(out): continue
            torch.cuda.synchronize(); t = time.time()
            with torch.no_grad():
                if mode in ("text", "text_v2"):
                    img = pipe(width=SIZE, height=SIZE, **kw(s["id"], seed, mode == "text_v2")).images[0]
                else:
                    img = i2i(image=Image.open(refp).convert("RGB"), strength=STRENGTH, width=SIZE, height=SIZE, **kw(s["id"], seed)).images[0]
            torch.cuda.synchronize(); dt = round(time.time() - t, 1)
            img.save(out)
            log["images"].append({"mode": mode, "id": s["id"], "try": tr_i, "seed": seed, "secs": dt, "file": out})
            print(mode, s["id"], tr_i, dt, flush=True)
            json.dump(log, open(f"{ROOT}/logs/qwen_timing_{'_'.join(MODES)}.json", "w"), indent=1)
log["peak_gpu_mem_gb"] = round(torch.cuda.max_memory_allocated() / 1e9, 1)
json.dump(log, open(f"{ROOT}/logs/qwen_timing_{'_'.join(MODES)}.json", "w"), indent=1)
print("QWEN DONE", flush=True)
