"""Local checks and final cuts for the H3 round-2 clips.
  python3 seq.py strips <clips_dir> <out_dir>          8-frame strips of every clip (for the eye check)
  python3 seq.py follow <clips_dir> <pkg_dir>          how well each *_k_run clip follows the lesson's motion (edge overlap with the control video)
  python3 seq.py cut <clips_dir> <out_dir>             the per-engine sequences: blueprint -> metal -> fire"""
import sys, os, glob, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from fx import finish


def frames(f):
    c = cv2.VideoCapture(f); out = []
    while True:
        ok, im = c.read()
        if not ok: break
        out.append(im)
    return out


def strips(src, dst):
    os.makedirs(dst, exist_ok=True)
    for f in sorted(glob.glob(src + '/*.mp4')):
        n = os.path.basename(f)[:-4]; F = frames(f); T = []
        for k in np.linspace(0, len(F) - 1, 8).astype(int):
            im = cv2.resize(F[k], (480, 272)); cv2.putText(im, f'{n} f{k}', (6, 18), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 255, 255), 1); T.append(im)
        cv2.imwrite(f'{dst}/{n}.jpg', np.vstack([np.hstack(T[:4]), np.hstack(T[4:])]), [cv2.IMWRITE_JPEG_QUALITY, 86])
    print('strips', len(glob.glob(dst + '/*.jpg')))


def ed(a, lo=40, hi=120): return cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (5, 5), 0), lo, hi) > 0


