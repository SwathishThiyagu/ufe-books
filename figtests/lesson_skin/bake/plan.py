"""Bake-off package for the pod: plan.json + assets (bold plates, masks, control frames, VLM id sheets).
usage: plan.py            (reads p2/mech/fig/*, writes p2/bake/pod/)
Every still, state picture and control frame comes from the ORIGINAL figure's own elements (split.js) and its recipe."""
import json, math, os, sys, zipfile, io, glob
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/ls/p2/mech')
import mech
ROOT = '/home/claude/ls/p2/mech/fig'; AN = '/home/claude/ls/work/an'; OUT = '/home/claude/ls/p2/bake/pod'; AS = OUT + '/assets'
A_SCENES = ['s03_fig', 's04_fig', 's05_vis', 's19_vis', 's23_vis']; B_SCENES = ['s12_vis', 's16_wv', 's16_rv']
SUBJ = {'s03_fig': 'cross-section of a single-cylinder two-stroke engine: cylinder with ports, piston, connecting rod, spark plug',
        's04_fig': 'cross-section of a two-stroke engine crankcase: cylinder walls, piston, connecting rod, sealed crankcase',
        's05_vis': 'four small cross-sections of a four-stroke engine cylinder, each with two poppet valves and a piston',
        's19_vis': 'cross-section of a two-stroke engine: cylinder with ports, piston, connecting rod, crankcase',
        's23_vis': 'cross-section of a two-stroke engine: cylinder with ports, piston, connecting rod, crankcase',
        's12_vis': 'two engine cylinders side by side in cross-section, each with a piston, gas particles inside',
        's16_wv': 'cross-section of an engine cylinder with a piston, gas particles inside', 's16_rv': 'cross-section of an engine cylinder with a piston and an injector, gas particles inside'}
STYLE = 'clean technical cutaway illustration, solid machined metal parts with soft shading, brushed steel and aluminium, soft studio light, plain white background, no text, no letters, no numbers, no people'
STYLE3D = 'three-quarter perspective 3D render of a cutaway model, thick extruded solid metal parts with visible depth and side faces, soft shadows, studio light, plain white background, no text, no letters, no numbers, no people'
NEG = 'text, letters, numbers, label, watermark, logo, signature, people, person, hands, extra parts, extra cylinder, bolts, car, photo, blurry, dark background, cluttered, line art, blueprint, dimension lines, sketch'
MOVE = {'loop': 'the piston slides smoothly up and down inside the cylinder while the connecting rod swings and the crank turns, static camera, plain white background',
        'strokes': 'the piston of one cylinder slides smoothly along its bore and its valve moves, the other cylinders stay still, static camera, plain white background',
        'none': 'the piston moves gently up and down inside the cylinder, static camera, plain white background',
        'flow': 'the gas particles drift and swirl gently inside the cylinder, the flame flickers, the metal parts stay perfectly still, static camera, plain white background'}
r16 = lambda v: max(16, int(round(v / 16)) * 16); r64 = lambda v: max(64, int(round(v / 64)) * 64)


def bbox_union(bs):
    x0 = min(b[0] for b in bs); y0 = min(b[1] for b in bs); x1 = max(b[0] + b[2] for b in bs); y1 = max(b[1] + b[3] for b in bs); return [x0, y0, x1 - x0, y1 - y0]


def crop_box(R, E, extra):
    P = mech.part_of(R) if R['status'] == 'ok' else {}
    bs = [e['bbox'] for e in E['elements'] if (e.get('role') == 'struct' or e['n'] in P or e.get('role') in extra) and e['tag'] != 'text' and e.get('visible', True)]
    if R['status'] == 'ok':
        for c in R['cylinders']:      # the piston's whole travel
            x0, x1 = c['px']; h = c['skirt0'] - c['crown0']; bs.append([x0, c['crown_tdc'], x1 - x0, c['crown_bdc'] - c['crown_tdc'] + h])
            if c.get('crank'): C, r = c['crank']['c'], c['crank']['r']; bs.append([C[0] - r - 6, C[1] - r - 6, 2 * r + 12, 2 * r + 12])
    b = bbox_union(bs); vb = E['vb']; m = .07 * max(b[2], b[3])
    x0 = max(vb[0], b[0] - m); y0 = max(vb[1], b[1] - m); x1 = min(vb[0] + vb[2], b[0] + b[2] + m); y1 = min(vb[1] + vb[3], b[1] + b[3] + m)
    return [round(x0, 2), round(y0, 2), round(x1 - x0, 2), round(y1 - y0, 2)]


