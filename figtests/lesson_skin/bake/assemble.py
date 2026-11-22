"""bake-off: turn the pod's results into lesson builds, one MOTION data set per method, with the checks.
usage: assemble.py            -> out/motion_<m>.json for m in 1a 1b 2 3a 3b (each: every section-A scene in that method, section B
as still + masked flow), out/checks.json. Then build.py / compare.py use them."""
import json, math, os, sys
import numpy as np, cv2
from bk import *
OUT = '/home/claude/ls/p2/bake/out'; os.makedirs(OUT, exist_ok=True)
A = [s for s in PLAN['scenes'] if s['section'] == 'A']; B = [s for s in PLAN['scenes'] if s['section'] == 'B']
ST = json.load(open(f'{RES}/stills.json')); LOG = [json.loads(l) for l in open(f'{RES}/log.jsonl')]
SECS = {}
for l in LOG: SECS[l['tag']] = SECS.get(l['tag'], 0) + (l.get('secs') or 0)
FPS = 8; CHK = {}
def gsec(prefix): return round(sum(v for k, v in SECS.items() if k.startswith(prefix)), 1)
def key(s): return f"{s['i']}:{s['key']}"
def clip(name): p = f'{RES}/clips/{name}.mp4'; return decode(p) if os.path.exists(p) else None
LOCK = {}
def stillimg(sid, look='F'):
    """the chosen still, with the meaning colours locked back to the plate where the model moved them (dE > 10)"""
    F = cv2.imread(f'{RES}/stills/{sid}_{look}.png'); init = cv2.imread(f'{POD}/assets/{sid}_init.png')
    if F is None or init is None or F.shape != init.shape: return F
    ch = init.max(2).astype(int) - init.min(2).astype(int); m = cv2.dilate((ch > 60).astype(np.uint8), np.ones((5, 5), np.uint8))
    if m.sum() < 30: return F
    lab = lambda im: cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32); n, cc = cv2.connectedComponents(m); out = F.copy(); rec = []
    for k in range(1, n):
        r = cc == k
        if r.sum() < 30: continue
        dE = float(np.linalg.norm(lab(F)[r].mean(0) - lab(init)[r].mean(0)) * np.array([100 / 255, 1, 1]).mean() if False else np.linalg.norm((lab(F)[r].mean(0) - lab(init)[r].mean(0)) * np.array([100 / 255, 1, 1])))
        if dE > 10:
            a = cv2.GaussianBlur(r.astype(np.float32), (7, 7), 0)[..., None]; out = (out * (1 - a) + init * a).astype(np.uint8)
        rec.append(round(dE, 1))
    LOCK[(sid, look)] = rec; return out
def to_vid(s, img): return cv2.resize(img, tuple(s['vid']), interpolation=cv2.INTER_AREA)
def moving_ids(sid):
    R = R_(sid); return set(mech.part_of(R)) if R['status'] == 'ok' else set()


import zipfile, glob
HEAD = {}; FLOOR = {}
def geom(s, c_): K = s['K']; VW, VH = s['vid']; return (c_['px'][0] - K[0]) * VW / K[2], (c_['px'][1] - K[0]) * VW / K[2], (c_['crown_bdc'] - K[1]) * VH / K[3] + 40
def ctrl_frames(sid, name):
    d = f'/tmp/cz_{sid}_{name}'
    if not os.path.isdir(d): zipfile.ZipFile(f'{POD}/assets/{sid}_{name}_ctrl.zip').extractall(d)
    return [cv2.imread(f) for f in sorted(glob.glob(d + '/bold/*.png'))]
for s_ in A:
    if not s_['recipe']: continue
    R_s = R_(s_['sid'])
    for v in s_['vace']:
        cf = ctrl_frames(s_['sid'], v['name'])
        for ci, c_ in enumerate(R_s['cylinders']):
            ty = [row[ci][1] for row in v['crown']]
            if max(ty) - min(ty) < 2: continue
            x0, x1, bot = geom(s_, c_); a = head_edge(s_['sid'], ci, x0, x1, ty, cf); HEAD[(s_['sid'], ci)] = a
            ok = np.array(ty) >= 16; e = np.abs(np.array(crown_scan(cf, x0, x1, a, bot)) - np.array(ty))[ok]; FLOOR[(s_['sid'], ci)] = round(float((e <= 3).mean()), 3)
