"""H3 cinematic test on the pod. MiniMax H3 open weights through ComfyUI's native nodes.
  python h3.py key [names...]     photoreal keyframes: H3 Image edit of the bold plates (the gate before any video)
  python h3.py smoke              one tiny clip per node path (first frame, last frame, reference + control video, prompt only)
  python h3.py vid  [names...]    the clips (960x544, 124 frames, 24 fps); audio is not decoded
Options: --steps N (default 8 with the turbo LoRA; --noturbo = 20 steps without it), --seed N, --w --h --len.
Every prompt ends with the same guard line. Results: out/key/*.png, out/clips/*.mp4, log.jsonl (GPU seconds per job)."""
import sys, os, json, shutil, subprocess, glob
import numpy as np, cv2
from common import *
A = sys.argv[1:]; cmd = A[0] if A else 'help'
opt = lambda k, d: type(d)(A[A.index(k) + 1]) if k in A else d
names = [a for i, a in enumerate(A[1:]) if not a.startswith('--') and not A[i].startswith('--') or (not a.startswith('--') and A[i] in ('--noturbo', '--nocn'))]
names = [a for a in A[1:] if not a.startswith('--') and not a.isdigit()]
os.makedirs(f'{W}/out/key', exist_ok=True); os.makedirs(f'{W}/out/clips', exist_ok=True)
CW, CH = PLAN['canvas']; N = PLAN['frames']
ENC = 'qwen3vl_32b_minimax_h3_int8_convrot.safetensors'
GUARD = 'No people, no hands, no text, no letters, no numbers, no logos, no brand names.'
LOOK = ('Photorealistic cinematic look: a dark, gritty engine workshop, hard shafts of cold window light through haze, deep shadows, near-monochrome steel-grey grade with a single warm accent, '
        'bare cast aluminium and machined steel with fine casting texture and crisp highlights, shallow depth of field, subtle film grain.')
BG = 'Replace the white background with a dark, gritty engine workshop: a hard shaft of cold window light through haze from the upper left, deep shadows, a near-monochrome steel-grey grade.'
ENG = {'2S': 'a single-cylinder two-stroke engine cut in half down the middle: a cylinder head with a spark plug on top, a cylinder with an exhaust port on the right wall and a transfer passage on the left, a piston with two rings, a connecting rod, and a round crank web inside a sealed crankcase with an inlet port',
       '4S': 'a single-cylinder four-stroke engine cut in half down the middle: a cylinder head with two poppet valves, the inlet valve on the left and the exhaust valve on the right, a cylinder, a flat-top piston, a connecting rod, and a round crank web inside the crankcase'}
RUN = {'2S': 'the crank web turns, the connecting rod swings, and the piston slides smoothly up and down the bore, two full turns. Each time the piston reaches the top, a brief warm orange glow of combustion lights the chamber above it. Every other part stays perfectly still',
       '4S': 'the crank web turns and the connecting rod swings; the piston slides down while the inlet valve is open, rises with both valves closed, is driven down by a brief warm orange glow of combustion, then rises again while the exhaust valve is open. Every other part stays perfectly still'}
ASM = {'2S': '[0s-1s] An empty dark workbench in a shaft of light; the crankcase slides in fast with motion blur and stops. [1s-2s] The cylinder walls slide in from both sides, then the crank web and the connecting rod fly in and seat. [2s-3s] The piston drops into the bore from above. [3s-4s] The cylinder head slams on top and the spark plug spins in. [4s-5s] The finished engine sits still as dust settles and the crank makes one slow turn.',
       '4S': '[0s-1s] An empty dark workbench in a shaft of light; the crankcase slides in fast with motion blur and stops. [1s-2s] The cylinder walls slide in from both sides, then the crank web and the connecting rod fly in and seat. [2s-3s] The piston drops into the bore from above. [3s-4s] The cylinder head slams on top and the two valves drop into their seats one after the other. [4s-5s] The finished engine sits still as dust settles and the crank makes one slow turn.'}
