"""bake-off pod step 1: the restyled stills and every start/end state picture.
For each figure: SDXL + ControlNet Union (canny of the bold plate) img2img, flat look (2 variants) and, for section A, a
perspective 3D look. Then OCR -> LaMa (stray letters) -> OCR, an edge check against the plate, pick one flat variant.
For figures with a recipe: the moving parts are cut out of the chosen still with the rigid-group masks, the hole is
inpainted (LaMa) to give the empty body, and a state picture is composed for every cue time by moving the cut-outs with the
recipe's matrices. So every state shares one restyle. usage: python stills.py [sid ...]"""
import json, os, sys, shutil
import numpy as np, cv2
from PIL import Image
from common import *
os.makedirs(f'{W}/out/stills', exist_ok=True); os.makedirs(f'{W}/out/states', exist_ok=True)
SEED = 4242
FLAT = [('a', .72, .60, .60), ('b', .86, .50, .60)]; LOOK3D = [('p', .90, .45, .50)]
want = sys.argv[1:]


def wf(prompt, neg, init, ctrl, dn, cn, en, prefix):
    return {
     "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": "sd_xl_base_1.0.safetensors"}},
     "2": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": prompt}},
     "3": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": neg}},
     "4": {"class_type": "ControlNetLoader", "inputs": {"control_net_name": "controlnet-union-sdxl-promax.safetensors"}},
     "5": {"class_type": "SetUnionControlNetType", "inputs": {"control_net": ["4", 0], "type": "canny/lineart/anime_lineart/mlsd"}},
     "6": {"class_type": "LoadImage", "inputs": {"image": ctrl}},
     "7": {"class_type": "ControlNetApplyAdvanced", "inputs": {"positive": ["2", 0], "negative": ["3", 0], "control_net": ["5", 0], "image": ["6", 0], "strength": cn, "start_percent": 0.0, "end_percent": en, "vae": ["1", 2]}},
     "8": {"class_type": "LoadImage", "inputs": {"image": init}},
     "9": {"class_type": "VAEEncode", "inputs": {"pixels": ["8", 0], "vae": ["1", 2]}},
     "10": {"class_type": "KSampler", "inputs": {"model": ["1", 0], "positive": ["7", 0], "negative": ["7", 1], "latent_image": ["9", 0], "seed": SEED, "steps": 30, "cfg": 6.0, "sampler_name": "dpmpp_2m", "scheduler": "karras", "denoise": dn}},
     "11": {"class_type": "VAEDecode", "inputs": {"samples": ["10", 0], "vae": ["1", 2]}},
     "12": {"class_type": "SaveImage", "inputs": {"images": ["11", 0], "filename_prefix": prefix}}}


res = json.load(open(f'{W}/out/stills.json')) if os.path.exists(f'{W}/out/stills.json') else {}
for s in PLAN['scenes']:
    sid = s['sid']
    if want and sid not in want: continue
    init = cv2.imread(f'{W}/assets/{sid}_init.png'); g = cv2.cvtColor(init, cv2.COLOR_BGR2GRAY)
    cv2.imwrite(f'{CO}/input/{sid}_init.png', init); cv2.imwrite(f'{CO}/input/{sid}_ctrl.png', cv2.Canny(cv2.GaussianBlur(g, (3, 3), 0), 50, 150))
    res.setdefault(sid, {'runs': {}})
    for look, variants, prompt in (('flat', FLAT, s['prompt']), ('3d', LOOK3D if s['section'] == 'A' else [], s['prompt3d'])):
        for name, dn, cn, en in variants:
            tag = f'{sid}_{name}'
            if os.path.exists(f'{W}/out/stills/{tag}.png'): continue
            ok, secs, files = run(wf(prompt, PLAN['neg'], f'{sid}_init.png', f'{sid}_ctrl.png', dn, cn, en, 'bake/' + tag), tag, 'sdxl', f'{W}/out/workflow_api_still.json')
            if ok: shutil.move(files[0], f'{W}/out/stills/{tag}.png')
            res[sid]['runs'][name] = {'look': look, 'denoise': dn, 'cn': cn, 'end': en, 'secs': secs, 'ok': ok}
    json.dump(res, open(f'{W}/out/stills.json', 'w'), indent=1)

# ---- OCR + LaMa, edge check, choice ----
from rapidocr_onnxruntime import RapidOCR
from simple_lama_inpainting import SimpleLama
ocr = RapidOCR(); lama = SimpleLama()
def boxes(img):
    r, _ = ocr(np.array(img.convert('RGB'))); return [(b, t, float(c)) for b, t, c in (r or []) if float(c) > .5 and len(t.strip()) >= 1]
def inpaint(img, mask):      # img PIL RGB, mask uint8 0/255
    return lama(img, Image.fromarray(mask)).convert('RGB').resize(img.size)
def edges(a): return cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (3, 3), 0), 50, 150) > 0

