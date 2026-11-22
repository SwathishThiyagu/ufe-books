/* ===== lesson_skin hook (appended by lesson_skin.py; no engine change) =====
   Layer 1 = the restyled picture (one transparent WebP per build piece, each fading in on the cue its original piece used,
   then one light sweep), drawn inside the figure's own coordinate box so it lines up exactly.
   Layer 2 = the original drawing on top, with only its structure elements hidden: text, leader lines, arrows, callouts,
   tints, gas dots, glows and dashes keep their own animations and cues. All motion is CSS on the scene timeline (--d). */
const SKIN = __SKIN__;
/* images become blob: URLs in the browser, so the drawing strings stay short and never contain base64 by-chance spellings of
   "NaN" or "undefined" (the build's render check rejects those); outside a browser (the build's node check) a placeholder is used */
(function () {
  const ok = typeof Blob !== 'undefined' && typeof URL !== 'undefined' && URL.createObjectURL && typeof atob === 'function';
  const conv = u => { if (!ok) return '#skin'; try { const b = atob(u.slice(u.indexOf(',') + 1)), a = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) a[i] = b.charCodeAt(i);
    return URL.createObjectURL(new Blob([a], { type: 'image/webp' })) } catch (e) { return '#skin' } };
  for (const k in SKIN) { SKIN[k].pieces.forEach(p => { p.img = conv(p.img) }); SKIN[k].sil = conv(SKIN[k].sil) }
})();
const SKIN_css = `<style>@keyframes skinSweep{from{transform:translateX(0)}to{transform:translateX(var(--sw))}}.skinSweep{animation:skinSweep 2.2s var(--d,0s) both ease-in-out}</style>`;
function SKIN_svg(S, n) {
  const [x, y, w, h] = S.box;
  let s = SKIN_css;
  S.pieces.forEach(p => { s += g('fade', p.t, `<image href="${p.img}" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="none"/>`) });
  if (S.sil && !STATIC) {
    const id = 'skS' + n, gw = w * .35;
    s += `<defs><mask id="${id}" maskUnits="userSpaceOnUse" x="${x}" y="${y}" width="${w}" height="${h}"><image href="${S.sil}" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="none"/></mask>
<linearGradient id="${id}g" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
<g mask="url(#${id})"><rect class="skinSweep" style="--d:${S.sweep}s;--sw:${w + gw}px" x="${x - gw}" y="${y}" width="${gw}" height="${h}" fill="url(#${id}g)"/></g>`;
  }
  return s;
}
function SKIN_hide(str, H) {          // H: [[exact element string, occurrence index]] of the structure elements to hide
  const marks = [];
  for (const [sub, nth] of H) { let i = -1; for (let k = 0; k <= nth; k++) { i = str.indexOf(sub, i + 1); if (i < 0) break } if (i >= 0) marks.push([i, sub]) }
  marks.sort((a, b) => b[0] - a[0]);
  for (const [i, sub] of marks) str = str.slice(0, i) + sub.replace(/^<(\w+)/, '<$1 visibility="hidden"') + str.slice(i + sub.length);
  return str;
}
(function () {
  const prevExtra = typeof EXTRA === 'function' ? EXTRA : null;
  EXTRA = function (R, ICON) {
    if (prevExtra) prevExtra(R, ICON);
    const bf = R.bookfig;
    R.bookfig = (sc, c, u) => {
      const n = SC.indexOf(sc), S = SKIN[n + ':fig'];
      if (!S) return bf(sc, c, u);
      try {
        const hide = new Set(S.hideItems);
        const fig = { ...sc.fig, defs: (sc.fig.defs || '') + SKIN_svg(S, n), items: sc.fig.items.map((it, k) => hide.has(k) ? [it[0], it[1].replace(/^<(\w+)/, '<$1 visibility="hidden"'), ...it.slice(2)] : it) };
        return bf({ ...sc, fig }, c, u);
      } catch (e) { console.warn('lesson_skin: scene', n + 1, 'kept original', e); return bf(sc, c, u) }
    };
    for (const k in SKIN) {
      const [n, key] = k.split(':'); if (key === 'fig') continue;
      const sc = SC[+n], orig = sc[key], S = SKIN[k];
      sc[key] = (c, u, b) => { const o = orig(c, u, b); try { return SKIN_svg(S, n + key) + SKIN_hide(o, S.hide) } catch (e) { console.warn('lesson_skin: scene', +n + 1, 'kept original', e); return o } };
    }
  };
})();
