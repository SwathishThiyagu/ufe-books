"""H3 test, round 2: real engine references from the internet, plain backdrop (no workshop).
  python h3ref.py rkey [names...]   photoreal keyframes from the reference drawings / photos (H3 Image edit)
  python h3ref.py rvid [names...]   the clips (960x544, 124 frames, 24 fps)
Options: --seed N, --steps N, --suffix S, --bg white|black.
References: out/ref/src/*.jpg with their licence and credit in out/ref/refs.json (Wikimedia Commons).
The three methods, as before:
  r1  reference -> photoreal perspective keyframe -> video (assembly ends on it; running starts on it)
  r2  reference -> photoreal keyframe in the drawing's own view -> image-to-video
  r3  the lesson's own SVG motion as control video; the look comes from a keyframe that fuses
      the lesson layout (Picture 1) with the real engine's detail (Picture 2)"""
import sys, os, json, glob, shutil, re
_argv = sys.argv[:]; sys.argv = [_argv[0], 'lib']          # h3.py reads argv when imported
import numpy as np, cv2
from h3 import *                                           # noqa: W, CO, PLAN, run, log, g_fl, g_ref, kf, put_img, ctl_edges, finish, CW, CH, N, ENG, GUARD, SOLID
A = _argv[1:]; cmd = A[0] if A else 'help'
VAL = ('--seed', '--steps', '--suffix', '--bg')
def opt(k, d): return type(d)(A[A.index(k) + 1]) if k in A else d
sel = [a for i, a in enumerate(A[1:], 1) if not a.startswith('--') and A[i - 1] not in VAL]
S = f'{W}/out/ref/src'
BGN = {'white': 'warm-white', 'black': 'near-black'}

def BG(bg): return (f'Plain seamless {BGN[bg]} studio backdrop and floor, completely empty, with only a soft contact shadow under the engine. '
                    'No stand, no table, no wall, no room, no window, no cables, no other objects.')
MAT = 'Bare cast aluminium and machined steel with fine casting texture and crisp highlights from a hard key light at the upper left.'
def LOOK2(bg): return (f'Photorealistic studio product film: the engine alone on a plain seamless {BGN[bg]} backdrop, nothing else in the frame, only a soft contact shadow under it; '
                       'a hard key light from the upper left with crisp highlights; bare cast aluminium and machined steel with fine casting texture; sharp focus, subtle film grain.')
ENGR = {'2S': 'a single-cylinder two-stroke motorcycle engine with part of its finned cylinder and crankcase cut away, showing the piston, the connecting rod and the crank with its flywheel',
        '4S': 'a single-cylinder side-valve four-stroke motorcycle engine with part of its castings cut away, showing the piston, the connecting rod, the crankshaft, the valve, the timing gears and the chain drive',
        'I6': 'an inline six-cylinder engine with the side of its block cut away, showing the six pistons, the connecting rods, the crankshaft, the valves, the flywheel and the fan'}
RUNR = {'2S': 'the crank and its flywheel turn steadily, the connecting rod swings, and the piston slides smoothly up and down inside the cut-open cylinder. Each time the piston reaches the top, a brief warm orange glow of combustion lights the space above it. The castings stay perfectly still',
        '4S': 'the crankshaft turns steadily, the connecting rod swings, the piston slides smoothly up and down inside the cut-open cylinder, the timing gears and the chain turn, and the valve lifts and closes. Once every two turns a brief warm orange glow of combustion lights the space above the piston. The castings stay perfectly still',
        'I6': 'the crankshaft turns steadily, the six pistons rise and fall one after another in their bores, and the fan and the flywheel turn. The block stays perfectly still'}