for s in PLAN['scenes']:
    sid = s['sid']
    if want and sid not in want: continue
    init = cv2.imread(f'{W}/assets/{sid}_init.png'); e0 = edges(init)
    for name, r in res[sid]['runs'].items():
        p = f'{W}/out/stills/{sid}_{name}.png'
        if not r.get('ok') or 'recall' in r: continue
        img = Image.open(p).convert('RGB'); B = boxes(img); r['ocr0'] = [[t, round(c, 2)] for _, t, c in B]
        if B:
            m = np.zeros((img.height, img.width), np.uint8)
            for b, _, _ in B:
                xs = [q[0] for q in b]; ys = [q[1] for q in b]; m[max(0, int(min(ys)) - 6):int(max(ys)) + 6, max(0, int(min(xs)) - 6):int(max(xs)) + 6] = 255
            r['ocr_area'] = round(float((m > 0).mean()), 4)
            if r['ocr_area'] < .06: img = inpaint(img, m); img.save(p); r['ocr1'] = [[t, round(c, 2)] for _, t, c in boxes(img)]
        a = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR); e1 = cv2.dilate(edges(a).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
        r['recall'] = round(float((e0 & e1).sum() / max(1, e0.sum())), 3)       # how much of the plate's outline is still there
        sil = cv2.dilate((cv2.cvtColor(init, cv2.COLOR_BGR2GRAY) < 250).astype(np.uint8), np.ones((25, 25), np.uint8)) > 0
        r['bg_clean'] = round(float((np.abs(a[~sil].astype(int) - 255).max(axis=1) < 24).mean()), 3) if (~sil).any() else 1.0      # nothing invented in the empty space
        r['change'] = round(float(np.abs(a.astype(int) - init.astype(int)).mean(axis=2)[sil].mean()), 1)
        r['text_left'] = len(r.get('ocr1', r['ocr0']))
    fl = {n: r for n, r in res[sid]['runs'].items() if r['look'] == 'flat' and r.get('ok')}
    good = [n for n, r in fl.items() if r['recall'] >= .80 and r['text_left'] == 0 and r['bg_clean'] >= .97]
    pick = max(good, key=lambda n: fl[n]['change']) if good else (max(fl, key=lambda n: fl[n]['recall']) if fl else None)
    res[sid]['pick'] = pick; res[sid]['pick_pass'] = bool(good)
    json.dump(res, open(f'{W}/out/stills.json', 'w'), indent=1)
    if not pick: continue
    for look, name in (('F', pick), ('F3', 'p')):
        src = f'{W}/out/stills/{sid}_{name}.png'
        if not os.path.exists(src): continue
        F = cv2.imread(src); cv2.imwrite(f'{W}/out/stills/{sid}_{look}.png', F)
        if not s['recipe']: continue
        gid = cv2.imread(f'{W}/assets/{sid}_gid.png', 0); pid = cv2.imread(f'{W}/assets/{sid}_pid.png', 0)
        mv = cv2.dilate((gid > 20).astype(np.uint8) * 255, np.ones((13, 13), np.uint8))
        Bg = cv2.cvtColor(np.array(inpaint(Image.fromarray(cv2.cvtColor(F, cv2.COLOR_BGR2RGB)), mv)), cv2.COLOR_RGB2BGR)
        cv2.imwrite(f'{W}/out/stills/{sid}_{look}_body.png', Bg)
        H_, W_ = F.shape[:2]; lv = {g['gid']: g['level'] for g in s['groups']}
        ptime = {p['level']: p['t'] for p in s['pieces']}
        def nearest_piece_time(mask):
            v = pid[mask > 0]; v = v[v > 0]
            if not len(v): return 0
            l = np.bincount(v).argmax(); return ptime.get(min(ptime, key=lambda k: abs(k - l)), 0)
        gm = {g: cv2.dilate(((np.abs(gid.astype(int) - l) < 6)).astype(np.uint8), np.ones((5, 5), np.uint8)) for g, l in lv.items()}
        gt = {g: nearest_piece_time(m) for g, m in gm.items()}
        for tk, mats in s.get('states', {}).items():
            t = float(tk); can = Bg.copy().astype(np.float32)
            for p in s['pieces']:       # body pieces not revealed yet are not there
                if p['t'] > t + 1e-6:
                    hid = cv2.dilate((np.abs(pid.astype(int) - p['level']) < 6).astype(np.uint8), np.ones((21, 21), np.uint8)) > 0; can[hid] = 255
            for g, M in mats.items():
                if gt[g] > t + 1e-6: continue
                A = np.array([[M[0], M[2], M[4]], [M[1], M[3], M[5]]], np.float32)
                lay = cv2.warpAffine(F, A, (W_, H_), flags=cv2.INTER_LINEAR, borderValue=(255, 255, 255)).astype(np.float32)
                al = cv2.GaussianBlur(cv2.warpAffine(gm[g].astype(np.float32), A, (W_, H_), flags=cv2.INTER_LINEAR), (3, 3), 0)[..., None]
                can = can * (1 - al) + lay * al
            cv2.imwrite(f'{W}/out/states/{sid}_{look}_{tk}.png', can.astype(np.uint8))
    print(sid, 'pick', pick, {n: (r.get('recall'), r.get('text_left'), r.get('bg_clean'), r.get('change')) for n, r in res[sid]['runs'].items()}, flush=True)

# preview sheet for a human look
rows = []
for s in PLAN['scenes']:
    sid = s['sid']
    if want and sid not in want: continue
    ims = [cv2.imread(f'{W}/assets/{sid}_init.png')] + [cv2.imread(f'{W}/out/stills/{sid}_{n}.png') for n in ('a', 'b', 'p') if os.path.exists(f'{W}/out/stills/{sid}_{n}.png')]
    st = sorted(f for f in os.listdir(f'{W}/out/states') if f.startswith(sid + '_F_'))[:3]
    ims += [cv2.imread(f'{W}/out/states/{f}') for f in st]
    rows.append(np.hstack([cv2.resize(i, (int(i.shape[1] * 300 / i.shape[0]), 300)) for i in ims]))
wmax = max(r.shape[1] for r in rows)
cv2.imwrite(f'{W}/out/stills_sheet.jpg', np.vstack([cv2.copyMakeBorder(r, 0, 0, 0, wmax - r.shape[1], cv2.BORDER_CONSTANT, value=(255, 255, 255)) for r in rows]), [cv2.IMWRITE_JPEG_QUALITY, 80])
print('STILLS DONE', flush=True)
