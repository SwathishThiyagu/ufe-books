"""lesson_skin pod step: restyle every plate with SDXL + ControlNet Union (canny) img2img in ComfyUI, then on each output:
OCR (rapidocr, PaddleOCR models in ONNX) -> LaMa inpaint of stray letters -> OCR again, and CLIP image similarity to the
reference skin. usage (on the pod): python pod_gen.py /workspace/skin   (expects jobs.json and in/ there; writes out/ and results.json)"""
import json, os, sys, time, uuid, urllib.request, shutil, copy
W = sys.argv[1]; H = 'http://127.0.0.1:18188'
CO = '/workspace/runpod-slim/ComfyUI'
J = json.load(open(f'{W}/jobs.json'))['jobs']
os.makedirs(f'{W}/out', exist_ok=True)
SEED = 4242
VARIANTS = [('a', .58, .9), ('b', .70, .85)]   # (name, denoise, controlnet strength)


def wf(job, init, ctrl, denoise, cn, prefix):
    return {
     "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": "sd_xl_base_1.0.safetensors"}},
     "2": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": job['prompt']}},
     "3": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": job['negative']}},
     "4": {"class_type": "ControlNetLoader", "inputs": {"control_net_name": "controlnet-union-sdxl-promax.safetensors"}},
     "5": {"class_type": "SetUnionControlNetType", "inputs": {"control_net": ["4", 0], "type": "canny/lineart/anime_lineart/mlsd"}},
     "6": {"class_type": "LoadImage", "inputs": {"image": ctrl}},
     "7": {"class_type": "ControlNetApplyAdvanced", "inputs": {"positive": ["2", 0], "negative": ["3", 0], "control_net": ["5", 0], "image": ["6", 0],
            "strength": cn, "start_percent": 0.0, "end_percent": 0.85, "vae": ["1", 2]}},
     "8": {"class_type": "LoadImage", "inputs": {"image": init}},
     "9": {"class_type": "VAEEncode", "inputs": {"pixels": ["8", 0], "vae": ["1", 2]}},
     "10": {"class_type": "KSampler", "inputs": {"model": ["1", 0], "positive": ["7", 0], "negative": ["7", 1], "latent_image": ["9", 0], "seed": SEED,
            "steps": 30, "cfg": 6.0, "sampler_name": "dpmpp_2m", "scheduler": "karras", "denoise": denoise}},
     "11": {"class_type": "VAEDecode", "inputs": {"samples": ["10", 0], "vae": ["1", 2]}},
     "12": {"class_type": "SaveImage", "inputs": {"images": ["11", 0], "filename_prefix": prefix}}}


def post(path, data=None):
    r = urllib.request.Request(H + path, data=json.dumps(data).encode() if data is not None else None, headers={'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r))


res = {'seed': SEED, 'variants': VARIANTS, 'runs': []}
for job in J:
    if job.get('skip'): continue
    for f in ('init', 'ctrl'): shutil.copy(f"{W}/in/{job['id']}_{f}.png", f"{CO}/input/{job['id']}_{f}.png")
    for name, dn, cn in VARIANTS:
        tag = f"{job['id']}_{name}"
        g = wf(job, job['id'] + '_init.png', job['id'] + '_ctrl.png', dn, cn, 'skin/' + tag)
        if not os.path.exists(f'{W}/workflow_api_skin.json'): json.dump(g, open(f'{W}/workflow_api_skin.json', 'w'), indent=1)
        t = time.time(); pid = post('/prompt', {'prompt': g, 'client_id': str(uuid.uuid4())})['prompt_id']
        while True:
            time.sleep(1); h = post('/history/' + pid)
            if pid in h and h[pid].get('status', {}).get('status_str') in ('success', 'error'): break
        im = [i for o in h[pid]['outputs'].values() for i in o.get('images', [])]
        st = h[pid]['status']['status_str']
        if st == 'success': shutil.move(f"{CO}/output/{im[0]['subfolder']}/{im[0]['filename']}", f'{W}/out/{tag}.png')
        res['runs'].append({'tag': tag, 'id': job['id'], 'variant': name, 'denoise': dn, 'cn': cn, 'secs': round(time.time() - t, 1), 'status': st,
                            'msg': [m[0] for m in h[pid]['status'].get('messages', [])]})
        print(tag, st, res['runs'][-1]['secs'], flush=True)
        json.dump(res, open(f'{W}/results.json', 'w'), indent=1)

# ---- OCR + LaMa + CLIP ----
import numpy as np
from PIL import Image
from rapidocr_onnxruntime import RapidOCR
ocr = RapidOCR()
try:
    from simple_lama_inpainting import SimpleLama
    lama = SimpleLama()
except Exception as e:
    lama = None; print('LaMa unavailable:', e)


def boxes(img):
    r, _ = ocr(np.array(img.convert('RGB')))
    return [(b, t, float(s)) for b, t, s in (r or []) if float(s) > .5 and len(t.strip()) >= 1]


for run in res['runs']:
    if run['status'] != 'success': continue
    p = f"{W}/out/{run['tag']}.png"; img = Image.open(p).convert('RGB')
    B = boxes(img); run['ocr0'] = [[t, round(s, 2)] for _, t, s in B]
    if B and lama:
        m = np.zeros((img.height, img.width), np.uint8)
        for b, _, _ in B:
            xs = [q[0] for q in b]; ys = [q[1] for q in b]
            m[max(0, int(min(ys)) - 6):int(max(ys)) + 6, max(0, int(min(xs)) - 6):int(max(xs)) + 6] = 255
        run['ocr_area'] = round(float((m > 0).mean()), 4)
        if run['ocr_area'] < .06:
            img = lama(img, Image.fromarray(m)).convert('RGB').resize((img.width, img.height)); img.save(f"{W}/out/{run['tag']}_clean.png")
            run['ocr1'] = [[t, round(s, 2)] for _, t, s in boxes(img)]
    json.dump(res, open(f'{W}/results.json', 'w'), indent=1)

import torch
from transformers import CLIPModel, CLIPProcessor
cm = CLIPModel.from_pretrained('openai/clip-vit-base-patch32').eval(); cp = CLIPProcessor.from_pretrained('openai/clip-vit-base-patch32')
def emb(path):
    with torch.no_grad():
        e = cm.get_image_features(**cp(images=Image.open(path).convert('RGB'), return_tensors='pt'))
    return torch.nn.functional.normalize(e, dim=-1)[0]
E = {}
for run in res['runs']:
    if run['status'] != 'success': continue
    q = f"{W}/out/{run['tag']}_clean.png"; E[run['tag']] = emb(q if os.path.exists(q) else f"{W}/out/{run['tag']}.png")
tags = list(E)
for run in res['runs']:
    if run['tag'] in E:
        others = [float(E[run['tag']] @ E[t]) for t in tags if t != run['tag'] and t.rsplit('_', 1)[1] == run['variant']]
        run['clip_mean_same_variant'] = round(sum(others) / max(1, len(others)), 3)
res['clip_pairs'] = {a + '|' + b: round(float(E[a] @ E[b]), 3) for a in tags for b in tags if a < b}
json.dump(res, open(f'{W}/results.json', 'w'), indent=1)
print('POST DONE', flush=True)
