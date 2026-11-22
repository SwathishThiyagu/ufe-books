"""lesson_skin step 2-3 (local): from analysis.json and the rendered plates, build per scene
  - the SDXL inputs: init plate (structure on white, padded to a multiple of 64) and a canny control map
  - the silhouette (alpha of the skin) and the piece partition (which piece reveals each silhouette pixel)
  - the prompt, written from the figure's own label texts and the scene title (no guessing)
Writes <work>/jobs.json and <work>/in/<id>_{init,ctrl}.png.  usage: prep.py <work> --style engine"""
import json, os, re, sys
import numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image

STYLES = {
 'engine': ('clean technical cutaway illustration, machined metal, soft studio light, plain light background, no text, no letters, no numbers, no people',
            'text, letters, numbers, label, watermark, logo, signature, people, person, hands, extra parts, extra cylinder, bolts, car, photo, blurry, dark background, cluttered'),
 'bio': ('clean scientific illustration, soft translucent tissue, gentle studio light, plain light background, no text, no letters, no numbers, no people',
         'text, letters, numbers, label, watermark, logo, people, person, face, extra organs, blurry, dark background, cluttered'),
 'circuit': ('clean technical illustration of electronic hardware, crisp copper and plastic, soft studio light, plain light background, no text, no letters, no numbers, no people',
             'text, letters, numbers, label, watermark, logo, people, extra components, blurry, dark background, cluttered'),
 'anatomy': ('clean medical atlas illustration, soft shading, plain light background, no text, no letters, no numbers, no people',
             'text, letters, numbers, label, watermark, logo, extra structures, blurry, dark background, cluttered'),
}
PARTS = ['spark plug', 'piston', 'cylinder', 'cylinder head', 'crankcase', 'crank', 'connecting rod', 'exhaust port', 'transfer port',
         'inlet port', 'inlet valve', 'exhaust valve', 'valve', 'injector', 'fuel injector', 'transfer passage', 'combustion chamber']


def subject(sc):
    t = ' '.join([sc.get('title', ''), sc.get('term', ''), sc.get('say', ''), ' '.join(sc.get('texts') or [])]).lower()
    if 'spark' in t and 'injector' in t: return 'two engine cylinder cross-sections side by side, the left one with a spark plug, the right one with a fuel injector'
    if 'two-stroke' in t or 'crankcase' in t or 'transfer' in t: return 'cross-section of a small single-cylinder two-stroke engine'
    if 'four stroke' in t or 'four-stroke' in t or 'intake' in t and 'exhaust' in t: return 'cross-sections of a four-stroke engine cylinder with poppet valves'
    if 'injector' in t or 'diesel' in t or ' ci ' in t: return 'cross-section of a diesel engine cylinder with a fuel injector'
    return 'cross-section of an engine cylinder'


def parts_of(sc):
    words = ' '.join(sc.get('texts') or []).lower() + ' ' + (sc.get('say') or '').lower()
    found = [p for p in PARTS if p in words]
    found = [p for p in found if not any(p != q and p in q for q in found)]
    return found[:6]


GROW = 6


def main(work, style):
    A = json.load(open(os.path.join(work, 'an', 'analysis.json')))
    os.makedirs(os.path.join(work, 'in'), exist_ok=True)
    pos0, neg = STYLES[style]
    jobs = []
    for sc in A['scenes']:
        if sc.get('err'): continue
        if sc.get('chart'):
            jobs.append({'id': sc['id'], 'skip': 'chart: data pictures are never restyled'}); continue
        if sc['roles']['struct'] < 3:
            jobs.append({'id': sc['id'], 'skip': 'too little structure to restyle'}); continue
        d = os.path.join(work, 'an', sc['id'])
        plate = np.array(Image.open(d + '_plate.png').convert('RGB'))
        alpha = np.array(Image.open(d + '_alpha.png'))[..., 3] > 40
        H, W = alpha.shape
        # silhouette: the structure, closed and hole-filled (a cylinder's bore is inside the part), grown a little
        # silhouette: the structure grown a little; small enclosed gaps (inside a valve, between rings) are filled, but a large
        # enclosed space such as a cylinder bore stays open, so gas tints and dots keep sitting in empty space as in the original
        grown = ndi.binary_dilation(alpha, iterations=GROW)
        holes = ndi.binary_fill_holes(grown) & ~grown
        lab, n = ndi.label(holes); small = np.zeros_like(holes)
        if n:
            sizes = ndi.sum(holes, lab, range(1, n + 1))
            for q, sz in enumerate(sizes, 1):
                if sz < .004 * H * W: small |= lab == q
        sil = grown | small
        # piece partition: every silhouette pixel belongs to the nearest structure pixel's piece; earlier pieces win ties
        P = [np.array(Image.open(f"{d}_piece{p['k']}.png"))[..., 3] > 40 for p in sc['pieces']]
        dist = np.stack([ndi.distance_transform_edt(~m) if m.any() else np.full(alpha.shape, 1e9) for m in P])
        part = np.argmin(dist, axis=0).astype(np.uint8)
        np.save(d + '_part.npy', np.where(sil, part, 255).astype(np.uint8))
        Image.fromarray((sil * 255).astype(np.uint8)).save(d + '_sil.png')
        # SDXL canvas: long side 1344, both sides multiples of 64, white padding
        s = 1344 / max(H, W); w2, h2 = int(round(W * s / 64) * 64), int(round(H * s / 64) * 64)
        w2, h2 = max(w2, 512), max(h2, 512)
        sc_ = min(w2 / W, h2 / H); nw, nh = int(W * sc_), int(H * sc_); ox, oy = (w2 - nw) // 2, (h2 - nh) // 2
        canvas = np.full((h2, w2, 3), 255, np.uint8); canvas[oy:oy + nh, ox:ox + nw] = cv2.resize(plate, (nw, nh), interpolation=cv2.INTER_AREA)
        g = cv2.cvtColor(canvas, cv2.COLOR_RGB2GRAY); edges = cv2.Canny(cv2.GaussianBlur(g, (3, 3), 0), 50, 150)
        Image.fromarray(canvas).save(os.path.join(work, 'in', sc['id'] + '_init.png'))
        Image.fromarray(edges).save(os.path.join(work, 'in', sc['id'] + '_ctrl.png'))
        parts = parts_of(sc)
        prompt = f"{pos0}, {subject(sc)}" + (f", showing the {', '.join(parts)}" if parts else '') + ', the parts drawn as solid machined metal with soft shading'
        jobs.append({'id': sc['id'], 'i': sc['i'], 'key': sc['key'], 'kind': sc['k'], 'term': sc['term'], 'prompt': prompt, 'negative': neg,
                     'size': [w2, h2], 'fit': [ox, oy, nw, nh], 'plate_px': [W, H], 'parts': parts, 'pieces': sc['pieces']})
        print(sc['id'], w2, h2, parts)
    json.dump({'style': style, 'jobs': jobs}, open(os.path.join(work, 'jobs.json'), 'w'), indent=1)


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--grow' in a: GROW = int(a[a.index('--grow') + 1])
    main(a[0], a[a.index('--style') + 1] if '--style' in a else 'engine')
