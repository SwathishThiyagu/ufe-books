"""lane 3 step 3: the clock, the pose function and everything rendered from them.
One pose function serves every method: for a scene-local time t it gives each moving ORIGINAL element an affine matrix in
the figure's own frame (slider-crank law for piston, rod and crankpin; lift for valves; the chamber's gas stretches with it).
  mech.py clock  <fig root> <sid>                      -> recipe.json gains 'clock' (period, phase, events, per-cell strokes)
  mech.py css    <fig root> <sid>                      -> motion3a.json: @keyframes + which source elements to wrap (method 3a)
  mech.py render <fig root> <sid> <out dir> --times a,b,c [--style plate|bold|depth|parts] [--w 1024]
"""
import json, math, os, sys, re
from recipe import pin_h, ends

I6 = [1, 0, 0, 1, 0, 0]
def mul(A, B): return [A[0]*B[0]+A[2]*B[1], A[1]*B[0]+A[3]*B[1], A[0]*B[2]+A[2]*B[3], A[1]*B[2]+A[3]*B[3], A[0]*B[4]+A[2]*B[5]+A[4], A[1]*B[4]+A[3]*B[5]+A[5]]
def inv(A):
    d = A[0]*A[3]-A[1]*A[2]; a, b, c, e = A[3]/d, -A[1]/d, -A[2]/d, A[0]/d
    return [a, b, c, e, -(a*A[4]+c*A[5]), -(b*A[4]+e*A[5])]
def T(x, y): return [1, 0, 0, 1, x, y]
def Rm(deg): t = math.radians(deg); return [math.cos(t), math.sin(t), -math.sin(t), math.cos(t), 0, 0]
def about(M, x, y): return mul(T(x, y), mul(M, T(-x, -y)))
def LD(root, sid, f): return json.load(open(f'{root}/{sid}/{f}'))


def crossing(e, x, y0, y1):
    """does a line or a path cross the wall x between y0 and y1 (a flow arrow drawn through a port)?"""
    if e['tag'] == 'line': pts = list(ends(e))
    elif e['tag'] == 'path':
        n = [float(v) for v in re.findall(r'-?\d+\.?\d*', e['attrs'].get('d', ''))]; m = e['m']
        pts = [(m[0]*n[i]+m[2]*n[i+1]+m[4], m[1]*n[i]+m[3]*n[i+1]+m[5]) for i in range(0, len(n) - 1, 2)]
    else: return False
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        if (xa - x) * (xb - x) < 0:
            yy = ya + (yb - ya) * (x - xa) / (xb - xa)
            if y0 - 2 <= yy <= y1 + 2: return True
    return False