ASMR = {'2S': '[0s-1s] An empty plain {bg} studio backdrop; the crankcase slides in fast with motion blur and stops. [1s-2s] The crank with its flywheel flies in and seats in the crankcase, and the connecting rod swings upright. [2s-3s] The piston drops onto the rod and the finned cylinder slides down over it. [3s-4s] The finned cylinder head slams on top and the spark plug spins in. [4s-5s] The finished engine sits still and the crank makes one slow turn.',
        '4S': '[0s-1s] An empty plain {bg} studio backdrop; the crankcase slides in fast with motion blur and stops. [1s-2s] The crankshaft flies in and seats; the timing gears and the chain click into place one after another. [2s-3s] The connecting rod and the piston drop in, and the finned cylinder slides down over the piston. [3s-4s] The valve and its spring drop into place, the cylinder head slams on top and the spark plug spins in. [4s-5s] The finished engine sits still and the crank makes one slow turn.',
        'I6': '[0s-1s] An empty plain {bg} studio backdrop; the bare engine block slides in fast with motion blur and stops. [1s-2s] The crankshaft flies in from the side and seats; six pistons with their connecting rods drop into the bores one after another. [2s-3s] The cylinder head slams down on top and the valves drop in, in a row. [3s-4s] The flywheel, the front pulley and the fan spin on. [4s-5s] The finished engine sits still and the crankshaft makes one slow turn.'}

def P_same(e, kind, bg): return (f'Turn the old {kind} in <Picture 1> into a sharp photorealistic colour studio photograph of the same real machine: {ENGR[e]}. '
                                 'Keep the exact layout of the picture: the same view, every part in the same position, at the same size and proportions, nothing added and nothing removed. '
                                 f'The cut faces are flat and polished. {MAT} {BG(bg)} {GUARD}')
def P_turn(e, kind, bg): return (f'Turn the old {kind} in <Picture 1> into a sharp photorealistic colour studio photograph of the same real machine: {ENGR[e]}. '
                                 'Show the same engine, upright, with the same parts and the same cut-away openings, but seen from a three-quarter angle about 35 degrees to the left and slightly above, with real depth and thickness in every part. '
                                 f'The cut faces are flat and polished. {MAT} {BG(bg)} {GUARD}')
def P_photo(e, bg): return (f'Re-shoot the cut-away engine in <Picture 1> as a clean photorealistic studio photograph: {ENGR[e]}. Keep the same engine, the same parts, the same cut-away openings and the same camera angle, '
                            'and keep the red-painted cut faces. Remove everything else: the stand, the plate, the cloth, the cables, the room, the other objects, and every letter, badge and name on the castings. '
                            f'{MAT} {BG(bg)} {GUARD}')
def P_fuse(e, bg): return (f'Turn the diagram in <Picture 1> into a photorealistic studio photograph of a real machine: {ENG[e]}. '
                           'Keep the exact layout of the diagram in <Picture 1>: the same straight-on front view, every part in the same position, at the same size and proportions, nothing added and nothing removed. '
                           'Give it the materials, the surface finish and the real-engine detail of the engine in <Picture 2>: cooling fins on the outside of the cylinder, bolts, casting texture. '
                           f'The cut faces are flat and polished. {MAT} {BG(bg)} {GUARD}')
def P_run2(e, cam, bg): return f'Photorealistic macro shot, {cam}. The cut-away engine from <Picture 1> runs at a slow, steady pace: {RUNR[e]}. {LOOK2(bg)} Sound: soft rhythmic mechanical ticking, no music, no speech. {GUARD}'
def P_asm2(e, bg): return (f'Photorealistic macro shot of {ENGR[e]}, assembling itself and ending exactly on the last frame. Timeline: {ASMR[e].replace("{bg}", BGN[bg])} '
                           f'{SOLID} {LOOK2(bg)} Sound: sharp metallic clicks and thuds, no music, no speech. {GUARD}')
def P_run3(e, bg): return f'Photorealistic macro shot, locked-off camera. The sectioned engine from <Picture 1> runs at a slow, steady pace: {RUN[e]}. {LOOK2(bg)} Sound: soft rhythmic mechanical ticking, no music, no speech. {GUARD}'
def P_asm3(e, bg): return (f'Photorealistic macro shot, locked-off camera. The solid parts of the sectioned engine from <Picture 1> fly in one after another and lock together in this order: crankcase, cylinder walls, crank web, connecting rod, piston, cylinder head, '
                           f'then the last small parts on top; then the crank makes one slow turn. {SOLID} {LOOK2(bg)} Sound: sharp metallic clicks and thuds, no music, no speech. {GUARD}')


