"""H3 test, round 2: "blueprint -> metal -> fire". Real engine references, no scenery (plain navy void, the lesson's ink colour).
  python h3ref.py rkey [names...]   keyframes: metal (M, K) by H3 Image edit, blueprint (B by H3; KB, Bc and the draw clips by code)
  python h3ref.py rvid [names...]   the clips (960x544, 124 frames, 24 fps)
Options: --seed N, --steps N, --suffix S.
References: out/ref/src/*.jpg, licence and credit in out/ref/refs.json (Wikimedia Commons).
  E_M   the real reference engine as a photoreal keyframe             E_B / E_Bc  its blueprint (H3 / code edges)
  E_K   the lesson's layout with the real engine's detail (2 pictures) E_KB        its blueprint, drawn in code from the lesson plate
  E_draw.mp4     code: the lesson's parts fly in as lines of light (exact assembly order, from the motion recipe)
  E_k_forge      H3 first frame E_KB -> last frame E_K (lines harden into metal)
  E_k_run        H3 reference E_K + the lesson's motion as control video (exact piston motion)
  E_forge, E_asm, E_run   the same three beats on the real reference engine (no control video)"""
import sys, os, json, glob, shutil, re
_argv = sys.argv[:]; sys.argv = [_argv[0], 'lib']          # h3.py reads argv when imported
import numpy as np, cv2
from h3 import *                                           # noqa
A = _argv[1:]; cmd = A[0] if A else 'help'
VAL = ('--seed', '--steps', '--suffix')
def opt(k, d): return type(d)(A[A.index(k) + 1]) if k in A else d
sel = [a for i, a in enumerate(A[1:], 1) if not a.startswith('--') and A[i - 1] not in VAL]
S = f'{W}/out/ref/src'; KEY = f'{W}/out/key'
NAVY = np.array([58, 33, 24], np.float32); CYAN = np.array([255, 232, 150], np.float32)      # BGR of #18213A and #96E8FF

VOID = ('The backdrop is a plain, completely empty, seamless deep navy-blue studio void, the same flat dark colour from edge to edge, with only a faint soft reflection under the engine. '
        'No floor texture, no wall, no room, no window, no stand, no table, no cables, no other objects.')
MAT = 'Bare cast aluminium and machined steel with fine casting texture; a hard cold key light from the upper left gives crisp highlights and deep shadows; the cut faces are flat, bright and polished.'
LOOKV = ('Photorealistic studio film: the engine alone in a plain, empty, seamless deep navy-blue void, nothing else in the frame; a hard cold key light from the upper left with crisp highlights and deep shadows; '
         'bare cast aluminium and machined steel with fine casting texture; the only warm colour is the orange glow of combustion; sharp focus, subtle film grain.')
ENGR = {'2S': 'a single-cylinder two-stroke motorcycle engine with part of its finned cylinder and crankcase cut away, showing the piston, the connecting rod and the crank with its flywheel',
        '4S': 'a single-cylinder side-valve four-stroke motorcycle engine with part of its castings cut away, showing the piston, the connecting rod, the crankshaft, the valve, the timing gears and the chain drive',
        'I6': 'an inline six-cylinder engine with the side of its block cut away, showing the six pistons, the connecting rods, the crankshaft, the valves, the flywheel and the fan'}
RUNR = {'2S': 'the crank and its flywheel turn steadily, the connecting rod swings, and the piston slides smoothly up and down inside the cut-open cylinder. Each time the piston reaches the top, a brief warm orange glow of combustion lights the space above it. The castings stay perfectly still',
        '4S': 'the crankshaft turns steadily, the connecting rod swings, the piston slides smoothly up and down inside the cut-open cylinder, the timing gears and the chain turn, and the valve lifts and closes. Once every two turns a brief warm orange glow of combustion lights the space above the piston. The castings stay perfectly still',
        'I6': 'the crankshaft turns steadily, the six pistons rise and fall one after another in their bores, and the fan and the flywheel turn. The block stays perfectly still'}