def clock(root, sid):
    R, E = LD(root, sid, 'recipe.json'), LD(root, sid, 'elements.json'); by = {e['n']: e for e in E['elements']}
    if R['status'] != 'ok': return R
    ck = {'mode': R['mode'], 'scene_start': E['start'], 'scene_len': round(E['end'] - E['start'], 3)}
    if R['mode'] == 'strokes':
        cells = []; order = ['intake', 'compression', 'power', 'exhaust']
        rev = sorted(set(by[c['piston']].get('t') or 0 for c in R['cylinders']))
        for c in R['cylinders']:
            t0 = by[c['piston']].get('t') or 0; nxt = [t for t in rev if t > t0 + .1]; gap = (nxt[0] if nxt else ck['scene_len']) - t0
            k = order.index(c['stroke_name'])
            cells.append({'cyl': c['n'], 'stroke': c['stroke_name'], 't0': round(t0, 3), 'dur': round(max(1.2, min(2.2, gap - .3)), 3), 'th_a': 180.0 * k, 'th_b': 180.0 * (k + 1)})
        ck['cells'] = cells
    else:
        c = R['cylinders'][0]; ev = []
        for p in c['ports']:
            if p.get('open_deg_after_tdc') is None: continue
            hit = [e for e in E['elements'] if e.get('role') in ('arrow', 'tint', 'glow') and crossing(e, p['x'], p['y_top'], p['y_bot'])]
            if hit:
                t = min(e.get('t') or 0 for e in hit)
                name = next((x.get('text') for x in E['elements'] if x['tag'] == 'text' and abs((x.get('t') or 0) - t) < .01), None)
                p['label'] = name; p['cue_t'] = round(t, 3); ev.append((t, p['open_deg_after_tdc'], name))
        ev.sort()
        if len(ev) >= 2:
            (t1, a1, n1), (t2, a2, n2) = ev[0], ev[1]; best = None
            for n in range(0, 4):
                P = (t2 - t1) / (n + ((a2 - a1) % 360) / 360)
                if 3 <= P <= 5 and (best is None or abs(P - 4) < abs(best - 4)): best = P
            if best: ck.update(P=round(best, 4), th_at0=round((a1 - 360 * t1 / best) % 360, 3), fit=f"'{n1}' opens on its cue at {t1:.2f} s and '{n2}' on its cue at {t2:.2f} s")
        if 'P' not in ck and ev:
            t1, a1, n1 = ev[0]; ck.update(P=4.0, th_at0=round((a1 - 360 * t1 / 4.0) % 360, 3), fit=f"'{n1}' opens on its cue at {t1:.2f} s; period 4 s by default")
        if 'P' not in ck:      # no port event in this view: carry on the clock of the scene before it when that is the same drawing
            prev = None
            for d in sorted(os.listdir(root)):
                f = f'{root}/{d}/recipe.json'
                if d != sid and os.path.exists(f):
                    Q = json.load(open(f))
                    if Q.get('clock', {}).get('P') and Q['cylinders'] and abs(Q['cylinders'][0]['r'] - c['r']) < .01 and abs(Q['cylinders'][0]['l'] - c['l']) < .01: prev = Q
            if prev:
                off = E['start'] - prev['clock']['scene_start']; P = prev['clock']['P']
                ck.update(P=P, th_at0=round((prev['clock']['th_at0'] + 360 * off / P) % 360, 3), fit=f"carries on the clock of {prev['id']} (same engine), so the cut between the scenes is seamless")
            else:
                t0 = min(e.get('t') or 0 for e in E['elements'] if e['n'] == c['piston']); ck.update(P=4.0, th_at0=round((c['theta0'] - 360 * t0 / 4.0) % 360, 3), fit='no port event: starts from the drawn position, period 4 s')
        ck['events'] = [{'t': round(t, 3), 'theta': a, 'label': n} for t, a, n in ev]
    R['clock'] = ck; json.dump(R, open(f'{root}/{sid}/recipe.json', 'w'), indent=1); return R


def cyl_theta(R, c, t):
    ck = R['clock']
    if ck['mode'] == 'strokes':
        z = next(q for q in ck['cells'] if q['cyl'] == c['n']); u = min(1, max(0, (t - z['t0']) / z['dur']))
        return z['th_a'] + (z['th_b'] - z['th_a']) * u
    return ck['th_at0'] + 360 * t / ck['P']


def cyl_pose(R, c, th, by):
    """matrices (figure frame) for the elements of one cylinder at crank angle th (deg after TDC; 0..720 for four-stroke cells)"""
    M = {}; r, l = c['r'], c['l']; pin = lambda a: c['Cy'] - pin_h(r, l, a); dy = pin(th) - pin(c['theta0'])
    for n in c['piston_ids']: M[n] = T(0, dy)
    if c.get('rod'):
        if c.get('crank'):
            C = c['crank']['c']; p0, e0 = c['rod']['pin'], c['rod']['end']
            q = (C[0] + r * math.sin(math.radians(th)), C[1] - r * math.cos(math.radians(th))); p1 = (p0[0], p0[1] + dy)
            a0 = math.degrees(math.atan2(e0[1] - p0[1], e0[0] - p0[0])); a1 = math.degrees(math.atan2(q[1] - p1[1], q[0] - p1[0]))
            M[c['rod']['id']] = mul(T(p1[0], p1[1]), mul(Rm(a1 - a0), T(-p0[0], -p0[1])))
            if c['crank'].get('pin_id') is not None: M[c['crank']['pin_id']] = about(Rm(th - c['theta0']), C[0], C[1])
        else: M[c['rod']['id']] = T(0, dy)
    crown = c['crown0'] + dy
    for n in c['chamber']:
        ya = by[n]['bbox'][1]; s = max(.02, (crown - ya) / max(1e-6, c['crown0'] - ya)); M[n] = [1, 0, 0, s, 0, ya * (1 - s)]
    for v in c['valves']:
        if not v['lift']: continue
        cyc = th % 720; rng = (0, 180) if v['kind'] == 'inlet' else (540, 720)
        u = 0.0
        if rng[0] <= cyc <= rng[1]: u = min(1, (cyc - rng[0]) / 22) if v['open0'] or cyc < rng[1] - 22 else max(0, (rng[1] - cyc) / 22)
        d = v['lift'] * (u - (1.0 if v['open0'] else 0.0))
        for n in (v['head'], v['stem']):
            if n is not None: M[n] = T(0, d)
    return M


