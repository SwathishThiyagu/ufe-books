"""lane 3 step 2: the motion recipe of one original figure, measured from the drawing itself and checked.
usage: recipe.py <fig root> <scene id> [--proposal vlm.json]      (fig root holds <id>/elements.json from split.js)
A proposal (from the local VLM, or the built-in geometric proposer) only says WHICH elements are the piston, rod, crank
circle, walls, valves. Every number (crank centre, radius, rod length, port edges, stroke) is measured here from those
elements, and the checks decide: the rod must reach from pin to crankpin; the piston must stay inside the bore over a turn.
Writes <fig root>/<id>/recipe.json  (status ok | fail, reasons, flags, per-cylinder geometry, ports with opening angles, clock)."""
import json, math, os, sys, glob, re

TOL = 3.0


def load(root, sid): return json.load(open(f'{root}/{sid}/elements.json'))


def ends(e):
    a, m = e['attrs'], e['m']; f = lambda x, y: (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])
    return f(float(a['x1']), float(a['y1'])), f(float(a['x2']), float(a['y2']))


def sw(e): return float(str(e['style']['stroke-width']).replace('px', '') or 0) * abs(e['m'][0])


def inside(b, r, pad=1.0): return b[0] >= r[0] - pad and b[1] >= r[1] - pad and b[0] + b[2] <= r[0] + r[2] + pad and b[1] + b[3] <= r[1] + r[3] + pad


