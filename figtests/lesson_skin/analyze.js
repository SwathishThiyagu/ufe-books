// lesson_skin step 1+3: open a built lesson in Chromium, find every picture scene, sort each figure element into
// "structure" (gets restyled) or "overlay" (stays the original: text, leaders, arrows, callouts, tints, gas dots, glows, dashes),
// and render plates: structure-only line plate, per-piece masks, silhouette. Writes <out>/analysis.json and PNGs.
// usage: node analyze.js lesson.html outdir
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [html, out] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 3 });
  const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(html) + '?render'); await p.waitForTimeout(1200);
  // wrap every picture function so its output sits in a tagged group with an invisible box rect, and record its string
  const cands = await p.evaluate(() => {
    window.__cap = {}; const C = [];
    SC.forEach((sc, i) => {
      for (const key of ['vis', 'wv', 'rv']) if (typeof sc[key] === 'function') {
        const orig = sc[key]; sc['__orig_' + key] = orig;
        sc[key] = (c, u, bx) => { const s = orig(c, u, bx); window.__cap[i + ':' + key] = { box: bx, str: s };
          return `<g data-skin="${key}"><rect data-skinbox="1" width="${bx.w}" height="${bx.h}" fill="none" stroke="none"/>${s}</g>` };
        C.push([i, key]);
      }
      if (sc.k === 'bookfig' && sc.fig) C.push([i, 'fig']);
    });
    return C.map(([i, key]) => ({ i, key, k: SC[i].k, term: SC[i].term || '', title: SC[i].title || '', say: SC[i].say,
      start: __T[i], end: (__T[i + 1] ?? __TOTAL) }));
  });
  const res = [];
  for (const cd of cands) {
    const r = await p.evaluate(async ({ i, key, start, end }) => {
      window.__frame(-1); window.__frame(end - 0.06);   // end state of the scene (force a rebuild)
      const now = document.querySelector('#layer .scene.now'); const cv = now.querySelector('svg.cv');
      let cont, boxEl, view = null;
      if (key === 'fig') { cont = cv.querySelector('svg'); boxEl = cont; view = (SC[i].view || SC[i].fig.vb) }
      else { cont = cv.querySelector(`g[data-skin="${key}"]`); boxEl = cont.querySelector('rect[data-skinbox]') }
      if (!cont) return { err: 'no container' };
      let br = boxEl.getBoundingClientRect(); const cvr = cv.getBoundingClientRect();
      if (key === 'fig') { const m = cv.getScreenCTM(), X = cont.x.baseVal.value, Y = cont.y.baseVal.value, Wd = cont.width.baseVal.value, Ht = cont.height.baseVal.value;
        br = { left: m.a * X + m.e, top: m.d * Y + m.f, width: m.a * Wd, height: m.d * Ht } }   // the figure's viewport, not its content box
      const toPage = (x, y) => [(x - cvr.left) * 1600 / cvr.width, (y - cvr.top) * 900 / cvr.height];
      const TAGS = 'line,path,rect,circle,ellipse,polygon,polyline,text';
      const els = [...cont.querySelectorAll(TAGS)].filter(e => !e.closest('defs,marker') && !e.hasAttribute('data-skinbox'));
      const hex = c => { const m = /rgba?\(([^)]+)\)/.exec(c || ''); if (!m) return null; const v = m[1].split(',').map(Number); return v };
      const sat = v => { if (!v) return 0; const [r, g, bb] = v; const mx = Math.max(r, g, bb), mn = Math.min(r, g, bb); return mx ? (mx - mn) / mx : 0 };
      const hue = v => { if (!v) return -1; let [r, g, bb] = v.map(x => x / 255); const mx = Math.max(r, g, bb), mn = Math.min(r, g, bb), d = mx - mn; if (!d) return -1; let h = mx === r ? ((g - bb) / d) % 6 : mx === g ? (bb - r) / d + 2 : (r - g) / d + 4; return (h * 60 + 360) % 360 };
      const lum = v => v ? (0.299 * v[0] + 0.587 * v[1] + 0.114 * v[2]) / 255 : 1;
      const animT = e => { let t = 0, a = e; while (a && a !== cont.parentNode) { const st = a.getAttribute && a.getAttribute('style') || ''; const m = /--d:\s*([-\d.]+)s/.exec(st); if (m && /\b(pop|fade|slam|rise|slideR|slideL|grow|growX|wig|type|tw|showAt)\b/.test(a.getAttribute('class') || '')) t = Math.max(t, +m[1]); a = a.parentNode } return t };
      const hiddenAtEnd = e => { let a = e; while (a && a !== cv) { const cs = getComputedStyle(a); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.05) return true; a = a.parentNode } return false };
      const info = els.map((e, n) => {
        const cs = getComputedStyle(e), r = e.getBoundingClientRect(), tag = e.tagName.toLowerCase();
        let lp = null; if (tag === 'line') lp = [+e.getAttribute('x1'), +e.getAttribute('y1'), +e.getAttribute('x2'), +e.getAttribute('y2')];
        const ctm = e.getScreenCTM(), pt = (x, y) => { const q = new DOMPoint(x, y).matrixTransform(ctm); return toPage(q.x, q.y) };
        const ends = lp ? [pt(lp[0], lp[1]), pt(lp[2], lp[3])] : null;
        const sw = parseFloat(cs.strokeWidth) * (ctm ? Math.hypot(ctm.a, ctm.b) * 1600 / cvr.width : 1);
        return { n, tag, outer: e.outerHTML.slice(0, 400), stroke: cs.stroke, fill: cs.fill, sw: +sw.toFixed(2), so: +cs.strokeOpacity, fo: +cs.fillOpacity, op: +cs.opacity,
          dash: cs.strokeDasharray !== 'none', marker: !!(e.getAttribute('marker-end') || e.getAttribute('marker-start') || cs.markerEnd !== 'none' && cs.markerEnd),
          bb: [...toPage(r.left, r.top), r.width * 1600 / cvr.width, r.height * 900 / cvr.height].map(v => +v.toFixed(1)), ends,
          t: animT(e), gone: hiddenAtEnd(e), text: tag === 'text' ? e.textContent : null, r: tag === 'circle' ? +e.getAttribute('r') : null };
      });
      // ---- sort ----
      const texts = info.filter(o => o.tag === 'text' && !o.gone);
      const near = (pt, pad) => texts.some(tx => pt[0] > tx.bb[0] - pad && pt[0] < tx.bb[0] + tx.bb[2] + pad && pt[1] > tx.bb[1] - pad && pt[1] < tx.bb[1] + tx.bb[3] + pad);
      const contains = (o, tx) => { const c = [tx.bb[0] + tx.bb[2] / 2, tx.bb[1] + tx.bb[3] / 2]; return c[0] > o.bb[0] && c[0] < o.bb[0] + o.bb[2] && c[1] > o.bb[1] && c[1] < o.bb[1] + o.bb[3] };
      info.forEach(o => {
        const s = hex(o.stroke), f = hex(o.fill), sS = sat(s), fS = sat(f), fh = hue(f), sh = hue(s), area = o.bb[2] * o.bb[3];
        const warm = h => h >= 10 && h <= 62;
        let role = 'struct', why = '';
        if (o.gone) { role = 'gone'; why = 'hidden at end' }
        else if (o.tag === 'text') { role = 'text' }
        else if (o.marker) { role = 'arrow'; why = 'marker' }
        else if (o.dash) { role = 'dash'; why = 'dashed: motion hint or spray' }
        else if ((o.tag === 'polygon') && area < 1200 && (fS > .25 || info.some(l => (l.tag === 'line' || l.tag === 'path') && l.stroke === o.fill && l.ends && l.ends.some(e => Math.hypot(e[0] - (o.bb[0] + o.bb[2] / 2), e[1] - (o.bb[1] + o.bb[3] / 2)) < 22)))) { role = 'arrow'; why = 'arrowhead' }
        else if (o.tag === 'circle' && o.r && o.r <= 12 && fS > .25) { role = 'gas'; why = 'small coloured dot' }
        else if ((o.fo < .5 && f && o.fill !== 'none' && fS > .2) || (o.so < .5 && s && sS > .2 && o.fill === 'none')) { role = 'tint'; why = 'translucent meaning colour' }
        else if ((o.tag === 'path' || o.tag === 'polyline' || o.tag === 'polygon') && ((f && fS > .45 && warm(fh)) || (o.fill === 'none' && s && sS > .45 && warm(sh) && o.sw >= 3))) { role = 'glow'; why = 'flame/spark' }
        else if ((o.tag === 'rect' || o.tag === 'circle' || o.tag === 'ellipse') && texts.some(tx => contains(o, tx)) && ((fS > .04 && lum(f) > .3) || (sS > .3 && lum(s) > .3) || (o.tag === 'rect' && +(o.outer.match(/rx="([\d.]+)"/) || [0, 0])[1] >= 8))) { role = 'callout'; why = 'tinted box/badge holds text' }
        else if ((o.tag === 'line' || o.tag === 'path') && o.sw <= 2.6 && s && lum(s) > .55 && o.ends && (near(o.ends[0], 26) || near(o.ends[1], 26))) { role = 'leader'; why = 'thin light line ending at a label' }
        else if ((o.tag === 'line') && s && sS > .35 && o.ends && texts.some(tx => near(o.ends[0], 30) || near(o.ends[1], 30))) { role = 'arrow'; why = 'coloured line at a label (arrow shaft)' }
        o.role = role; o.why = why;
      });
      // anything drawn inside a callout box belongs to the callout (icons in a legend card, a dial in a note)
      const cb = info.filter(o => o.role === 'callout' && o.tag === 'rect');
      info.filter(o => o.role === 'struct').forEach(o => { if (cb.some(c => o.bb[0] >= c.bb[0] - 1 && o.bb[1] >= c.bb[1] - 1 && o.bb[0] + o.bb[2] <= c.bb[0] + c.bb[2] + 1 && o.bb[1] + o.bb[3] <= c.bb[1] + c.bb[3] + 1)) { o.role = 'callout'; o.why = 'inside a callout box' } });
      // arrow shafts: a coloured line whose end touches a small coloured polygon of the same colour
      info.filter(o => o.role === 'arrow' && o.tag === 'polygon').forEach(pg => {
        info.filter(o => o.role === 'struct' && (o.tag === 'line' || o.tag === 'path') && o.stroke === pg.fill && o.ends).forEach(l => {
          const c = [pg.bb[0] + pg.bb[2] / 2, pg.bb[1] + pg.bb[3] / 2]; if (l.ends.some(e => Math.hypot(e[0] - c[0], e[1] - c[1]) < 22)) { l.role = 'arrow'; l.why = 'arrow shaft' }
        })
      });
      const box = key === 'fig' ? null : window.__cap[i + ':' + key].box;
      // charts: data pictures are never restyled (bars on a shared baseline, or many pure-number labels such as axis ticks)
      const numT = texts.filter(t => /^[\s\d.,−\-+×%°]+$/.test(t.text || '')).length;
      const bars = info.filter(o => o.role === 'struct' && o.tag === 'rect' && o.bb[3] > 20);
      const base = {}; bars.forEach(o => { const k = Math.round((o.bb[1] + o.bb[3]) / 3); base[k] = (base[k] || 0) + 1 });
      const barChart = Object.values(base).some(v => v >= 2) && info.some(o => o.tag === 'line' && o.role === 'struct' && Math.abs(o.ends[0][1] - o.ends[1][1]) < 1 && bars.length && Math.abs(o.ends[0][1] - (bars[0].bb[1] + bars[0].bb[3])) < 6);
      const chart = barChart || numT >= 5;
      return { page: [...toPage(br.left, br.top), br.width * 1600 / cvr.width, br.height * 900 / cvr.height], client: [br.left, br.top, br.width, br.height], cvr: [cvr.left, cvr.top, cvr.width, cvr.height], view, box, info,
        texts: texts.map(t => t.text), chart, numT, barChart,
        src: key === 'fig' ? { items: SC[i].fig.items.map(it => it[1]) } : { str: window.__cap[i + ':' + key].str } };
    }, cd);
    if (r.err) { res.push({ ...cd, err: r.err }); continue }
    // map every DOM element to its exact source substring (and occurrence), so the hook can hide it by string at runtime
    const TAGRE = /<(line|path|rect|circle|ellipse|polygon|polyline|text)\b[^>]*>/g;
    const toks = [];
    if (r.src.items) r.src.items.forEach((s, k) => { for (const m of s.matchAll(TAGRE)) toks.push({ item: k, sub: m[0] }) });
    else { const S = r.src.str, defs = [...S.matchAll(/<defs[\s>][\s\S]*?<\/defs>|<marker[\s\S]*?<\/marker>/g)].map(m => [m.index, m.index + m[0].length]);
      const seen = {}; for (const m of S.matchAll(TAGRE)) { if (defs.some(([a, b]) => m.index >= a && m.index < b)) continue; const k = m[0]; seen[k] = (seen[k] || 0); toks.push({ sub: k, nth: seen[k] + [...S.slice(0, m.index).matchAll(new RegExp(k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'g'))].length - seen[k] }); seen[k]++ } }
    const mapOK = toks.length === r.info.length;
    if (!mapOK) console.log('  map mismatch', toks.length, r.info.length);
    r.info.forEach((o, n) => { if (mapOK) Object.assign(o, toks[n]) });
    const ambiguous = !r.src.items && mapOK && r.info.some(o => o.role === 'struct' && r.info.some(q => q !== o && q.role !== 'struct' && q.sub === o.sub));
    const id = `s${String(cd.i).padStart(2, '0')}_${cd.key}`;
    const st = r.info.filter(o => o.role === 'struct'), times = [...new Set(st.map(o => o.t))].sort((a, b) => a - b);
    // ---- plates: only structure visible (all at end state), page white, clip to the container ----
    const clip = { x: r.client[0], y: r.client[1], width: r.client[2], height: r.client[3] };
    const showOnly = async (sel, bg) => p.evaluate(({ key, sel, bg }) => {
      const now = document.querySelector('#layer .scene.now'), cv = now.querySelector('svg.cv');
      const cont = key === 'fig' ? cv.querySelector('svg') : cv.querySelector(`g[data-skin="${key}"]`);
      const els = [...cont.querySelectorAll('line,path,rect,circle,ellipse,polygon,polyline,text')].filter(e => !e.closest('defs,marker') && !e.hasAttribute('data-skinbox'));
      let st = document.getElementById('skinst'); if (!st) { st = document.createElement('style'); st.id = 'skinst'; document.head.appendChild(st) }
      st.textContent = `#layer .scene.prev{display:none!important} #layer .scene.now svg.cv *{visibility:hidden!important} #layer .scene.now svg.cv .skinon{visibility:visible!important} #layer .scene.now{background:${bg}!important} body,html,.stage{background:${bg}!important} .cc,.controls,.hint{display:none!important}
       #layer .scene.now svg.cv .skinon{stroke-dasharray:none!important}`;
      els.forEach((e, n) => e.classList.toggle('skinon', sel.includes(n)));
      return true }, { key: cd.key, sel, bg });
    const shot = async (file, omit) => p.screenshot({ path: path.join(out, file), clip, omitBackground: !!omit });
    await showOnly(st.map(o => o.n), '#ffffff'); await shot(id + '_plate.png');
    await showOnly(st.map(o => o.n), 'transparent'); await shot(id + '_alpha.png', true);
    const pieces = [];
    for (let k = 0; k < times.length; k++) {
      const sel = st.filter(o => o.t === times[k]).map(o => o.n);
      await showOnly(sel, 'transparent'); await shot(`${id}_piece${k}.png`, true); pieces.push({ k, t: times[k], n: sel.length });
    }
    // overlay-only render (what the original layer will still show), for the review sheet
    await showOnly(r.info.filter(o => !['struct', 'gone'].includes(o.role)).map(o => o.n), '#ffffff'); await shot(id + '_overlay.png');
    await showOnly(r.info.map(o => o.n), '#ffffff'); await shot(id + '_orig.png');
    await p.evaluate(() => { document.getElementById('skinst').textContent = '' });
    res.push({ ...cd, id, cvr: r.cvr, client: r.client, chart: r.chart, mapOK, ambiguous, page: r.page, view: r.view, box: r.box, pieces, texts: r.texts,
      roles: Object.fromEntries(['struct', 'text', 'leader', 'arrow', 'callout', 'tint', 'gas', 'glow', 'dash', 'gone'].map(k => [k, r.info.filter(o => o.role === k).length])),
      elements: r.info.map(o => ({ n: o.n, item: o.item, sub: o.sub, nth: o.nth, tag: o.tag, role: o.role, why: o.why, t: o.t, outer: o.outer, bb: o.bb, ends: o.ends, stroke: o.stroke, fill: o.fill, sw: o.sw })) });
    console.log(id, r.chart ? 'CHART' : '', JSON.stringify(res[res.length - 1].roles), 'pieces', pieces.length);
  }
  fs.writeFileSync(path.join(out, 'analysis.json'), JSON.stringify({ html, errors: errs, scenes: res }, null, 1));
  await b.close();
})();