def pose(R, E, t):
    by = {e['n']: e for e in E['elements']}; M = {}
    for c in R['cylinders']: M.update(cyl_pose(R, c, cyl_theta(R, c, t), by))
    return M


def css3a(root, sid):
    """method 3a: the original elements moved by CSS on the scene timeline. One @keyframes per (cylinder, kind, parent frame)."""
    R, E = LD(root, sid, 'recipe.json'), LD(root, sid, 'elements.json'); by = {e['n']: e for e in E['elements']}
    ck = R['clock']; kf = {}; wraps = []; f3 = lambda v: ('%.3f' % v).rstrip('0').rstrip('.')
    def local(n, A): pm = by[n]['pm']; L = mul(inv(pm), mul(A, pm)); return 'matrix(' + ','.join(f3(v) for v in L) + ')'
    for c in R['cylinders']:
        if ck['mode'] == 'strokes':
            z = next(q for q in ck['cells'] if q['cyl'] == c['n']); N = 30; ths = [z['th_a'] + (z['th_b'] - z['th_a']) * i / N for i in range(N + 1)]
            timing = f"{z['dur']}s linear {z['t0']}s both"
        else:
            N = 72; ths = [360 * i / N for i in range(N + 1)]
            timing = f"{ck['P']}s linear {round(-ck['th_at0'] / 360 * ck['P'], 4)}s infinite both"
        frames = [cyl_pose(R, c, th, by) for th in ths]
        for n in frames[0]:
            body = ''.join(f"{f3(100 * i / N)}%{{transform:{local(n, fr[n])}}}" for i, fr in enumerate(frames))
            name = kf.setdefault(body, f"mk{R['i']}_{len(kf)}")
            e = by[n]; w = {'n': n, 'style': f"animation:{name} {timing}"}
            if e.get('item') is not None: w['item'] = e['item']
            else: w['sub'] = e.get('sub'); w['nth'] = e.get('nth'); w['tag'] = e['tag']
            wraps.append(w)
    css = ''.join(f"@keyframes {name}{{{body}}}" for body, name in kf.items())
    out = {'id': sid, 'i': R['i'], 'key': R['key'], 'css': css, 'wraps': wraps}
    json.dump(out, open(f'{root}/{sid}/motion3a.json', 'w')); return out


# ---------- standalone renders of the figure at any time (plates for the stills, control frames, depth, part masks) ----------
STEEL = {'body': ('#8d96a6', '#5a6373'), 'piston': ('#c9cfd8', '#6d7684'), 'rod': ('#7a8494', '#4a5262'), 'crank': ('#9aa3b2', '#5a6373'), 'valve': ('#737d8c', '#454d5b')}
DEPTH = {'body': 95, 'crank': 150, 'rod': 190, 'valve': 170, 'piston': 235}


def part_of(R):
    P = {}
    for c in (R.get('cylinders') or []):
        for n in c.get('piston_ids', []): P[n] = 'piston'
        if c.get('rod'): P[c['rod']['id']] = 'rod'
        if c.get('crank') and c['crank'].get('pin_id') is not None: P[c['crank']['pin_id']] = 'crank'
        for v in c.get('valves', []):
            for n in (v['head'], v['stem']):
                if n is not None: P[n] = 'valve'
    return P


