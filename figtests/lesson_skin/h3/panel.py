"""Stroke panels (the textbook layout, made real): stills or clips side by side on the navy void, with code-set labels.
  python3 panel.py still <key_dir> <out.jpg> 4S|2S
  python3 panel.py grab  <clips_dir> <out.jpg> 4S|2S     the still panel cut from the motion-guided stroke clips
  python3 panel.py video <clips_dir> <out.mp4> 4S|2S     each panel plays its stroke in turn, the others hold
The backdrop of every frame is keyed to one flat colour (the lesson's ink, #18213A): no scenery, no seams."""
import sys, os, glob, subprocess, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf'
ST = {'4S': [('intake', 'INTAKE', 'Inlet valve open. Piston moves down. Fresh charge is drawn in.'),
             ('compression', 'COMPRESSION', 'Both valves shut. Piston moves up. The charge is squeezed.'),
             ('power', 'POWER', 'Spark. The burning gas drives the piston down.'),
             ('exhaust', 'EXHAUST', 'Exhaust valve open. Piston moves up. Burned gas leaves.')],
      '2S': [('up', 'UPSTROKE', 'Charge squeezed above the piston, fresh charge drawn into the crankcase. Spark at the top.'),
             ('down', 'DOWNSTROKE', 'Burning gas drives the piston down. Ports open: burned gas out, fresh charge up.')]}
TITLE = {'4S': 'THE FOUR-STROKE CYCLE', '2S': 'THE TWO-STROKE CYCLE'}
CYAN = (150, 232, 255); WHITE = (244, 246, 250); MUTED = (150, 164, 196)
W, H = 1920, 1080


def font(sz, wght=600):
    f = ImageFont.truetype(FONT, sz)
    try: f.set_variation_by_axes([14 if sz < 24 else 24, wght])
    except Exception: pass
    return f


def wrap(d, text, f, maxw):
    out, line = [], ''
    for w in text.split():
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: line = t
        else: out.append(line); line = w
    return out + [line]


def bg_of(im): return np.median(np.concatenate([im[:30].reshape(-1, 3), im[:, :30].reshape(-1, 3), im[:, -30:].reshape(-1, 3)]), 0)


from fx import INK, key_bg, finish


def feather(tile, bg, m=46):
    """fade the left and right edges of a tile into the backdrop colour"""
    h, w = tile.shape[:2]; a = np.ones(w, np.float32); r = np.linspace(0, 1, m); a[:m] = r; a[-m:] = r[::-1]; a = a[None, :, None]
    return (tile.astype(np.float32) * a + bg[None, None, :] * (1 - a)).astype(np.uint8)


def layout(eng):
    n = len(ST[eng]); pw = W // n; top = 120; ph = 720 if n == 4 else 760
    return n, pw, top, ph


def crop(im, eng, pw, ph):
    """the engine region of a 16:9 frame, scaled to the panel"""
    h, w = im.shape[:2]; cw = int(h * pw / ph); x0 = (w - cw) // 2 + (int(.02 * w) if eng == '2S' else 0); c = im[:, max(0, x0):max(0, x0) + cw]
    return cv2.resize(c, (pw, ph), interpolation=cv2.INTER_AREA if c.shape[0] > ph else cv2.INTER_LANCZOS4)


def chrome(eng, bg, active=None):
    """title, rules and labels on a transparent layer (drawn once per state)"""
    n, pw, top, ph = layout(eng); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ft = font(30, 700); d.text((64, 44), TITLE[eng], font=ft, fill=CYAN + (255,))
    tw = d.textlength(TITLE[eng], font=ft); d.line([(64 + tw + 24, 62), (W - 64, 62)], fill=CYAN + (90,), width=2)
    fn, fl, fs = font(54, 700), font(34, 700), font(22, 450)
    for i, (key, name, line) in enumerate(ST[eng]):
        x = i * pw + 40; y = top + ph + 18; on = active is None or active == i
        d.text((x, y - 6), str(i + 1), font=fn, fill=(CYAN if on else MUTED) + (255 if on else 150,))
        d.text((x + 52, y + 10), name, font=fl, fill=(WHITE if on else MUTED) + (255 if on else 150,))
        d.line([(x, y + 66), (x + pw - 80, y + 66)], fill=CYAN + (200 if on else 60,), width=2)
        for k, t in enumerate(wrap(d, line, fs, pw - 84)): d.text((x, y + 80 + k * 30), t, font=fs, fill=MUTED + (255 if on else 130,))
    return np.array(im)