ASMV = {'2S': '[0s-1s] An empty deep navy-blue void; a small point of pale-cyan light appears and unfolds into the glowing wireframe outline of the crankcase, which hardens into solid cast metal. [1s-2s] The crank with its flywheel flies in fast as a wireframe of light, seats, and hardens into steel; the connecting rod follows. [2s-3s] The piston and the finned cylinder drop in from above as lines of light and turn to metal as they seat. [3s-4s] The finned cylinder head and the spark plug snap on and harden. [4s-5s] The finished metal engine sits still and the crank makes one slow turn.',
        '4S': '[0s-1s] An empty deep navy-blue void; a small point of pale-cyan light appears and unfolds into the glowing wireframe outline of the crankcase, which hardens into solid cast metal. [1s-2s] The crankshaft flies in fast as a wireframe of light, seats, and hardens into steel; the timing gears and the chain click into place after it. [2s-3s] The connecting rod, the piston and the finned cylinder drop in from above as lines of light and turn to metal as they seat. [3s-4s] The valve, the cylinder head and the spark plug snap on and harden. [4s-5s] The finished metal engine sits still and the crank makes one slow turn.',
        'I6': '[0s-1s] An empty deep navy-blue void; a small point of pale-cyan light appears and unfolds into the glowing wireframe outline of a long engine block, which hardens into solid cast iron. [1s-2s] The crankshaft flies in from the side as a wireframe of light, seats, and hardens into steel; six pistons with their connecting rods drop into the bores one after another. [2s-3s] The cylinder head drops on top as lines of light and turns to metal; the valves follow in a row. [3s-4s] The flywheel, the front pulley and the fan spin on and harden. [4s-5s] The finished metal engine sits still and the crankshaft makes one slow turn.'}
SOLID2 = 'Each part is either clean lines of light or solid rigid metal; nothing melts, nothing smears, nothing grows out of smoke.'

def P_same(e, kind): return (f'Turn the old {kind} in <Picture 1> into a sharp photorealistic colour studio photograph of the same real machine: {ENGR[e]}. '
                             f'Keep the exact layout of the picture: the same view, every part in the same position, at the same size and proportions, nothing added and nothing removed. {MAT} {VOID} {GUARD}')
def P_photo(e): return (f'Re-shoot the cut-away engine in <Picture 1> as a clean photorealistic studio photograph: {ENGR[e]}. Keep the same engine, the same parts, the same cut-away openings and the same camera angle. '
                        'The cut faces are bare polished metal instead of red paint. Remove everything else: the stand, the cloth, the cable, the table, the room, and every letter, badge and name on the castings. '
                        f'{MAT} {VOID} {GUARD}')
NOVALVE = {'2S': ' This is a two-stroke engine, so it has no valves at all: the space above the piston is an empty, smooth combustion chamber, and the only thing in the cylinder head is the one spark plug in the centre.', '4S': ''}
def P_fuse(e): return (f'Turn the diagram in <Picture 1> into a photorealistic studio photograph of a real machine: {ENG[e]}. '
                       'Keep the exact layout of the diagram in <Picture 1>: the same straight-on front view, every part in the same position, at the same size and proportions, nothing added and nothing removed. '
                       f'Give it the materials, the surface finish and the real-engine detail of the engine in <Picture 2>: cooling fins on the outside of the cylinder, bolts, casting texture.{NOVALVE[e]} {MAT} {VOID} {GUARD}')
P_blue = ('Redraw the engine in <Picture 1> as a glowing technical blueprint: every part and every edge is traced as a thin, luminous pale-cyan line, like a wireframe hologram made of light, '
          'with no solid surfaces and no metal, on the same plain deep navy-blue backdrop. Keep the exact layout: the same view, every part in the same position, at the same size and proportions, nothing added and nothing removed. ' + GUARD)
P_forge = ('Photorealistic macro shot, locked-off camera. The glowing pale-cyan blueprint line drawing of an engine in the first frame turns into the real machine of the last frame: starting at the crank and spreading outward part by part, '
           'the lines of light fill in and harden into solid cast aluminium and machined steel, with a thin bright edge of light sweeping across each part as it becomes real, until the finished metal engine of the last frame stands there. '
           'No part changes its position or its shape; only the material changes. Plain, empty, seamless deep navy-blue void behind it, nothing else in the frame. '
           'Sound: a rising electric hum, then sharp metallic clicks, no music, no speech. ' + GUARD)
