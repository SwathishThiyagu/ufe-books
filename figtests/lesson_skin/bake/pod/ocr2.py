"""OCR with the plate as control. A cylinder with a rod reads as "T" and gas dots read as "O": those are the drawing's own
shapes, not letters the model drew. So the bold plate of each figure is read first; a hit in a still or clip frame counts as
drawn text only if the plate has no hit of the same character and none in the same place. -> out/ocr2.json"""
import os, json, glob, numpy as np, cv2
from common import W, PLAN
from rapidocr_onnxruntime import RapidOCR
ocr = RapidOCR()
def hits(img):
    h, w = img.shape[:2]; r, _ = ocr(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); out = []
    for b, t, s in (r or []):
        if float(s) < .5 or not t.strip(): continue
        xs = [p[0] / w for p in b]; ys = [p[1] / h for p in b]; out.append({'t': t, 'c': round(float(s), 2), 'box': [round(min(xs), 3), round(min(ys), 3), round(max(xs), 3), round(max(ys), 3)]})
    return out
def iou(a, b):
    x0, y0, x1, y1 = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3]); i = max(0, x1 - x0) * max(0, y1 - y0)
    return i / max(1e-9, (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i)
def new(hs, plate): return [h for h in hs if not any(p['t'] == h['t'] or iou(p['box'], h['box']) > .25 for p in plate)]
res = {'plate': {}, 'stills': {}, 'clips': {}}
for s in PLAN['scenes']:
    sid = s['sid']; P = hits(cv2.imread(f'{W}/assets/{sid}_init.png')); res['plate'][sid] = P
    for f in sorted(glob.glob(f'{W}/out/stills/{sid}_*.png')):
        n = os.path.basename(f)[:-4]
        if n.endswith('_body'): continue
        H = hits(cv2.imread(f)); res['stills'][n] = {'all': [h['t'] for h in H], 'drawn_text': new(H, P)}
    for f in sorted(glob.glob(f'{W}/out/clips/{sid}_*.mp4')):
        if f.endswith('_mask.mp4'): continue
        c = cv2.VideoCapture(f); n = int(c.get(cv2.CAP_PROP_FRAME_COUNT)); allh, nw = [], []
        for k in sorted(set([0, n // 2, max(0, n - 1)])):
            c.set(cv2.CAP_PROP_POS_FRAMES, k); ok, fr = c.read()
            if ok: H = hits(fr); allh += [h['t'] for h in H]; nw += [dict(h, frame=k) for h in new(H, P)]
        res['clips'][os.path.basename(f)[:-4]] = {'all': allh, 'drawn_text': nw}
json.dump(res, open(f'{W}/out/ocr2.json', 'w'), indent=1)
print('OCR2 DONE', {k: sum(1 for v in res[k].values() if v['drawn_text']) for k in ('stills', 'clips')}, 'with drawn text', flush=True)
