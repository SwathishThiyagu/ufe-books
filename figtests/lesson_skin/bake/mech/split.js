// lane B step 1: split an original lesson figure into its own elements, in the figure's own user units.
// usage: node split.js lesson.html analysis.json outdir [sceneId,sceneId,...]
// For each figure: <out>/<id>/elements.json (id, tag, role from analysis, bbox, fill/stroke, matrix to the figure frame,
// geometry attributes, text) and fig.svg (a standalone SVG of the end state, every element with its computed style inlined).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [html, anf, out, only] = process.argv.slice(2); const A = JSON.parse(fs.readFileSync(anf));
  const want = only ? only.split(',') : null;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 900 } });
  await p.goto('file://' + path.resolve(html) + '?render'); await p.waitForTimeout(1200);
  await p.evaluate(() => { SC.forEach((sc, i) => { for (const key of ['vis', 'wv', 'rv']) if (typeof sc[key] === 'function') { const o = sc[key];
    sc[key] = (c, u, bx) => `<g data-skin="${key}"><rect data-skinbox="1" width="${bx.w}" height="${bx.h}" fill="none" stroke="none"/>${o(c, u, bx)}</g>` } }) });
  for (const sc of A.scenes) {
    if (sc.err || (want && !want.includes(sc.id))) continue;
    const key = sc.id.split('_')[1], i = sc.i;
    const r = await p.evaluate(({ i, key, end }) => {
      window.__frame(-1); window.__frame(end - 0.06);
      const cv = document.querySelector('#layer .scene.now svg.cv');
      const cont = key === 'fig' ? cv.querySelector('svg') : cv.querySelector(`g[data-skin="${key}"]`);
      const els = [...cont.querySelectorAll('line,path,rect,circle,ellipse,polygon,polyline,text')].filter(e => !e.closest('defs,marker') && !e.hasAttribute('data-skinbox'));
      const C = (key === 'fig' ? cont : cont).getScreenCTM().inverse();
      let vb; if (key === 'fig') { const v = cont.viewBox.baseVal; vb = [v.x, v.y, v.width, v.height] } else { const bx = cont.querySelector('rect[data-skinbox]'); vb = [0, 0, +bx.getAttribute('width'), +bx.getAttribute('height')] }
      const G = ['x', 'y', 'width', 'height', 'rx', 'x1', 'y1', 'x2', 'y2', 'cx', 'cy', 'r', 'rx', 'ry', 'd', 'points', 'text-anchor', 'font-size', 'font-weight'];
      const vis = e => { let a = e; while (a && a !== cv) { const cs = getComputedStyle(a); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity < 0.05) return false; a = a.parentNode } return true };
      return { vb, els: els.map((e, n) => {
        const m = C.multiply(e.getScreenCTM()); const bb = e.getBBox(); const cs = getComputedStyle(e);
        const corners = [[bb.x, bb.y], [bb.x + bb.width, bb.y], [bb.x, bb.y + bb.height], [bb.x + bb.width, bb.y + bb.height]].map(([x, y]) => new DOMPoint(x, y).matrixTransform(m));
        const xs = corners.map(q => q.x), ys = corners.map(q => q.y);
        const attrs = {}; G.forEach(a => { if (e.hasAttribute(a)) attrs[a] = e.getAttribute(a) });
        const marker = e.getAttribute('marker-end') || e.getAttribute('marker-start') || null;
        let op = 1, a = e; while (a && a !== cont) { op *= +getComputedStyle(a).opacity; a = a.parentNode }
        const pm = C.multiply(e.parentNode.getScreenCTM());
        return { n, tag: e.tagName.toLowerCase(), m: [m.a, m.b, m.c, m.d, m.e, m.f].map(v => +v.toFixed(4)), pm: [pm.a, pm.b, pm.c, pm.d, pm.e, pm.f].map(v => +v.toFixed(4)), outer: e.outerHTML, attrs, text: e.tagName === 'text' ? e.textContent : null,
          bbox: [Math.min(...xs), Math.min(...ys), Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)].map(v => +v.toFixed(2)),
          style: { fill: cs.fill, stroke: cs.stroke, 'stroke-width': cs.strokeWidth, 'stroke-dasharray': cs.strokeDasharray, 'fill-opacity': cs.fillOpacity, 'stroke-opacity': cs.strokeOpacity,
            'stroke-linecap': cs.strokeLinecap, 'stroke-linejoin': cs.strokeLinejoin, 'font-family': cs.fontFamily, 'font-weight': cs.fontWeight, 'font-size': cs.fontSize, opacity: +op.toFixed(3) },
          marker, visible: vis(e), inner: e.tagName === 'text' ? e.innerHTML : null } }) };
    }, { i, key, end: sc.end });
    const roles = {}; sc.elements.forEach(o => roles[o.n] = { role: o.role, t: o.t, why: o.why, item: o.item, sub: o.sub, nth: o.nth });
    r.els.forEach(o => Object.assign(o, roles[o.n] || {}, { id: `${sc.id}:${o.n}` }));
    const d = path.join(out, sc.id); fs.mkdirSync(d, { recursive: true });
    fs.writeFileSync(path.join(d, 'elements.json'), JSON.stringify({ id: sc.id, i, key, term: sc.term, title: sc.title, say: sc.say, start: sc.start, end: sc.end, vb: r.vb, elements: r.els }, null, 1));
    console.log(sc.id, r.els.length, 'elements', JSON.stringify(r.vb));
  }
  await b.close();
})();