def propose(E):
    """geometric proposer: a piston is a rect flanked by two vertical wall lines; returns the same schema the VLM is asked for"""
    els = [e for e in E['elements'] if e.get('visible', True) and e.get('role') != 'gone']
    vl = []
    for e in els:
        if e['tag'] == 'line' and e.get('role') not in ('text', 'leader'):
            (x1, y1), (x2, y2) = ends(e)
            if abs(x1 - x2) < 1.5 and abs(y1 - y2) >= 30: vl.append((e, x1, min(y1, y2), max(y1, y2)))
    cyls = []
    for r in els:
        if r['tag'] != 'rect' or r.get('role') != 'struct': continue
        x, y, w, h = r['bbox']
        if w < 40 or h < 20: continue
        pad = max(8, .08 * w)
        L = [v for v in vl if x - pad <= v[1] <= x + 1 and v[3] > y - 4 * h and v[2] < y + 4 * h]
        Rr = [v for v in vl if x + w - 1 <= v[1] <= x + w + pad and v[3] > y - 4 * h and v[2] < y + 4 * h]
        if not L or not Rr: continue
        lx, rx = max(v[1] for v in L), min(v[1] for v in Rr)
        def chain(x0):      # the wall segments of THIS cylinder: collinear pieces chained across port gaps, not the next cell's wall
            S = sorted([v for v in vl if abs(v[1] - x0) < 1.5], key=lambda v: v[2]); g = [v for v in S if v[3] > y - h and v[2] < y + 2 * h][:1]
            if not g: g = S[:1]
            grew = True
            while grew:
                grew = False
                for v in S:
                    if v in g: continue
                    lo, hi = min(q[2] for q in g), max(q[3] for q in g)
                    if (0 <= lo - v[3] < .45 * (rx - lx)) or (0 <= v[2] - hi < .45 * (rx - lx)) or (v[2] < hi and v[3] > lo): g.append(v); grew = True
            return g
        L = chain(lx); Rr = chain(rx)
        parts = [e['n'] for e in els if e is not r and e['tag'] in ('line', 'text', 'rect', 'path') and inside(e['bbox'], r['bbox'])]
        rod = None
        for e in els:
            if e['tag'] != 'line' or e.get('role') in ('text', 'leader') or e['n'] in parts: continue
            p, q = ends(e); top, bot = (p, q) if p[1] < q[1] else (q, p)
            if x <= top[0] <= x + w and y - 2 <= top[1] <= y + h + 2 and bot[1] > y + h + 10 and (rod is None or sw(e) > sw(rod)): rod = e
        cc = cp = cd = None
        if rod:
            p, q = ends(rod); bot = p if p[1] > q[1] else q
            for e in els:
                if e['tag'] == 'circle' and e['bbox'][2] >= 24 and e['style']['fill'] in ('none', 'rgba(0, 0, 0, 0)'):
                    c = (e['bbox'][0] + e['bbox'][2] / 2, e['bbox'][1] + e['bbox'][3] / 2)
                    if abs(c[0] - bot[0]) < e['bbox'][2] / 2 + 4 and c[1] > y + h: cc = e
            if cc:
                c = (cc['bbox'][0] + cc['bbox'][2] / 2, cc['bbox'][1] + cc['bbox'][3] / 2); rr = cc['bbox'][2] / 2
                for e in els:
                    if e['tag'] == 'circle' and e is not cc and e['bbox'][2] <= 16:
                        d = math.hypot(e['bbox'][0] + e['bbox'][2] / 2 - c[0], e['bbox'][1] + e['bbox'][3] / 2 - c[1])
                        if d < 2.5: cd = e
                        elif abs(d - rr) < 2.5: cp = e
        top = min(v[2] for v in L + Rr)
        valves = []
        for e in els:      # a valve head: a small filled path near the head line, with a vertical stem line ending on it
            if e['tag'] == 'path' and e.get('role') == 'struct' and 16 <= e['bbox'][2] <= 44 and 4 <= e['bbox'][3] <= 14 and lx < e['bbox'][0] and e['bbox'][0] + e['bbox'][2] < rx and top - 14 <= e['bbox'][1] <= top + 34:
                cxv = e['bbox'][0] + e['bbox'][2] / 2
                stem = [v for v in vl if abs(v[1] - cxv) < 2 and abs(v[3] - e['bbox'][1]) < 8 and v[0]['n'] not in parts and (not rod or v[0] is not rod)]
                valves.append({'head': e['n'], 'stem': stem[0][0]['n'] if stem else None})
        valves.sort(key=lambda v: next(e for e in els if e['n'] == v['head'])['bbox'][0])
        chamber = [e['n'] for e in els if e.get('role') in ('tint', 'glow') and e['tag'] in ('rect', 'path') and e['bbox'][0] >= lx - 1 and e['bbox'][0] + e['bbox'][2] <= rx + 1
                   and e['bbox'][1] >= top - 2 and e['bbox'][1] + e['bbox'][3] <= y + 4 and e['style']['fill'] not in ('none',)]
        # a stroke name near the cylinder (the nearest label among the four stroke words)
        stroke = None; best = 1e9
        for e in els:
            if e['tag'] == 'text':
                m = re.match(r'\s*(intake|compression|power|exhaust)\s*$', e.get('text') or '', re.I)
                if m:
                    d = math.hypot(e['bbox'][0] + e['bbox'][2] / 2 - (lx + rx) / 2, e['bbox'][1] - top)
                    if d < best and d < 2.2 * (rx - lx): best, stroke = d, m.group(1).lower()
        cyls.append({'piston': r['n'], 'piston_parts': parts, 'walls_left': [v[0]['n'] for v in L], 'walls_right': [v[0]['n'] for v in Rr], 'rod': rod['n'] if rod else None,
                     'crank_circle': cc['n'] if cc else None, 'crankpin': cp['n'] if cp else None, 'crank_centre': cd['n'] if cd else None,
                     'valves': valves, 'chamber': chamber, 'stroke': stroke})
    return {'source': 'geometric proposer', 'cylinders': cyls}


def pin_h(r, l, th): t = math.radians(th); return r * math.cos(t) + math.sqrt(max(l * l - (r * math.sin(t)) ** 2, 0))


