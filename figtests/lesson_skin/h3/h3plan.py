"""H3 cinematic test: the package built locally from the ORIGINAL figure shapes.
Two engines: 2S = the two-stroke of scenes 4 and 5 (the two views are one drawing: merged), 4S = the first cell of scene 6
(one cylinder with its two valves; crank, full rod, crankcase and head block are ADDED, they are not in the drawing).
For each: a bold plate of the keyframe state (input of the photoreal keyframe edit), a rigid-part mask, and two control
videos made by moving the original shapes: 'run' (slider-crank law, valves) and 'asm' (parts fly in and seat, then one turn).
usage: python3 h3plan.py   -> pkg/ (plates, masks, control mp4s, h3plan.json)"""
import sys, json, os, math, subprocess, shutil, copy
sys.path.insert(0, '/home/claude/ls/p2/mech'); import mech
from mech import mul, T, I6
ROOT = '/home/claude/ls/p2/mech/fig'; OUT = '/home/claude/ls/p2/h3/pkg'; TMP = '/tmp/h3r'
CW, CH = 960, 544; N = 124; FPS = 24; DUR = N / FPS; UPX = 0.30
LD = lambda sid: json.load(open(f'{ROOT}/{sid}/elements.json'))


def take(E, ns, off=0, **style):
    by = {e['n']: e for e in E['elements']}; out = []
    for n in ns:
        e = copy.deepcopy(by[n]); e['n'] = n + off; e['role'] = 'struct'; e['t'] = 0; e['visible'] = True; e['style'].update(style); out.append(e)
    return out


def synth(n, tag, outer, fill='none', stroke='rgb(52, 58, 64)', sw=5):
    return {'n': n, 'tag': tag, 'outer': outer, 'pm': I6, 'm': I6, 'role': 'struct', 't': 0, 'visible': True, 'bbox': [0, 0, 0, 0], 'attrs': {}, 'synthetic': True,
            'style': {'fill': fill, 'stroke': stroke, 'stroke-width': f'{sw}px', 'stroke-dasharray': 'none', 'fill-opacity': '1', 'stroke-opacity': '1', 'stroke-linecap': 'round', 'stroke-linejoin': 'round'}}


STEELF = dict(fill='rgb(200, 205, 214)', stroke='rgb(70, 78, 92)')
def two_stroke():
    A, B = LD('s03_fig'), LD('s04_fig')
    els = (take(A, [10]) + take(B, [14, 15], 100) + take(A, [4, 5, 7, 8]) + take(A, [6, 9]) + take(B, [9], 100, **STEELF, **{'stroke-dasharray': 'none', 'stroke-width': '2px'})
           + take(A, [11, 12, 13]) + take(A, [15]) + take(B, [10], 100, fill='rgb(70, 78, 92)', stroke='rgb(70, 78, 92)') + take(B, [11], 100)
           + take(A, [0]) + take(A, [1], 0, fill='rgb(236, 236, 230)', stroke='rgb(90, 98, 112)'))
    c = {'n': 0, 'piston': 11, 'piston_ids': [11, 12, 13], 'r': 32.0, 'l': 169.0, 'theta0': 180.0, 'Cx': 290.0, 'Cy': 382.0, 'pin_to_crown': 40.0, 'crown0': 205, 'skirt0': 275, 'px': [223, 357],
         'crown_tdc': 141.0, 'crown_bdc': 205.0, 'bore': {'x0': 220.0, 'x1': 360.0, 'top': 70.0, 'bottom': 300.0}, 'chamber': [], 'valves': [],
         'rod': {'id': 15, 'pin': [290.0, 245.0], 'end': [290.0, 414.0]}, 'crank': {'c': [290.0, 382.0], 'r': 32.0, 'pin_id': 111, 'centre_id': 110}}
    P = {11: 'piston', 12: 'piston', 13: 'piston', 15: 'rod', 109: 'crank', 110: 'crank', 111: 'crank', 1: 'valve'}
    groups = [('crankcase', [10, 114, 115], (0, 620)), ('walls_left', [4, 7], (-720, 0)), ('walls_right', [5, 8, 6, 9], (720, 0)), ('crank', [109, 110, 111], (-560, 420)),
              ('rod', [15], (720, 60)), ('piston', [11, 12, 13], (0, -640)), ('head', [0], (0, -640)), ('spark_plug', [1], (0, -640))]
    return {'eng': '2S', 'els': els, 'c': c, 'P': P, 'groups': groups, 'th_key': 180.0, 'turns_run': 2, 'bbox': [176, 20, 248, 430],
            'rigid': [('piston', [11, 12, 13]), ('rod', [15]), ('crankpin', [111])],
            'from': 'scenes 4 and 5 of the original lesson (one drawing shown as two views), merged; every shape is the original', 'added': []}