def main():
    os.makedirs(AS, exist_ok=True); plan = {'scenes': [], 'style': STYLE, 'style3d': STYLE3D, 'neg': NEG}; jobs = []; ctrl = {}
    for sid in A_SCENES + B_SCENES:
        E = mech.LD(ROOT, sid, 'elements.json'); R = mech.LD(ROOT, sid, 'recipe.json'); ok = R['status'] == 'ok' and sid in A_SCENES
        if not ok: R = dict(R, status='fail')
        sec = 'A' if sid in A_SCENES else 'B'; extra = ('gas', 'glow', 'tint') if sec == 'B' else ()
        if sec == 'B':      # only the fluids inside a cylinder count (not legend pills or icons): mark the rest as plain overlay
            bores = [c['bore'] for c in R['cylinders']]
            for e in E['elements']:
                if e.get('role') in extra:
                    cx, cy = e['bbox'][0] + e['bbox'][2] / 2, e['bbox'][1] + e['bbox'][3] / 2
                    if not any(b['x0'] - 4 <= cx <= b['x1'] + 4 and b['top'] - 34 <= cy <= b['bottom'] for b in bores): e['role'] = 'callout'
        K = crop_box(R, E, extra); asp = K[2] / K[3]
        SW = min(1344, r64(math.sqrt(1.05e6 * asp))); SH = min(1344, r64(SW / asp)); VW = r16(math.sqrt(3.7e5 * asp)); VH = r16(VW / asp)
        L = round(E['end'] - E['start'], 3); by = {e['n']: e for e in E['elements']}
        struct = [e for e in E['elements'] if e.get('role') == 'struct' and e['tag'] != 'text' and e.get('visible', True)]
        rev = sorted(set(round(e.get('t') or 0, 3) for e in struct)); t_end = L - .05
        sc = {'sid': sid, 'i': E['i'], 'key': E['key'], 'section': sec, 'recipe': ok, 'K': K, 'sdxl': [SW, SH], 'vid': [VW, VH], 'len': L, 'start': E['start'],
              'prompt': f"{STYLE}, {SUBJ[sid]}", 'prompt3d': f"{STYLE3D}, {SUBJ[sid]}", 'reveals': rev, 'mode': R.get('mode') if ok else 'none'}
        # bold plate of the drawn (end) state, and the masks that cut the restyled still into layers
        jobs.append((f'{sid}_init', *mech.svg_at(R, E, None, 'bold', (SW, SH), crop=K, extra=extra, posed=False, hide_before=False)))
        G = mech.groups_of(R) if ok else []
        sc['groups'] = [{'gid': g, 'level': 40 + 20 * k} for k, (g, ns) in enumerate(G)]
        flat = {n: 40 + 20 * k for k, (g, ns) in enumerate(G) for n in ns}
        if flat: jobs.append((f'{sid}_gid', *mech.svg_at(R, E, None, 'depth', (SW, SH), crop=K, flat=flat, posed=False, hide_before=False)))
        pflat = {e['n']: 30 + 25 * rev.index(round(e.get('t') or 0, 3)) for e in struct}
        for g, ns in G:
            for n in ns: pflat[n] = 30 + 25 * rev.index(round(by[n].get('t') or 0, 3)) if round(by[n].get('t') or 0, 3) in rev else 30
        jobs.append((f'{sid}_pid', *mech.svg_at(R, E, None, 'depth', (SW, SH), crop=K, flat=pflat, posed=False, hide_before=False)))
        sc['pieces'] = [{'t': t, 'level': 30 + 25 * k} for k, t in enumerate(rev)]
        if sec == 'B':
            fl = {e['n']: 255 for e in E['elements'] if e.get('role') in ('gas', 'glow', 'tint') and e.get('visible', True) and e['tag'] != 'text'}
            jobs.append((f'{sid}_fluid', *mech.svg_at(R, E, None, 'depth', (SW, SH), crop=K, flat=fl, posed=False, hide_before=False, extra=extra)))
            sc['t_all'] = max([round(e.get('t') or 0, 3) for e in E['elements'] if e['n'] in fl] + rev)
        # cue segments (scene-local seconds)
        cues = json.load(open('/home/claude/ls/p2/bake/cues.json'))[str(E['i'])]
        cut = sorted(set([round(v, 3) for k, v in cues.items() if k != 'end' and v >= rev[0] - .01] + [rev[0]]))
        if sc['mode'] == 'strokes':
            last = max(z['t0'] + z['dur'] for z in R['clock']['cells']); cut = sorted(set(z['t0'] for z in R['clock']['cells'])) + [next((c for c in cut if c >= last), t_end)]
        else: cut = cut + [t_end]
        segs = [{'t0': a, 't1': b, 'frames': min(81, max(17, 4 * round((b - a) * 16 / 4) + 1))} for a, b in zip(cut, cut[1:]) if b - a >= .6]
        if sec == 'B': segs = []
        sc['segments'] = segs
        # state times: every segment boundary; pixel matrices of each rigid group at SDXL size
        S = [SW / K[2], 0, 0, SH / K[3], -K[0] * SW / K[2], -K[1] * SH / K[3]]
        def pix(t):
            M = mech.pose(R, E, t); o = {}
            for g, ns in G: o[g] = [round(v, 5) for v in mech.mul(S, mech.mul(M.get(ns[0], mech.I6), mech.inv(S)))]
            return o
        times = sorted(set([s['t0'] for s in segs] + [s['t1'] for s in segs]))
        sc['vace'] = []
        if ok:
            ck = R['clock']
            if ck['mode'] == 'loop':
                P = ck['P']; n = 4 * round(P * 16 / 4) + 1; t_tdc = ((0 - ck['th_at0']) % 360) / 360 * P      # the loop runs TDC to TDC
                ft = [round(t_tdc + P * k / (n - 1), 4) for k in range(n)]
                sc['vace'].append({'name': 'loop', 'frames': n, 'times': ft, 'loop': {'P': P, 'D': round(-ck['th_at0'] / 360 * P, 4)}, 'show_from': rev[-1]})
            else:
                for z in ck['cells']:
                    n = 4 * round(z['dur'] * 16 / 4) + 1; ft = [round(z['t0'] + z['dur'] * k / (n - 1), 4) for k in range(n)]
                    sc['vace'].append({'name': f"cell{z['cyl']}", 'frames': n, 'times': ft, 't0': z['t0'], 't1': round(z['t0'] + z['dur'], 3)})
            for v in sc['vace']:
                times += [v['times'][0], v['times'][-1]]
                fr = [(f"{k:04d}", *mech.svg_at(R, E, t, 'bold', (VW, VH), crop=K, hide_before=(ck['mode'] != 'loop'))) for k, t in enumerate(v['times'])]
                dp = [(f"{k:04d}", *mech.svg_at(R, E, t, 'depth', (VW, VH), crop=K, hide_before=(ck['mode'] != 'loop'))) for k, t in enumerate(v['times'])]
                ctrl[f"{sid}_{v['name']}"] = (fr, dp)
            sc['states'] = {f'{t:.4f}': pix(t) for t in sorted(set(times))}
            # the truth the checks use: crown position (video pixels) for every control frame
            for v in sc['vace']:
                v['crown'] = []
                for t in v['times']:
                    row = []
                    for c in R['cylinders']:
                        th = mech.cyl_theta(R, c, t); cy = c['Cy'] - mech.pin_h(c['r'], c['l'], th) - c['pin_to_crown']
                        row.append([round(((c['px'][0] + c['px'][1]) / 2 - K[0]) * VW / K[2], 2), round((cy - K[1]) * VH / K[3], 2)])
                    v['crown'].append(row)
        plan['scenes'].append(sc)
        print(sid, sec, 'recipe' if ok else 'no recipe', 'K', K, 'sdxl', SW, SH, 'vid', VW, VH, 'segs', [(s['t0'], s['t1'], s['frames']) for s in segs], 'vace', [(v['name'], v['frames']) for v in sc['vace']])
    mech.render(jobs, AS)
    # control frames: bold plate and depth for every VACE frame, one zip per clip
    for name, (fr, dp) in ctrl.items():
        for kind, js in (('bold', fr), ('depth', dp)):
            d = f'/tmp/ctrl/{name}_{kind}'; os.makedirs(d, exist_ok=True); mech.render(js, d)
        with zipfile.ZipFile(f'{AS}/{name}_ctrl.zip', 'w', zipfile.ZIP_DEFLATED) as z:
            for kind in ('bold', 'depth'):
                for f in sorted(glob.glob(f'/tmp/ctrl/{name}_{kind}/*.png')): z.write(f, f'{kind}/{os.path.basename(f)}')
    # VLM sheets: the original figure with a numbered tag on every shape, and the element table
    for sid in A_SCENES + B_SCENES:
        E = mech.LD(ROOT, sid, 'elements.json'); im = Image.open(f'{AN}/{sid}_orig.png').convert('RGB'); vb = E['vb']; s = im.width / vb[2]
        im = im.resize((im.width * 1400 // max(im.size), im.height * 1400 // max(im.size))); s = im.width / vb[2]; d = ImageDraw.Draw(im); tab = []
        for e in E['elements']:
            if not e.get('visible', True): continue
            b = e['bbox']; row = {'id': e['n'], 'shape': e['tag'], 'box': [round(v) for v in b]}
            if e['tag'] == 'text': row['text'] = e.get('text'); tab.append(row); continue
            if e['style']['stroke-dasharray'] not in ('none', ''): row['dashed'] = True
            x, y = (b[0] - vb[0]) * s, (b[1] - vb[1]) * s + (b[3] * s) / 2
            d.rectangle([x - 1, y - 8, x + 7 * len(str(e['n'])) + 3, y + 6], fill=(255, 235, 59)); d.text((x + 1, y - 8), str(e['n']), fill=(200, 0, 0)); tab.append(row)
        im.save(f'{AS}/{sid}_ids.jpg', quality=88); json.dump({'id': sid, 'title': E.get('title') or E.get('term'), 'view': vb, 'elements': tab}, open(f'{AS}/{sid}_table.json', 'w'))
    json.dump(plan, open(f'{OUT}/plan.json', 'w'), indent=1)
    print('assets', len(os.listdir(AS)), 'files', sum(os.path.getsize(f'{AS}/{f}') for f in os.listdir(AS)) // 1024, 'KB')


if __name__ == '__main__':
    main()
