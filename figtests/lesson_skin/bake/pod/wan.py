"""bake-off pod step 2: Wan 2.2 I2V A14B clips, one per cue segment (methods 2 and 1b), and the masked-flow loops (section B).
Each clip is first-frame/last-frame conditioned (FLF2V with the I2V weights): the state pictures at the segment's two cue
times where the figure has a recipe, the still itself at both ends where it has none. No control video. The model never sets
timing: the clip is later played over exactly the segment's seconds. usage: python wan.py [m2|m1b|flow] [sid ...]"""
import sys, os, json, shutil, cv2
from common import *
os.makedirs(f'{W}/out/clips', exist_ok=True)
MOVE = {'loop': 'the piston slides smoothly up and down inside the cylinder while the connecting rod swings, the cylinder walls stay still, static camera, plain white background',
        'strokes': 'the piston of one cylinder slides smoothly along its bore and its valve moves, everything else stays still, static camera, plain white background',
        'none': 'the piston moves gently up and down inside the cylinder, the cylinder walls stay still, static camera, plain white background',
        'flow': 'the coloured gas particles drift and swirl gently inside the cylinder, the flame flickers, the metal parts stay perfectly still, static camera, plain white background'}
LORA = os.path.exists(f'{CO}/models/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors') and '--nolora' not in sys.argv


def wf(prompt, start, end, w, h, n, prefix, seed=7):
    g = {
     "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors", "weight_dtype": "default"}},
     "2": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors", "weight_dtype": "default"}},
     "3": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan", "device": "default"}},
     "4": {"class_type": "VAELoader", "inputs": {"vae_name": "wan_2.1_vae.safetensors"}},
     "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["3", 0], "text": prompt}},
     "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["3", 0], "text": WAN_NEG}},
     "7": {"class_type": "LoadImage", "inputs": {"image": start}},
     "8": {"class_type": "LoadImage", "inputs": {"image": end}},
     "9": {"class_type": "WanFirstLastFrameToVideo", "inputs": {"positive": ["5", 0], "negative": ["6", 0], "vae": ["4", 0], "width": w, "height": h, "length": n, "batch_size": 1, "start_image": ["7", 0], "end_image": ["8", 0]}},
     "12": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["10", 0], "shift": 5.0}},
     "13": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["11", 0], "shift": 5.0}},
     "16": {"class_type": "VAEDecode", "inputs": {"samples": ["15", 0], "vae": ["4", 0]}},
     "17": {"class_type": "SaveImage", "inputs": {"images": ["16", 0], "filename_prefix": prefix}}}
    if LORA:
        g["10"] = {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": "wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors", "strength_model": 1.0}}
        g["11"] = {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["2", 0], "lora_name": "wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors", "strength_model": 1.0}}
        steps, cfg, mid = 4, 1.0, 2
    else:
        g["12"]["inputs"]["model"] = ["1", 0]; g["13"]["inputs"]["model"] = ["2", 0]; g["12"]["inputs"]["shift"] = g["13"]["inputs"]["shift"] = 8.0; steps, cfg, mid = 20, 3.5, 10
    g["14"] = {"class_type": "KSamplerAdvanced", "inputs": {"model": ["12", 0], "add_noise": "enable", "noise_seed": seed, "steps": steps, "cfg": cfg, "sampler_name": "euler", "scheduler": "simple",
               "positive": ["9", 0], "negative": ["9", 1], "latent_image": ["9", 2], "start_at_step": 0, "end_at_step": mid, "return_with_leftover_noise": "enable"}}
    g["15"] = {"class_type": "KSamplerAdvanced", "inputs": {"model": ["13", 0], "add_noise": "disable", "noise_seed": seed, "steps": steps, "cfg": cfg, "sampler_name": "euler", "scheduler": "simple",
               "positive": ["9", 0], "negative": ["9", 1], "latent_image": ["14", 0], "start_at_step": mid, "end_at_step": 10000, "return_with_leftover_noise": "disable"}}
    return g


def put(src, name, w, h):
    im = cv2.imread(src); cv2.imwrite(f'{CO}/input/{name}', cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)); return name


args = [a for a in sys.argv[1:] if not a.startswith('--')]; methods = [a for a in args if a in ('m2', 'm1b', 'flow')] or ['m2', 'm1b', 'flow']; want = [a for a in args if a not in ('m2', 'm1b', 'flow')]
for meth in methods:
    look = 'F3' if meth == 'm1b' else 'F'; style = PLAN['style3d'] if meth == 'm1b' else PLAN['style']
    for s in PLAN['scenes']:
        sid = s['sid']; w, h = s['vid']
        if want and sid not in want: continue
        still = f'{W}/out/stills/{sid}_{look}.png'
        if not os.path.exists(still): continue
        if meth == 'flow':
            if s['section'] != 'B': continue
            jobs = [('loop', still, still, 81, MOVE['flow'])]
        else:
            if s['section'] != 'A': continue
            jobs = []
            for k, sg in enumerate(s['segments']):
                a = f"{W}/out/states/{sid}_{look}_{sg['t0']:.4f}.png"; b = f"{W}/out/states/{sid}_{look}_{sg['t1']:.4f}.png"
                if not (s['recipe'] and os.path.exists(a) and os.path.exists(b)): a = b = still
                jobs.append((f'seg{k}', a, b, sg['frames'], MOVE[s['mode'] if s['recipe'] else 'none']))
        for name, a, b, n, mv in jobs:
            tag = f'{sid}_{meth}_{name}'; out = f'{W}/out/clips/{tag}.mp4'
            if os.path.exists(out): continue
            g = wf(f'{mv}, {style}', put(a, tag + '_a.png', w, h), put(b, tag + '_b.png', w, h), w, h, n, 'bake/' + tag)
            ok, secs, files = run(g, tag, 'wan22_flf', f'{W}/out/workflow_api_wan22_flf.json')
            if ok and files:
                to_mp4(files, out)
                for f in files: os.remove(f)
print('WAN DONE', methods, flush=True)
