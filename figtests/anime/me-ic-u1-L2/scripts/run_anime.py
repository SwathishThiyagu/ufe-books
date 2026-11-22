"""Qwen-Image (fp8, ComfyUI native nodes, settings of the official 'image_qwen_image' template without the Lightning LoRA:
20 steps, CFG 4, shift 3.1, euler/simple) at 1664x928, then rembg BiRefNet cut-outs for mid/fg layers,
then every layer scaled to 1937x1080 and centre-cropped to 1920x1080."""
import json, time, urllib.request, uuid, os, sys, subprocess, glob
H = 'http://127.0.0.1:18188'
P = json.load(open('/workspace/h3/anime_prompts.json'))
OUT = '/workspace/anime'; os.makedirs(OUT + '/raw', exist_ok=True)
W, Hh = P['size']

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
    r = urllib.request.Request(H + path, data=json.dumps(data).encode() if data is not None else None, headers={'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r))

log = {'model': 'Qwen-Image fp8_e4m3fn (Comfy-Org/Qwen-Image_ComfyUI)', 'size': P['size'], 'steps': P['steps'], 'cfg': P['cfg'], 'shift': P['shift'], 'runs': []}
json.dump(wf('x', 0, 'x'), open('/workspace/anime/workflow_api_qwen_image.json', 'w'), indent=1)
for L in P['layers']:
    text = P['style'] + ' ' + L['text'] + ' ' + P['faceless'] + ((' ' + P['isolated']) if L['kind'] == 'obj' else '')
    for t, seed in enumerate(P['seeds'], 1):
        tag = f"{L['name']}_try{t}"
        if glob.glob(f'{OUT}/raw/{tag}*.png'): continue
        s = time.time(); pid = post('/prompt', {'prompt': wf(text, seed, 'anime/' + tag), 'client_id': str(uuid.uuid4())})['prompt_id']
        while True:
            time.sleep(1.5); h = post('/history/' + pid)
            if pid in h and h[pid].get('status', {}).get('status_str') in ('success', 'error'): break
        dt = round(time.time() - s, 1)
        imgs = [i['filename'] for o in h[pid]['outputs'].values() for i in o.get('images', [])]
        src = '/workspace/runpod-slim/ComfyUI/output/anime/' + imgs[0]
        os.replace(src, f'{OUT}/raw/{tag}.png')
        log['runs'].append({'tag': tag, 'seed': seed, 'secs': dt, 'status': h[pid]['status']['status_str'], 'prompt': text})
        print(tag, dt, flush=True)
        json.dump(log, open(f'{OUT}/anime_log.json', 'w'), indent=1)
print('GEN DONE', flush=True)
