"""Screenshot tool for the agent: see the lesson's scenes as they render.
usage: python3 /workspace/os/tools/shot.py <lesson.html> [scene numbers...]      (no numbers = every scene)
Saves /workspace/os/shots/Lnn.png (1600x900, the stage near the end of each scene) and /workspace/os/shots/sheet.png (all of them small).
Open a PNG with the file viewer to look at it."""
import sys, os, json
from playwright.sync_api import sync_playwright
from PIL import Image
f = os.path.abspath(sys.argv[1]); want = [int(a) for a in sys.argv[2:]]; out = '/workspace/os/shots'; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1600, 'height': 900}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto('file://' + f + '?render'); pg.wait_for_timeout(1500)
    st = pg.evaluate('() => window.EPISODE_DATA.scenes.map(s => s.start)')
    tot = pg.evaluate('() => { const w = window.EPISODE_DATA.scenes.at(-1).words || []; return w.length ? w.at(-1)[1] + 1 : 0; }')
    en = st[1:] + [max(tot, st[-1] + 5)]; done = []
    for i, (a, z) in enumerate(zip(st, en)):
        if want and i not in want: continue
        pg.evaluate('t => window.__frame(t)', a + (z - a) * 0.92); pg.wait_for_timeout(150)
        p_ = f'{out}/L{i:02d}.png'; pg.locator('#stage').screenshot(path=p_); done.append(p_)
    b.close()
if done:
    W, H, C = 400, 225, 4; sh = Image.new('RGB', (W * C, H * ((len(done) + C - 1) // C)), 'white')
    for k, p_ in enumerate(done): sh.paste(Image.open(p_).convert('RGB').resize((W, H)), ((k % C) * W, (k // C) * H))
    sh.save(f'{out}/sheet.png')
print(json.dumps({'scenes': len(st), 'saved': done, 'sheet': f'{out}/sheet.png', 'page_errors': errs}))
