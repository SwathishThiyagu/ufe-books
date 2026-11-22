"""After assemble.py: build the five method pages (for the comparison), then the three deliverable lessons.
_m1 takes 1a or 1b per section-A scene, _m2 takes 2, _m3 takes 3a or 3b: the first that PASSES its checks; a scene whose method
fails keeps the restyled still + reveals + ambient light if the still passed, else the original drawing. Section B: still + masked
flow where the flow passed, still only where it did not. usage: finalize.py [pages] [lessons]"""
import json, os, sys, shutil
import build
OUT = '/home/claude/ls/p2/bake/out'; PLAN = json.load(open('/home/claude/ls/p2/bake/pod/plan.json'))
CH = json.load(open(f'{OUT}/checks.json')); M = {m: json.load(open(f'{OUT}/motion_{m}.json')) for m in ('st', '1a', '1b', '2', '3a', '3b')}
key = lambda s: f"{s['i']}:{s['key']}"; A = [s for s in PLAN['scenes'] if s['section'] == 'A']; B = [s for s in PLAN['scenes'] if s['section'] == 'B']
BASE = 'me-ic-u1-L2_four-stroke-two-stroke-si-and-ci'
def imgs_of(ent): return [p['img'] for p in ent.get('pieces', [])] + [l['img'] for l in ent.get('layers', [])]
def combo(order):
    out = {}; img = {}; choice = {}
    def take(m, k):
        out[k] = M[m][k]
        for n in imgs_of(M[m][k]): img[n] = M[m]['__img'][n]
    for s in A:
        sid, k = s['sid'], key(s); pick = next((m for m in order if CH[m][sid].get('ok') and k in M[m]), None)
        if pick is None and CH['st'][sid].get('ok'): pick = 'st'
        choice[sid] = pick or 'original'
        if pick: take(pick, k)
    for s in B:
        sid, k = s['sid'], key(s); c = CH['3a'][sid]
        if c.get('ok'): take('3a', k); choice[sid] = 'still + masked flow'
        elif c.get('still_ok'):
            e = {x: v for x, v in M['3a'][k].items() if x not in ('layers', 'wraps')}; out[k] = e
            for n in imgs_of(e): img[n] = M['3a']['__img'][n]
            choice[sid] = 'still (flow failed: ' + str(c.get('why')) + ')'
        else: choice[sid] = 'original'
    out['__img'] = img; return out, choice
R = json.load(open(f'{OUT}/builds.json')) if os.path.exists(f'{OUT}/builds.json') else {}
if 'pages' in sys.argv or len(sys.argv) == 1:
    h = build.build({}, 'm0'); R['base_bytes'] = os.path.getsize(h)
    for m in ('1a', '1b', '2', '3a', '3b'):
        h = build.build(M[m], 'm' + m); R['page_' + m] = {'bytes': os.path.getsize(h), 'mb_added': round((os.path.getsize(h) - R['base_bytes']) / 1e6, 2)}
if 'lessons' in sys.argv or len(sys.argv) == 1:
    for name, order in (('m1', ['1a', '1b']), ('m2', ['2']), ('m3', ['3a', '3b']), ('v5', [])):
        mo, choice = combo(order); nm = f'{BASE}_{name}'; h = build.build(mo, nm, sheet=True)
        log = open(f'{OUT}/{nm}/sheet.log').read().strip().splitlines()
        R['lesson_' + name] = {'file': h, 'bytes': os.path.getsize(h), 'mb_added': round((os.path.getsize(h) - R['base_bytes']) / 1e6, 2), 'choice': choice,
                               'sheet': [l.strip()[:200] for l in log if 'page errors' in l or 'play-through' in l]}
        print(name, R['lesson_' + name]['mb_added'], 'MB added', choice, R['lesson_' + name]['sheet'])
json.dump(R, open(f'{OUT}/builds.json', 'w'), indent=1)
