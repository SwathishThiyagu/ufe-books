"""Structure check: overlay the reference outlines on each edited image and measure how well outlines line up.

For every method's output (MiniMax H3 edits, Qwen-Image-Edit-2511, OCR+LaMa):
  - resize output to 1024x1024 (the reference input size), grayscale, Canny edges
  - reference edges likewise; on the three Gray's plates the label boxes (PaddleOCR mask from the RunPod test, grown 6 px)
    are excluded plus a further 6 px, so removing a label does not count as a structure change. The Servier heart and
    nephron have no labels, so nothing is excluded there. Leader lines are NOT excluded: removing them lowers recall a little.
  - outline recall = share of reference edge pixels with an output edge within 3 px
  - outline precision = share of output edge pixels with a reference edge within 3 px (low = new lines added)
  - F = harmonic mean. Overlay PNG: output faded to 45%, reference edges magenta, output-only edges cyan.
"""
import cv2, numpy as np, json, os, sys, glob

REF = '/home/claude/ufe-books/figtests/minimax_h3/inputs'
MASK = '/home/claude/ft/res/out/ocr_lama'
OUT = sys.argv[1]  # output dir for overlays
os.makedirs(OUT, exist_ok=True)
T = 3

def edges(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    g = cv2.GaussianBlur(g, (3, 3), 0)
    return cv2.Canny(g, 60, 150) > 0

def load(p):
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    if im.ndim == 3 and im.shape[2] == 4:
        a = im[:, :, 3:4] / 255.0; im = (im[:, :, :3] * a + 255 * (1 - a)).astype(np.uint8)
    if im.ndim == 2: im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    return cv2.resize(im, (1024, 1024), interpolation=cv2.INTER_AREA)

def score(sid, out_path, tag):
    ref = load(f'{REF}/{sid}.png'); out = load(out_path)
    m = cv2.imread(f'{MASK}/{sid}_mask.png', 0) if sid in ('04_cranial_floor', '07_ear', '10_liver_lobule') else None
    m = (m > 0).astype(np.uint8) if m is not None else np.zeros((1024, 1024), np.uint8)
    m = cv2.dilate(m, np.ones((13, 13), np.uint8)) > 0
    er, eo = edges(ref) & ~m, edges(out) & ~m
    k = np.ones((2 * T + 1, 2 * T + 1), np.uint8)
    dr, do = cv2.dilate(er.astype(np.uint8), k) > 0, cv2.dilate(eo.astype(np.uint8), k) > 0
    rec = (er & do).sum() / max(er.sum(), 1); prec = (eo & dr).sum() / max(eo.sum(), 1)
    f = 2 * rec * prec / max(rec + prec, 1e-9)
    vis = (out.astype(np.float32) * 0.45 + 255 * 0.55).astype(np.uint8)
    vis[eo & ~dr] = (255, 200, 0)      # output-only edges: cyan (BGR)
    vis[er] = (200, 0, 200)            # reference outlines: magenta
    cv2.imwrite(f'{OUT}/{tag}_overlay.png', vis)
    return {'tag': tag, 'recall': round(float(rec), 3), 'precision': round(float(prec), 3), 'F': round(float(f), 3)}

if __name__ == '__main__':
    jobs = json.load(open(sys.argv[2]))   # [[sid, path, tag], ...]
    res = [score(*j) for j in jobs]
    json.dump(res, open(f'{OUT}/structure_scores.json', 'w'), indent=1)
    for r in res: print(r)