def P_asmv(e): return f'Photorealistic macro shot of {ENGR[e]}, building itself and ending exactly on the last frame. Timeline: {ASMV[e]} {SOLID2} {LOOKV} Sound: an electric hum and sharp metallic clicks and thuds, no music, no speech. {GUARD}'
def P_runv(e, cam): return f'Photorealistic macro shot, {cam}. The cut-away engine from <Picture 1> runs at a slow, steady pace: {RUNR[e]}. {LOOKV} Sound: soft rhythmic mechanical ticking, no music, no speech. {GUARD}'
def P_run3(e): return f'Photorealistic macro shot, locked-off camera. The sectioned engine from <Picture 1> runs at a slow, steady pace: {RUN[e]}. {LOOKV} Sound: soft rhythmic mechanical ticking, no music, no speech. {GUARD}'


def canvas(src, name, crop=None, fit=(1560, 1010)):
    """a reference picture centred on a white canvas of the keyframe size"""
    im = cv2.imread(src); h, w = im.shape[:2]
    if crop: im = im[int(crop[1] * h):int(crop[3] * h), int(crop[0] * w):int(crop[2] * w)]
    s = min(fit[0] / im.shape[1], fit[1] / im.shape[0]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4)
    c = np.full((CH * 2, CW * 2, 3), 255, np.uint8); y, x = (CH * 2 - im.shape[0]) // 2, (CW * 2 - im.shape[1]) // 2; c[y:y + im.shape[0], x:x + im.shape[1]] = im
    cv2.imwrite(f'{CO}/input/{name}', c); return name


def edges(im, lo=50, hi=150): return cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (3, 3), 0), lo, hi)


def bg_of(name):
    """the backdrop colour of an H3 keyframe (median of its border), so the code-drawn frames sit on the same navy"""
    f = first_key(name)
    if not f: return NAVY
    im = cv2.imread(f); return np.median(np.concatenate([im[:40].reshape(-1, 3), im[:, :40].reshape(-1, 3), im[:, -40:].reshape(-1, 3)]), 0).astype(np.float32)


def glow(e, k=1.0, bg=None):
    """line mask (0/255) -> lines of pale-cyan light on the navy void"""
    bg = NAVY if bg is None else bg
    s = max(1.0, e.shape[1] / 960); e = cv2.dilate(e, np.ones((2, 2), np.uint8)).astype(np.float32) / 255
    a = np.clip(e + cv2.GaussianBlur(e, (0, 0), 2.5 * s) * 1.6 + cv2.GaussianBlur(e, (0, 0), 10 * s) * 1.8, 0, 1)[..., None] * k
    out = bg * (1 - a) + CYAN * a; core = e[..., None] * .55 * k
    return np.clip(out * (1 - core) + 255.0 * core, 0, 255).astype(np.uint8)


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


def first_key(name):
    pk = json.load(open(f'{KEY}/pick.json')) if os.path.exists(f'{KEY}/pick.json') else {}
    if name in pk: return f'{KEY}/{pk[name]}'
    f = sorted(glob.glob(f'{KEY}/{name}_s*.png')); return f[0] if f else None


def code_parts():
    """everything the code draws itself: blueprint of the lesson plate, edge-blueprints of the metal keyframes, the draw clips"""
    for e in ('2S', '4S'):
        bg = bg_of(f'{e}_K'); p = cv2.imread(f'{W}/pkg/{e}_plate.png'); cv2.imwrite(f'{KEY}/{e}_KB_s0.png', glow(edges(p), bg=bg))
        out = f'{W}/out/clips/{e}_draw.mp4'
        if not os.path.exists(out):
            d = f'/tmp/draw/{e}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); c = cv2.VideoCapture(f'{W}/pkg/{e}_asm_ctl.mp4'); k = 0; fs = []
            while True:
                ok, f = c.read()
                if not ok: break
                f = cv2.resize(f, (CW * 2, CH * 2), interpolation=cv2.INTER_CUBIC); cv2.imwrite(f'{d}/{k:04d}.png', cv2.resize(glow(edges(f), bg=bg), (CW, CH), interpolation=cv2.INTER_AREA)); fs.append(f'{d}/{k:04d}.png'); k += 1
            to_mp4(fs, out, fps=24, crf=14)
    for e in ('2S', '4S', 'I6'):
        m = first_key(f'{e}_M')
        if m: cv2.imwrite(f'{KEY}/{e}_Bc_s0.png', glow(edges(cv2.imread(m), 40, 110), bg=bg_of(f'{e}_M')))


