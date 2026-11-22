"""bake-off pod step: method 1a. Restyled still -> Pixal3D or TRELLIS.2 (native ComfyUI nodes, int8 weights) -> vertex-painted
mesh -> rendered frames with a mask: a slow orbit from 25 degrees that settles on the front view, plus one side view (90 degrees)
to measure how thick the mesh really is. usage: python tri.py pixal|trellis [sid ...]   -> out/clips/<sid>_m1a_<model>_{rgb,mask}.mp4"""
import sys, os, json, shutil, glob, cv2
from common import *
os.makedirs(f'{W}/out/clips', exist_ok=True); os.makedirs(f'{W}/out/glb', exist_ok=True)
which = sys.argv[1]; want = sys.argv[2:]; N = 36; SZ = 640
ease = lambda u: 1 - (1 - u) ** 3
YAW = [round(25 * (1 - ease(k / (N - 1))), 3) for k in range(N)] + [90.0]


def wf(img, prefix):
    px = which == 'pixal'
    g = {
     "1": {"class_type": "LoadImage", "inputs": {"image": img}},
     "2": {"class_type": "LoadBackgroundRemovalModel", "inputs": {"bg_removal_name": "birefnet.safetensors"}},
     "3": {"class_type": "RemoveBackground", "inputs": {"bg_removal_model": ["2", 0], "image": ["1", 0]}},
     "4": {"class_type": "ImageCropToMask", "inputs": {"images": ["1", 0], "masks": ["3", 0], "width": 1024, "height": 1024, "pad_factor": 1.1, "grow_mask": 0, "background": "#000000"}},
     "5": {"class_type": "CLIPVisionLoader", "inputs": {"clip_name": "dino_v3_L_naf_fp32.safetensors"}},
     "10": {"class_type": "UNETLoader", "inputs": {"unet_name": "pixal3d_int8_convrot.safetensors" if px else "trellis_2_int8_convrot.safetensors", "weight_dtype": "default"}},
     "11": {"class_type": "VAELoader", "inputs": {"vae_name": "trellis_2_shape_vae_bf16.safetensors"}},
     "12": {"class_type": "VAELoader", "inputs": {"vae_name": "trellis_2_texture_vae_bf16.safetensors"}},
     "13": {"class_type": "CFGOverride", "inputs": {"model": ["10", 0], "cfg": 1.0, "start_percent": 0.667, "end_percent": 1.0}},
     "14": {"class_type": "RescaleCFG", "inputs": {"model": ["13", 0], "multiplier": 0.7}},
     "15": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["14", 0], "shift": 5.0}},
     "16": {"class_type": "EmptyTrellis2LatentStructure", "inputs": {"batch_size": 1}},
     "17": {"class_type": "KSampler", "inputs": {"model": ["15", 0], "seed": 56, "steps": 12, "cfg": 7.5, "sampler_name": "euler", "scheduler": "normal", "positive": ["9", 0], "negative": ["9", 1], "latent_image": ["16", 0], "denoise": 1.0}},
     "18": {"class_type": "VaeDecodeStructureTrellis2", "inputs": {"samples": ["17", 0], "vae": ["11", 0], "resolution": "32"}},
     "19": {"class_type": "Trellis2ShapeStage", "inputs": {"positive": ["9", 0], "negative": ["9", 1], "voxel": ["18", 0]}},
     "20": {"class_type": "CFGOverride", "inputs": {"model": ["10", 0], "cfg": 1.0, "start_percent": 0.769, "end_percent": 1.0}},
     "21": {"class_type": "RescaleCFG", "inputs": {"model": ["20", 0], "multiplier": 0.5}},
     "22": {"class_type": "KSampler", "inputs": {"model": ["21", 0], "seed": 42, "steps": 20, "cfg": 7.5, "sampler_name": "euler", "scheduler": "normal", "positive": ["19", 0], "negative": ["19", 1], "latent_image": ["19", 2], "denoise": 1.0}},
     "23": {"class_type": "Trellis2UpsampleStage", "inputs": {"positive": ["19", 0], "negative": ["19", 1], "shape_latent": ["22", 0], "vae": ["11", 0], "target_resolution": 1024}},
     "24": {"class_type": "KSampler", "inputs": {"model": ["21", 0], "seed": 42, "steps": 12, "cfg": 7.5, "sampler_name": "euler", "scheduler": "simple", "positive": ["23", 0], "negative": ["23", 1], "latent_image": ["23", 2], "denoise": 1.0}},
     "25": {"class_type": "VaeDecodeShapeTrellis", "inputs": {"samples": ["24", 0], "vae": ["11", 0]}},
     "26": {"class_type": "Trellis2TextureStage", "inputs": {"positive": ["23", 0], "negative": ["23", 1], "shape_latent": ["24", 0]}},
     "27": {"class_type": "KSampler", "inputs": {"model": ["10", 0], "seed": 43, "steps": 12, "cfg": 1.0, "sampler_name": "euler", "scheduler": "normal", "positive": ["26", 0], "negative": ["26", 1], "latent_image": ["26", 2], "denoise": 1.0}},
     "28": {"class_type": "VaeDecodeTextureTrellis", "inputs": {"samples": ["27", 0], "vae": ["12", 0], "shape_subdivides": ["25", 1]}},
     "29": {"class_type": "DecimateMesh", "inputs": {"mesh": ["25", 0], "target_face_count": 400000, "placement_mode": "midpoint"}},
     "30": {"class_type": "MeshSmoothNormals", "inputs": {"mesh": ["29", 0], "crease_angle": 180.0}},
     "31": {"class_type": "PaintMesh", "inputs": {"mesh": ["30", 0], "voxel_colors": ["28", 0]}},
     "32": {"class_type": "SaveGLB", "inputs": {"mesh": ["31", 0], "filename_prefix": "3d/" + prefix}},
     "33": {"class_type": "SaveImage", "inputs": {"images": ["4", 0], "filename_prefix": "bake/" + prefix + "_in"}}}
    if px:
        g["6"] = {"class_type": "LoadMoGeModel", "inputs": {"model_name": "moge_2_vitl_normal_fp16.safetensors"}}
        g["7"] = {"class_type": "MoGeInference", "inputs": {"moge_model": ["6", 0], "image": ["4", 0], "resolution_level": 9, "fov_x_degrees": 0.0, "batch_size": 4, "force_projection": True, "apply_mask": True, "refine_steps": 3}}
        g["8"] = {"class_type": "MoGeGeometryToFOV", "inputs": {"moge_geometry": ["7", 0], "axis": "horizontal", "unit": "degrees"}}
        g["9"] = {"class_type": "Pixal3DConditioning", "inputs": {"clip_vision_model": ["5", 0], "image": ["4", 0], "camera_angle_x": ["8", 0]}}
    else:
        g["9"] = {"class_type": "Trellis2Conditioning", "inputs": {"clip_vision_model": ["5", 0], "image": ["4", 0]}}
    for k, a in enumerate(YAW):
        g[f"r{k}"] = {"class_type": "RotateMesh", "inputs": {"mesh": ["31", 0], "mode": "euler_xyz", "mode.angle_x": 0.0, "mode.angle_y": a, "mode.angle_z": 0.0}}
        g[f"v{k}"] = {"class_type": "RenderMesh", "inputs": {"mesh": [f"r{k}", 0], "mode": "vertex colors", "width": SZ, "height": SZ, "background": "#ffffff"}}
        g[f"m{k}"] = {"class_type": "MaskToImage", "inputs": {"mask": [f"v{k}", 1]}}
        g[f"s{k}"] = {"class_type": "SaveImage", "inputs": {"images": [f"v{k}", 0], "filename_prefix": f"bake/{prefix}_rgb{k:02d}"}}
        g[f"t{k}"] = {"class_type": "SaveImage", "inputs": {"images": [f"m{k}", 0], "filename_prefix": f"bake/{prefix}_msk{k:02d}"}}
    return g