def canvas(src, name, crop=None, fit=(1560, 1010)):
    """a reference picture centred on a white canvas of the keyframe size"""
    im = cv2.imread(src); h, w = im.shape[:2]
    if crop: im = im[int(crop[1] * h):int(crop[3] * h), int(crop[0] * w):int(crop[2] * w)]
    s = min(fit[0] / im.shape[1], fit[1] / im.shape[0]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4)
    c = np.full((CH * 2, CW * 2, 3), 255, np.uint8); y, x = (CH * 2 - im.shape[0]) // 2, (CW * 2 - im.shape[1]) // 2; c[y:y + im.shape[0], x:x + im.shape[1]] = im
    cv2.imwrite(f'{CO}/input/{name}', c); return name


def g_key2(prompt, imgs, w, h, seed, prefix, steps=6):
    g = {}; m = loaders(g, 'minimax_h3_image_pruned_int8_convrot.safetensors', None, image=True)
    g['ic'] = {'class_type': 'MiniMaxH3ImageConditioning', 'inputs': {'prompt': prompt, 'width': w, 'height': h, 'clip': ['c', 0], 'vae': ['v', 0]}}
    for k, im in enumerate(imgs, 1):
        g[f'li{k}'] = {'class_type': 'LoadImage', 'inputs': {'image': im}}; g['ic']['inputs'][f'images.image_{k}'] = [f'li{k}', 0]
    g['zo'] = {'class_type': 'ConditioningZeroOut', 'inputs': {'conditioning': ['ic', 0]}}
    g['ks'] = {'class_type': 'KSampler', 'inputs': {'seed': seed, 'steps': steps, 'cfg': 1.0, 'sampler_name': 'euler', 'scheduler': 'simple', 'denoise': 1.0, 'model': m, 'positive': ['ic', 0], 'negative': ['zo', 0], 'latent_image': ['ic', 1]}}
    g['dec'] = {'class_type': 'VAEDecode', 'inputs': {'samples': ['ks', 0], 'vae': ['v', 0]}}
    g['sav'] = {'class_type': 'SaveImage', 'inputs': {'images': ['dec', 0], 'filename_prefix': prefix}}
    return g


def rkey():
    seed = opt('--seed', 11)
    c = {'bp2S': canvas(f'{S}/bp2S.jpg', 'c_bp2S.png'), 'bp4S': canvas(f'{S}/bp4S.jpg', 'c_bp4S.png'), 'ph2S': canvas(f'{S}/ph2S.jpg', 'c_ph2S.png'),
         'ph4S': canvas(f'{S}/ph4S.jpg', 'c_ph4S.png', crop=(0.03, 0.0, 0.80, 0.80)), 'bpI6': canvas(f'{S}/bpI6.jpg', 'c_bpI6.png', crop=(0.03, 0.08, 0.97, 0.84))}
    for e in ('2S', '4S'): put_img(f'{W}/pkg/{e}_plate.png', f'{e}_plate.png', CW * 2, CH * 2)
    jobs = [('4S_R2', [c['bp4S']], P_same('4S', 'engineering drawing', 'white')), ('4S_R3', [c['bp4S']], P_turn('4S', 'engineering drawing', 'white')),
            ('2S_R3', [c['ph2S']], P_photo('2S', 'white')), ('2S_R2', [c['bp2S']], P_same('2S', 'printed illustration', 'white')),
            ('4S_RK', ['4S_plate.png', c['bp4S']], P_fuse('4S', 'white')), ('2S_RK', ['2S_plate.png', c['ph2S']], P_fuse('2S', 'white')),
            ('4S_RP', [c['ph4S']], P_photo('4S', 'white')), ('I6_R3', [c['bpI6']], P_same('I6', 'printed illustration', 'white')),
            ('4S_R3d', [c['bp4S']], P_turn('4S', 'engineering drawing', 'black'))]
    for name, pics, prompt in jobs:
        if sel and not any(s in name for s in sel): continue
        tag = f'{name}_s{seed}'; out = f'{W}/out/key/{tag}.png'
        if os.path.exists(out): continue
        ok, secs, files = run(g_key2(prompt, pics, CW * 2, CH * 2, seed, 'h3/' + tag), tag, 'h3_image_edit_ref', f'{W}/out/workflow_api_h3_image_edit_ref.json')
        if ok and files: shutil.move(files[0], out)
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR(); rep = {}; tiles = []
    for f in sorted(glob.glob(f'{W}/out/key/*_R*_s*.png')):
        n = os.path.basename(f)[:-4]; im = cv2.imread(f); r, _ = ocr(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
        words = [t for b, t, s in (r or []) if float(s) > .5 and len(re.sub('[^A-Za-z0-9]', '', t)) >= 2]; rep[n] = {'words': words}
        t = cv2.resize(im, (640, 363)); cv2.putText(t, f'{n} words {len(words)}', (8, 22), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 0, 255), 2); tiles.append(t)
    json.dump(rep, open(f'{W}/out/key/rgate.json', 'w'), indent=1)
    if tiles:
        while len(tiles) % 3: tiles.append(np.full_like(tiles[0], 60))
        cv2.imwrite(f'{W}/out/rkey_sheet.jpg', np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]), [cv2.IMWRITE_JPEG_QUALITY, 86])
    print('RKEY DONE', json.dumps(rep), flush=True)