def measure(E, prop, root=None):
    by = {e['n']: e for e in E['elements']}
    out = {'id': E['id'], 'i': E['i'], 'key': E['key'], 'vb': E['vb'], 'proposal': prop.get('source'), 'cylinders': [], 'status': 'ok', 'reasons': [], 'flags': []}
    if not prop.get('cylinders'):
        out['status'] = 'fail'; out['reasons'].append('no piston found between two bore walls'); return out
    for ci, c in enumerate(prop['cylinders']):
        try:
            pr = by[c['piston']]; x, y, w, h = pr['bbox']
            segs = {}
            for side in ('left', 'right'):
                s = []
                for n in c['walls_' + side]:
                    p, q = ends(by[n]); s.append((min(p[1], q[1]), max(p[1], q[1]), p[0]))
                segs[side] = sorted(s)
            lx, rx = segs['left'][0][2], segs['right'][0][2]
            top = min(s[0] for s in segs['left'] + segs['right']); bottom = max(s[1] for s in segs['left'] + segs['right'])
            ports = []
            for side in ('left', 'right'):
                for a, b in zip(segs[side], segs[side][1:]):
                    if b[0] - a[1] > 8: ports.append({'side': side, 'x': lx if side == 'left' else rx, 'y_top': a[1], 'y_bot': b[0]})
            cy = {'n': ci, 'piston': c['piston'], 'piston_ids': [c['piston']] + list(c.get('piston_parts') or []), 'walls': c['walls_left'] + c['walls_right'], 'bore': {'x0': lx, 'x1': rx, 'top': top, 'bottom': bottom},
                  'crown0': y, 'skirt0': y + h, 'px': [x, x + w], 'ports': ports, 'stroke_name': c.get('stroke'), 'chamber': list(c.get('chamber') or []), 'valves': [], 'checks': {}, 'flags': []}
            rod = by.get(c.get('rod')) if c.get('rod') is not None else None
            if rod:
                p, q = ends(rod); pt, pb = (p, q) if p[1] < q[1] else (q, p)
                cy['rod'] = {'id': rod['n'], 'pin': [round(v, 3) for v in pt], 'end': [round(v, 3) for v in pb]}
            cc = by.get(c.get('crank_circle')) if c.get('crank_circle') is not None else None
            if cc is None and rod and root:      # the same drawing in a sibling figure may carry the crank (e.g. the lower half of the same engine)
                for f in sorted(glob.glob(f'{root}/*/elements.json')):
                    S = json.load(open(f))
                    if S['id'] == E['id'] or S.get('key') != E.get('key'): continue
                    same = [e for e in S['elements'] if e['tag'] == 'line' and e['attrs'] == rod['attrs']]
                    circ = [e for e in S['elements'] if e['tag'] == 'circle' and e['bbox'][2] >= 24 and e['style']['fill'] in ('none', 'rgba(0, 0, 0, 0)')]
                    if same and circ:
                        cc = circ[0]; cy['flags'].append(f"crank circle taken from the sibling figure {S['id']} (same drawing, same rod line)"); break
            if cc and rod:
                C = (cc['bbox'][0] + cc['bbox'][2] / 2, cc['bbox'][1] + cc['bbox'][3] / 2); r = cc['bbox'][2] / 2
                e_ = cy['rod']['end']; d = math.hypot(e_[0] - C[0], e_[1] - C[1])
                cy['crank'] = {'c': [round(C[0], 3), round(C[1], 3)], 'r': round(r, 3), 'circle': cc['n'] if cc['n'] in by and by[cc['n']] is cc else None,
                               'pin_id': c.get('crankpin'), 'centre_id': c.get('crank_centre')}
                cy['checks']['rod_reach'] = {'ok': abs(d - r) <= TOL, 'rod_end_to_crank_circle': round(abs(d - r), 2)}
                if abs(d - r) > TOL:
                    out['status'] = 'fail'; out['reasons'].append(f"cylinder {ci}: the drawn rod ends {abs(d - r):.0f} units from the crank circle (rod end {e_}, circle centre {cy['crank']['c']}, r {r:.0f}): the rod does not reach the crankpin")
                cy['r'] = r; cy['l'] = round(math.hypot(e_[0] - cy['rod']['pin'][0], e_[1] - cy['rod']['pin'][1]), 3); cy['Cy'] = C[1]; cy['Cx'] = C[0]
                cy['theta0'] = round(math.degrees(math.atan2(e_[0] - C[0], C[1] - e_[1])) % 360, 2); cy['stroke_source'] = 'crank circle and rod, as drawn'
            if top <= E['vb'][1] + 8 and root:
                cy['flags'].append('the bore runs out of the top of this view')
                for f in sorted(glob.glob(f'{root}/*/elements.json')):
                    S = json.load(open(f))
                    if S['id'] == E['id']: continue
                    same = [e for e in S['elements'] if e['tag'] == 'rect' and e['attrs'] == pr['attrs']]
                    if same:
                        P2 = measure(S, propose(S), None)
                        if P2['cylinders']:
                            cy['bore']['top'] = top = P2['cylinders'][0]['bore']['top']; cy['flags'].append(f"bore top taken from the sibling figure {S['id']} (same piston)"); break
            cy['_rel'] = y - top; out['cylinders'].append(cy)
            for k, v in enumerate(c.get('valves') or []):
                hd = by[v['head']]; cy['valves'].append({'head': v['head'], 'stem': v.get('stem'), 'x': hd['bbox'][0] + hd['bbox'][2] / 2, 'y': hd['bbox'][1], 'side': 'left' if k == 0 else 'right'})
        except Exception as ex:
            out['status'] = 'fail'; out['reasons'].append(f'cylinder {ci}: proposal does not fit the drawing ({type(ex).__name__}: {ex})')
    cs = out['cylinders']
    # no crank drawn: the stroke can still be measured when sibling cylinders show the piston at both ends of its travel
    nc = [c for c in cs if 'r' not in c]
    if nc and out['status'] == 'ok':
        rel = sorted(set(round(c['_rel'], 1) for c in nc))
        if len(nc) >= 2 and rel[-1] - rel[0] > 10:
            r = (rel[-1] - rel[0]) / 2
            for c in nc:
                c['r'] = r; c['l'] = round(3.5 * r, 3); c['theta0'] = 0.0 if abs(c['_rel'] - rel[0]) < 1 else 180.0
                c['Cx'] = (c['px'][0] + c['px'][1]) / 2
                pin0 = c['rod']['pin'][1] if c.get('rod') else c['crown0'] + 30
                c['pin0'] = pin0; c['Cy'] = pin0 + pin_h(r, c['l'], c['theta0']); c['stroke_source'] = 'sibling cylinders drawn at both ends of the stroke'
                c['checks']['rod_reach'] = {'ok': None, 'note': 'no crank drawn: nothing for the rod to reach; the rod stub moves with the piston'}
            out['flags'].append('no crank is drawn: stroke measured from the cells; rod length not drawn, l = 3.5 r assumed for the slider-crank law; the rod stub translates with the piston')
        else:
            out['status'] = 'fail'; out['reasons'].append('no crank is drawn and the piston is shown at one position only: the stroke cannot be measured from the drawing')
    for c in cs:
        c.pop('_rel', None)
        if 'r' not in c: continue
        r, l, th0 = c['r'], c['l'], c['theta0']
        if c.get('rod') and 'pin0' not in c: c['pin0'] = c['rod']['pin'][1]
        c['pin_to_crown'] = round(c['pin0'] - c['crown0'], 3)
        crown = lambda th, c=c: c['Cy'] - pin_h(c['r'], c['l'], th) - c['pin_to_crown']
        c['crown_tdc'], c['crown_bdc'] = round(crown(0), 2), round(crown(180), 2)
        okb = crown(0) >= c['bore']['top'] - 0.5 and c['px'][0] >= c['bore']['x0'] - 0.5 and c['px'][1] <= c['bore']['x1'] + 0.5 and crown(0) < c['bore']['bottom']
        c['checks']['in_bore'] = {'ok': bool(okb), 'crown_tdc': c['crown_tdc'], 'bore_top': c['bore']['top'], 'crown_bdc': c['crown_bdc'], 'bore_bottom': c['bore']['bottom']}
        if not okb: out['status'] = 'fail'; out['reasons'].append(f"cylinder {c['n']}: the piston leaves the bore (crown at TDC {c['crown_tdc']}, bore top {c['bore']['top']})")
        for p in c['ports']:            # opening angle of the port's top edge on the downstroke
            if p['y_top'] >= c['skirt0'] + (crown(180) - c['crown0']) and p['y_top'] > crown(180) + (c['skirt0'] - c['crown0']) - 1:
                p['open_deg_after_tdc'] = None; p['note'] = 'below the piston skirt: the piston crown never controls this port'; continue
            if crown(0) > p['y_top']: p['open_deg_after_tdc'] = None; p['note'] = 'never covered: the crown at TDC is still below the port top edge'; continue
            if crown(180) < p['y_top']: p['open_deg_after_tdc'] = None; p['note'] = 'never uncovered'; continue
            lo, hi = 0.0, 180.0
            for _ in range(40):
                mid = (lo + hi) / 2
                if crown(mid) < p['y_top']: lo = mid
                else: hi = mid
            p['open_deg_after_tdc'] = round(lo, 1); p['open_deg_before_bdc'] = round(180 - lo, 1)
    # valves: lift and which side is the inlet, from the cells themselves
    vs = [(c, v) for c in cs for v in c['valves']]
    if vs:
        ys = sorted(set(round(v['y'] - c['bore']['top'], 1) for c, v in vs)); closed = ys[0]; lift = ys[-1] - ys[0] if len(ys) > 1 else 0
        for c, v in vs: v['open0'] = (v['y'] - c['bore']['top'] - closed) > 2; v['lift'] = lift
        side_in = next((v['side'] for c, v in vs if v['open0'] and c.get('stroke_name') == 'intake'), 'left')
        for c, v in vs: v['kind'] = 'inlet' if v['side'] == side_in else 'exhaust'
        if lift == 0: out['flags'].append('valves found but never drawn open: lift unknown, valves stay still')
    out['mode'] = 'strokes' if cs and all(c.get('stroke_name') for c in cs) else 'loop'
    return out


