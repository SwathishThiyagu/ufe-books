/* ===== lesson_skin motion hook (appended to the lesson source; no engine change) =====
   Per figure (key "sceneIndex:fig|vis|wv|rv") it can add, all on the scene timeline (--d / animation-delay, scrubbed by the player):
   - pieces: restyled stills that fade in on the cues of the original pieces;
   - layers: timed pictures in the figure's own box: a still, or a grid sprite stepped with steps() over exactly its seconds
     (one clip per cue segment), or a loop sprite with its own period and phase;
   - wraps: ORIGINAL elements moved by @keyframes (method 3a: the motion recipe, no AI);
   - hide: structure elements of the original that a restyled picture replaces. Text, leaders, arrows and glows stay on top. */
const MOTION = __MOTION__;
(function () {
  const ok = typeof Blob !== 'undefined' && typeof URL !== 'undefined' && URL.createObjectURL && typeof atob === 'function';
  const memo = {};
  const conv = u => { if (!ok || !u) return '#skin'; if (memo[u]) return memo[u]; try { const b = atob(u.slice(u.indexOf(',') + 1)), a = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) a[i] = b.charCodeAt(i);
    return memo[u] = URL.createObjectURL(new Blob([a], { type: 'image/webp' })) } catch (e) { return '#skin' } };
  const IM = MOTION.__img || {};
  for (const k in MOTION) { if (k === '__img') continue; const S = MOTION[k]; (S.pieces || []).forEach(p => { p.img = conv(IM[p.img]) }); (S.layers || []).forEach(l => { l.img = conv(IM[l.img]) }) }
})();
const ML_css = `<style>@keyframes mlOn{from{visibility:visible}to{visibility:hidden}}@keyframes mlStay{from{visibility:visible}to{visibility:visible}}@keyframes mlX{to{transform:translateX(var(--tx))}}@keyframes mlY{to{transform:translateY(var(--ty))}}@keyframes mlFade{from{opacity:0}to{opacity:1}}@keyframes mlAmb{0%,100%{filter:brightness(1)}50%{filter:brightness(1.07)}}</style>`;
function ML_svg(S) {
  const r3 = v => Math.round(v * 1000) / 1000;
  let s = ML_css + (S.css ? `<style>${S.css}</style>` : '');
  (S.pieces || []).forEach(p => { const [x, y, w, h] = S.box; let im = `<image href="${p.img}" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="none"/>`;
    if (S.amb && !STATIC) im = `<g style="animation:mlAmb 5s ease-in-out ${r3(p.t + 1.2)}s infinite">${im}</g>`;      // ambient only: a slow light breath, no mechanics
    s += g('fade', p.t, im) });
  (S.layers || []).forEach(L => {
    const [x, y, w, h] = L.box || S.box, open = L.t1 == null, len = open ? 0 : r3(L.t1 - L.t0);
    if (STATIC && !open) return;
    const vis = STATIC ? '' : open ? `visibility:hidden;animation:mlStay 1s steps(1,end) ${r3(L.t0)}s forwards` : `visibility:hidden;animation:mlOn ${len}s steps(1,end) ${r3(L.t0)}s forwards`;
    let inner;
    if (!L.grid || STATIC) inner = L.grid ? '' : `<image href="${L.img}" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="none"/>`;
    else { const G = L.grid, lp = L.loop, D = lp ? lp.P : len, d0 = lp ? r3(lp.D) : r3(L.t0), it = lp ? 'infinite' : '1';
      inner = `<svg x="${x}" y="${y}" width="${w}" height="${h}" viewBox="0 0 ${G.cw} ${G.ch}" preserveAspectRatio="none" overflow="hidden"><g style="--ty:${-G.rows * G.ch}px;animation:mlY ${r3(D)}s steps(${G.rows},end) ${d0}s ${it} both"><g style="--tx:${-G.cols * G.cw}px;animation:mlX ${r3(D / G.rows)}s steps(${G.cols},end) ${d0}s ${lp ? 'infinite' : G.rows} both"><image href="${L.img}" x="0" y="0" width="${G.cols * G.cw}" height="${G.rows * G.ch}" preserveAspectRatio="none"/></g></g></svg>` }
    if (L.fade && !STATIC) inner = `<g style="animation:mlFade ${L.fade}s linear ${r3(L.t0)}s both">${inner}</g>`;
    s += `<g style="${vis}">${inner}</g>`;
  });
  return s;
}
function ML_edit(str, hide, wraps) {      // string surgery on a vis picture: hide structure elements, wrap moved ones
  const ops = [];
  const find = (sub, nth) => { let i = -1; for (let k = 0; k <= nth; k++) { i = str.indexOf(sub, i + 1); if (i < 0) break } return i };
  for (const [sub, nth] of (hide || [])) { const i = find(sub, nth); if (i >= 0) ops.push([i, i + sub.length, sub.replace(/^<(\w+)/, '<$1 visibility="hidden"')]) }
  for (const w of (wraps || [])) { if (w.sub == null) continue; const i = find(w.sub, w.nth); if (i < 0) continue;
    let j = i + w.sub.length; if (!/\/>$/.test(w.sub)) { const c = str.indexOf('</' + w.tag + '>', j); if (c < 0) continue; j = c + w.tag.length + 3 }
    ops.push([i, j, `<g style="${w.style}">${str.slice(i, j)}</g>`]) }
  ops.sort((a, b) => b[0] - a[0]);
  for (const [i, j, rep] of ops) str = str.slice(0, i) + rep + str.slice(j);
  return str;
}
(function () {
  const prevExtra = typeof EXTRA === 'function' ? EXTRA : null;
  EXTRA = function (R, ICON) {
    if (prevExtra) prevExtra(R, ICON);
    const bf = R.bookfig;
    R.bookfig = (sc, c, u) => {
      const n = SC.indexOf(sc), S = MOTION[n + ':fig'];
      if (!S) return bf(sc, c, u);
      try {
        const hide = new Set(S.hideItems || []), wr = {}; (S.wraps || []).forEach(w => { if (w.item != null) wr[w.item] = w.style });
        const fig = { ...sc.fig, defs: (sc.fig.defs || '') + ML_svg(S), items: sc.fig.items.map((it, k) => { let t = it[1];
          if (hide.has(k)) t = t.replace(/^<(\w+)/, '<$1 visibility="hidden"'); if (wr[k]) t = `<g style="${wr[k]}">${t}</g>`; return [it[0], t, ...it.slice(2)] }) };
        return bf({ ...sc, fig }, c, u);
      } catch (e) { console.warn('lesson_skin: scene', n + 1, 'kept original', e); return bf(sc, c, u) }
    };
    for (const k in MOTION) {
      if (k === '__img') continue;
      const [n, key] = k.split(':'); if (key === 'fig') continue;
      const sc = SC[+n], orig = sc[key], S = MOTION[k];
      sc[key] = (c, u, b) => { const o = orig(c, u, b); try { return ML_svg(S) + ML_edit(o, S.hide, S.wraps) } catch (e) { console.warn('lesson_skin: scene', +n + 1, 'kept original', e); return o } };
    }
  };
})();