def rkey():
    seed = opt('--seed', 11); os.makedirs(KEY, exist_ok=True)
    c = {'bp4S': canvas(f'{S}/bp4S.jpg', 'c_bp4S.png'), 'ph2S': canvas(f'{S}/ph2S.jpg', 'c_ph2S.png'), 'bpI6': canvas(f'{S}/bpI6.jpg', 'c_bpI6.png', crop=(0.03, 0.08, 0.97, 0.84))}
    for e in ('2S', '4S'): put_img(f'{W}/pkg/{e}_plate.png', f'{e}_plate.png', CW * 2, CH * 2)
    jobs = [('4S_M', [c['bp4S']], P_same('4S', 'engineering drawing')), ('2S_M', [c['ph2S']], P_photo('2S')),
            ('4S_K', ['4S_plate.png', c['bp4S']], P_fuse('4S')), ('2S_K', ['2S_plate.png', c['ph2S']], P_fuse('2S')),
            ('4S_B', '4S_M', P_blue), ('2S_B', '2S_M', P_blue), ('I6_M', [c['bpI6']], P_same('I6', 'printed illustration')), ('I6_B', 'I6_M', P_blue)]
    for name, pics, prompt in jobs:
        if sel and not any(s in name for s in sel): continue
        tag = f'{name}_s{seed}'; out = f'{KEY}/{tag}.png'
        if os.path.exists(out): continue
        if isinstance(pics, str):
            src = first_key(pics)
            if not src: continue
            pics = [put_img(src, f'{pics}_in.png', CW * 2, CH * 2)]
        ok, secs, files = run(g_key2(prompt, pics, CW * 2, CH * 2, seed, 'h3/' + tag), tag, 'h3_image_edit_ref', f'{W}/out/workflow_api_h3_image_edit_ref.json')
        if ok and files: shutil.move(files[0], out)
    code_parts()
    if '--nogate' in A: return
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR(); rep = {}; tiles = []
    for f in sorted(glob.glob(f'{KEY}/*_[MKB]*_s*.png')):
        n = os.path.basename(f)[:-4]
        if re.search(r'_K[23]', n): continue
        im = cv2.imread(f); r, _ = ocr(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
        words = [t for b, t, s in (r or []) if float(s) > .5 and len(re.sub('[^A-Za-z0-9]', '', t)) >= 2]; rep[n] = {'words': words}
        t = cv2.resize(im, (640, 363)); cv2.putText(t, f'{n} words {len(words)}', (8, 22), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 255, 255), 2); tiles.append(t)
    json.dump(rep, open(f'{KEY}/rgate.json', 'w'), indent=1)
    if tiles:
        while len(tiles) % 3: tiles.append(np.full_like(tiles[0], 30))
        cv2.imwrite(f'{W}/out/rkey_sheet.jpg', np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]), [cv2.IMWRITE_JPEG_QUALITY, 86])
    print('RKEY DONE', json.dumps(rep), flush=True)


def rvid():
    seed = opt('--seed', 21); st = opt('--steps', 8); suf = opt('--suffix', ''); J = []
    for e in ('4S', '2S'):
        J += [(f'{e}_k_forge', 'fl', P_forge, f'{e}_KB', f'{e}_K', None), (f'{e}_k_run', 'ref', P_run3(e), f'{e}_K', None, f'{e}_run'),
              (f'{e}_asm', 'fl', P_asmv(e), None, f'{e}_M', None), (f'{e}_forge', 'fl', P_forge, f'{e}_B', f'{e}_M', None),
              (f'{e}_run', 'fl', P_runv(e, 'the camera pushes in very slowly'), f'{e}_M', None, None)]
    J += [('I6_asm', 'fl', P_asmv('I6'), None, 'I6_M', None), ('I6_forge', 'fl', P_forge, 'I6_Bc', 'I6_M', None), ('I6_run', 'fl', P_runv('I6', 'the camera pushes in very slowly'), 'I6_M', None, None)]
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