for s in PLAN['scenes']:
    sid = s['sid']
    if s['section'] != 'A' or (want and sid not in want): continue
    still = f'{W}/out/stills/{sid}_F.png'; tag = f'{sid}_m1a_{which}'
    if not os.path.exists(still) or os.path.exists(f'{W}/out/clips/{tag}_rgb.mp4'): continue
    shutil.copy(still, f'{CO}/input/{tag}.png')
    ok, secs, files = run(wf(f'{tag}.png', tag), tag, '3d_' + which, f'{W}/out/workflow_api_3d_{which}.json')
    if not ok: continue
    rgb = sorted(f for f in files if '_rgb' in f); msk = sorted(f for f in files if '_msk' in f); src = [f for f in files if '_in_' in f]
    if len(rgb) == len(YAW):
        to_mp4(rgb, f'{W}/out/clips/{tag}_rgb.mp4', fps=12); to_mp4(msk, f'{W}/out/clips/{tag}_mask.mp4', fps=12)
    if src: shutil.copy(src[0], f'{W}/out/glb/{tag}_input.png')
    for f in glob.glob(f'{CO}/output/3d/{tag}*'): shutil.move(f, f'{W}/out/glb/{os.path.basename(f)}')
    for f in files:
        if os.path.exists(f): os.remove(f)
print('3D DONE', which, flush=True)