def compose(eng, tiles, bg, active=None, dim=0.42):
    n, pw, top, ph = layout(eng); out = np.empty((H, W, 3), np.uint8); out[:] = bg
    for i, t in enumerate(tiles):
        t = feather(t, bg)
        if active is not None and active != i: t = (t.astype(np.float32) * dim + bg[None, None, :] * (1 - dim)).astype(np.uint8)
        out[top:top + ph, i * pw:(i + 1) * pw] = t
    c = chrome(eng, bg, active); a = c[..., 3:4].astype(np.float32) / 255
    return (out * (1 - a) + c[..., 2::-1].astype(np.float32) * a).astype(np.uint8)       # chrome is RGBA -> BGR


def still(key, out, eng):
    n, pw, top, ph = layout(eng); ims = []
    for k, _, _ in ST[eng]:
        f = sorted(glob.glob(f'{key}/{eng}_S{k}_s*.*'))
        if not f: print('missing', k); return
        ims.append(cv2.imread(f[0]))
    cv2.imwrite(out, compose(eng, [crop(finish(i), eng, pw, ph) for i in ims], INK), [cv2.IMWRITE_JPEG_QUALITY, 92]); print(out)


def load(clips, eng, trim=2):
    F = []
    for k, _, _ in ST[eng]:
        c = cv2.VideoCapture(f'{clips}/{eng}_st_{k}.mp4'); fr = []
        while True:
            ok, im = c.read()
            if not ok: break
            fr.append(im)
        if not fr: print('missing', k); return None
        F.append(fr[trim:])
    return F


def grab(clips, out, eng, plan='/home/claude/ls/p2/h3/pkg2/strokes.json', trim=2):
    """the still panel cut from the motion-guided clips: each stroke at its textbook pose"""
    import json
    P = json.load(open(plan))[eng]; n, pw, top, ph = layout(eng); F = load(clips, eng, 0)
    if F is None: return
    tiles = []
    for (k, _, _), fr in zip(ST[eng], F):
        th = P[k]['theta']; i = int(np.argmin([abs(t - P[k]['still']) for t in th])); i = max(trim, min(len(fr) - 1, i)); tiles.append(crop(finish(fr[i]), eng, pw, ph))
    cv2.imwrite(out, compose(eng, tiles, INK), [cv2.IMWRITE_JPEG_QUALITY, 93]); print(out)


def video(clips, out, eng, hold=10):
    n, pw, top, ph = layout(eng); F = load(clips, eng)                       # the first frames of a reference clip can show the reference pose
    if F is None: return
    bg = INK; d = '/tmp/panel_' + eng; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); q = 0
    T = [[crop(finish(im), eng, pw, ph) for im in f] for f in F]
    for a in range(n):
        for j in range(len(T[a]) + hold):
            tiles = [T[i][min(j, len(T[i]) - 1)] if i == a else (T[i][-1] if i < a else T[i][0]) for i in range(n)]
            cv2.imwrite(f'{d}/{q:05d}.jpg', compose(eng, tiles, bg, active=a), [cv2.IMWRITE_JPEG_QUALITY, 95]); q += 1
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '24', '-i', f'{d}/%05d.jpg', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
    print(out, q, 'frames', round(os.path.getsize(out) / 1e6, 2), 'MB')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'still': still, 'video': video, 'grab': grab}[a[0]](a[1], a[2], a[3])