# ---- the strokes: one realistic still and one clip per stroke (the textbook stroke panels, made real) ----
ST = {'4S': ['intake', 'compression', 'power', 'exhaust'], '2S': ['up', 'down']}
GAS = {('4S', 'intake'): 'Intake stroke: a fine, pale, swirling mist of fresh air and fuel streams in past the open inlet valve on the left and fills the space above the piston.',
       ('4S', 'compression'): 'Compression stroke: both valves are shut and the space above the piston is filled with a dense, faintly glowing pale haze of squeezed air and fuel.',
       ('4S', 'power'): 'Power stroke: both valves are shut and a real, bright, turbulent orange-and-yellow flame, lit at the top centre of the chamber, fills the space above the piston and lights the cylinder walls and the piston crown.',
       ('4S', 'exhaust'): 'Exhaust stroke: dark grey burned gas with a few dying orange embers streams out of the cylinder past the open exhaust valve on the right.',
       ('2S', 'up'): 'The piston is near the top of its upstroke: above it, the fresh mixture is squeezed into a dense, cool, pale white haze; below it, a fine pale mist of fresh air and fuel fills the crankcase. There is no fire and no flame in this picture.',
       ('2S', 'down'): 'The piston is near the bottom of its downstroke and has uncovered the ports in the cylinder wall: the last of a dull orange flame fades above the piston while thick dark grey smoke rushes out through the exhaust port on the right, while a pale mist of fresh mixture flows up from the crankcase through the transfer passage on the left into the cylinder.'}
NOFIRE = 'There is no fire, no flame, no spark and no orange or red glow anywhere in this shot; the gas is cool and pale.'
LOOKC = ('Photorealistic studio film: the engine alone in a plain, empty, seamless deep navy-blue void, nothing else in the frame; a hard cold key light from the upper left with crisp highlights and deep shadows; '
         'bare cast aluminium and machined steel with fine casting texture; cool colours only; sharp focus, subtle film grain.')
MOVE = {('4S', 'intake'): ('The intake stroke: the piston slides smoothly down the bore from the top to the bottom. The inlet valve on the left is open, and a fine, cool, pale blue-white mist of fresh air and fuel streams in past it, '
                           'swirling and spreading to fill the growing space above the piston. The exhaust valve on the right stays shut. ' + NOFIRE, LOOKC),
        ('4S', 'compression'): ('The compression stroke: both valves stay shut and the piston slides smoothly up the bore from the bottom to the top, squeezing the cool, pale blue-white mist above it into a smaller and smaller space '
                                'until it is a dense white haze. ' + NOFIRE, LOOKC),
        ('4S', 'power'): ('The power stroke: both valves stay shut. At the very start a small white spark flashes at the top centre of the chamber and the squeezed mixture ignites: a real, bright, turbulent orange-and-yellow flame bursts through '
                          'the combustion chamber, lights the cylinder walls and the piston crown, and drives the piston smoothly down the bore from the top to the bottom as the fire expands and dims to a dull red glow.', LOOKV),
        ('4S', 'exhaust'): ('The exhaust stroke: the fire is out. The exhaust valve on the right is open and the piston slides smoothly up the bore from the bottom to the top, pushing thick dark grey smoke out past the open exhaust valve; '
                            'the smoke thins as the piston reaches the top. The inlet valve on the left stays shut. There is no fire and no flame in this shot, only dark grey smoke.', LOOKC),
        ('2S', 'up'): ('The upstroke of a two-stroke engine: the piston slides smoothly up the bore from the bottom to the top. It covers the ports in the cylinder wall and squeezes the cool, pale blue-white mist above it into a dense white haze; '
                       'below the piston, a fine pale mist of fresh air and fuel is drawn in and fills the crankcase. ' + NOFIRE, LOOKC),
        ('2S', 'down'): ('The downstroke of a two-stroke engine. Timeline: [0s-3s] A real, bright, turbulent orange-and-yellow flame above the piston drives it smoothly down the bore, dimming as it expands. '
                         '[3s-5s] The piston reaches the bottom and uncovers the ports: the fire is out, thick dark grey smoke rushes out through the exhaust port on the right, and a cool pale mist of fresh mixture flows up '
                         'from the crankcase through the transfer passage on the left into the cylinder.', LOOKV)}