def sat(col):
    """chroma 0..1: dark ink is not a meaning colour, orange or blue is"""
    m = re.match(r'rgba?\(([^)]+)\)', col or '');
    if not m: return 0
    v = [float(x) for x in m.group(1).split(',')[:3]]; return (max(v) - min(v)) / 255 * 1.6


def groups_of(R):
    """rigid groups: [(gid, [element n...])]; each moves as one piece"""
    G = []
    for c in (R.get('cylinders') or []):
        G.append((f"c{c['n']}_piston", list(c.get('piston_ids', []))))
        if c.get('rod'): G.append((f"c{c['n']}_rod", [c['rod']['id']]))
        if c.get('crank') and c['crank'].get('pin_id') is not None: G.append((f"c{c['n']}_crankpin", [c['crank']['pin_id']]))
        for k, v in enumerate(c.get('valves', [])):
            if v.get('lift'): G.append((f"c{c['n']}_valve{k}", [n for n in (v['head'], v['stem']) if n is not None]))
    return G


def el_svg(e, style, part, upx):
    """one element as SVG text, restyled: plate = as drawn; bold = thick solid machined parts; depth = flat grey by part; parts = flat id colour"""
    o = e['outer']; o = re.sub(r'\s(style|class|visibility|marker-end|marker-start)="[^"]*"', '', o)
    st = e['style']; fill, stroke = st['fill'], st['stroke']; swv = float(str(st['stroke-width']).replace('px', '') or 0)
    closed = fill not in ('none', 'rgba(0, 0, 0, 0)') and e['tag'] != 'line'
    mf = re.match(r'rgba?\(([^)]+)\)', fill or ''); lum = sum(float(x) for x in mf.group(1).split(',')[:3]) / 765 if mf else 0
    if style == 'bold' and closed and stroke in ('none', 'rgba(0, 0, 0, 0)') and lum > .85: style = 'plate'      # a pale wash marks a space (the crankcase volume), not a part
    if style == 'plate':
        css = f"fill:{fill};stroke:{stroke};stroke-width:{swv};fill-opacity:{st['fill-opacity']};stroke-opacity:{st['stroke-opacity']};stroke-linecap:{st['stroke-linecap']};stroke-linejoin:{st['stroke-linejoin']}"
        if st['stroke-dasharray'] not in ('none', ''): css += f";stroke-dasharray:{st['stroke-dasharray']}"
    elif style == 'bold':
        lt, dk = STEEL[part]; keepc = sat(stroke) > .45 or (closed and sat(fill) > .45)     # meaning colours stay (spark plug orange and the like)
        w = max(swv * 3.0, 13 * upx)
        if closed:
            f = fill if keepc and sat(fill) > .2 else f"url(#g_{part})"
            css = f"fill:{f};stroke:{stroke if keepc else dk};stroke-width:{max(swv * 1.6, 4.5 * upx):.2f};stroke-linejoin:round"
        else:
            css = f"fill:none;stroke:{stroke if keepc else lt};stroke-width:{w:.2f};stroke-linecap:round;stroke-linejoin:round"
    else:
        v = DEPTH[part] if style == 'depth' else {'body': 60, 'piston': 250, 'rod': 190, 'crank': 150, 'valve': 110}[part]; col = f'rgb({v},{v},{v})'
        w = max(swv * 3.0, 13 * upx)
        css = (f"fill:{col};stroke:{col};stroke-width:{max(swv * 1.6, 4.5 * upx):.2f}" if closed else f"fill:none;stroke:{col};stroke-width:{w:.2f};stroke-linecap:round;stroke-linejoin:round")
    o = re.sub(r'^<(\w+)', lambda m: f'<{m.group(1)} style="{css}"', o)
    hl = ''
    if style == 'bold' and not closed and not (sat(stroke) > .45):      # a soft highlight down the middle of every wall and pipe
        hl = re.sub(r'style="[^"]*"', f'style="fill:none;stroke:#eef1f6;stroke-opacity:.55;stroke-width:{max(swv * 3.0, 13 * upx) * .28:.2f};stroke-linecap:round"', o, count=1)
    return o + hl