_TR = {}
def truth_frame(s, t):
    """what the frame should be: the restyled still's own rigid parts moved by the recipe to time t (no video model)"""
    sid = s['sid']
    if sid not in _TR:
        F = cv2.imread(f'{RES}/stills/{sid}_F.png'); Bg = cv2.imread(f'{RES}/stills/{sid}_F_body.png'); gid = cv2.imread(f'{POD}/assets/{sid}_gid.png', 0)
        gm = {g['gid']: cv2.dilate((np.abs(gid.astype(int) - g['level']) < 6).astype(np.uint8), np.ones((5, 5), np.uint8)) for g in s['groups']}; _TR[sid] = (F, Bg, gm)
    F, Bg, gm = _TR[sid]; H_, W_ = F.shape[:2]; K = s['K']; R = R_(sid); E = E_(sid); M = mech.pose(R, E, t); S = [W_ / K[2], 0, 0, H_ / K[3], -K[0] * W_ / K[2], -K[1] * H_ / K[3]]; can = Bg.astype(np.float32)
    for g, ns in mech.groups_of(R):
        m = mech.mul(S, mech.mul(M.get(ns[0], mech.I6), mech.inv(S))); A_ = np.array([[m[0], m[2], m[4]], [m[1], m[3], m[5]]], np.float32)
        lay = cv2.warpAffine(F, A_, (W_, H_), flags=cv2.INTER_LINEAR, borderValue=(255, 255, 255)).astype(np.float32); al = cv2.GaussianBlur(cv2.warpAffine(gm[g].astype(np.float32), A_, (W_, H_)), (3, 3), 0)[..., None]
        can = can * (1 - al) + lay * al
    return to_vid(s, can.astype(np.uint8))
def invented(s, fr, times):
    """share of the picture where a frame is clearly unlike 'the still's parts moved by the recipe': parts drawn that are not in the drawing, or parts missing"""
    out = []
    for k in range(4, len(fr) - 4, 6):
        a = cv2.GaussianBlur(cv2.cvtColor(fr[k], cv2.COLOR_BGR2GRAY), (9, 9), 0).astype(int); b = cv2.GaussianBlur(cv2.cvtColor(truth_frame(s, times[k]), cv2.COLOR_BGR2GRAY), (9, 9), 0).astype(int)
        out.append(float((np.abs(a - b)[8:-8, 8:-8] > 60).mean()))
    return round(float(np.median(out)), 3), round(float(np.max(out)), 3)


def crown_err(s, ci, c_, fr, ty):
    """|detected crown - recipe crown| for the frames whose crown is inside the view"""
    x0, x1, bot = geom(s, c_); ok = np.array(ty) >= 16
    return list(np.abs(np.array(crown_scan(fr, x0, x1, HEAD.get((s['sid'], ci), 0), bot)) - np.array(ty))[ok])
def need(s): return min([.95] + [FLOOR[k] - .03 for k in FLOOR if k[0] == s['sid']])


def still_pieces(s, reg, look='F', upto=None):
    """the restyled still cut by the original reveal pieces: [{t, img}] (RGBA, alpha = the bold plate's own silhouette)"""
    sid = s['sid']; F = stillimg(sid, look); init = cv2.imread(f'{POD}/assets/{sid}_init.png'); pid = cv2.imread(f'{POD}/assets/{sid}_pid.png', 0)
    sil = cv2.dilate((cv2.cvtColor(init, cv2.COLOR_BGR2GRAY) < 250).astype(np.uint8), np.ones((9, 9), np.uint8)); alpha = cv2.GaussianBlur(sil.astype(np.float32), (5, 5), 0)
    lv = [p['level'] for p in s['pieces']]; dist = np.stack([cv2.distanceTransform((np.abs(pid.astype(int) - l) >= 6).astype(np.uint8), cv2.DIST_L2, 3) for l in lv]); near = dist.argmin(0)
    sc = page_scale(sid); W_, H_ = int(round(s['K'][2] * sc)), int(round(s['K'][3] * sc)); out = []
    for k, p in enumerate(s['pieces']):
        if upto is not None and p['t'] >= upto - 1e-6: continue
        a = (alpha * (near == k) * 255).astype(np.uint8)
        if a.max() == 0: continue
        rgba = cv2.resize(np.dstack([F, a]), (W_, H_), interpolation=cv2.INTER_AREA); out.append({'t': p['t'], 'img': reg.add(f'{sid}_{look}_p{k}', rgba, 80, sid)})
    return out