def P_still(e, st): return (f'Turn the diagram in <Picture 1> into a photorealistic studio photograph of a real machine: {ENG[e]}. '
                            'Keep the exact layout of the diagram in <Picture 1>: the same straight-on front view, every part in the same position, at the same size and proportions, nothing added and nothing removed. '
                            'It is the same engine as in <Picture 2>, with the same metal, the same cooling fins, bolts and casting texture, the same lighting and the same backdrop; only the positions of the moving parts follow <Picture 1>. '
                            f'{GAS[e, st]} The gas, the mist, the flame and the smoke look real: volumetric, turbulent and lit from inside.{NOVALVE[e]} {MAT} {VOID} {GUARD}')
def P_clip(e, st): return (f'Photorealistic macro shot, locked-off camera, of the sectioned engine from <Picture 1>. {MOVE[e, st][0]} The crank web turns half a turn and the connecting rod swings with it. Every casting stays perfectly still. '
                           f'The gas looks real: volumetric and turbulent. {MOVE[e, st][1]} Sound: soft mechanical ticking and the rush of gas, no music, no speech. {GUARD}')


def skey():
    seed = opt('--seed', 11)
    for e in ('4S', '2S'):
        k = first_key(f'{e}_K')
        if not k: continue
        look = put_img(k, f'{e}_K_in.png', CW * 2, CH * 2)
        for st in ST[e]:
            name = f'{e}_S{st}'; tag = f'{name}_s{seed}'; out = f'{KEY}/{tag}.png'
            if (sel and not any(x in name for x in sel)) or os.path.exists(out): continue
            plate = put_img(f'{W}/pkg/{e}_{st}_plate.png', f'{e}_{st}_plate.png', CW * 2, CH * 2)
            ok, secs, files = run(g_key2(P_still(e, st), [plate, look], CW * 2, CH * 2, seed, 'h3/' + tag), tag, 'h3_image_edit_stroke', f'{W}/out/workflow_api_h3_image_edit_stroke.json')
            if ok and files: shutil.move(files[0], out)
    tiles = []
    for f in sorted(glob.glob(f'{KEY}/*_S*_s*.png')):
        t = cv2.resize(cv2.imread(f), (640, 363)); cv2.putText(t, os.path.basename(f)[:-4], (8, 22), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 255, 255), 2); tiles.append(t)
    if tiles:
        while len(tiles) % 3: tiles.append(np.full_like(tiles[0], 30))
        cv2.imwrite(f'{W}/out/skey_sheet.jpg', np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]), [cv2.IMWRITE_JPEG_QUALITY, 86])
    print('SKEY DONE', flush=True)


def svid():
    seed = opt('--seed', 21); st_ = opt('--steps', 8); suf = opt('--suffix', '')
    for e in ('4S', '2S'):
        for st in ST[e]:
            name = f'{e}_st_{st}'; tag = name + suf; out = f'{W}/out/clips/{tag}.mp4'
            if (sel and not any(x in name for x in sel)) or os.path.exists(out) or os.path.exists(f'{W}/STOP'): continue
            try:
                g = g_ref(P_clip(e, st), kf(f'{e}_S{st}'), ctl_edges(f'{e}_{st}', 'canny'), CW, CH, N, st_, seed, 'h3/' + tag, True, 1.0, 1.0)
            except Exception as ex:
                log(tag=tag, kind='prep', ok=False, err=repr(ex)[:300]); continue
            ok, secs, files = run(g, tag, 'h3_ref2va_cn_turbo', f'{W}/out/workflow_api_h3_ref2va_controlnet.json')
            finish(ok, files, out)
    print('SCLIPS DONE', flush=True)


if cmd == 'rkey': rkey()
elif cmd == 'rvid': rvid()
elif cmd == 'code': code_parts()
elif cmd == 'skey': skey()
elif cmd == 'svid': svid()
else: print(__doc__)
