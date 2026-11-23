"""Restyle the ORIGINAL lesson figures with Qwen-Image-Edit in ComfyUI: two looks (anime cel, flat vector), two seeds each; then trace to SVG.
  python q.py gen [names...] [--seed N]    -> out/q/<scene>_<look>_s<seed>.png
  python q.py post                         -> out/q/*.svg (vtracer), out/q/gate.json (outline kept, OCR words), out/q_sheet.jpg"""
import sys, os, json, glob, shutil, re
import numpy as np, cv2
from common import *
A = sys.argv[1:]; cmd = A[0] if A else 'help'
opt = lambda k, d: type(d)(A[A.index(k) + 1]) if k in A else d
sel = [a for i, a in enumerate(A[1:], 1) if not a.startswith('--') and A[i - 1] != '--seed']
Q = f'{W}/out/q'; os.makedirs(Q, exist_ok=True); WW, HH = 1664, 928
UNET = next((f for f in sorted(os.listdir(f'{CO}/models/diffusion_models')) if 'qwen_image_edit' in f), None)
KEEP = ('Keep the exact layout and proportions of the diagram: every part stays in the same place, at the same size and shape, nothing is added and nothing is removed. '
        'Plain white background. No text, no letters, no numbers, no labels, no logos, no people.')
LOOKS = {'anime': 'Redraw this technical engine diagram as a clean modern anime cel-shaded illustration: crisp dark ink outlines of even weight, flat cel colours with one soft shadow tone and one highlight tone, '
                  'metal parts in cool steel greys and blues, the gas areas in soft clear tints. ' + KEEP,
         'vector': 'Redraw this technical engine diagram as a polished flat vector illustration, like a professional infographic: solid flat colour fills, clean geometric shapes, crisp edges, uniform dark outlines, '
                   'a limited palette of steel grey, navy, pale blue and amber, no gradients, no texture, no noise. ' + KEEP}


def g_edit(prompt, img, seed, prefix, steps=20, cfg=2.5):
    g = {'u': {'class_type': 'UNETLoader', 'inputs': {'unet_name': UNET, 'weight_dtype': 'default'}},
         'c': {'class_type': 'CLIPLoader', 'inputs': {'clip_name': 'qwen_2.5_vl_7b_fp8_scaled.safetensors', 'type': 'qwen_image', 'device': 'default'}},
         'v': {'class_type': 'VAELoader', 'inputs': {'vae_name': 'qwen_image_vae.safetensors'}},
         'li': {'class_type': 'LoadImage', 'inputs': {'image': img}},
         'ms': {'class_type': 'ModelSamplingAuraFlow', 'inputs': {'model': ['u', 0], 'shift': 3.0}},
         'cn': {'class_type': 'CFGNorm', 'inputs': {'model': ['ms', 0], 'strength': 1.0}},
         'p': {'class_type': 'TextEncodeQwenImageEditPlus', 'inputs': {'clip': ['c', 0], 'prompt': prompt, 'vae': ['v', 0], 'image1': ['li', 0]}},
         'n': {'class_type': 'TextEncodeQwenImageEditPlus', 'inputs': {'clip': ['c', 0], 'prompt': '', 'vae': ['v', 0], 'image1': ['li', 0]}},
         'lat': {'class_type': 'EmptySD3LatentImage', 'inputs': {'width': WW, 'height': HH, 'batch_size': 1}},
         'ks': {'class_type': 'KSampler', 'inputs': {'seed': seed, 'steps': steps, 'cfg': cfg, 'sampler_name': 'euler', 'scheduler': 'simple', 'denoise': 1.0, 'model': ['cn', 0], 'positive': ['p', 0], 'negative': ['n', 0], 'latent_image': ['lat', 0]}},
         'dec': {'class_type': 'VAEDecode', 'inputs': {'samples': ['ks', 0], 'vae': ['v', 0]}}, 'sav': {'class_type': 'SaveImage', 'inputs': {'images': ['dec', 0], 'filename_prefix': prefix}}}
    return g


def gen():
    seeds = [opt('--seed', 0)] if '--seed' in A else [101, 202]
    for sid in ('s05_vis', 's03_fig', 's04_fig'):
        shutil.copy(f'{W}/qpkg/{sid}.png', f'{CO}/input/{sid}.png')
        for look in ('vector', 'anime'):
            for seed in seeds:
                tag = f'{sid}_{look}_s{seed}'; out = f'{Q}/{tag}.png'
                if (sel and not any(x in tag for x in sel)) or os.path.exists(out) or os.path.exists(f'{W}/STOP'): continue
                ok, secs, files = run(g_edit(LOOKS[look], f'{sid}.png', seed, 'q/' + tag), tag, 'qwen_image_edit', f'{W}/out/workflow_api_qwen_image_edit.json')
                if ok and files: shutil.move(files[0], out)
    print('GEN DONE', flush=True)


def post():
    import vtracer
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR(); rep = {}; ed = lambda a: cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (5, 5), 0), 40, 120) > 0; rows = []
    for sid in ('s05_vis', 's03_fig', 's04_fig'):
        o = cv2.imread(f'{W}/qpkg/{sid}.png'); a = ed(o); t0 = cv2.resize(o, (416, 232)); cv2.putText(t0, sid + ' original', (6, 16), cv2.FONT_HERSHEY_SIMPLEX, .45, (0, 0, 255), 1); row = [t0]
        for f in sorted(glob.glob(f'{Q}/{sid}_*_s*.png')):
            n = os.path.basename(f)[:-4]; im = cv2.imread(f); im = cv2.resize(im, (o.shape[1], o.shape[0])) if im.shape[:2] != o.shape[:2] else im
            b = cv2.dilate(ed(im).astype(np.uint8), np.ones((17, 17), np.uint8)) > 0; r, _ = ocr(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
            words = [t for bx, t, s in (r or []) if float(s) > .5 and len(re.sub('[^A-Za-z0-9]', '', t)) >= 2]
            vtracer.convert_image_to_svg_py(f, f'{Q}/{n}.svg', colormode='color', hierarchical='stacked', mode='spline', filter_speckle=8, color_precision=6, layer_difference=20, corner_threshold=60, length_threshold=4.0, max_iterations=10, splice_threshold=45, path_precision=2)
            rep[n] = {'outline_kept': round(float((a & b).sum() / max(1, a.sum())), 3), 'words': words, 'svg_kb': round(os.path.getsize(f'{Q}/{n}.svg') / 1024), 'svg_paths': open(f'{Q}/{n}.svg').read().count('<path')}
            t = cv2.resize(im, (416, 232)); cv2.putText(t, f"{n[len(sid) + 1:]} kept {rep[n]['outline_kept']}", (6, 16), cv2.FONT_HERSHEY_SIMPLEX, .45, (0, 0, 255), 1); row.append(t)
        while len(row) < 5: row.append(np.full_like(t0, 255))
        rows.append(np.hstack(row[:5]))
    json.dump(rep, open(f'{Q}/gate.json', 'w'), indent=1); cv2.imwrite(f'{W}/out/q_sheet.jpg', np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88]); print('POST DONE', json.dumps(rep), flush=True)


if cmd == 'gen': gen()
elif cmd == 'post': post()
else: print(__doc__)
