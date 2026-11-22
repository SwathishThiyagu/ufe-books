"""One comparison video per section-A scene: original | 1a | 1b | 2 | 3a | 3b, every panel captured from a built lesson page
with __frame(t), so labels, cues and timing are the real ones; the narration is the lesson's own audio for that scene.
usage: compare.py [scene index ...]   -> out/compare/<sid>_compare.mp4"""
import json, os, sys, subprocess, shutil, textwrap
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
HERE = '/home/claude/ls/p2/bake'; OUT = f'{HERE}/out'; FPS = 12
PAGES = [('original', '/home/claude/ls/L2.html', 'Original'), ('1a', f'{OUT}/m1a/m1a.html', '1a  still → 3D mesh → orbit'), ('1b', f'{OUT}/m1b/m1b.html', '1b  3D-look image → image-to-video'),
         ('2', f'{OUT}/m2/m2.html', '2  flat still → image-to-video'), ('3a', f'{OUT}/m3a/m3a.html', '3a  original SVG moved by the recipe'), ('3b', f'{OUT}/m3b/m3b.html', '3b  recipe motion → Wan VACE')]
CH = json.load(open(f'{OUT}/checks.json')); PLAN = json.load(open(f'{HERE}/pod/plan.json'))
SC = [s for s in PLAN['scenes'] if s['section'] == 'A']
want = [int(a) for a in sys.argv[1:] if not a.startswith('--')]
def font(sz, bold=False):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
F1, F2, F3 = font(19, True), font(15), font(24, True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for s in SC:
        if want and s['i'] not in want: continue
        sid, i = s['sid'], s['i']; d = f'/tmp/cmp/{sid}'; T0 = T1 = None; n = 0
        if '--recompose' not in sys.argv: shutil.rmtree(d, ignore_errors=True)
        RE = '--recompose' in sys.argv and os.path.isdir(f'{d}/3b')
        if RE: shutil.rmtree(f'{d}/out', ignore_errors=True)
        for m, html, label in PAGES:
            if RE and m != 'original': n = len(os.listdir(f'{d}/{m}')); continue
            os.makedirs(f'{d}/{m}', exist_ok=True)
            pg = b.new_page(viewport={'width': 1600, 'height': 900}, device_scale_factor=.4)
            pg.goto('file://' + html + '?render'); pg.wait_for_timeout(1500); T = pg.evaluate('window.__T'); TOT = pg.evaluate('window.__TOTAL')
            T0, T1 = T[i], (T[i + 1] if i + 1 < len(T) else TOT); n = int((T1 - T0) * FPS)
            st = pg.query_selector('#stage') or pg.query_selector('.stage')
            for k in range(n):
                pg.evaluate(f'window.__frame({T0 + k / FPS + 1e-3})')
                if k == 0: pg.wait_for_timeout(250)
                st.screenshot(path=f'{d}/{m}/{k:05d}.jpg', type='jpeg', quality=88)
            pg.close()
        # captions
        caps = []
        for m, html, label in PAGES:
            if m == 'original': caps.append((label, None, 'the lesson as it is')); continue
            c = CH.get(m, {}).get(sid, {}); ok = c.get('ok'); why = c.get('why') or c.get('note') or ''
            caps.append((label, ok, why))
        W, PH, CAPH, HEAD = 640, 360, 62, 50; os.makedirs(f'{d}/out', exist_ok=True); os.makedirs(f'{OUT}/compare', exist_ok=True)
        base = Image.new('RGB', (W * 3, HEAD + 2 * (PH + CAPH)), (18, 22, 34)); dr = ImageDraw.Draw(base)
        title = json.load(open(f'/home/claude/ls/p2/mech/fig/{sid}/elements.json')).get('title') or sid
        dr.text((16, 11), f'Scene {i + 1}: {title}   ·   same narration and cue timing in every panel', font=F3, fill=(240, 242, 248))
        for q, (label, ok, why) in enumerate(caps):
            x, y = (q % 3) * W, HEAD + (q // 3) * (PH + CAPH) + PH
            dr.rectangle([x, y, x + W - 1, y + CAPH - 1], fill=(28, 34, 52)); dr.text((x + 10, y + 6), label, font=F1, fill=(255, 255, 255))
            if ok is not None:
                tag = 'PASS' if ok else 'FAILED'; col = (38, 150, 90) if ok else (200, 54, 54); tw = dr.textlength(tag, font=F1)
                dr.rectangle([x + W - tw - 22, y + 4, x + W - 6, y + 30], fill=col); dr.text((x + W - tw - 14, y + 6), tag, font=F1, fill=(255, 255, 255))
            line = textwrap.shorten(why, width=84, placeholder='…') if why else ''
            dr.text((x + 10, y + 36), line, font=F2, fill=(190, 198, 216))
        for k in range(n):
            fr = base.copy()
            for q, (m, html, label) in enumerate(PAGES):
                im = Image.open(f'{d}/{m}/{k:05d}.jpg').convert('RGB').resize((W, PH)); fr.paste(im, ((q % 3) * W, HEAD + (q // 3) * (PH + CAPH)))
            fr.save(f'{d}/out/{k:05d}.jpg', quality=90)
        mp3 = '/home/claude/ls/ex/me-ic-u1-L2_four-stroke-two-stroke-si-and-ci_v5.mp3'; out = f'{OUT}/compare/{sid}_compare.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{d}/out/%05d.jpg', '-ss', f'{T0:.3f}', '-t', f'{n / FPS:.3f}', '-i', mp3,
                        '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'aac', '-b:a', '128k', '-shortest', out], check=True)
        print(sid, n, 'frames ->', out, os.path.getsize(out) // 1024, 'KB', flush=True)
    b.close()
