"""Screenshot a built lesson's stage at absolute or scene-relative times. usage: shots.py lesson.html outdir "3:2,6.06,7;5:6,12" [--w 800]"""
import sys, os
from playwright.sync_api import sync_playwright
html, out, spec = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1600, 'height': 900})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.on('console', lambda m: errs.append(m.text[:200]) if 'lesson_skin' in m.text else None)
    pg.goto('file://' + os.path.abspath(html) + '?render'); pg.wait_for_timeout(1500); T = pg.evaluate('window.__T')
    for part in spec.split(';'):
        i, ts = part.split(':'); i = int(i)
        for t in ts.split(','):
            pg.evaluate(f'window.__frame({T[i] + float(t)})'); pg.wait_for_timeout(120)
            (pg.query_selector('#stage') or pg.query_selector('.stage')).screenshot(path=f'{out}/s{i:02d}_{float(t):06.2f}.png')
    print('errors:', errs[:5]); b.close()
