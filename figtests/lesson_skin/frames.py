"""Render chosen scenes of a built lesson at given fractions of their length. usage: frames.py lesson.html outdir scene,scene,... [--at .97,.5]"""
import sys, os
from playwright.sync_api import sync_playwright
html, out, scenes = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(',')]
ats = [float(x) for x in sys.argv[sys.argv.index('--at') + 1].split(',')] if '--at' in sys.argv else [.97]
os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1600, 'height': 900})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if 'lesson_skin' in m.text else None)
    pg.goto('file://' + os.path.abspath(html) + '?render'); pg.wait_for_timeout(1200)
    T = pg.evaluate('window.__T'); TOT = pg.evaluate('window.__TOTAL')
    for i in scenes:
        t0, t1 = T[i], (T[i + 1] if i + 1 < len(T) else TOT)
        for a in ats:
            pg.evaluate(f'window.__frame({t0 + (t1 - t0) * a})'); pg.wait_for_timeout(250)
            el = pg.query_selector('#stage') or pg.query_selector('.stage')
            el.screenshot(path=os.path.join(out, f'L{i:02d}_{int(a * 100)}.png'))
    print('errors:', errs)
    b.close()
