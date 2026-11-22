"""bake-off: write report.md from the checks, builds, recipes, VLM notes and the pod log. usage: report.py <pod $ total> <pod minutes>"""
import json, os, sys, glob
sys.path.insert(0, '/home/claude/ls/p2/mech')
OUT = '/home/claude/ls/p2/bake/out'; RES = '/home/claude/ls/p2/res'; ROOT = '/home/claude/ls/p2/mech/fig'; RATE = 0.61
CH = json.load(open(f'{OUT}/checks.json')); BL = json.load(open(f'{OUT}/builds.json')); PLAN = json.load(open('/home/claude/ls/p2/bake/pod/plan.json'))
LOG = [json.loads(l) for l in open(f'{RES}/log.jsonl')]; ST = json.load(open(f'{RES}/stills.json'))
OCR = json.load(open(f'{RES}/ocr2.json')) if os.path.exists(f'{RES}/ocr2.json') else {'stills': {}, 'clips': {}, 'plate': {}}
M3A = json.load(open(f'{OUT}/motion_3a.json'))
A = [s for s in PLAN['scenes'] if s['section'] == 'A']; B = [s for s in PLAN['scenes'] if s['section'] == 'B']
NAME = {'s03_fig': 'scene 4, two-stroke near BDC', 's04_fig': 'scene 5, crankcase pump', 's05_vis': 'scene 6, four strokes (4 cells)', 's19_vis': 'scene 20, answer 1 (two-stroke)', 's23_vis': 'scene 24, answer 3 (two-stroke)',
        's12_vis': 'scene 13, spark or squeeze', 's16_wv': 'scene 17, trap (wrong side)', 's16_rv': 'scene 17, trap (right side)'}
ML = {'1a': '1a mesh orbit', '1b': '1b 3D-look → I2V', '2': '2 flat → I2V', '3a': '3a SVG recipe', '3b': '3b recipe → VACE'}
usd = lambda s: f'${s * RATE / 3600:.3f}'
def drawn(sid, m):      # letters the video model drew (OCR with the plate as control)
    pre = {'1a': f'{sid}_m1a', '1b': f'{sid}_m1b', '2': f'{sid}_m2', '3b': f'{sid}_m3b'}.get(m)
    import re
    return sum(1 for k, v in OCR['clips'].items() if pre and k.startswith(pre) for t in v['all'] if len(re.sub('[^A-Za-z0-9]', '', t)) >= 2)
L = []; W = L.append
W('# lesson_skin bake-off: report\n')
W(f'Lesson: `me-ic-u1-L2_four-stroke-two-stroke-si-and-ci.html` (the original; no `_v2`/`_v3` used anywhere). Pod: 1× A40 48 GB at $0.61/hr, {sys.argv[2]} min, **${sys.argv[1]} in total** (budget $8).\n')
W('__SUMMARY__\n')
W('## 1. Section A: every method on every four-stroke and two-stroke scene\n')
W('GPU seconds are ComfyUI\'s own execution time for that scene\'s jobs (both tries where two ran); $ = seconds × $0.61/hr. MB = added to the lesson page by that scene.\n')
W('| scene | method | result | what went wrong | GPU s | $ | MB |\n|---|---|---|---|---|---|---|')
for s in A:
    sid = s['sid']
    for m in ('1a', '1b', '2', '3a', '3b'):
        c = CH[m][sid]; why = (c.get('why') or '').replace('|', '/'); d = drawn(sid, m)
        if d: why = (why + '; ' if why else '') + f'{d} word(s) read in the frames'
        mb = c.get('mb', 0)
        if m == '3a' and c.get('ok'): e3 = M3A.get(f"{s['i']}:{s['key']}", {}); mb = (len(e3.get('css', '')) + len(json.dumps(e3.get('wraps', [])))) / 1e6
        note = c.get('note', '') if c.get('ok') else ''
        W(f"| {NAME[sid]} | {ML[m]} | {'PASS' if c.get('ok') else '**FAILED**'} | {why or note or '—'} | {c.get('gpu_s', 0):.0f} | {usd(c.get('gpu_s', 0))} | {mb:.2f} |")