def svg_at(R, E, t, style='plate', px=(1024, 0), only=None, hide_before=True, crop=None, flat=None, extra=(), posed=True):
    """crop: [x,y,w,h] in frame units (fills the output exactly); flat: {element n: grey 0..255} draws those elements flat on black
    (masks); extra: overlay roles drawn as they are (the fluids of the flow scenes); posed False = the drawn state"""
    vb = crop or E['vb']; W = px[0]; H = px[1] or round(W * vb[3] / vb[2]); upx = vb[2] / W     # frame units per output pixel
    P = part_of(R) if (R and R.get('status') == 'ok') else {}; M = pose(R, E, t) if (posed and R and R.get('status') == 'ok' and R.get('clock')) else {}
    defs = ''.join(f'<linearGradient id="g_{k}" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="{lt}"/><stop offset="1" stop-color="{dk}"/></linearGradient>' for k, (lt, dk) in STEEL.items())
    body = ''
    for e in E['elements']:
        isx = e.get('role') in extra
        if e.get('role') != 'struct' and not (e['n'] in P) and not isx: continue
        if e['tag'] == 'text' or not e.get('visible', True): continue
        if flat is not None and e['n'] not in flat: continue
        part = P.get(e['n'], 'body')
        if only and part not in only: continue
        if hide_before and t is not None and (e.get('t') or 0) > t + 1e-6: continue
        A = M.get(e['n'], I6)
        if flat is not None:
            v = flat[e['n']]; x = el_svg(e, 'depth', part, upx).replace(f'rgb({DEPTH[part]},{DEPTH[part]},{DEPTH[part]})', f'rgb({v},{v},{v})')
        elif isx and e['n'] not in P: x = el_svg(e, 'plate', part, upx)
        else: x = el_svg(e, style, part, upx)
        body += f'<g transform="matrix({",".join("%.4f" % v for v in A)})"><g transform="matrix({",".join(str(v) for v in e["pm"])})">{x}</g></g>'
    bg = '#000' if (style in ('depth', 'parts') or flat is not None) else '#fff'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{" ".join(str(v) for v in vb)}" preserveAspectRatio="none" shape-rendering="{'crispEdges' if flat is not None else 'auto'}"><defs>{defs}</defs><rect x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}" fill="{bg}"/>{body}</svg>', (W, H)


def render(jobs, outdir):
    """jobs: [(name, svg text, (W,H))] -> PNG files, one Chromium page"""
    from playwright.sync_api import sync_playwright
    os.makedirs(outdir, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1600, 'height': 1200}, device_scale_factor=1)
        for name, svg, (W, H) in jobs:
            pg.set_viewport_size({'width': W, 'height': H}); pg.set_content(f'<body style="margin:0">{svg}</body>')
            pg.screenshot(path=f'{outdir}/{name}.png', clip={'x': 0, 'y': 0, 'width': W, 'height': H})
        b.close()


if __name__ == '__main__':
    cmd, root, sid = sys.argv[1:4]
    if cmd == 'clock':
        R = clock(root, sid); print(sid, json.dumps(R.get('clock'))[:700])
    elif cmd == 'css':
        o = css3a(root, sid); print(sid, len(o['css']), 'chars of keyframes,', len(o['wraps']), 'elements wrapped')
    elif cmd == 'render':
        out = sys.argv[4]; a = sys.argv; ts = [float(x) for x in a[a.index('--times') + 1].split(',')]
        style = a[a.index('--style') + 1] if '--style' in a else 'plate'; W = int(a[a.index('--w') + 1]) if '--w' in a else 1024
        R, E = LD(root, sid, 'recipe.json'), LD(root, sid, 'elements.json')
        render([(f'{sid}_{style}_{t:06.2f}', *svg_at(R, E, t, style, (W, 0))) for t in ts], out)