def follow(src, pkg):
    """per frame: share of the control frame's moving-part outline that the clip frame also shows (within 6 px).
    'still' is the same score against the clip's frame 0, i.e. what a clip that ignored the motion would get."""
    rep = {}
    for f in sorted(glob.glob(src + '/*_k_run*.mp4')) + sorted(glob.glob(src + '/*_m3_run*.mp4')):
        n = os.path.basename(f)[:-4]; e = n[:2]; C = frames(f'{pkg}/{e}_run_ctl.mp4'); V = frames(f); gid = cv2.imread(f'{pkg}/{e}_gid.png', 0)
        m = min(len(C), len(V)); k = np.ones((13, 13), np.uint8)
        stat = np.all([ed(c) for c in C[:m:6]], axis=0)                       # outline that never moves
        got, still = [], []; v0 = cv2.dilate(ed(V[0]).astype(np.uint8), k) > 0
        for i in range(m):
            a = ed(C[i]) & ~cv2.dilate(stat.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
            if a.sum() < 50: continue
            b = cv2.dilate(ed(cv2.resize(V[i], (C[i].shape[1], C[i].shape[0]))).astype(np.uint8), k) > 0
            got.append((a & b).sum() / a.sum()); still.append((a & v0).sum() / a.sum())
        rep[n] = {'frames': m, 'follow_mean': round(float(np.mean(got)), 3), 'follow_min': round(float(np.min(got)), 3), 'still_mean': round(float(np.mean(still)), 3)}
    print(json.dumps(rep, indent=1)); return rep


def fin(src, dst, trim_ref=2):
    """every clip with the flat ink backdrop and the one line colour; reference-driven clips lose their first frames"""
    os.makedirs(dst, exist_ok=True)
    for f in sorted(glob.glob(src + '/*.mp4')):
        n = os.path.basename(f)[:-4]; o = f'{dst}/{n}.mp4'
        if os.path.exists(o) or n.startswith('smoke'): continue
        F = frames(f); F = F[trim_ref:] if ('_st_' in n or '_k_run' in n or '_m3_' in n) else F
        d = '/tmp/fin_' + n; os.makedirs(d, exist_ok=True)
        for i, im in enumerate(F): cv2.imwrite(f'{d}/{i:04d}.png', im if '_draw' in n else finish(im))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '24', '-i', f'{d}/%04d.png', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', o], check=True)
        subprocess.run(['rm', '-rf', d]); print('fin', n, len(F))


def cut(src, dst):
    os.makedirs(dst, exist_ok=True)
    def cat(parts, out, trims=None):
        parts = [p for p in parts if os.path.exists(p)]
        if len(parts) < 2: return
        cmd = ['ffmpeg', '-y', '-loglevel', 'error']
        for p in parts: cmd += ['-i', p]
        f = ''.join(f'[{i}:v]fps=24,scale=960:544,setsar=1[v{i}];' for i in range(len(parts))) + ''.join(f'[v{i}]' for i in range(len(parts))) + f'concat=n={len(parts)}:v=1[v]'
        subprocess.run(cmd + ['-filter_complex', f, '-map', '[v]', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True); print(os.path.basename(out), round(os.path.getsize(out) / 1e6, 2), 'MB')
    for e in ('2S', '4S'):
        cat([f'{src}/{e}_draw.mp4', f'{src}/{e}_k_forge.mp4', f'{src}/{e}_k_run.mp4'], f'{dst}/{e}_lesson_blueprint_metal_fire.mp4')
        cat([f'{src}/{e}_asm.mp4', f'{src}/{e}_run.mp4'], f'{dst}/{e}_real_engine_build_run.mp4')
        cat([f'{src}/{e}_forge.mp4', f'{src}/{e}_run.mp4'], f'{dst}/{e}_real_engine_forge_run.mp4')
    cat([f'{src}/I6_asm.mp4', f'{src}/I6_run.mp4'], f'{dst}/I6_real_engine_build_run.mp4')


def pose_err(clip, ctl, crown_y, px, top, bot, trim=0):
    """Which control frame does each clip frame look like (piston band only)? -> piston position error in px (canvas 544 high)."""
    C = frames(ctl); V = frames(clip); x0, x1 = int(px[0]) - 6, int(px[1]) + 6; y0, y1 = int(top) - 12, int(bot) + 8
    M = [ed(c)[y0:y1, x0:x1] for c in C]; stat = np.all(M[::4], axis=0); M = [m & ~stat for m in M]
    err = []
    for i in range(trim, min(len(C), len(V))):
        e = cv2.dilate(ed(cv2.resize(V[i], (C[0].shape[1], C[0].shape[0])))[y0:y1, x0:x1].astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        sc = [(m & e).sum() / max(1, m.sum()) for m in M]; j = int(np.argmax(sc)); err.append(abs(crown_y[j] - crown_y[i]))
    return err


def cycle(src, out, eng, xf=6):
    """one engine, full frame: blueprint drawn in code -> forged into metal -> its strokes in order, each named (finished clips in src)"""
    from PIL import Image, ImageDraw
    import panel
    names = [(k, n) for k, n, _ in panel.ST[eng]]; parts = [(f'{src}/{eng}_draw.mp4', None), (f'{src}/{eng}_k_forge.mp4', None)] + [(f'{src}/{eng}_st_{k}.mp4', (i + 1, n)) for i, (k, n) in enumerate(names)]
    parts = [(p, c) for p, c in parts if os.path.exists(p)]; seqf = []
    f1, f2 = panel.font(40, 700), panel.font(26, 700)
    def cap(im, c):
        if not c: return im
        pil = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil)
        d.text((36, im.shape[0] - 74), str(c[0]), font=f1, fill=panel.CYAN); d.text((72, im.shape[0] - 62), c[1], font=f2, fill=panel.WHITE)
        return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
    for p, c in parts:
        F = [cap(cv2.resize(f, (960, 544)), c) for f in frames(p)]
        if seqf and xf and c:                                               # short dissolve between beats whose gas differs
            a, b = seqf[-xf:], F[:xf]
            for k in range(xf): seqf[-xf + k] = cv2.addWeighted(a[k], 1 - (k + 1) / (xf + 1), b[k], (k + 1) / (xf + 1), 0)
            F = F[xf:]
        seqf += F
    d = '/tmp/cycle_' + eng; subprocess.run(['rm', '-rf', d]); os.makedirs(d)
    for i, f in enumerate(seqf): cv2.imwrite(f'{d}/{i:05d}.png', f)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '24', '-i', f'{d}/%05d.png', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
    print(out, len(seqf), 'frames', round(os.path.getsize(out) / 1e6, 2), 'MB', [os.path.basename(p) for p, c in parts])


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'strips': strips(a[1], a[2])
    elif a[0] == 'follow': follow(a[1], a[2])
    elif a[0] == 'cut': cut(a[1], a[2])
    elif a[0] == 'fin': fin(a[1], a[2])
    elif a[0] == 'cycle': cycle(a[1], a[2], a[3])