def leader_ends(sid):
    """leader and arrow ends that touch the structure must still land on a part in the restyled still"""
    a = ANS[sid]; s = SCN[sid]; E = E_(sid); sc = page_scale(sid); F = stillimg(sid); init = cv2.imread(f'{POD}/assets/{sid}_init.png'); K = s['K']; vb = E['vb']
    sil = cv2.dilate((cv2.cvtColor(init, cv2.COLOR_BGR2GRAY) < 250).astype(np.uint8), np.ones((7, 7), np.uint8)); n = bad = 0
    for e in a['elements']:
        if e.get('role') in ('leader', 'arrow') and e.get('ends'):
            for px, py in e['ends']:
                fx, fy = vb[0] + (px - a['page'][0]) / sc, vb[1] + (py - a['page'][1]) / sc; x, y = int((fx - K[0]) * F.shape[1] / K[2]), int((fy - K[1]) * F.shape[0] / K[3])
                if 0 <= x < F.shape[1] and 0 <= y < F.shape[0] and sil[y, x]:
                    n += 1; bad += int(F[max(0, y - 6):y + 7, max(0, x - 6):x + 7].min() > 232)
    return n, bad


import re
OCR2 = json.load(open(f'{RES}/ocr2.json')) if os.path.exists(f'{RES}/ocr2.json') else None
def words(texts): return [t for t in texts if len(re.sub('[^A-Za-z0-9]', '', t)) >= 2]
def still_ok(sid):
    r = ST[sid]; p = r.get('pick'); rr = dict(r['runs'].get(p, {})); n, bad = leader_ends(sid); rr['leader_ends'] = [n, bad]; rr['colour_dE'] = LOCK.get((sid, 'F'), [])
    if OCR2 and f'{sid}_F' in OCR2['stills']: rr['words'] = words(OCR2['stills'][f'{sid}_F']['all']); rr['shape_reads'] = [t for t in OCR2['stills'][f'{sid}_F']['all'] if t not in rr['words']]
    else: rr['words'] = [t for t, c in (rr.get('ocr1') or rr.get('ocr0') or []) if len(re.sub('[^A-Za-z0-9]', '', t)) >= 2]
    rr['text_left'] = len(rr['words'])
    ok = (rr.get('recall') or 0) >= .80 and (rr.get('bg_clean') or 0) >= .97 and not rr['words'] and bad == 0
    why = '' if ok else f"still: outline kept {rr.get('recall')}, words drawn {rr['words']}, empty space clean {rr.get('bg_clean')}, leader ends off a part {bad}/{n}"
    return ok, why, rr


def white(frames):
    b = np.concatenate([frames[0][:6].reshape(-1, 3), frames[0][-6:].reshape(-1, 3), frames[0][:, :6].reshape(-1, 3), frames[0][:, -6:].reshape(-1, 3)]); w = np.median(b, 0)
    if w.min() < 215: return frames
    g = 255.0 / np.maximum(w - 3, 1); return [np.clip(f.astype(np.float32) * g, 0, 255).astype(np.uint8) for f in frames]


def seg_layers(s, reg, meth, look, tagfmt, raw_checks):
    """methods 2 and 1b: one sprite per cue segment, played over exactly the segment's seconds; then the last frame stays"""
    sid = s['sid']; layers = []; last = None; res = []
    for k, sg in enumerate(s['segments']):
        fr = clip(tagfmt % (sid, k))
        if fr is None: res.append({'seg': k, 'ok': False, 'why': 'no clip'}); continue
        raw_checks(k, sg, fr, res); fr = white(fr)
        cells = max(2, int(round((sg['t1'] - sg['t0']) * FPS))); S, G = sheet(fr, cells)
        L = {'t0': sg['t0'], 't1': sg['t1'], 'img': reg.add(f'{sid}_{meth}_s{k}', S, 68, sid), 'grid': G}
        if not layers: L['fade'] = .4
        layers.append(L); last = fr[-1]
    if last is not None: layers.append({'t0': s['segments'][-1]['t1'], 'img': reg.add(f'{sid}_{meth}_end', last, 80, sid)})
    return layers, res