def four_stroke():
    A = LD('s05_vis')
    case = synth(200, 'path', '<path d="M50,246 L24,246 L24,384 Q24,404 44,404 L196,404 Q216,404 216,384 L216,246 L190,246"/>')
    head = synth(201, 'rect', '<rect x="36" y="40" width="168" height="54" rx="6"/>', fill='rgb(222, 226, 230)', stroke='rgb(73, 80, 87)', sw=3)
    disc = synth(209, 'circle', '<circle cx="120" cy="336" r="44"/>', fill='rgb(200, 205, 214)', stroke='rgb(70, 78, 92)', sw=2)
    rod = synth(215, 'line', '<line x1="120" y1="226" x2="120" y2="380"/>', stroke='rgb(92, 101, 119)', sw=7)
    ctr = synth(210, 'circle', '<circle cx="120" cy="336" r="7"/>', fill='rgb(70, 78, 92)', stroke='rgb(70, 78, 92)', sw=1)
    pin = synth(211, 'circle', '<circle cx="120" cy="380" r="7"/>', fill='rgb(24, 32, 58)', stroke='rgb(24, 32, 58)', sw=1)
    els = [case, head] + take(A, [1, 2]) + [disc] + take(A, [8]) + [rod, ctr, pin] + take(A, [3]) + take(A, [4, 5, 6, 7])
    c = {'n': 0, 'piston': 8, 'piston_ids': [8], 'r': 44.0, 'l': 154.0, 'theta0': 180.0, 'Cx': 120.0, 'Cy': 336.0, 'pin_to_crown': 30.0, 'crown0': 196, 'skirt0': 240, 'px': [55, 185],
         'crown_tdc': 108.0, 'crown_bdc': 196.0, 'bore': {'x0': 50.0, 'x1': 190.0, 'top': 96.0, 'bottom': 246.0}, 'chamber': [], 'valves': [],
         'rod': {'id': 215, 'pin': [120.0, 226.0], 'end': [120.0, 380.0]}, 'crank': {'c': [120.0, 336.0], 'r': 44.0, 'pin_id': 211, 'centre_id': 210}}
    P = {8: 'piston', 215: 'rod', 209: 'crank', 210: 'crank', 211: 'crank', 4: 'valve', 5: 'valve', 6: 'valve', 7: 'valve'}
    groups = [('crankcase', [200], (0, 620)), ('walls_left', [1], (-720, 0)), ('walls_right', [2], (720, 0)), ('crank', [209, 210, 211], (-560, 420)), ('rod', [215], (720, 60)),
              ('piston', [8], (0, -640)), ('head', [201, 3], (0, -640)), ('inlet_valve', [4, 5], (-200, -640)), ('exhaust_valve', [6, 7], (200, -640))]
    # valves as drawn in cell 1: inlet (left) drawn open by 16, exhaust (right) drawn closed
    valves = [{'ids': [4, 5], 'kind': 'inlet', 'open0': True, 'lift': 16.0, 'rng': (0, 180)}, {'ids': [6, 7], 'kind': 'exhaust', 'open0': False, 'lift': 16.0, 'rng': (540, 720)}]
    return {'eng': '4S', 'els': els, 'c': c, 'P': P, 'groups': groups, 'th_key': 90.0, 'turns_run': 2, 'bbox': [20, 34, 200, 374], 'valves': valves,
            'rigid': [('piston', [8]), ('rod', [215]), ('crankpin', [211]), ('inlet_valve', [4, 5]), ('exhaust_valve', [6, 7])],
            'from': 'cell 1 (intake) of scene 6 of the original lesson: walls, head line, two valves, piston are the original shapes',
            'added': ['crank disc, crank centre and crankpin', 'full-length connecting rod (the drawing has a stub; l = 3.5 r assumed)', 'crankcase outline', 'cylinder head block']}


