"""Pixel-difference check for label-removal edits.

Baseline = the reference input (the same image OCR+LaMa was given). Protected area = where labels and leader lines were:
  - label boxes: the PaddleOCR mask from the OCR+LaMa run, grown 8 px
  - leader lines: straight segments found by HoughLinesP on the reference (>= 35 px long) with one end within 30 px of a
    label box or of the image edge (the heart's leaders run off the crop), drawn 7 px wide
Changed pixel: after a 3x3 blur on both images (output scaled 2048 -> 1024), the largest RGB difference is > THR even at the
best of the 9 one-pixel shifts (so 1 px resampling jitter is not counted).
Reported: % of changed pixels outside the protected area, over (i) the whole image and (ii) the drawing only
(reference pixels darker than 235 in any channel, grown 4 px). Map: grey = output, red = changed outside, green = protected.
Usage: python3 diffmap.py <outdir> <jobs.json>  with jobs [[sid, output_path, tag], ...]
"""
import cv2, numpy as np, json, os, sys

REF = '/home/claude/ufe-books/figtests/minimax_h3/inputs'
MASK = '/home/claude/ft/res/out/ocr_lama'
THRS = (40, 20)

def load(p):
    im = cv2.imread(p, cv2.IMREAD_COLOR)
    return cv2.resize(im, (1024, 1024), interpolation=cv2.INTER_AREA)

_cache = {}
def protected(sid):
    if sid in _cache: return _cache[sid]
    ref = load(f'{REF}/{sid}.png')
    box = (cv2.imread(f'{MASK}/{sid}_mask.png', 0) > 0).astype(np.uint8)
    box = cv2.resize(box, (1024, 1024), interpolation=cv2.INTER_NEAREST)
    if box.mean() > 0.3: box[:] = 0   # heart: the detector's one box over 53% of the image held no text
    boxg = cv2.dilate(box, np.ones((17, 17), np.uint8))
    near = cv2.dilate(box, np.ones((51, 51), np.uint8)) > 0
    g = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY)
    dark = (g < 200).astype(np.uint8)
    k = 5                               # leaders are 1-4 px wide at 1024 px
    thin = dark & (1 - cv2.morphologyEx(dark, cv2.MORPH_OPEN, np.ones((k, k), np.uint8)))
    segs = cv2.HoughLinesP(thin * 255, 1, np.pi / 360, 30, minLineLength=40, maxLineGap=3)
    lead = np.zeros_like(box); n = 0
    hasbox = box.any()
    edge = lambda x, y: min(x, y, 1023 - x, 1023 - y) < 30
    def light(x, y): return 0 <= x < 1024 and 0 <= y < 1024 and g[y, x] > 200
    for x1, y1, x2, y2 in (segs.reshape(-1, 4) if segs is not None else []):
        L = np.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; px, py = -uy, ux
        pts = [(x1 + ux * t, y1 + uy * t) for t in np.linspace(0, L, int(L))]
        side = np.mean([light(int(x + px * 4), int(y + py * 4)) and light(int(x - px * 4), int(y - py * 4)) for x, y in pts])
        if side < 0.6: continue
        gi = g.astype(np.int16)
        def on(x, y):   # a dark ridge across the line direction, whatever the fill colour around it
            for o in (-1, 0, 1):
                cx, cy = int(round(x + px * o)), int(round(y + py * o))
                ax, ay, bx, by = int(round(cx + px * 4)), int(round(cy + py * 4)), int(round(cx - px * 4)), int(round(cy - py * 4))
                if all(0 <= v < 1024 for v in (cx, cy, ax, ay, bx, by)) and gi[cy, cx] < min(gi[ay, ax], gi[by, bx]) - 12: return True
            return False
        if hasbox:
            if not (near[y1, x1] or near[y2, x2]): continue
        elif L < 80 or not (edge(x1, y1) or edge(x2, y2)): continue
        ends = []
        for sgn, (sx, sy) in ((-1, (x1, y1)), (1, (x2, y2))):   # follow the line through the drawing
            t, miss, x, y = 0, 0, sx, sy
            while miss < 8 and t < 700:
                t += 1; x = sx + sgn * ux * t; y = sy + sgn * uy * t
                miss = 0 if on(x, y) else miss + 1
            ends.append((int(round(sx + sgn * ux * (t - miss))), int(round(sy + sgn * uy * (t - miss)))))
        cv2.line(lead, ends[0], ends[1], 1, 5); n += 1
    prot = (boxg > 0) | (lead > 0)
    draw = cv2.dilate(((ref < 235).any(2)).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    _cache[sid] = (ref, prot, draw, n)
    return _cache[sid]

def changed(ref, out, thr):
    a = cv2.GaussianBlur(ref, (3, 3), 0).astype(np.int16)
    b = cv2.GaussianBlur(out, (3, 3), 0).astype(np.int16)
    best = None
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            s = np.roll(np.roll(b, dy, 0), dx, 1)
            d = np.abs(a - s).max(2)
            best = d if best is None else np.minimum(best, d)
    return best > thr

def run(sid, path, tag, outdir):
    ref, prot, draw, nlead = protected(sid)
    out = load(path)
    r = {'tag': tag, 'leader_segments_masked': nlead, 'protected_pct': round(100 * prot.mean(), 1)}
    for thr in THRS:
        ch = changed(ref, out, thr)
        outside = ch & ~prot
        r[f'chg_outside_pct_all_t{thr}'] = round(100 * outside.sum() / (~prot).sum(), 2)
        r[f'chg_outside_pct_drawing_t{thr}'] = round(100 * (outside & draw).sum() / max((draw & ~prot).sum(), 1), 2)
        if thr == THRS[0]:
            vis = cv2.cvtColor(cv2.cvtColor(out, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
            vis = (vis * 0.5 + 127).astype(np.uint8)
            vis[prot] = (vis[prot] * 0.5 + np.array([0, 160, 0]) * 0.5).astype(np.uint8)
            vis[outside] = (0, 0, 230)
            cv2.imwrite(f'{outdir}/{tag}_diff.png', vis)
    return r

if __name__ == '__main__':
    outdir = sys.argv[1]; os.makedirs(outdir, exist_ok=True)
    res = [run(*j, outdir) for j in json.load(open(sys.argv[2]))]
    json.dump(res, open(f'{outdir}/diff_scores.json', 'w'), indent=1)
    for r in res: print(r)