def seg_checks(s, look):
    """per segment: does the picture follow the recipe (piston crown within 3 px), does it end on the end state, does it hold the drawing"""
    sid = s['sid']; R = R_(sid); plate = to_vid(s, cv2.imread(f'{POD}/assets/{sid}_init.png'))
    def f(k, sg, fr, res):
        n = len(fr); o = {'seg': k, 'frames': n}
        endp = f"{RES}/states_jpg/{sid}_{look}_{sg['t1']:.4f}_pre.jpg"
        if not os.path.exists(endp): endp = f"{RES}/states_jpg/{sid}_{look}_{sg['t1']:.4f}.jpg"
        tgt = to_vid(s, cv2.imread(endp)) if (s['recipe'] and os.path.exists(endp)) else to_vid(s, stillimg(sid, look))
        o['end_ssim'] = round(ssim(fr[-1], tgt), 3); o['outline_kept_last'] = edge_scores(fr[-1], tgt)[0]
        o['motion'] = round(float(np.mean([np.abs(a.astype(int) - b.astype(int)).mean() for a, b in zip(fr, fr[1:])])), 2)
        if s['recipe']:
            times = [sg['t0'] + (sg['t1'] - sg['t0']) * i / (n - 1) for i in range(n)]; tr = crown_truth(sid, times, s['vid']); errs = []
            for ci, c in enumerate(R['cylinders']):
                ty = [row[ci][2] for row in tr]
                if max(ty) - min(ty) < 2: continue                      # this cylinder does not move in this segment
                errs += crown_err(s, ci, c, fr, ty)
            if errs: o['crown_within_3px'] = round(float(np.mean(np.array(errs) <= 3.0)), 3); o['crown_err_px_median'] = round(float(np.median(errs)), 1); o['crown_err_px_max'] = round(float(np.max(errs)), 1)
        res.append(o)
    return f


def verdict_segments(s, res):
    if not res or any(r.get('ok') is False for r in res): return False, 'clips missing'
    why = []
    if s['recipe']:
        cw = [r['crown_within_3px'] for r in res if 'crown_within_3px' in r]
        if cw and min(cw) < need(s): why.append(f"piston off the recipe: within 3 px in {min(cw) * 100:.0f} % of frames at worst (median error up to {max(r.get('crown_err_px_median', 0) for r in res)} px)")
    if min(r['end_ssim'] for r in res) < .80: why.append(f"does not end on the end state (SSIM {min(r['end_ssim'] for r in res)})")
    if min(r['outline_kept_last'] for r in res) < .70: why.append(f"drawing not held (outline kept {min(r['outline_kept_last'] for r in res)})")
    if not s['recipe'] and max(r['motion'] for r in res) < .15: why.append('nothing moves')
    return (not why), '; '.join(why)


