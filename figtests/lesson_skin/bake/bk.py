"""bake-off local helpers: decode clips, pack sprites, registry of images, checks."""
import base64, io, json, math, os, subprocess, sys, glob, shutil
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, '/home/claude/ls/p2/mech')
import mech
ROOT = '/home/claude/ls/p2/mech/fig'; RES = '/home/claude/ls/p2/res'; POD = '/home/claude/ls/p2/bake/pod'
PLAN = json.load(open(f'{POD}/plan.json')); AN = json.load(open('/home/claude/ls/work/an/analysis.json'))
SCN = {s['sid']: s for s in PLAN['scenes']}; ANS = {s['id']: s for s in AN['scenes']}


def E_(sid): return mech.LD(ROOT, sid, 'elements.json')
def R_(sid): return mech.LD(ROOT, sid, 'recipe.json')
def page_scale(sid): a = ANS[sid]; return a['page'][2] / E_(sid)['vb'][2]      # page px per figure unit


def decode(mp4):
    """mp4 -> list of BGR frames"""
    d = '/tmp/dec/' + os.path.basename(mp4)[:-4]; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp4, f'{d}/%04d.png'], check=True)
    return [cv2.imread(f) for f in sorted(glob.glob(d + '/*.png'))]


class Imgs:
    """image registry of one build: name -> data URI (WebP); the hook turns them into blob URLs"""
    def __init__(self): self.d = {}; self.bytes = {}
    def add(self, name, arr, q=74, owner=None):
        im = Image.fromarray(cv2.cvtColor(arr, cv2.COLOR_BGRA2RGBA if arr.shape[2] == 4 else cv2.COLOR_BGR2RGB))
        b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=5); raw = b.getvalue()
        self.d[name] = 'data:image/webp;base64,' + base64.b64encode(raw).decode(); self.bytes[name] = (len(raw), owner); return name
    def mb(self, owner=None): return round(sum(n for n, o in self.bytes.values() if owner is None or o == owner) * 4 / 3 / 1e6, 2)


def sheet(frames, cells, maxside=8000):
    """resample a clip to exactly cols*rows cells and pack them in a grid no side of which exceeds maxside"""
    h, w = frames[0].shape[:2]; cells = max(2, cells)
    cols = max(1, min(maxside // w, int(math.ceil(math.sqrt(cells * h / w))))); rows = int(math.ceil(cells / cols))
    while rows * h > maxside: cols += 1; rows = int(math.ceil(cells / cols))
    n = cols * rows; idx = [min(len(frames) - 1, int(round(i * (len(frames) - 1) / (n - 1)))) for i in range(n)]
    S = np.zeros((rows * h, cols * w, frames[0].shape[2]), np.uint8)
    for i, k in enumerate(idx): r, c = divmod(i, cols); S[r * h:(r + 1) * h, c * w:(c + 1) * w] = frames[k]
    return S, {'cols': cols, 'rows': rows, 'cw': w, 'ch': h}


def loop_sheet(frames, cells, maxside=8000):
    """a loop: the last frame equals the first, so cell i shows phase i/cells of the turn"""
    h, w = frames[0].shape[:2]; cols = max(1, min(maxside // w, int(math.ceil(math.sqrt(cells * h / w))))); rows = int(math.ceil(cells / cols)); n = cols * rows
    idx = [int(round(i * (len(frames) - 1) / n)) % (len(frames) - 1) for i in range(n)]
    S = np.zeros((rows * h, cols * w, frames[0].shape[2]), np.uint8)
    for i, k in enumerate(idx): r, c = divmod(i, cols); S[r * h:(r + 1) * h, c * w:(c + 1) * w] = frames[k]
    return S, {'cols': cols, 'rows': rows, 'cw': w, 'ch': h}


def edges(a, lo=50, hi=150): return cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (3, 3), 0), lo, hi) > 0
def edge_scores(img, ref, tol=9):
    """how much of ref's outline is in img (recall), of img's outline is in ref (precision), and their IoU with a tolerance"""
    a, b = edges(img), edges(ref); k = np.ones((tol, tol), np.uint8); ad, bd = cv2.dilate(a.astype(np.uint8), k) > 0, cv2.dilate(b.astype(np.uint8), k) > 0
    rec = (b & ad).sum() / max(1, b.sum()); pre = (a & bd).sum() / max(1, a.sum()); return round(float(rec), 3), round(float(pre), 3), round(float(rec * pre / max(1e-9, rec + pre - rec * pre)), 3)


def ssim(a, b):
    a = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float64); b = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY).astype(np.float64)
    mu = lambda x: cv2.GaussianBlur(x, (11, 11), 1.5); ma, mb = mu(a), mu(b); va, vb, vab = mu(a * a) - ma * ma, mu(b * b) - mb * mb, mu(a * b) - ma * mb
    return float((((2 * ma * mb + 6.5) * (2 * vab + 58.5)) / ((ma * ma + mb * mb + 6.5) * (va + vb + 58.5))).mean())


