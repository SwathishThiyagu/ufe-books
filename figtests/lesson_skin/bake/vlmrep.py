"""score the VLM's proposals against the drawing: per figure and role. usage: vlmrep.py -> out/vlm_report.json + a markdown table on stdout"""
import json, os, sys, subprocess, shutil
sys.path.insert(0, '/home/claude/ls/p2/mech'); import recipe
ROOT = '/home/claude/ls/p2/mech/fig'; RES = '/home/claude/ls/p2/res'; SIDS = ['s03_fig', 's04_fig', 's05_vis', 's19_vis', 's23_vis', 's12_vis', 's16_wv', 's16_rv']
out = {}; rows = []
for ask in ('vlm', 'vlm2'):
    for sid in SIDS:
        f = f'{RES}/{ask}/{sid}.json'
        if not os.path.exists(f): continue
        V = json.load(open(f)); E = recipe.load(ROOT, sid); G = recipe.propose(E)
        full = recipe.measure(E, V, ROOT) if ask == 'vlm' else None
        prop, notes = recipe.hybrid(E, V); R = recipe.measure(E, prop, ROOT); geoR = json.load(open(f'{ROOT}/{sid}/recipe.json'))
        pis = [n for n in notes if n['role'] == 'piston']; rod = [n for n in notes if n['role'] == 'rod']; cr = [n for n in notes if n['role'] == 'crank_circle']; st = [n for n in notes if n['role'] == 'stroke']
        ncyl = len(G['cylinders'])
        o = {'cylinders': ncyl, 'vlm_cylinders': len(V.get('cylinders') or []), 'piston_right': sum(n['ok'] for n in pis), 'rod_right': sum(n['ok'] for n in rod), 'rod_asked': len(rod),
             'crank_right': sum(n['ok'] for n in cr), 'crank_asked': len(cr), 'stroke_wrong': len(st), 'secs': V.get('secs'), 'parsed': V.get('parsed'),
             'full_proposal_passes_checks': (full['status'] == 'ok') if full else None, 'full_fail': (full['reasons'][:1] if full else None),
             'with_geometry': R['status'], 'same_as_geometry_only': R['status'] == geoR['status'], 'notes': [n for n in notes if not n['ok']]}
        out.setdefault(ask, {})[sid] = o
        rows.append(f"| {ask} | {sid} | {o['vlm_cylinders']}/{ncyl} | {o['piston_right']}/{ncyl} | {o['rod_right']}/{o['rod_asked']} | {o['crank_right']}/{o['crank_asked']} | {'yes' if o['full_proposal_passes_checks'] else ('no' if full else '—')} | {o['with_geometry']} | {o['secs']} |")
json.dump(out, open('/home/claude/ls/p2/bake/out/vlm_report.json', 'w'), indent=1)
print('| ask | figure | cylinders found | piston right | rod right | crank circle right | full proposal passes the checks | VLM roles + geometry | s |\n|---|---|---|---|---|---|---|---|---|'); print('\n'.join(rows))
