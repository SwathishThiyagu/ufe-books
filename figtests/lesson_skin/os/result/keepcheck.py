"""Did the upgrade keep the narration, timings and on-screen text exactly? usage: python3 keepcheck.py original.html new.html
1. audio and the word-timing data (EPISODE_DATA) byte-identical;
2. each scene's narration (say) and cue phrases identical (read from the running page's SC);
3. the visible text on the stage at 6 moments of every scene identical (rendered with ?render and __frame(t))."""
import sys, re, json, asyncio, hashlib
from playwright.async_api import async_playwright

def parts(path):
    s = open(path, encoding='utf-8').read()
    audio = re.search(r'data:audio/mpeg;base64,([A-Za-z0-9+/=]+)', s); ep = re.search(r'window\.EPISODE_DATA=(\{.*?\});\s*\n?</script>', s, re.S)
    return hashlib.md5(audio.group(1).encode()).hexdigest() if audio else None, ep.group(1) if ep else None

JS = r'''() => { const out = {say: [], cues: []};
  try { for (const sc of SC) { out.say.push(sc.say || ''); out.cues.push(JSON.stringify(sc.cues || {})); } } catch (e) { out.err = String(e); }
  return out; }'''
TXT = r'''() => { const st = document.getElementById('stage'); const seen = [];
  for (const e of st.querySelectorAll('text, tspan, div, span, p, h1, h2, h3, li')) {
    if (e.children.length && e.tagName !== 'text') continue;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    let o = 1, x = e; while (x && x !== st) { const v = parseFloat(getComputedStyle(x).opacity); if (!isNaN(v)) o *= v; x = x.parentElement; }
    const t = (e.textContent || '').replace(/\s+/g, ' ').trim(); if (t && o > 0.05) seen.push(t); }
  return [...new Set(seen)].sort(); }'''

async def grab(p, path):
    page = await p.new_page(viewport={'width': 1600, 'height': 900}); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)))
    await page.goto('file://' + path + '?render'); await page.wait_for_timeout(1500)
    data = await page.evaluate(JS); starts = await page.evaluate('() => window.EPISODE_DATA.scenes.map(s => s.start)')
    total = await page.evaluate('() => { const w = window.EPISODE_DATA.scenes.at(-1).words || []; return w.length ? w.at(-1)[1] + 1 : 0; }')
    ends = starts[1:] + [max(total, starts[-1] + 5)]; texts = []
    for a, b in zip(starts, ends):
        row = []
        for f in (0.1, 0.3, 0.5, 0.7, 0.9, 0.99):
            await page.evaluate('t => window.__frame(t)', a + (b - a) * f); await page.wait_for_timeout(60); row.append(await page.evaluate(TXT))
        texts.append(row)
    await page.close(); return data, texts, errs

async def main(a, b):
    ra, rb = parts(a), parts(b); rep = {'audio_same': ra[0] == rb[0], 'timing_data_same': ra[1] == rb[1] and ra[1] is not None}
    async with async_playwright() as p:
        br = await p.chromium.launch(); (da, ta, ea), (db, tb, eb) = await grab(br, a), await grab(br, b); await br.close()
    rep['narration_same'] = da['say'] == db['say'] and bool(da['say']); rep['cues_same'] = da['cues'] == db['cues']
    diff = []
    for i, (x, y) in enumerate(zip(ta, tb)):
        for k, (u, v) in enumerate(zip(x, y)):
            if u != v: diff.append({'scene': i, 'moment': k, 'missing': sorted(set(u) - set(v))[:6], 'added': sorted(set(v) - set(u))[:6]})
    rep['scenes'] = [len(ta), len(tb)]; rep['onscreen_text_same'] = not diff and len(ta) == len(tb); rep['onscreen_text_diffs'] = len(diff); rep['first_diffs'] = diff[:8]
    rep['page_errors_new'] = eb[:5]; rep['err'] = [da.get('err'), db.get('err')]
    print(json.dumps(rep, indent=1, ensure_ascii=False))

asyncio.run(main(sys.argv[1], sys.argv[2]))