def track_y(frames, x0, x1, y_start, th=18, lim=None):
    """follow a part's top edge down each frame: the template is the band around the edge in frame 0 (NCC along y)"""
    g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]; H = g[0].shape[0]; x0, x1 = int(max(0, x0)), int(min(g[0].shape[1], x1))
    y0 = int(round(y_start)); t0 = max(0, y0 - th); tpl = g[0][t0:y0 + th, x0:x1]; off = y0 - t0; ys = []
    for f in g:
        r = cv2.matchTemplate(f[:, x0:x1], tpl, cv2.TM_CCOEFF_NORMED)[:, 0]
        if lim:      # the edge can only be somewhere along its travel
            a, b = max(0, int(lim[0] - off)), min(len(r), int(lim[1] - off) + 1); ys.append(float(np.argmax(r[a:b]) + a + off))
        else: ys.append(float(np.argmax(r) + off))
    return ys


def crown_truth(sid, times, size):
    """recipe's crown y (px, in a frame of the given size over the crop K) per cylinder for each time"""
    R, s = R_(sid), SCN[sid]; K = s['K']; out = []
    for t in times:
        row = []
        for c in R['cylinders']:
            th = mech.cyl_theta(R, c, t); cy = c['Cy'] - mech.pin_h(c['r'], c['l'], th) - c['pin_to_crown']
            row.append(((c['px'][0] - K[0]) * size[0] / K[2], (c['px'][1] - K[0]) * size[0] / K[2], (cy - K[1]) * size[1] / K[3]))
        out.append(row)
    return out


def hide_spec(sid, roles=('struct',), extra_ids=()):
    """which original elements a restyled picture replaces: bookfig item indices, or [sub, nth] pairs for a vis string"""
    E = E_(sid); items, subs = [], []
    for e in E['elements']:
        if e.get('role') in roles or e['n'] in extra_ids:
            if e.get('item') is not None: items.append(e['item'])
            elif e.get('sub'): subs.append([e['sub'], e['nth']])
    return ({'hideItems': sorted(set(items))} if E['key'] == 'fig' else {'hide': subs})


def wrap_spec(sid, ids, style):
    E = E_(sid); out = []
    for e in E['elements']:
        if e['n'] in ids:
            if e.get('item') is not None: out.append({'item': e['item'], 'style': style})
            elif e.get('sub'): out.append({'sub': e['sub'], 'nth': e['nth'], 'tag': e['tag'], 'style': style})
    return out


def _band(f, xa, xb):
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)[:, xa:xb].astype(np.float32).mean(1); return np.convolve(np.pad(g, 1, mode='edge'), np.ones(3) / 3, mode='valid')


_HEAD = {}
def head_edge(sid, ci, x0, x1, ty_ctrl, ctrl_frames):
    """the first row below the cylinder head in the piston's middle band, read once from the control frames (exact geometry)"""
    xa, xb = int(x0 + .42 * (x1 - x0)), int(x0 + .58 * (x1 - x0)); k = int(np.argmax(ty_ctrl)); g = _band(ctrl_frames[k], xa, xb); y = max(0, int(ty_ctrl[k]) - 16)
    while y > 0 and g[y] >= 225: y -= 1
    _HEAD[(sid, ci)] = (y + 1) if g[y] < 225 else 0; return _HEAD[(sid, ci)]


def crown_scan(frames, x0, x1, a, y_to, bias=4.0):
    """where the piston's top is, whatever it looks like. In the middle sixth of the piston's width (clear of valves and walls)
    the bore above the piston is empty, so scanning down from just under the head (row a), the first clearly darker row is
    the crown. The drawn top sits about 4 px above the geometric crown (the thick outline), hence the fixed bias. Returns ys."""
    xa, xb = int(x0 + .42 * (x1 - x0)), int(x0 + .58 * (x1 - x0)); H = frames[0].shape[0]; b = int(min(H - 1, y_to)); a = int(max(0, min(b - 2, a))); ys = []
    for f in frames:
        g = _band(f, xa, xb)[a:b]; bright = max(200.0, np.percentile(g, 92)); thr = bright - max(22.0, .12 * bright); idx = np.where(g < thr)[0]; ys.append(float(a + idx[0]) + bias if len(idx) else float(b))
    return ys