def pose(G, th):
    """figure-frame matrices of the moving shapes at crank angle th (deg after TDC; 4S: 0-720 cycle, intake first)"""
    by = {e['n']: e for e in G['els']}; M = mech.cyl_pose({'clock': None}, G['c'], th, by)
    for v in G.get('valves', []):
        cyc = th % 720; a, b = v['rng']; u = 0.0
        if a <= cyc <= b: u = min(1.0, (cyc - a) / 25.0, (b - cyc) / 25.0)
        u = u * u * (3 - 2 * u); d = v['lift'] * (u - (1.0 if v['open0'] else 0.0))
        for n in v['ids']: M[n] = T(0, d)
    return M


def crop_of(G):
    x, y, w, h = G['bbox']; H = h / 0.86; W = H * CW / CH; return [round(x + w / 2 - W / 2, 3), round(y + h / 2 - H / 2, 3), round(W, 3), round(H, 3)]


def svg(G, M, X, style, px, flat=None):
    K = crop_of(G); W, H = px
    defs = ''.join(f'<linearGradient id="g_{k}" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="{lt}"/><stop offset="1" stop-color="{dk}"/></linearGradient>' for k, (lt, dk) in mech.STEEL.items())
    body = ''
    for e in G['els']:
        if flat is not None and e['n'] not in flat: continue
        part = G['P'].get(e['n'], 'body'); A = mul(X.get(e['n'], I6), M.get(e['n'], I6))
        if flat is not None:
            v = flat[e['n']]; d = mech.DEPTH[part]; x = mech.el_svg(e, 'depth', part, UPX).replace(f'rgb({d},{d},{d})', f'rgb({v},{v},{v})')
        else: x = mech.el_svg(e, style, part, UPX)
        body += f'<g transform="matrix({",".join("%.4f" % q for q in A)})"><g transform="matrix({",".join(str(q) for q in e["pm"])})">{x}</g></g>'
    bg = '#000' if flat is not None else '#fff'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{" ".join(str(q) for q in K)}" preserveAspectRatio="none"><defs>{defs}</defs>'
            f'<rect x="{K[0]}" y="{K[1]}" width="{K[2]}" height="{K[3]}" fill="{bg}"/>{body}</svg>', (W, H))


def back_out(u): u = min(1.0, max(0.0, u)); c1 = 1.20; c3 = c1 + 1; return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2
def asm_offsets(G, t):
    X = {}
    for k, (name, ns, (dx, dy)) in enumerate(G['groups']):
        a = 0.20 + k * G['asm_step']; e = back_out((t - a) / 0.50)
        for n in ns: X[n] = T(dx * (1 - e), dy * (1 - e))
    return X


def mp4(d, out): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{d}/%04d.png', '-c:v', 'libx264', '-crf', '10', '-pix_fmt', 'yuv420p', out], check=True)


