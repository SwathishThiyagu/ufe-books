"""Stroke package for the H3 test, built locally from the ORIGINAL figure shapes (same engines as h3plan.py):
one plate (still pose) and one control video per stroke. 4S: intake, compression, power, exhaust. 2S: up, down.
usage: python3 h3strokes.py  -> pkg2/ (plates, control mp4s, strokes.json)"""
import sys, os, json, shutil
sys.path.insert(0, '/home/claude/ls/p2/h3'); import h3plan as HP
from h3plan import mech, pose, svg, mp4, crop_of, CW, CH, N, TMP
OUT2 = '/home/claude/ls/p2/h3/pkg2'
STROKES = {'4S': [('intake', 0, 180, 105), ('compression', 180, 360, 290), ('power', 360, 540, 405), ('exhaust', 540, 720, 630)],
           '2S': [('up', 180, 360, 335), ('down', 360, 540, 508)]}
shutil.rmtree(OUT2, ignore_errors=True); os.makedirs(OUT2); plan = {}
for G in (HP.two_stroke(), HP.four_stroke()):
    e = G['eng']; K = crop_of(G); c = G['c']; plan[e] = {}
    crown = lambda th: (c['Cy'] - mech.pin_h(c['r'], c['l'], th) - c['pin_to_crown'] - K[1]) * CH / K[3]
    for name, a, b, still in STROKES[e]:
        mech.render([(f'{e}_{name}_plate', *svg(G, pose(G, still), {}, 'bold', (CW * 2, CH * 2)))], OUT2)
        th = [a + (b - a) * k / (N - 1) for k in range(N)]; d = f'{TMP}/{e}_{name}'; shutil.rmtree(d, ignore_errors=True)
        mech.render([(f'{k:04d}', *svg(G, pose(G, t), {}, 'bold', (CW, CH))) for k, t in enumerate(th)], d); mp4(d, f'{OUT2}/{e}_{name}_ctl.mp4')
        plan[e][name] = {'from': a, 'to': b, 'still': still, 'crown_still': round(crown(still), 1), 'theta': [round(v, 2) for v in th], 'crown_y': [round(crown(v), 2) for v in th]}
        print(e, name, a, b, 'still', still, 'crown', plan[e][name]['crown_still'])
json.dump(plan, open(f'{OUT2}/strokes.json', 'w'), indent=1)
print(sorted(os.listdir(OUT2)), sum(os.path.getsize(f'{OUT2}/{f}') for f in os.listdir(OUT2)) // 1024, 'KB')
