"""lesson_skin final step (local): for every restyled scene pick the variant that passes the checks, cut it into
per-piece transparent WebPs (silhouette x piece partition), write the SKIN data and hook into the lesson source.
usage: finish.py <work> <results dir (out/ + results.json)> <extract dir with the lesson .js> <out_name>
Checks per variant (all must pass, else the scene keeps its original drawing):
  recall   plate structure edges found in the output within 3 px          >= 0.80
  leaders  every leader / arrow end that touches the structure lands on restyled structure (output differs from white)
  ocr      no text left after LaMa (pod: rapidocr)                           == 0
  style    CLIP similarity to the reference skin (pod)                       >= 0.80 (logged; fails only below 0.70)
  edge IoU (logged, not gated: a shaded render adds edges a line plate does not have)"""
import base64, io, json, os, re, sys
import numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageFilter

WORK, RES, EXD, NAME = sys.argv[1:5]
A = json.load(open(f'{WORK}/an/analysis.json')); J = {j['id']: j for j in json.load(open(f'{WORK}/jobs.json'))['jobs']}
runs = {}
for fn in ('results.json', 'results2.json'):
    if os.path.exists(f'{RES}/{fn}'): runs.update({r['tag']: r for r in json.load(open(f'{RES}/{fn}'))['runs']})
VARS = sorted({t.rsplit('_', 1)[1] for t in runs})
SC = {s['id']: s for s in A['scenes']}
os.makedirs(f'{WORK}/fin', exist_ok=True)


def edges(img, lo=60, hi=150):
    g = cv2.cvtColor(np.asarray(img), cv2.COLOR_RGB2GRAY)
    return cv2.Canny(cv2.GaussianBlur(g, (3, 3), 0), lo, hi) > 0


def b64(im, q=82, lossless=False):
    bio = io.BytesIO(); im.save(bio, 'WEBP', quality=q, method=6, lossless=lossless)
    return 'data:image/webp;base64,' + base64.b64encode(bio.getvalue()).decode(), len(bio.getvalue())