def main():
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT); plan = {'canvas': [CW, CH], 'frames': N, 'fps': FPS, 'engines': {}}
    for G in (two_stroke(), four_stroke()):
        eng = G['eng']; K = crop_of(G); c = G['c']; th0 = G['th_key']; G['asm_step'] = 3.3 / len(G['groups'])
        crown = lambda th: (c['Cy'] - mech.pin_h(c['r'], c['l'], th) - c['pin_to_crown'] - K[1]) * CH / K[3]
        # keyframe plate, a second state for first/last-frame clips, rigid-part mask
        th1 = th0 + 180
        jobs = [(f'{eng}_plate', *svg(G, pose(G, th0), {}, 'bold', (CW * 2, CH * 2))), (f'{eng}_plate_b', *svg(G, pose(G, th1), {}, 'bold', (CW * 2, CH * 2))),
                (f'{eng}_plate_small', *svg(G, pose(G, th0), {}, 'bold', (CW, CH)))]
        flat = {n: 60 + 40 * k for k, (g, ns) in enumerate(G['rigid']) for n in ns}
        jobs.append((f'{eng}_gid', *svg(G, pose(G, th0), {}, 'depth', (CW * 2, CH * 2), flat=flat)))
        mech.render(jobs, OUT)
        # run: the crank turns at a steady pace, starting from the keyframe state
        run_th = [th0 + 360 * G['turns_run'] * k / (N - 1) for k in range(N)]
        d = f'{TMP}/{eng}_run'; shutil.rmtree(d, ignore_errors=True); mech.render([(f'{k:04d}', *svg(G, pose(G, th), {}, 'bold', (CW, CH))) for k, th in enumerate(run_th)], d); mp4(d, f'{OUT}/{eng}_run_ctl.mp4')
        # asm: parts fly in one after another and seat; then one slow turn
        t_done = 0.20 + (len(G['groups']) - 1) * G['asm_step'] + 0.50; asm_th = []; d = f'{TMP}/{eng}_asm'; shutil.rmtree(d, ignore_errors=True); js = []
        for k in range(N):
            t = k / FPS; u = max(0.0, (t - t_done - 0.1) / max(1e-6, DUR - t_done - 0.1)); u = u * u * (3 - 2 * u) if u < 1 else 1.0
            th = th0 + 360 * u; asm_th.append(th); js.append((f'{k:04d}', *svg(G, pose(G, th), asm_offsets(G, t), 'bold', (CW, CH))))
        mech.render(js, d); mp4(d, f'{OUT}/{eng}_asm_ctl.mp4')
        px = [(c['px'][0] - K[0]) * CW / K[2], (c['px'][1] - K[0]) * CW / K[2]]
        plan['engines'][eng] = {'from': G['from'], 'added': G['added'], 'K': K, 'th_key': th0, 'th_b': th1, 'piston_x': [round(v, 1) for v in px], 'piston_h': round((c['skirt0'] - c['crown0']) * CH / K[3], 1),
                                'bore_top': round((c['bore']['top'] - K[1]) * CH / K[3], 1), 'crown_tdc': round(crown(0), 1), 'crown_bdc': round(crown(180), 1),
                                'rigid': [{'gid': g, 'level': 60 + 40 * k} for k, (g, ns) in enumerate(G['rigid'])],
                                'run': {'theta': [round(v, 2) for v in run_th], 'crown_y': [round(crown(v), 2) for v in run_th]},
                                'asm': {'theta': [round(v, 2) for v in asm_th], 'crown_y': [round(crown(v), 2) for v in asm_th], 't_done': round(t_done, 3),
                                        'order': [{'part': g, 'at': round(0.20 + k * G['asm_step'], 2)} for k, (g, ns, o) in enumerate(G['groups'])]}}
        print(eng, 'K', K, 'crown tdc/bdc px', plan['engines'][eng]['crown_tdc'], plan['engines'][eng]['crown_bdc'], 'asm done', round(t_done, 2))
    json.dump(plan, open(f'{OUT}/h3plan.json', 'w'), indent=1)
    print(sorted(os.listdir(OUT)), sum(os.path.getsize(f'{OUT}/{f}') for f in os.listdir(OUT)) // 1024, 'KB')


if __name__ == '__main__':
    main()
