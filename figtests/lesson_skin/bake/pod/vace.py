"""bake-off pod step 3: method 3b. The recipe's motion (the ORIGINAL shapes moved by the slider-crank law, rendered as bold
plates) is the control video; Wan 2.1 VACE 14B redraws it in the restyled look. First and last frames are the state pictures
(kept, mask 0); every frame between follows the control (mask 1); the restyled still is the reference image.
usage: python vace.py [canny|depth] [sid ...]     outputs out/clips/<sid>_m3b_<clip>[_depth].mp4"""
import sys, os, json, shutil, zipfile, glob, cv2, numpy as np
from common import *
os.makedirs(f'{W}/out/clips', exist_ok=True)
args = sys.argv[1:]; ctl = 'depth' if 'depth' in args else 'canny'; want = [a for a in args if a not in ('canny', 'depth') and not a.startswith('--')]
LOR = [f for f in os.listdir(f'{CO}/models/loras') if 'vace' in f.lower() or ('wan2.1' in f.lower() or 'wan21' in f.lower())] if os.path.isdir(f'{CO}/models/loras') else []
LOR = [f for f in LOR if 'i2v' not in f.lower()]; LORA = LOR[0] if LOR and '--nolora' not in args else None


def wf(prompt, ctrl_mp4, mask_mp4, ref, w, h, n, prefix, seed=11):
    g = {
     "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "wan2.1_vace_14B_fp16.safetensors", "weight_dtype": "fp8_e4m3fn"}},
     "3": {"class_type": "CLIPLoader", "inputs": {"clip_name": "umt5_xxl_fp8_e4m3fn_scaled.safetensors", "type": "wan", "device": "default"}},
     "4": {"class_type": "VAELoader", "inputs": {"vae_name": "wan_2.1_vae.safetensors"}},
     "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["3", 0], "text": prompt}},
     "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["3", 0], "text": WAN_NEG}},
     "7": {"class_type": "LoadVideo", "inputs": {"file": ctrl_mp4}}, "8": {"class_type": "GetVideoComponents", "inputs": {"video": ["7", 0]}},
     "9": {"class_type": "LoadVideo", "inputs": {"file": mask_mp4}}, "10": {"class_type": "GetVideoComponents", "inputs": {"video": ["9", 0]}},
     "11": {"class_type": "ImageToMask", "inputs": {"image": ["10", 0], "channel": "red"}},
     "12": {"class_type": "LoadImage", "inputs": {"image": ref}},
     "13": {"class_type": "WanVaceToVideo", "inputs": {"positive": ["5", 0], "negative": ["6", 0], "vae": ["4", 0], "width": w, "height": h, "length": n, "batch_size": 1, "strength": 1.0,
            "control_video": ["8", 0], "control_masks": ["11", 0], "reference_image": ["12", 0]}},
     "15": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["14", 0] if LORA else ["1", 0], "shift": 5.0 if LORA else 8.0}},
     "16": {"class_type": "KSampler", "inputs": {"model": ["15", 0], "positive": ["13", 0], "negative": ["13", 1], "latent_image": ["13", 2], "seed": seed,
            "steps": 6 if LORA else 20, "cfg": 1.0 if LORA else 5.0, "sampler_name": "uni_pc", "scheduler": "simple", "denoise": 1.0}},
     "17": {"class_type": "TrimVideoLatent", "inputs": {"samples": ["16", 0], "trim_amount": ["13", 3]}},
     "18": {"class_type": "VAEDecode", "inputs": {"samples": ["17", 0], "vae": ["4", 0]}},
     "19": {"class_type": "SaveImage", "inputs": {"images": ["18", 0], "filename_prefix": prefix}}}
    if LORA: g["14"] = {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": LORA, "strength_model": 1.0}}
    return g


print('VACE lora:', LORA, 'control:', ctl, flush=True)
for s in PLAN['scenes']:
    sid = s['sid']; w, h = s['vid']
    if not s['recipe'] or (want and sid not in want): continue
    still = f'{W}/out/stills/{sid}_F.png'
    if not os.path.exists(still): continue
    for v in s['vace']:
        tag = f"{sid}_m3b_{v['name']}" + ('_depth' if ctl == 'depth' else ''); out = f'{W}/out/clips/{tag}.mp4'
        if os.path.exists(out): continue
        d = f'/tmp/vc/{tag}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d + '/c'); os.makedirs(d + '/m')
        z = zipfile.ZipFile(f"{W}/assets/{sid}_{v['name']}_ctrl.zip"); z.extractall(d + '/src'); n = v['frames']
        for k in range(n):
            if k in (0, n - 1):
                im = cv2.resize(cv2.imread(f"{W}/out/states/{sid}_F_{v['times'][k]:.4f}.png"), (w, h), interpolation=cv2.INTER_AREA); m = np.zeros((h, w, 3), np.uint8)
            else:
                if ctl == 'depth': im = cv2.imread(f'{d}/src/depth/{k:04d}.png')
                else:
                    b = cv2.imread(f'{d}/src/bold/{k:04d}.png'); e = cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), (3, 3), 0), 50, 150); im = cv2.cvtColor(e, cv2.COLOR_GRAY2BGR)
                m = np.full((h, w, 3), 255, np.uint8)
            cv2.imwrite(f'{d}/c/{k:04d}.png', im); cv2.imwrite(f'{d}/m/{k:04d}.png', m)
        for kind in ('c', 'm'):
            subprocess.run([ffmpeg(), '-y', '-loglevel', 'error', '-framerate', '16', '-i', f'{d}/{kind}/%04d.png', '-c:v', 'libx264', '-crf', '2', '-pix_fmt', 'yuv444p', f'{CO}/input/{tag}_{kind}.mp4'], check=True)
        cv2.imwrite(f'{CO}/input/{tag}_ref.png', cv2.resize(cv2.imread(still), (w, h), interpolation=cv2.INTER_AREA))
        mv = 'the piston slides smoothly along the cylinder bore, the connecting rod swings and the crank turns, the cylinder walls stay still, static camera, plain white background'
        ok, secs, files = run(wf(f"{mv}, {PLAN['style']}", f'{tag}_c.mp4', f'{tag}_m.mp4', f'{tag}_ref.png', w, h, n, 'bake/' + tag), tag, 'vace14b_' + ctl, f'{W}/out/workflow_api_vace.json')
        if ok and files:
            to_mp4(files, out)
            for f in files: os.remove(f)
print('VACE DONE', flush=True)