SOLID = 'Solid rigid metal parts only; nothing morphs, nothing grows out of smoke.'
def P_key2(e): return f'Turn the diagram in <Picture 1> into a photorealistic photograph of a real machine: {ENG[e]}. Keep the exact layout of the diagram: the same straight-on front view, every part in the same position, at the same size and proportions, nothing added and nothing removed. The cut faces are flat and polished; the parts are bare cast aluminium and machined steel with fine casting texture and crisp highlights. {BG} {GUARD}'
def P_key3(e): return f'Turn the diagram in <Picture 1> into a photorealistic photograph of a real machine: {ENG[e]}. Show the same engine, upright, with the same parts in the same arrangement, but seen from a low three-quarter angle about 35 degrees to the left, with real depth: a round bore and a round piston cut in half, a thick crank web, bolts and cooling fins on the outside of the castings. Shallow depth of field. {BG} {GUARD}'
def P_run(e, cam): return f'Photorealistic cinematic macro shot, {cam}. The sectioned engine from <Picture 1> runs at a slow, steady pace: {RUN[e]}. {LOOK} Sound: soft rhythmic mechanical ticking, no music, no speech. {GUARD}'
def P_flf(e): return f'Photorealistic cinematic macro shot, locked-off camera. In the sectioned engine from <Picture 1>, the crank web makes half a turn and the connecting rod pushes the piston smoothly along the bore to the position shown in the last frame. Every other part stays perfectly still. {LOOK} Sound: soft mechanical ticking, no music, no speech. {GUARD}'
def P_asm(e, pic): return f'Photorealistic cinematic macro shot of {ENG[e]}, assembling itself{" and ending exactly on " + pic if pic else ""}. Timeline: {ASM[e]} {SOLID} {LOOK} Sound: sharp metallic clicks and thuds, no music, no speech. {GUARD}'
def P_ctl_asm(e): return f'Photorealistic cinematic macro shot, locked-off camera. The solid parts of the sectioned engine from <Picture 1> fly in one after another and lock together in this order: crankcase, cylinder walls, crank web, connecting rod, piston, cylinder head, then the last small parts on top; then the crank makes one slow turn. {SOLID} {LOOK} Sound: sharp metallic clicks and thuds, no music, no speech. {GUARD}'


def loaders(g, unet, lora, image=False):
    g['u'] = {'class_type': 'UNETLoader', 'inputs': {'unet_name': unet, 'weight_dtype': 'default'}}
    g['c'] = {'class_type': 'CLIPLoader', 'inputs': {'clip_name': ENC, 'type': 'minimax', 'device': 'default'}}
    g['v'] = {'class_type': 'VAELoader', 'inputs': {'vae_name': 'minimax_h3_image_vae_fp16.safetensors' if image else 'minimax_h3_video_vae_int8_convrot.safetensors'}}
    if lora: g['l'] = {'class_type': 'LoraLoaderModelOnly', 'inputs': {'model': ['u', 0], 'lora_name': lora, 'strength_model': 1.0}}
    return ['l', 0] if lora else ['u', 0]


def tail(g, model, cond, latent, steps, seed, prefix):
    g['sel'] = {'class_type': 'KSamplerSelect', 'inputs': {'sampler_name': 'res_multistep'}}
    g['sch'] = {'class_type': 'BasicScheduler', 'inputs': {'model': model, 'scheduler': 'simple', 'steps': steps, 'denoise': 1.0}}
    g['noi'] = {'class_type': 'RandomNoise', 'inputs': {'noise_seed': seed}}
    g['gd'] = {'class_type': 'BasicGuider', 'inputs': {'model': model, 'conditioning': cond}}
    g['smp'] = {'class_type': 'SamplerCustomAdvanced', 'inputs': {'noise': ['noi', 0], 'guider': ['gd', 0], 'sampler': ['sel', 0], 'sigmas': ['sch', 0], 'latent_image': latent}}
    g['dec'] = {'class_type': 'VAEDecode', 'inputs': {'samples': ['smp', 0], 'vae': ['v', 0]}}
    g['sav'] = {'class_type': 'SaveImage', 'inputs': {'images': ['dec', 0], 'filename_prefix': prefix}}
    return g