report, SKIN, total = [], {}, 0
for sid, sc in SC.items():
    j = J.get(sid)
    row = {'id': sid, 'scene': sc['i'] + 1, 'kind': sc['k'] + ('' if sc['key'] == 'fig' else '.' + sc['key']), 'term': sc['term']}
    if not j or j.get('skip'):
        row.update(result='kept', why=(j or {}).get('skip', 'not a candidate')); report.append(row); continue
    d = f'{WORK}/an/{sid}'
    plate = Image.open(d + '_plate.png').convert('RGB'); W, H = plate.size
    alpha = np.array(Image.open(d + '_alpha.png'))[..., 3] > 40
    sil = np.array(Image.open(d + '_sil.png')) > 0; part = np.load(d + '_part.npy')
    ox, oy, nw, nh = j['fit']
    pe = edges(plate) & ndi.binary_dilation(alpha, iterations=2)
    best = None
    for v in VARS:
        r = runs.get(f'{sid}_{v}')
        if not r or r['status'] != 'success': continue
        p = f'{RES}/out/{sid}_{v}_clean.png'; p = p if os.path.exists(p) else f'{RES}/out/{sid}_{v}.png'
        out = Image.open(p).convert('RGB').crop((ox, oy, ox + nw, oy + nh)).resize((W, H), Image.LANCZOS)
        oe = edges(out, 40, 120)
        k = np.ones((7, 7), bool)
        rec = (pe & ndi.binary_dilation(oe, structure=k)).sum() / max(1, pe.sum())
        prec = (oe & sil & ndi.binary_dilation(pe, structure=k)).sum() / max(1, (oe & sil).sum())
        iou = (pe & oe).sum() / max(1, (pe | oe).sum())
        # leaders and arrows that end on the structure must still end on restyled structure
        sx, sy = W / sc['page'][2], H / sc['page'][3]; bad = 0; n_end = 0
        diff = np.abs(np.asarray(out, np.int16) - 255).max(2) > 25
        for e in sc['elements']:
            if e['role'] not in ('leader', 'arrow') or not e.get('ends'): continue
            for (px, py) in e['ends']:
                x, y = int((px - sc['page'][0]) * sx), int((py - sc['page'][1]) * sy)
                if not (0 <= x < W and 0 <= y < H): continue
                y0, y1, x0, x1 = max(0, y - 8), y + 9, max(0, x - 8), x + 9
                if alpha[y0:y1, x0:x1].any():
                    n_end += 1
                    if not (sil[y0:y1, x0:x1].any() and diff[y0:y1, x0:x1].any()): bad += 1
        ocr_left = len(r.get('ocr1', r.get('ocr0', [])))
        clip = r.get('clip_mean_same_variant')
        change = float(np.abs(np.asarray(out, np.int16) - np.asarray(plate, np.int16)).mean(2)[sil].mean())   # how much the restyle actually changed
        ocr_ran = 'ocr0' in r
        ok = ocr_ran and rec >= .80 and bad == 0 and ocr_left == 0 and (clip is None or clip >= .70) and change >= 15
        cand = dict(variant=v, recall=round(float(rec), 3), precision=round(float(prec), 3), iou=round(float(iou), 3), leader_ends=n_end, leader_bad=bad,
                    ocr_found=len(r.get('ocr0', [])), ocr_left=ocr_left, clip=clip, gpu_s=r['secs'], ok=ok, ocr_ran=ocr_ran, change=round(change, 1), out=out, denoise=r.get('denoise'), cn=r.get('cn'))
        if best is None or (cand['ok'], cand['change'] if cand['ok'] else cand['recall']) > (best['ok'], best['change'] if best['ok'] else best['recall']): best = cand
    if not best:
        row.update(result='kept', why='no output'); report.append(row); continue
    row.update({k: v for k, v in best.items() if k != 'out'})
    if not best['ok']:
        why = []
        if best['recall'] < .8: why.append(f"recall {best['recall']} < 0.80")
        if best['leader_bad']: why.append(f"{best['leader_bad']} leader ends off the part")
        if best['ocr_left']: why.append(f"{best['ocr_left']} OCR text left")
        if not best.get('ocr_ran', True): why.append('OCR not run on this output')
        if best['clip'] is not None and best['clip'] < .7: why.append(f"style {best['clip']}")
        if best['change'] < 15: why.append(f"no visible restyle (mean change {best['change']})")
        row.update(result='kept', why='; '.join(why)); report.append(row); continue
    # ---- skin pieces: display at 1.5x page px, soft silhouette edge, one RGBA WebP per piece ----
    out = best['out']; dw, dh = int(sc['page'][2] * 1.5), int(sc['page'][3] * 1.5)
    soft = Image.fromarray((sil * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    pieces = []
    for p in sc['pieces']:
        a = Image.fromarray(((part == p['k']) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
        a = Image.fromarray(np.minimum(np.asarray(a), np.asarray(soft)))
        im = out.copy(); im.putalpha(a); im = im.resize((dw, dh), Image.LANCZOS)
        uri, n = b64(im); total += n; pieces.append({'t': p['t'], 'img': uri})
    sl = soft.resize((dw // 3, dh // 3), Image.LANCZOS).convert('L'); suri, n = b64(sl, 70); total += n
    box = list(sc['view']) if sc['key'] == 'fig' else [0, 0, sc['box']['w'], sc['box']['h']]
    S = {'box': box, 'pieces': pieces, 'sil': suri, 'sweep': round(max(p['t'] for p in sc['pieces']) + 1.0, 2)}
    if sc['key'] == 'fig': S['hideItems'] = sorted({e['item'] for e in sc['elements'] if e['role'] == 'struct'})
    else: S['hide'] = [[e['sub'], e['nth']] for e in sc['elements'] if e['role'] == 'struct']
    SKIN[f"{sc['i']}:{sc['key']}"] = S
    comp = Image.new('RGB', out.size, 'white'); comp.paste(out, (0, 0), Image.fromarray((sil * 255).astype(np.uint8)))
    comp.save(f'{WORK}/fin/{sid}_skin.png')
    row.update(result='upgraded', why='all checks pass'); report.append(row)
    print(sid, 'upgraded', best['variant'], best['recall'])

# ---- write the new lesson source ----
src = open([os.path.join(EXD, f) for f in os.listdir(EXD) if f.endswith('.js')][0], encoding='utf-8').read()
hook = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'skin_hook.js'), encoding='utf-8').read()
src2 = src.rstrip() + '\n\n' + hook.replace('__SKIN__', json.dumps(SKIN)) + '\n'
open(f'{WORK}/fin/{NAME}.js', 'w', encoding='utf-8').write(src2)
json.dump({'skin_bytes': total, 'scenes': report}, open(f'{WORK}/fin/finish.json', 'w'), indent=1)
print('skin bytes', total, 'upgraded', sum(r['result'] == 'upgraded' for r in report), 'of', len(report))