def rvid():
    seed = opt('--seed', 21); st = opt('--steps', 8); suf = opt('--suffix', ''); J = []
    for e in ('4S', '2S'):
        J += [(f'{e}_r1_asm', 'fl', P_asm2(e, 'white'), None, f'{e}_R3', None), (f'{e}_r1_run', 'fl', P_run2(e, 'the camera pushes in very slowly', 'white'), f'{e}_R3', None, None),
              (f'{e}_r3_run', 'ref', P_run3(e, 'white'), f'{e}_RK', None, f'{e}_run'), (f'{e}_r3_asm', 'ref', P_asm3(e, 'white'), f'{e}_RK', None, f'{e}_asm'),
              (f'{e}_r2_run', 'fl', P_run2(e, 'locked-off camera', 'white'), f'{e}_R2', None, None)]
    J += [('4S_rp_asm', 'fl', P_asm2('4S', 'white'), None, '4S_RP', None), ('4S_rp_run', 'fl', P_run2('4S', 'the camera pushes in very slowly', 'white'), '4S_RP', None, None),
          ('I6_r1_asm', 'fl', P_asm2('I6', 'white'), None, 'I6_R3', None), ('I6_r1_run', 'fl', P_run2('I6', 'the camera pushes in very slowly', 'white'), 'I6_R3', None, None),
          ('4S_r1d_asm', 'fl', P_asm2('4S', 'black'), None, '4S_R3d', None), ('4S_r1d_run', 'fl', P_run2('4S', 'the camera pushes in very slowly', 'black'), '4S_R3d', None, None)]
    for name, path, prompt, a, b, ctl in J:
        if sel and not any(x in name for x in sel): continue
        tag = name + suf; out = f'{W}/out/clips/{tag}.mp4'
        if os.path.exists(out) or os.path.exists(f'{W}/STOP'): continue
        try:
            fa = kf(a) if a else None; fb = kf(b) if b else None
            g = g_fl(prompt, fa, fb, CW, CH, N, st, seed, 'h3/' + tag, True) if path == 'fl' else g_ref(prompt, fa, ctl_edges(ctl, 'canny'), CW, CH, N, st, seed, 'h3/' + tag, True, 1.0, 1.0)
        except Exception as ex:
            log(tag=tag, kind='prep', ok=False, err=repr(ex)[:300]); continue
        ok, secs, files = run(g, tag, 'h3_fl2va_turbo' if path == 'fl' else 'h3_ref2va_cn_turbo', f"{W}/out/workflow_api_h3_{'fl2va' if path == 'fl' else 'ref2va_controlnet'}.json")
        finish(ok, files, out)
    print('RCLIPS DONE', flush=True)


if cmd == 'rkey': rkey()
elif cmd == 'rvid': rvid()
else: print(__doc__)