def put_img(src, name, w, h):
    im = cv2.imread(src); cv2.imwrite(f'{CO}/input/{name}', cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA) if (im.shape[1], im.shape[0]) != (w, h) else im); return name


def g_fl(prompt, first, last, w, h, n, steps, seed, prefix, turbo=True):
    g = {}; m = loaders(g, 'minimax_h3_fl2va_pruned_int8_convrot.safetensors', 'minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors' if turbo else None)
    g['i2v'] = {'class_type': 'MiniMaxH3ImageToVideo', 'inputs': {'clip': ['c', 0], 'vae': ['v', 0], 'prompt': prompt, 'width': w, 'height': h, 'length': n}}
    for k, im in (('first_frame', first), ('last_frame', last)):
        if im: g['L' + k] = {'class_type': 'LoadImage', 'inputs': {'image': im}}; g['i2v']['inputs'][k] = ['L' + k, 0]
    return tail(g, m, ['i2v', 0], ['i2v', 1], steps, seed, prefix)


def g_ref(prompt, ref_img, ctl_mp4, w, h, n, steps, seed, prefix, turbo=True, cn=1.0, cn_end=1.0):
    g = {}; m = loaders(g, 'minimax_h3_ref2va_pruned_int8_convrot.safetensors', REF_LORA if turbo else None)
    g['r2v'] = {'class_type': 'MiniMaxH3ReferenceToVideo', 'inputs': {'clip': ['c', 0], 'vae': ['v', 0], 'prompt': prompt, 'width': w, 'height': h, 'length': n, 'ref_image_size': 'match'}}
    if ref_img: g['Lr'] = {'class_type': 'LoadImage', 'inputs': {'image': ref_img}}; g['r2v']['inputs']['ref_images.ref_image_0'] = ['Lr', 0]
    if ctl_mp4 and cn > 0:
        g['lv'] = {'class_type': 'LoadVideo', 'inputs': {'file': ctl_mp4}}; g['gv'] = {'class_type': 'GetVideoComponents', 'inputs': {'video': ['lv', 0]}}
        g['mp'] = {'class_type': 'ModelPatchLoader', 'inputs': {'name': CN_PATCH}}
        g['cn'] = {'class_type': 'MiniMaxH3FunControlNetApply', 'inputs': {'model': m, 'model_patch': ['mp', 0], 'vae': ['v', 0], 'strength': cn, 'start_percent': 0.0, 'end_percent': cn_end, 'control_video': ['gv', 0]}}
        m = ['cn', 0]
    return tail(g, m, ['r2v', 0], ['r2v', 1], steps, seed, prefix)


def g_key(prompt, img, w, h, seed, prefix, steps=6):
    g = {}; m = loaders(g, 'minimax_h3_image_pruned_int8_convrot.safetensors', None, image=True)
    g['li'] = {'class_type': 'LoadImage', 'inputs': {'image': img}}
    g['ic'] = {'class_type': 'MiniMaxH3ImageConditioning', 'inputs': {'prompt': prompt, 'width': w, 'height': h, 'clip': ['c', 0], 'vae': ['v', 0], 'images.image_1': ['li', 0]}}
    g['zo'] = {'class_type': 'ConditioningZeroOut', 'inputs': {'conditioning': ['ic', 0]}}
    g['ks'] = {'class_type': 'KSampler', 'inputs': {'seed': seed, 'steps': steps, 'cfg': 1.0, 'sampler_name': 'euler', 'scheduler': 'simple', 'denoise': 1.0, 'model': m, 'positive': ['ic', 0], 'negative': ['zo', 0], 'latent_image': ['ic', 1]}}
    g['dec'] = {'class_type': 'VAEDecode', 'inputs': {'samples': ['ks', 0], 'vae': ['v', 0]}}
    g['sav'] = {'class_type': 'SaveImage', 'inputs': {'images': ['dec', 0], 'filename_prefix': prefix}}
    return g


