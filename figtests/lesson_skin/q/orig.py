"""Inputs for the ComfyUI restyle: the ORIGINAL lesson figures only, as the lesson draws them, with the text hidden.
Nothing is added: every shape is the figure's own (roles struct, arrow, tint). usage: python3 orig.py -> qpkg/<scene>.png (1664x928)"""
import sys, json, os
sys.path.insert(0, '/home/claude/ls/p2/mech'); import mech
ROOT = '/home/claude/ls/p2/mech/fig'; OUT = '/home/claude/ls/p2/q/qpkg'; W, H = 1664, 928
jobs = []
for sid in ('s03_fig', 's04_fig', 's05_vis'):
    E = json.load(open(f'{ROOT}/{sid}/elements.json')); use = [e for e in E['elements'] if e['role'] in ('struct', 'arrow', 'tint') and e['visible']]
    bb = [e['bbox'] for e in use if e['bbox'][2] + e['bbox'][3] > 0]; x = min(b[0] for b in bb) - 14; y = min(b[1] for b in bb) - 14
    w = max(b[0] + b[2] for b in bb) + 14 - x; h = max(b[1] + b[3] for b in bb) + 14 - y                       # fit the figure's own shapes, proportions kept
    s = min(W * 0.92 / w, H * 0.92 / h); tx, ty = (W - w * s) / 2 - x * s, (H - h * s) / 2 - y * s
    st = lambda e: ';'.join(f'{k}:{v}' for k, v in e['style'].items() if k in ('fill', 'stroke', 'stroke-width', 'stroke-dasharray', 'fill-opacity', 'stroke-opacity', 'stroke-linecap', 'stroke-linejoin', 'opacity'))
    body = ''.join(f'<g transform="matrix({",".join(str(v) for v in e["pm"])})" style="{st(e)}">{e["outer"]}</g>' for e in use)
    jobs.append((sid, f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/><g transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})">{body}</g></svg>', (W, H)))
    print(sid, E['title'], 'vb', E['vb'], 'shapes', body.count('<g '))
mech.render(jobs, OUT); open(f'{OUT}/../qpkg.txt', 'w').write('\n'.join(f'{j[0]}.png' for j in jobs) + '\n'); print(sorted(os.listdir(OUT)))