def build_method(m):
    reg = Imgs(); M = {}; C = {}
    for s in B: M[key(s)], C[s['sid']] = flow_scene(s, reg)
    for s in A:
        sid = s['sid']; sok, swhy, srun = still_ok(sid); hs = hide_spec(sid, extra_ids=moving_ids(sid)); c = {'still_ok': sok, 'still': srun}
        ov = [e['n'] for e in E_(sid)['elements'] if e.get('role') not in ('struct', 'gone') and e['n'] not in moving_ids(sid)]
        if m == 'st':
            txt = {e['n'] for e in E_(sid)['elements'] if e['tag'] == 'text'}      # a still keeps the labels drawn on its parts (the word "piston")
            M[key(s)] = {'box': s['K'], 'pieces': still_pieces(s, reg), 'amb': 1, **hide_spec(sid, extra_ids=moving_ids(sid) - txt)}; c.update(ok=sok, why=swhy, gpu_s=gsec(f'{sid}_a') + gsec(f'{sid}_b'))
        elif m == '3a':
            f = f'{ROOT}/{sid}/motion3a.json'
            if s['recipe'] and os.path.exists(f):
                o = json.load(open(f)); M[key(s)] = {'css': o['css'], 'wraps': o['wraps']}; R = R_(sid)
                c.update(ok=True, why='', gpu_s=0, note='original shapes moved by the recipe' + ('; ' + '; '.join(R.get('flags', [])) if R.get('flags') else ''))
            else: c.update(ok=False, why='recipe: ' + '; '.join(R_(sid)['reasons']) + ' -> needs a hand-built rig', gpu_s=0)
        elif m in ('2', '1b'):
            look = 'F' if m == '2' else 'F3'
            layers, res = seg_layers(s, reg, 'm' + m, look, '%s_m' + m + '_seg%d', seg_checks(s, look)); ok, why = verdict_segments(s, res)
            ent = {'box': s['K'], 'layers': layers, **hs}
            if m == '1b':
                rec = srun and ST[sid]['runs'].get('p', {}).get('recall'); c['view_recall'] = rec
                if not rec or rec < .80: ent.update(hide_spec(sid, roles=('struct', 'text', 'leader', 'arrow', 'callout', 'tint', 'gas', 'glow', 'dash'), extra_ids=moving_ids(sid))); c['labels'] = f'hidden: the 3D-look picture does not keep the original view (outline kept {rec})'
            if m == '1b' and c.get('labels'): ok = False; why = (why + '; ' if why else '') + f"the 3D-look picture does not keep the original view (outline kept {c['view_recall']}, need 0.80), so the labels cannot be shown"
            if ok and not s['recipe']: c['note'] = 'passes only the weak checks (it moves, ends on the still, holds the drawing): there is no recipe for this figure, so the motion itself is unverified'
            M[key(s)] = ent; c.update(ok=ok, why=why, segments=res, gpu_s=gsec(f'{sid}_m{m}_'))
        elif m == '3b':
            if not s['recipe']: c.update(ok=False, why='recipe: ' + '; '.join(R_(sid)['reasons']) + ' -> no control video', gpu_s=0)
            else:
                layers = []; res = []; R = R_(sid)
                for v in s['vace']:
                    tries = {}
                    for ctl, suf in (('canny', ''), ('depth', '_depth')):
                        fr = clip(f"{sid}_m3b_{v['name']}{suf}")
                        if fr is None: continue
                        o = {'frames': len(fr), 'gpu_s': gsec(f"{sid}_m3b_{v['name']}{suf}") - (gsec(f"{sid}_m3b_{v['name']}_depth") if not suf else 0)}; errs = []; looks = []
                        for ci, c_ in enumerate(R['cylinders']):
                            ty = [row[ci][1] for row in v['crown']]
                            if max(ty) - min(ty) < 2: continue
                            errs += crown_err(s, ci, c_, fr, ty); x0, x1, bot = geom(s, c_); K = s['K']
                            ph = int((c_['skirt0'] - c_['crown0']) * s['vid'][1] / K[3] * .8); pa = lambda f, y: f[int(max(0, y + 4)):int(max(0, y + 4)) + ph, int(x0 + 8):int(x1 - 8)]
                            # the reference look: the given first frame, or the still at its drawn pose when the piston starts out of view
                            p0 = pa(fr[0], ty[0]) if ty[0] >= 16 else pa(to_vid(s, stillimg(sid)), (c_['crown0'] - K[1]) * s['vid'][1] / K[3])
                            sm = [ssim(p0, pa(f, y)) for f, y in zip(fr, ty) if y >= 16 and pa(f, y).shape == p0.shape and p0.size > 400]
                            if sm: looks.append(float(np.median(sm)))
                        if looks: o['look_kept'] = round(min(looks), 2)
                        if errs: o['crown_within_3px'] = round(float(np.mean(np.array(errs) <= 3.0)), 3); o['crown_err_px_median'] = round(float(np.median(errs)), 1); o['crown_err_px_max'] = round(float(np.max(errs)), 1)
                        d = [np.abs(a_.astype(int) - b_.astype(int)).mean() for a_, b_ in zip(fr, fr[1:])]; o['seam_jump_ratio'] = round(float(d[-1] / max(1e-6, np.median(d))), 2)
                        o['outline_kept'] = edge_scores(fr[len(fr) // 2], ctrl_frames(sid, v['name'])[len(fr) // 2])[0]
                        if 'loop' in v: o['unlike_recipe_picture'] = invented(s, fr, v['times'])
                        tries[ctl] = (o, fr)
                    if not tries: res.append({'clip': v['name'], 'ok': False}); continue
                    best = max(tries, key=lambda k: (tries[k][0].get('crown_within_3px', 0), tries[k][0].get('look_kept', 0))); o, fr = tries[best]
                    o = dict(o, clip=v['name'], control=best, other={k: {q: t[0].get(q) for q in ('crown_within_3px', 'crown_err_px_median', 'look_kept', 'outline_kept')} for k, t in tries.items() if k != best})
                    res.append(o); fr = white(fr)
                    if 'loop' in v:
                        S, G = loop_sheet(fr, 32); layers.append({'t0': v['show_from'], 'img': reg.add(f'{sid}_m3b_loop', S, 68, sid), 'grid': G, 'loop': v['loop'], 'fade': .4})
                    else:
                        S, G = sheet(fr, max(2, int(round((v['t1'] - v['t0']) * FPS)))); layers.append({'t0': v['t0'], 't1': v['t1'], 'img': reg.add(f"{sid}_m3b_{v['name']}", S, 68, sid), 'grid': G})
                        nxt = [w['t0'] for w in s['vace'] if w.get('t0', -1) > v['t0']]; layers.append({'t0': v['t1'], 't1': nxt[0] if nxt else None, 'img': reg.add(f"{sid}_m3b_{v['name']}_end", fr[-1], 80, sid)})
                ent = {'box': s['K'], 'layers': layers, **hs}
                if any('loop' in v for v in s['vace']) and s['vace'][0]['show_from'] > s['reveals'][0] + .01: ent['pieces'] = still_pieces(s, reg, upto=s['vace'][0]['show_from'])
                M[key(s)] = ent; why = []
                if any(r.get('ok') is False for r in res): why.append('clip missing')
                cw = [r['crown_within_3px'] for r in res if 'crown_within_3px' in r]
                if cw and min(cw) < need(s): why.append(f"piston off the control: within 3 px in {min(cw) * 100:.0f} % of frames at worst (best of the canny and depth tries)")
                if any(r.get('seam_jump_ratio', 1) > 3 for r in res if 'loop' in next(v for v in s['vace'] if v['name'] == r['clip'])): why.append('loop seam jumps')
                if any(r.get('outline_kept', 1) < .70 for r in res): why.append('drawing not held')
                iv = [r['unlike_recipe_picture'][0] for r in res if 'unlike_recipe_picture' in r]
                if iv and max(iv) > .03: why.append(f"draws parts that are not in the drawing: {max(iv) * 100:.1f} % of the picture is unlike the still's own parts moved by the recipe (limit 3 %)")
                lk = [r['look_kept'] for r in res if 'look_kept' in r]
                if lk and min(lk) < .45: why.append(f'the piston changes its look between the given frames (patch SSIM {min(lk)})')
                c.update(ok=not why, why='; '.join(why), clips=res, gpu_s=gsec(f'{sid}_m3b_'))
        elif m == '1a':
            ent, cc = orbit_scene(s, reg, hs, ov); M[key(s)] = ent; c.update(cc)
        c['mb'] = reg.mb(sid); C[sid] = c
    M['__img'] = reg.d
    return M, C, reg


def orbit_scene(s, reg, hs, ov):
    """method 1a: the mesh's orbit, fitted in 2D so its settled front view sits on the original figure; labels wait for the settle"""
    sid = s['sid']; best = None; tried = []
    for model in ('pixal', 'trellis'):
        rgb, msk = clip(f'{sid}_m1a_{model}_rgb'), clip(f'{sid}_m1a_{model}_mask')
        if rgb is None or msk is None: continue
        F = stillimg(sid); init = cv2.imread(f'{POD}/assets/{sid}_init.png'); VW, VH = s['vid']
        silF = (cv2.cvtColor(init, cv2.COLOR_BGR2GRAY) < 250); ys, xs = np.where(silF); fb = [xs.min() * VW / silF.shape[1], ys.min() * VH / silF.shape[0], xs.max() * VW / silF.shape[1], ys.max() * VH / silF.shape[0]]
        m35 = msk[35][..., 0] > 127
        if m35.sum() < 50: continue
        ys, xs = np.where(m35); mb = [xs.min(), ys.min(), xs.max(), ys.max()]
        sx, sy = (fb[2] - fb[0]) / max(1, mb[2] - mb[0]), (fb[3] - fb[1]) / max(1, mb[3] - mb[1]); sc = (sx + sy) / 2
        Mx = np.array([[sc, 0, (fb[0] + fb[2]) / 2 - sc * (mb[0] + mb[2]) / 2], [0, sc, (fb[1] + fb[3]) / 2 - sc * (mb[1] + mb[3]) / 2]], np.float32)
        fr = []
        for a, b in zip(rgb[:36], msk[:36]):
            al = cv2.warpAffine(b[..., 0], Mx, (VW, VH), flags=cv2.INTER_LINEAR); fr.append(np.dstack([cv2.warpAffine(a, Mx, (VW, VH), flags=cv2.INTER_LINEAR, borderValue=(255, 255, 255)), al]))
        settled = fr[-1]; flat = settled[..., :3].copy(); flat[settled[..., 3] < 128] = 255
        rec, pre, iou = edge_scores(flat, to_vid(s, init)); side = (msk[36][..., 0] > 127); ws = (np.ptp(np.where(side.any(0))[0]) + 1) if side.any() else 0; wf = mb[2] - mb[0] + 1
        sv = cv2.resize(silF.astype(np.uint8), (VW, VH)) > 0; mv = settled[..., 3] > 127; sil_iou = float((sv & mv).sum() / max(1, (sv | mv).sum()))
        o = {'model': model, 'edge_iou': iou, 'outline_kept': rec, 'silhouette_iou': round(sil_iou, 3), 'thickness_ratio': round(float(ws / max(1, wf)), 3), 'aspect_misfit': round(float(abs(sx - sy) / max(sx, sy)), 3), 'gpu_s': gsec(f'{sid}_m1a_{model}')}
        tried.append({k: o[k] for k in ('model', 'edge_iou', 'silhouette_iou', 'thickness_ratio', 'gpu_s')})
        if best is None or o['edge_iou'] > best[0]['edge_iou']: best = (o, fr)
    if best is None: return {**hs, 'box': s['K'], 'pieces': still_pieces(s, reg)}, {'ok': False, 'why': 'no mesh', 'gpu_s': gsec(f'{sid}_m1a_')}
    o, fr = best; o['tried'] = tried; t_all = s['reveals'][-1]; dur = round(max(1.5, min(3.0, s['len'] - t_all - .6)), 2); ts = round(t_all + dur, 3)
    S, G = sheet(fr, int(round(dur * 12)))
    layers = [{'t0': t_all, 't1': ts, 'img': reg.add(f'{sid}_m1a_orbit', S, 70, sid), 'grid': G, 'fade': .3}, {'t0': ts, 'img': reg.add(f'{sid}_m1a_settled', fr[-1], 82, sid)}]
    ent = {'box': s['K'], 'layers': layers, **hs}
    if len(s['reveals']) > 1: ent['pieces'] = still_pieces(s, reg, upto=t_all)      # NB: pieces stay under the orbit; they are covered by the mesh picture
    E = E_(sid); late = [e['n'] for e in E['elements'] if e['n'] in ov and (e.get('t') or 0) < ts and e.get('visible', True)]
    ent['wraps'] = wrap_spec(sid, set(late), f'visibility:hidden;animation:mlStay 1s steps(1,end) {round(ts + .2, 3)}s forwards')
    why = []
    if o['edge_iou'] < .80: why.append(f"settled view does not sit on the plate (edge IoU {o['edge_iou']}, need 0.80)")
    if o['thickness_ratio'] < .15: why.append(f"flat as card: depth/width {o['thickness_ratio']}")
    return ent, {'ok': not why, 'why': '; '.join(why), 'orbit': [t_all, ts], 'labels_delayed': len(late), **o, 'gpu_s': gsec(f'{sid}_m1a_')}


def flow_scene(s, reg):
    """section B: restyled still with reveals; once everything is shown, a loop of the fluid only (masked), the rest stays the still"""
    sid = s['sid']; sok, swhy, _ = still_ok(sid); ent = {'box': s['K'], 'pieces': still_pieces(s, reg), **hide_spec(sid)}; c = {'still_ok': sok, 'gpu_s': gsec(f'{sid}_flow_')}
    fr = clip(f'{sid}_flow_loop')
    if fr is None: c.update(ok=False, why='no clip'); c['mb'] = reg.mb(sid); return ent, c
    VW, VH = s['vid']; F = to_vid(s, stillimg(sid)); fm = cv2.resize(cv2.imread(f'{POD}/assets/{sid}_fluid.png', 0), (VW, VH)) > 60
    mk = cv2.dilate(fm.astype(np.uint8), np.ones((17, 17), np.uint8)); al = cv2.GaussianBlur(mk.astype(np.float32), (13, 13), 0)[..., None]
    ys, xs = np.where(mk > 0); x0, y0, x1, y1 = max(0, xs.min() - 8), max(0, ys.min() - 8), min(VW, xs.max() + 8), min(VH, ys.max() + 8)
    comp = [(f.astype(np.float32) * al + F.astype(np.float32) * (1 - al)).astype(np.uint8)[y0:y1, x0:x1] for f in fr]
    g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in fr[::4]]; fl = [np.linalg.norm(cv2.calcOpticalFlowFarneback(a, b, None, .5, 3, 15, 3, 5, 1.2, 0), axis=2)[mk > 0].mean() / 4 for a, b in zip(g, g[1:])]
    lab = lambda im: cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32); dE = float(np.linalg.norm(lab(fr[len(fr) // 2])[fm].mean(0) - lab(F)[fm].mean(0)))
    out_drift = float(np.abs(fr[len(fr) // 2].astype(int) - F.astype(int)).mean(2)[mk == 0].mean())
    S, G = loop_sheet(comp, 40); K = s['K']; bx = [K[0] + x0 * K[2] / VW, K[1] + y0 * K[3] / VH, (x1 - x0) * K[2] / VW, (y1 - y0) * K[3] / VH]
    ent['layers'] = [{'t0': s['t_all'] + .3, 'img': reg.add(f'{sid}_flow', S, 70, sid), 'grid': G, 'loop': {'P': 5.0, 'D': 0}, 'box': [round(v, 2) for v in bx], 'fade': .5}]
    E = E_(sid); bores = [c_['bore'] for c_ in R_(sid)['cylinders']]; fl_ids = set()
    for e in E['elements']:
        if e.get('role') in ('gas', 'glow', 'tint') and e.get('visible', True):
            cx, cy = e['bbox'][0] + e['bbox'][2] / 2, e['bbox'][1] + e['bbox'][3] / 2
            if any(b['x0'] - 4 <= cx <= b['x1'] + 4 and b['top'] - 34 <= cy <= b['bottom'] for b in bores): fl_ids.add(e['n'])
    ent['wraps'] = wrap_spec(sid, fl_ids, f"visibility:hidden;animation:mlOn {round(s['t_all'] + .5, 3)}s steps(1,end) 0s forwards")
    why = []
    if np.mean(fl) < .5: why.append(f'fluid barely moves ({np.mean(fl):.2f} px/frame, need 0.5)')
    if dE > 10: why.append(f'fluid colour drifts (dE {dE:.1f})')
    c.update(ok=not why, why='; '.join(why), flow_px_per_frame=round(float(np.mean(fl)), 2), fluid_dE=round(dE, 1), outside_change_before_composite=round(out_drift, 1)); c['mb'] = reg.mb(sid)
    return ent, c


if __name__ == '__main__':
    only = sys.argv[1:] or ['3a', '2', '1b', '3b', '1a']
    allc = json.load(open(f'{OUT}/checks.json')) if os.path.exists(f'{OUT}/checks.json') else {}
    for m in only:
        M, C, reg = build_method(m); json.dump(M, open(f'{OUT}/motion_{m}.json', 'w')); allc[m] = C
        print(m, 'MB', reg.mb(), {sid: ('PASS' if c.get('ok') else 'FAIL ' + str(c.get('why'))[:90]) for sid, c in C.items()})
        json.dump(allc, open(f'{OUT}/checks.json', 'w'), indent=1)