LOR = sorted(os.listdir(f'{CO}/models/loras')); REF_LORA = next((f for f in LOR if 'ref2v_turbo_8step' in f), next((f for f in LOR if 'ref2v_turbo_4step' in f), None))
PAT = sorted(os.listdir(f'{CO}/models/model_patches')) if os.path.isdir(f'{CO}/models/model_patches') else []; CN_PATCH = next((f for f in PAT if 'controlnet_union' in f), None)
REF_STEPS = 8 if (REF_LORA and '8step' in REF_LORA) else 4


def ctl_edges(name, kind='canny'):
    """control video for the ControlNet: edges of the recipe's bold frames (white on black), or the frames themselves"""
    out = f'{CO}/input/{name}_{kind}.mp4'
    if os.path.exists(out): return os.path.basename(out)
    d = f'/tmp/ctl/{name}_{kind}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); c = cv2.VideoCapture(f'{W}/pkg/{name}_ctl.mp4'); k = 0
    while True:
        ok, f = c.read()
        if not ok: break
        if kind == 'canny': f = cv2.cvtColor(cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (3, 3), 0), 50, 150), cv2.COLOR_GRAY2BGR)
        cv2.imwrite(f'{d}/{k:04d}.png', f); k += 1
    subprocess.run([ffmpeg(), '-y', '-loglevel', 'error', '-framerate', '24', '-i', f'{d}/%04d.png', '-c:v', 'libx264', '-crf', '4', '-pix_fmt', 'yuv420p', out], check=True); return os.path.basename(out)


def finish(ok, files, out, fps=24):
    if ok and files:
        to_mp4(files, out, fps=fps, crf=14)
        for f in files: os.remove(f)


def keyframes():
    seed = opt('--seed', 11)
    jobs = [(f'{e}_K2', f'{e}_plate.png', P_key2(e)) for e in ('2S', '4S')] + [(f'{e}_K3', f'{e}_plate.png', P_key3(e)) for e in ('2S', '4S')] + [(f'{e}_K2b', f'{e}_plate_b.png', P_key2(e)) for e in ('2S', '4S')]
    for name, plate, prompt in jobs:
        if names and not any(n in name for n in names): continue
        tag = f'{name}_s{seed}'; out = f'{W}/out/key/{tag}.png'
        if os.path.exists(out): continue
        put_img(f'{W}/pkg/{plate}', plate, CW * 2, CH * 2)
        ok, secs, files = run(g_key(prompt, plate, CW * 2, CH * 2, seed, 'h3/' + tag), tag, 'h3_image_edit', f'{W}/out/workflow_api_h3_image_edit.json')
        if ok and files: shutil.move(files[0], out)
    # gate: outline kept (flat keyframes), OCR words; contact sheet for the eye check
    from rapidocr_onnxruntime import RapidOCR
    import re
    ocr = RapidOCR(); rep = {}; tiles = []
    for f in sorted(glob.glob(f'{W}/out/key/*.png')):
        n = os.path.basename(f)[:-4]; e = n[:2]; im = cv2.imread(f); r, _ = ocr(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
        words = [t for b, t, s in (r or []) if float(s) > .5 and len(re.sub('[^A-Za-z0-9]', '', t)) >= 2]
        plate = cv2.imread(f"{W}/pkg/{e}_plate{'_b' if 'K2b' in n else ''}.png"); ed = lambda a: cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (5, 5), 0), 40, 120) > 0
        a, b = ed(plate), cv2.dilate(ed(im).astype(np.uint8), np.ones((17, 17), np.uint8)) > 0
        rep[n] = {'words': words, 'outline_kept': round(float((a & b).sum() / max(1, a.sum())), 3)}
        t = cv2.resize(im, (640, 363)); cv2.putText(t, f"{n} kept {rep[n]['outline_kept']} words {len(words)}", (8, 22), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 255, 255), 2); tiles.append(t)
    json.dump(rep, open(f'{W}/out/key/gate.json', 'w'), indent=1)
    if tiles:
        while len(tiles) % 3: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(f'{W}/out/key_sheet.jpg', np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]), [cv2.IMWRITE_JPEG_QUALITY, 84])
    print('KEY DONE', json.dumps(rep), flush=True)