def hybrid(E, vlm):
    """the VLM names the piston, rod and crank circle; the geometry code supplies walls, rings, valves. Returns (proposal, notes):
    every role the VLM got wrong against the drawing is noted and replaced by the geometric one."""
    geo = propose(E); by = {e['n']: e for e in E['elements']}; notes = []; cyls = []; used = set()
    gp = {c['piston']: c for c in geo['cylinders']}
    for k, v in enumerate(vlm.get('cylinders') or []):
        pid = v.get('piston')
        if pid not in gp:
            what = f"{by[pid]['tag']} \"{by[pid].get('text') or ''}\"".strip() if pid in by else 'an id that is not in the figure'
            notes.append({'cyl': k, 'role': 'piston', 'vlm': pid, 'ok': False, 'why': f'the VLM named shape {pid} ({what}); no piston fits between two bore walls there'}); continue
        if pid in used: continue
        used.add(pid); c = dict(gp[pid]); notes.append({'cyl': k, 'role': 'piston', 'vlm': pid, 'ok': True})
        for role in ('rod', 'crank_circle'):
            if role == 'crank_circle' and c.get(role) is None and v.get(role) is None: continue
            okr = v.get(role) == c.get(role); notes.append({'cyl': k, 'role': role, 'vlm': v.get(role), 'geometry': c.get(role), 'ok': okr})
        if v.get('stroke') != c.get('stroke'): notes.append({'cyl': k, 'role': 'stroke', 'vlm': v.get('stroke'), 'geometry': c.get('stroke'), 'ok': False})
        cyls.append(c)
    missed = [c for c in geo['cylinders'] if c['piston'] not in used]
    for c in missed: notes.append({'cyl': None, 'role': 'piston', 'vlm': None, 'geometry': c['piston'], 'ok': False, 'why': 'a cylinder the VLM did not list'}); cyls.append(c)
    return {'source': (vlm.get('source') or 'VLM') + ' + geometry', 'cylinders': cyls}, notes