W('\n### The numbers behind the verdicts\n')
W('| scene | method | detail |\n|---|---|---|')
for s in A:
    sid = s['sid']
    for m in ('1a', '1b', '2', '3b'):
        c = CH[m][sid]; d = ''
        if m == '1a' and 'tried' in c: d = '; '.join(f"{t['model']}: edge IoU {t['edge_iou']}, silhouette IoU {t['silhouette_iou']}, depth/width {t['thickness_ratio']}, {t['gpu_s']:.0f} s" for t in c['tried']) + f"; used {c.get('model')}; orbit {c['orbit'][0]}–{c['orbit'][1]} s; {c.get('labels_delayed')} labels wait for the settle"
        if m in ('1b', '2') and c.get('segments'):
            sg = c['segments']; cw = [x['crown_within_3px'] for x in sg if 'crown_within_3px' in x]
            d = f"{len(sg)} clips; end-state SSIM {min(x['end_ssim'] for x in sg):.2f}–{max(x['end_ssim'] for x in sg):.2f}; outline kept {min(x['outline_kept_last'] for x in sg):.2f} at worst"
            if cw: d += f"; piston within 3 px of the recipe in {min(cw) * 100:.0f}–{max(cw) * 100:.0f} % of frames (median error up to {max(x.get('crown_err_px_median', 0) for x in sg)} px)"
            if m == '1b': d += f"; view kept {c.get('view_recall')}" + (f"; {c['labels']}" if c.get('labels') else '; labels shown')
        if m == '3b' and c.get('clips'):
            d = '; '.join(f"{x['clip']} ({x.get('control')} control): piston within 3 px in {x.get('crown_within_3px', 0) * 100:.0f} % of frames (median {x.get('crown_err_px_median')} px, max {x.get('crown_err_px_max')} px), look kept {x.get('look_kept')}, unlike the recipe picture {str(round(x['unlike_recipe_picture'][0] * 100, 1)) + ' %' if x.get('unlike_recipe_picture') else 'not measured'}, seam {x.get('seam_jump_ratio')}×, outline kept {x.get('outline_kept')}" for x in c['clips'] if 'frames' in x)
        if d: W(f'| {NAME[sid]} | {ML[m]} | {d} |')
W('\n## 2. The real test: mechanism figures animated automatically from the originals\n')
rows = []; okn = 0
for sid in ['s03_fig', 's04_fig', 's05_vis', 's19_vis', 's23_vis', 's12_vis', 's16_wv', 's16_rv']:
    R = json.load(open(f'{ROOT}/{sid}/recipe.json')); ok = R['status'] == 'ok'; okn += ok
    c = (R.get('cylinders') or [{}])[0]
    geo = f"r {c.get('r')}, l {c.get('l')}, drawn at {c.get('theta0')}° ({c.get('stroke_source', '—')})" if c.get('r') else '—'
    rows.append(f"| {NAME[sid]} | {len(R.get('cylinders', []))} | {'animates' if ok else '**needs a hand-built rig**'} | {geo} | {'; '.join(R['reasons'] + R.get('flags', []) + [f for x in R.get('cylinders', []) for f in x.get('flags', [])]) or '—'} |")
W(f'**{okn} of 8 figures with a piston animate automatically** (3 of the 5 two-stroke and four-stroke scenes). The split step worked on all 8 (every shape with its id, box, fill and matrix); the failures are all in the drawings themselves.\n')
W('| figure | cylinders | result | measured from the drawing | reasons and flags |\n|---|---|---|---|---|'); L.extend(rows)
W('\n### Port timing: as drawn against as narrated\n')
for sid in ['s03_fig', 's19_vis']:
    R = json.load(open(f'{ROOT}/{sid}/recipe.json'))
    for c in R.get('cylinders', []):
        for p in c.get('ports', []):
            W(f"- {NAME[sid]}, {p['side']} wall port (top edge y {p['y_top']}, {p.get('label') or 'no label'}): " + (f"opens {p['open_deg_before_bdc']}° before BDC as drawn" if p.get('open_deg_before_bdc') is not None else p.get('note', '')))