def kf(name):
    """the chosen keyframe (out/key/pick.json maps e.g. 2S_K2 -> file), resized to the canvas in ComfyUI's input"""
    pick = json.load(open(f'{W}/out/key/pick.json')) if os.path.exists(f'{W}/out/key/pick.json') else {}
    f = pick.get(name) or sorted(glob.glob(f'{W}/out/key/{name}_s*.png'))[0]
    return put_img(f if os.path.isabs(f) else f'{W}/out/key/{f}', f'{name}_{CW}.png', CW, CH)


def clips(smoke=False):
    w, h, n = (480, 288, 22) if smoke else (opt('--w', CW), opt('--h', CH), opt('--len', N)); turbo = '--noturbo' not in A; seed = opt('--seed', 21)
    st = opt('--steps', 8 if turbo else 20); rst = opt('--steps', REF_STEPS if turbo else 20); cn = opt('--cn', 1.0); cne = opt('--cnend', 1.0); kind = 'depth' if '--depth' in A else 'canny'
    J = []
    for e in ('2S', '4S'):
        J += [(f'{e}_m1_run', 'fl', P_run(e, 'the camera pushes in very slowly'), f'{e}_K3', None, None),
              (f'{e}_m1_asm', 'fl', P_asm(e, 'the last frame'), None, f'{e}_K3', None),
              (f'{e}_m2_run', 'fl', P_run(e, 'locked-off camera'), f'{e}_K2', None, None),
              (f'{e}_m2_flf', 'fl', P_flf(e), f'{e}_K2', f'{e}_K2b', None),
              (f'{e}_m3_run', 'ref', P_run(e, 'locked-off camera'), f'{e}_K2', None, f'{e}_run'),
              (f'{e}_m3_asm', 'ref', P_ctl_asm(e), f'{e}_K2', None, f'{e}_asm'),
              (f'{e}_t2v_asm', 'fl', P_asm(e, ''), None, None, None)]
    if smoke: J = [j for j in J if j[0] in ('2S_m2_run', '2S_m1_asm', '2S_m2_flf', '2S_m3_run', '2S_t2v_asm')]
    for name, path, prompt, a, b, ctl in J:
        if names and not any(x in name for x in names): continue
        suf = opt('--suffix', '') ; tag = ('smoke_' if smoke else '') + name + suf; out = f'{W}/out/clips/{tag}.mp4'
        if os.path.exists(out): continue
        try:
            fa = kf(a) if a else None; fb = kf(b) if b else None
            if smoke:
                fa = put_img(f'{CO}/input/{fa}', 'sm_' + fa, w, h) if fa else None; fb = put_img(f'{CO}/input/{fb}', 'sm_' + fb, w, h) if fb else None
            if path == 'fl': g = g_fl(prompt, fa, fb, w, h, n, st, seed, 'h3/' + tag, turbo)
            else: g = g_ref(prompt, fa, ctl_edges(ctl, kind) if ctl else None, w, h, n, rst, seed, 'h3/' + tag, turbo, cn, cne)
        except Exception as ex:
            log(tag=tag, kind='prep', ok=False, err=repr(ex)[:300]); continue
        ok, secs, files = run(g, tag, ('h3_fl2va' if path == 'fl' else 'h3_ref2va_cn') + ('_turbo' if turbo else ''), f"{W}/out/workflow_api_h3_{'fl2va' if path == 'fl' else 'ref2va_controlnet'}.json")
        finish(ok, files, out)
    print('CLIPS DONE', 'smoke' if smoke else '', flush=True)


if cmd == 'key': keyframes()
elif cmd == 'smoke': clips(True)
elif cmd == 'vid': clips(False)
else: print(__doc__)
