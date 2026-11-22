"""v2 anime layers: Qwen-Image fp8 in ComfyUI (20 steps, CFG 4, shift 3.1, euler/simple, 1664x928).
Usage:  python run_anime_v2.py                 -> every layer, try1 = seed 101, try2 = seed 202 (skips existing)
        python run_anime_v2.py hook_bg_try1:303 -> regenerate that layer with a new seed; old image moved to rejected/
Prompts come from anime_prompts_v2.json ('prompt' = full positive, 'negative' = shared negative)."""
import json, time, urllib.request, uuid, os, sys, shutil
H = 'http://127.0.0.1:18188'
D = '/workspace/v2'
P = json.load(open(f'{D}/anime_prompts_v2.json'))
OUT = '/workspace/anime2'
for s in ('raw', 'rejected'): os.makedirs(f'{OUT}/{s}', exist_ok=True)
W, Hh = P['size']
REGEN_MODE = len(sys.argv) > 1
if not REGEN_MODE and os.path.exists(f'{OUT}/GEN_DONE'): os.remove(f'{OUT}/GEN_DONE')
COMFY_OUT = '/workspace/runpod-slim/ComfyUI/output/'

def wf(text, seed, prefix):
    return {
     "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "qwen_image_fp8_e4m3fn.safetensors", "weight_dtype": "default"}},
     "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_2.5_vl_7b_fp8_scaled.safetensors", "type": "qwen_image", "device": "default"}},
     "3": {"class_type": "VAELoader", "inputs": {"vae_name": "qwen_image_vae.safetensors"}},
     "4": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["1", 0], "shift": P['shift']}},
     "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": text}},
     "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": P['negative']}},
     "7": {"class_type": "EmptySD3LatentImage", "inputs": {"width": W, "height": Hh, "batch_size": 1}},
     "8": {"class_type": "KSampler", "inputs": {"model": ["4", 0], "positive": ["5", 0], "negative": ["6", 0], "latent_image": ["7", 0],
            "seed": seed, "steps": P['steps'], "cfg": P['cfg'], "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0}},
     "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["3", 0]}},
     "10": {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": prefix}}}

def post(path, data=None):
    r = urllib.request.Request(H + path, data=json.dumps(data).encode() if data is not None else None,
                               headers={'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r))

LOG = f'{OUT}/anime_log.json' if len(sys.argv) == 1 else f'{OUT}/anime_log_regen.json'
log = json.load(open(LOG)) if os.path.exists(LOG) else {
    'model': 'Qwen-Image fp8_e4m3fn (Comfy-Org/Qwen-Image_ComfyUI)', 'size': P['size'], 'steps': P['steps'],
    'cfg': P['cfg'], 'shift': P['shift'], 'negative': P['negative'], 'runs': []}
json.dump(wf('<prompt>', 0, 'anime2/<tag>'), open(f'{OUT}/workflow_api_qwen_image_v2.json', 'w'), indent=1)
byname = {L['name']: L for L in P['layers']}

jobs = []
if len(sys.argv) > 1:
    for a in sys.argv[1:]:
        tag, seed = a.split(':'); jobs.append((tag, int(seed), True))
else:
    for L in P['layers']:
        for t, seed in enumerate(P['seeds'], 1): jobs.append((f"{L['name']}_try{t}", seed, False))

for tag, seed, regen in jobs:
    name = tag.rsplit('_', 1)[0]; dst = f'{OUT}/raw/{tag}.png'
    if os.path.exists(dst):
        if not regen: continue
        n = len([f for f in os.listdir(f'{OUT}/rejected') if f.startswith(tag + '_')]) + 1
        shutil.move(dst, f'{OUT}/rejected/{tag}_reject{n}.png')
    s = time.time()
    ptxt = byname[name].get('prompt_v2', byname[name]['prompt']) if regen else byname[name]['prompt']
    pid = post('/prompt', {'prompt': wf(ptxt, seed, 'anime2/' + tag), 'client_id': str(uuid.uuid4())})['prompt_id']
    while True:
        time.sleep(1.5); h = post('/history/' + pid)
        if pid in h and h[pid].get('status', {}).get('status_str') in ('success', 'error'): break
    dt = round(time.time() - s, 1)
    ts = {m[0]: m[1].get('timestamp') for m in h[pid]['status'].get('messages', []) if isinstance(m[1], dict)}
    gpu = round((ts['execution_success'] - ts['execution_start']) / 1000, 1) if ts.get('execution_success') and ts.get('execution_start') else None
    imgs = [i for o in h[pid]['outputs'].values() for i in o.get('images', [])]
    shutil.move(COMFY_OUT + imgs[0]['subfolder'] + '/' + imgs[0]['filename'], dst)
    log['runs'].append({'tag': tag, 'seed': seed, 'secs': dt, 'exec_secs': gpu, 'status': h[pid]['status']['status_str'],
                        'regenerated': regen, 'kept': True, 'prompt': ptxt})
    print(tag, seed, dt, flush=True)
    json.dump(log, open(LOG, 'w'), indent=1)
open(f'{OUT}/GEN_DONE' if not REGEN_MODE else f'{OUT}/REGEN_DONE', 'w').write(time.strftime('%H:%M:%S'))
print('GEN DONE', flush=True)