if __name__ == '__main__':
    root, sid = sys.argv[1], sys.argv[2]
    E = load(root, sid)
    notes = None
    if '--hybrid' in sys.argv: prop, notes = hybrid(E, json.load(open(sys.argv[sys.argv.index('--hybrid') + 1])))
    else: prop = json.load(open(sys.argv[sys.argv.index('--proposal') + 1])) if '--proposal' in sys.argv else propose(E)
    R = measure(E, prop, root)
    if notes is not None: R['vlm_notes'] = notes
    json.dump(R, open(f'{root}/{sid}/recipe.json', 'w'), indent=1)
    json.dump(prop, open(f'{root}/{sid}/proposal_{"vlm" if "--proposal" in sys.argv else "geo"}.json', 'w'), indent=1)
    print(sid, R['status'], '|', len(R['cylinders']), 'cyl |', R.get('mode'), '|', '; '.join(R['reasons'] + R['flags'])[:300])
    for c in R['cylinders']:
        print('   cyl', c['n'], 'r', c.get('r'), 'l', c.get('l'), 'theta0', c.get('theta0'), 'stroke', c.get('stroke_name'), 'crown tdc/bdc', c.get('crown_tdc'), c.get('crown_bdc'),
              'ports', [(p['side'], p['y_top'], p.get('open_deg_before_bdc'), p.get('note', '')[:22]) for p in c['ports']], 'valves', [(v['kind'], v['open0'], v['lift']) for v in c['valves']], 'rod', bool(c.get('rod')))