W('__PORTS__\n')
W('### The clock\n')
for sid in ['s03_fig', 's04_fig', 's05_vis']:
    R = json.load(open(f'{ROOT}/{sid}/recipe.json')); ck = R['clock']
    W(f"- {NAME[sid]}: " + (f"period {ck['P']} s; {ck['fit']}" if ck['mode'] == 'loop' else 'each cell plays its own stroke on its cue: ' + ', '.join(f"{z['stroke']} {z['t0']}–{round(z['t0'] + z['dur'], 2)} s" for z in ck['cells'])))
W('\n### What the local VLM proposed (Qwen2.5-VL-7B-Instruct, Apache-2.0)\n')
W('__VLM__\n')
W('## 3. Section B: flows as masked image-to-video\n')
W('| scene | result | what went wrong | fluid motion px/frame | fluid colour dE | GPU s | $ | MB |\n|---|---|---|---|---|---|---|---|')
for s in B:
    c = CH['3a'][s['sid']]; W(f"| {NAME[s['sid']]} | {'PASS' if c.get('ok') else '**FAILED**'} | {c.get('why') or '—'} | {c.get('flow_px_per_frame', '—')} | {c.get('fluid_dE', '—')} | {c.get('gpu_s', 0):.0f} | {usd(c.get('gpu_s', 0))} | {c.get('mb', 0):.2f} |")
W('\nCharts (scenes 10 and 12) are never restyled. There is no whole-object figure in this lesson, so no 3D orbit in section B.\n')
W('## 4. The stills (phase 1)\n')
W('| figure | variant | outline kept | words drawn | empty space clean | leader ends on a part | colour dE before lock | result |\n|---|---|---|---|---|---|---|---|')
for s in A + B:
    sid = s['sid']; c = CH['st'].get(sid) or CH['3a'][sid]; r = c.get('still') or ST[sid]['runs'].get(ST[sid].get('pick'), {}); o = OCR['stills'].get(f'{sid}_F', {})
    le = r.get('leader_ends', ['—', '—'])
    W(f"| {NAME[sid]} | {ST[sid].get('pick')} | {r.get('recall')} | {len(r.get('words', [])) if 'words' in r else '—'} | {r.get('bg_clean')} | {le[0] - le[1] if isinstance(le[0], int) else '—'}/{le[0]} | {r.get('colour_dE', '—')} | {'PASS' if c.get('still_ok') else '**FAILED**'} |")
W('\n## 5. The three lessons\n')
W('| lesson | per scene | MB added | sheet check |\n|---|---|---|---|')
for n in ('m1', 'm2', 'm3', 'v5'):
    b = BL['lesson_' + n]; W(f"| `{os.path.basename(b['file'])}` | {'; '.join(f'{NAME[k].split(chr(44))[0]}: {v}' for k, v in b['choice'].items())} | {b['mb_added']} | {' / '.join(b['sheet'])} |")
W('\nMethod pages built for the comparison (every section-A scene forced into one method, passing or not): ' + ', '.join(f"{m}: +{BL['page_' + m]['mb_added']} MB" for m in ('1a', '1b', '2', '3a', '3b')) + '.\n')
W('## 6. Pod time by step\n')
kinds = {}
for l in LOG: kinds.setdefault(l['kind'], [0, 0]); kinds[l['kind']][0] += 1; kinds[l['kind']][1] += l.get('secs') or 0
W('| step | jobs | GPU s | $ |\n|---|---|---|---|')
for k, (n, s_) in kinds.items(): W(f'| {k} | {n} | {s_:.0f} | {usd(s_)} |')
W(f"| **all jobs** | {len(LOG)} | {sum(l.get('secs') or 0 for l in LOG):.0f} | {usd(sum(l.get('secs') or 0 for l in LOG))} |")
W('\n__TAIL__\n')
open(f'{OUT}/report.md', 'w').write('\n'.join(L)); print('report.md', len(L), 'lines')
