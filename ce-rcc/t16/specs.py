"""t16 thumbnails for Design of Reinforced Concrete Structures (ce-rcc), civil look (t16_looks.civil, pencil drawing sheet).
Each drawing is that lesson's own book example, computed here and checked against the book's printed answers (chk).
Build: python3 t16_split.py build specs.py <out dir>"""
import json, math, os, sys
sys.path.insert(0, os.environ.get('T16_TOOL', '/home/user/pack/thumbs/t16_split'))
from t16_looks import civil, arrowhead, g

I, R, BL, F = civil.INK, civil.RED, civil.BLUE, civil.FAINT
HERE = os.path.dirname(os.path.abspath(__file__))
HOOKS = json.load(open(os.path.join(HERE, '..', 'thumbs.json'), encoding='utf-8'))['lessons']
SUBJ = 'DESIGN OF RC STRUCTURES'


def chk(v, book, tol=0.01):
    """the computed value must match the book's printed value (relative tolerance)"""
    assert abs(v - book) <= tol * max(abs(book), 1e-9), (v, book)
    return v


def f1(v, n=1):
    return f'{v:,.{n}f}'.replace(',', ' ')


# ---------------------------------------------------------------- drawing helpers (page coordinates)
def T(x, y, s, cls='lab', a='start', col=None, extra=''):
    c = f' fill="{col}"' if col else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{a}"{c} {extra}>{s}</text>'


def sub(s):
    """a subscript inside SVG text"""
    return f'<tspan dy="5" font-size="72%">{s}</tspan><tspan dy="-5">​</tspan>'


def L(x0, y0, x1, y1, w=2, col=None, dash=None, extra=''):
    c = f' stroke="{col}"' if col else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke-width="{w}"{c}{d} {extra}/>'


def RECT(x, y, w, h, sw=2.4, fill='none', col=None, dash=None):
    c = f' stroke="{col}"' if col else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" stroke-width="{sw}" fill="{fill}"{c}{d}/>'


def PATH(d, sw=2.4, col=None, fill='none', dash=None):
    c = f' stroke="{col}"' if col else ''
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" stroke-width="{sw}" fill="{fill}"{c}{ds}/>'


def BAR(cx, cy, r, col=I):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}" stroke="{col}" stroke-width="1"/>'


def ARR(x0, y0, x1, y1, col=I, w=2.4, s=11):
    """straight arrow, head at (x1, y1), any direction"""
    a = math.atan2(y1 - y0, x1 - x0)
    bx, by = x1 - s * math.cos(a), y1 - s * math.sin(a)
    px, py = -math.sin(a) * s * .45, math.cos(a) * s * .45
    return (L(x0, y0, bx, by, w, col) +
            f'<polygon points="{x1:.1f},{y1:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{col}" stroke="none"/>')


def DIMH(x0, x1, y, text, ext=None):
    return civil.dim_h(round(x0, 1), round(x1, 1), round(y, 1), text, ext)


def DIMV(x, y0, y1, text, ext=None, side='r', col=I, rot=False):
    """vertical dimension line with arrowheads; text beside it (side r or l); ext = x the extension lines start at"""
    e = ''
    if ext is not None:
        e = L(ext, y0, x + (6 if ext < x else -6), y0, 1.2) + L(ext, y1, x + (6 if ext < x else -6), y1, 1.2)
    tx, a = (x + 8, 'start') if side == 'r' else (x - 8, 'end')
    if rot:
        ym = (y0 + y1) / 2
        lab = T(x - 8, ym, text, 'dim', 'middle', col if col != I else None, f'transform="rotate(-90 {x - 8} {ym})"')
    else:
        lab = T(tx, (y0 + y1) / 2 + 6, text, 'dim', a, col if col != I else None)
    return (f'<g stroke-width="1.2">{e}{L(x, y0, x, y1, 1.2, col)}</g>{arrowhead(x, y0, "u", col)}{arrowhead(x, y1, "d", col)}' + lab)


def PIN(x, y):
    h = civil.hatch
    return (PATH(f'M{x} {y} L{x - 15} {y + 24} H{x + 15} Z', 2) + L(x - 26, y + 24, x + 26, y + 24, 2)
            + f'<g stroke-width="1.2">{h(x - 26, y + 24, 52, 9)}</g>')


def ROLLER(x, y):
    h = civil.hatch
    return (f'<circle cx="{x - 7}" cy="{y + 7}" r="6.5" stroke-width="2"/><circle cx="{x + 7}" cy="{y + 7}" r="6.5" stroke-width="2"/>'
            + L(x - 26, y + 14, x + 26, y + 14, 2) + f'<g stroke-width="1.2">{h(x - 26, y + 14, 52, 9)}</g>')


def UDL(x0, x1, y, col, n=9, h=26):
    """a row of load arrows standing on the line y, with the load line h above"""
    s = L(x0, y - h, x1, y - h, 2, col)
    for k in range(n):
        x = x0 + (x1 - x0) * k / (n - 1)
        s += L(x, y - h, x, y - 9, 1.8, col) + arrowhead(x, y - 1, 'd', col, 8)
    return s


def HATCH(x, y, w, h, step=8, ang=1, col=I, sw=1, op=.5):
    return f'<g stroke="{col}" stroke-width="{sw}" opacity="{op}">{civil.hatch(x, y, w, h, step, ang)}</g>'


def LEADER(x0, y0, x1, y1, text, a='start'):
    tx = x1 + (6 if a == 'start' else -6)
    return (f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="3" fill="{I}"/>' + L(x0, y0, x1, y1, 1.3)
            + T(tx, y1 + 5, text, 'note', a))


def NOTES(left, top, width, lines, head='BOOK EXAMPLE'):
    top = min(top, 578)
    return (f'<div class="notes" style="left:{left}px;top:{top}px;width:{width}px"><b class="h">{head}</b><br>'
            + '<br>'.join(lines) + '</div>')


def spec(key, title, takeaway, s, notes, tb):
    h = HOOKS[key]
    return dict(key=key, dept='civil', subject=SUBJ, title=title, question=h['hook'], takeaway=takeaway,
                drawing=civil.pencil(''.join(s)), boxes=notes, tb=['DESIGN OF RC', tb, 'NOT TO SCALE'],
                css='.notes{font-size:16px !important;line-height:1.5 !important;white-space:nowrap}',
                page_title=f'{h["topic"]}: Design of Reinforced Concrete Structures')


# ---------------------------------------------------------------- IS 456 helpers
FE415 = [(0, 0), (0.00144, 288.7), (0.00163, 306.7), (0.00192, 324.8), (0.00241, 342.8), (0.00276, 351.8), (0.00380, 360.9)]


def fs415(eps):
    """design stress of Fe415 (IS 456 design curve, SP 16 points), sign kept"""
    e = abs(eps)
    if e >= FE415[-1][0]:
        f = FE415[-1][1]
    else:
        for (e0, f0), (e1, f1_) in zip(FE415, FE415[1:]):
            if e <= e1:
                f = f0 + (f1_ - f0) * (e - e0) / (e1 - e0); break
    return math.copysign(f, eps)


# ================================================================ unit 1
def u1_l1():
    """Working stress method: beam 250 x 500, d = 460, 2-16 + 1-12 = 515 mm2, M20 Fe415, 5 m span, 12 kN/m + self-weight"""
    b, D, d, scbc, sst = 250, 500, 460, 7, 230
    m = 280 / (3 * scbc)
    w = 12 + 0.25 * 0.50 * 25
    M = w * 5 ** 2 / 8; chk(M, 47.27)
    Ast = 2 * math.pi * 16 ** 2 / 4 + math.pi * 12 ** 2 / 4; chk(Ast, 515, .005)
    Ast = 515
    # b x^2 / 2 = m Ast (d - x)
    x = (-m * Ast + math.sqrt((m * Ast) ** 2 + 2 * b * m * Ast * d)) / b; chk(x, 133.9, .002)
    z = d - x / 3; chk(z, 415.4, .002)
    fc = M * 1e6 / (0.5 * b * x * z); chk(fc, 6.80, .005)
    fs = M * 1e6 / (Ast * z); chk(fs, 220.9, .003)
    s = []
    k = .62; X0, Y0 = 712, 168
    bw, Dh, dh, xh = b * k, D * k, d * k, x * k
    s.append(RECT(X0, Y0, bw, Dh, 2.6, '#EFEBDF'))
    s.append(HATCH(X0, Y0, bw, xh, 9, 1, R, 1, .55))
    s.append(L(X0 - 14, Y0 + xh, 1010, Y0 + xh, 1.3, F, '8 5'))
    for xx, r in ((40, 16), (125, 12), (210, 16)):
        s.append(BAR(X0 + xx * k, Y0 + dh, r * k / 2 + 3))
    s.append(DIMH(X0, X0 + bw, Y0 - 26, f'{b}', Y0 - 4))
    s.append(DIMV(X0 - 30, Y0, Y0 + dh, f'd = {d}', X0 - 4, 'l'))
    s.append(DIMV(X0 + bw + 22, Y0, Y0 + xh, f'x = {f1(x)}', X0 + bw + 4, 'r', R))
    s.append(T(X0 + bw / 2, Y0 + Dh + 28, '2-16φ + 1-12φ = 515 mm²', 'note', 'middle'))
    # elastic stress diagram: linear, scbc at the top, sst/m at the steel
    ax = 1000; ks = 4.6
    top, bot = fc * ks, fs / m * ks
    s.append(L(ax, Y0 - 6, ax, Y0 + dh + 10, 1.6))
    s.append(PATH(f'M{ax} {Y0} H{ax + top:.1f} L{ax} {Y0 + xh:.1f} Z', 2.6, R))
    s.append(HATCH(ax, Y0, top, xh, 7, -1, R, 1, .5).replace('<g ', f'<g clip-path="url(#wsmc)" ', 1)
             + f'<clipPath id="wsmc"><path d="M{ax} {Y0} H{ax + top:.1f} L{ax} {Y0 + xh:.1f} Z"/></clipPath>')
    s.append(PATH(f'M{ax} {Y0 + xh:.1f} L{ax - bot:.1f} {Y0 + dh:.1f} H{ax}', 2.2, BL, dash='7 5'))
    s.append(T(ax - 4, Y0 - 14, f'σ{sub("cbc")} = {f1(fc, 2)} ≤ 7', 'dim', col=R))
    s.append(T(ax - bot, Y0 + dh + 28, f'σ{sub("st")}/m = {f1(fs / m)}', 'dim', 'middle', BL))
    s.append(T(ax + 8, Y0 + dh + 58, f'σ{sub("st")} = {f1(fs)} ≤ 230 N/mm²', 'dim', 'middle', BL))
    # C and T with the lever arm
    cy = Y0 + xh / 3
    s.append(ARR(ax + 96, cy, ax + 46, cy, R, 2.6) + T(ax + 104, cy + 6, 'C', 'lab', col=R))
    s.append(ARR(ax + 46, Y0 + dh, ax + 96, Y0 + dh, BL, 2.6) + T(ax + 104, Y0 + dh + 6, 'T', 'lab', col=BL))
    s.append(DIMV(ax + 70, cy + 8, Y0 + dh - 8, f'z = {f1(z)}'))
    s.append(T(ax - 12, Y0 + xh - 8, 'N.A.', 'lab2', 'end'))
    n = NOTES(668, 566, 432, [f'M = {f1(w, 3)} × 5²/8 = <span class="b">{f1(M, 2)} kN·m</span>,  m = {f1(m, 2)}',
                              f'σ<sub>cbc</sub> = <span class="r">{f1(fc, 2)}</span> ≤ 7,  σ<sub>st</sub> = <span class="b">{f1(fs)}</span> ≤ 230 N/mm²'])
    return spec('ce-rcc-u1-L1', 'Working<br>Stress<br>Method',
                f'Concrete {f1(fc, 2)}, steel {f1(fs, 0)}:<br>both <span class="hl">PERMISSIBLE</span>', s, n, 'WORKING STRESS')


def u1_l2():
    """Ultimate load method: 6 m span, 12 + 8 kN/m, load factor 1.5; 300 x 500 (d), 4-20 Fe415, M20"""
    w = 12 + 8; L_ = 6.0
    Ms = w * L_ ** 2 / 8; chk(Ms, 90)
    Mreq = 1.5 * w * L_ ** 2 / 8; chk(Mreq, 135)
    Ast = 4 * 314.2; Tf = 415 * Ast; chk(Tf, 521500, .002)
    xu = Tf / (0.5424 * 20 * 300); chk(xu, 160.3, .003)
    z = 500 - 0.416 * xu
    Mu = Tf * z / 1e6; chk(Mu, 226, .003)
    fos = Mu / Ms; chk(fos, 2.5, .01)
    s = []
    x0, x1, yb = 712, 1092, 210
    s.append(RECT(x0, yb, x1 - x0, 22, 2.6, '#ECE7DA'))
    s.append(PIN(x0, yb + 22) + ROLLER(x1, yb + 22))
    s.append(UDL(x0, x1, yb - 2, BL, 11, 30) + T(x0, yb - 70, f'service w = 12 + 8 = {g(w)} kN/m', 'dim', col=BL))
    s.append(T(x1, yb - 42, f'w{sub("u")} = 1.5 × {g(w)} = {g(1.5 * w)} kN/m', 'dim', 'end', R))
    s.append(DIMH(x0, x1, yb + 74, f'{g(L_)} m', yb + 50))
    # moment ladder: three bars
    bx, by, kk = 780, 330, 1.38
    rows = [(Ms, 'M service = wL²/8', BL, '90'), (Mreq, 'M u,req = 1.5 × 90', R, '135'), (Mu, 'M u (capacity)', I, f'{f1(Mu, 0)}')]
    for i, (v, lab, col, txt) in enumerate(rows):
        y = by + i * 58
        s.append(RECT(bx, y, v * kk, 30, 2.4, 'none', col))
        s.append(HATCH(bx, y, v * kk, 30, 9, 1, col, 1, .45))
        s.append(T(bx + v * kk + 10, y + 23, f'{txt} kN·m', 'dim', col=col))
        s.append(T(bx - 10, y + 22, ['service', 'required', 'capacity'][i], 'lab2', 'end'))
    s.append(L(bx, by - 14, bx, by + 2 * 58 + 44, 2))
    # bracket: 2.5 times
    yb2 = by + 2 * 58 + 52
    s.append(PATH(f'M{bx} {yb2} V{yb2 + 10} H{bx + Mu * kk:.1f} V{yb2}', 1.4))
    s.append(T(bx + Mu * kk / 2, yb2 + 32, f'226 ÷ 90 = {f1(fos)} × service', 'note', 'middle'))
    n = NOTES(668, 600, 440, [f'x<sub>u</sub> = 521.5 kN ÷ 3254 = {f1(xu)} mm',
                              f'M<sub>u</sub> = 521.5 × {f1(z)} = <span class="r">{f1(Mu, 0)} kN·m</span> ≥ 135'])
    return spec('ce-rcc-u1-L2', 'Ultimate<br>Load &amp; Limit<br>States',
                f'It collapses at <span class="hl">{f1(fos)} ×</span><br>its service load', s, n, 'ULTIMATE LOAD')


def u1_l3():
    """Stress block: 230 wide, d = 450, 3-16 Fe415, M25 (worked example 1.7)"""
    b, d, fck, fy = 230, 450, 25, 415
    Ast = 3 * 201.1
    Tf = 0.87 * fy * Ast; chk(Tf, 217700, .002)
    xu = Tf / (0.36 * fck * b); chk(xu, 105.2, .002)
    xmax = 0.48 * d; chk(xmax, 216)
    z = d - 0.42 * xu; chk(z, 405.8, .002)
    Mu = Tf * z / 1e6; chk(Mu, 88.4, .003)
    es = 0.0035 * (d - xu) / xu
    s = []
    k = .74; X0, Y0 = 708, 168
    bw, dh, xh = b * k, d * k, xu * k
    s.append(PATH(f'M{X0} {Y0 + dh + 40} V{Y0} H{X0 + bw:.1f} V{Y0 + dh + 40}', 2.6))
    s.append(PATH(f'M{X0 - 8} {Y0 + dh + 32} l8 8 l8 -8 l8 8 M{X0 + bw - 16:.1f} {Y0 + dh + 32} l8 8 l8 -8', 1.4))
    s.append(HATCH(X0, Y0, bw, xh, 9, 1, R, 1, .55))
    for xx in (45, 115, 185):
        s.append(BAR(X0 + xx * k, Y0 + dh, 9))
    s.append(DIMH(X0, X0 + bw, Y0 - 24, f'{b}', Y0 - 4))
    s.append(DIMV(X0 - 30, Y0, Y0 + dh, f'd = {d}', X0 - 4, 'l'))
    s.append(L(X0 - 8, Y0 + xh, 1110, Y0 + xh, 1.3, F, '8 5'))
    s.append(L(X0 - 8, Y0 + xmax * k, X0 + bw + 8, Y0 + xmax * k, 1.3, BL, '4 5'))
    s.append(T(X0 + bw / 2, Y0 + xmax * k + 22, f'x{sub("u,max")} = {g(xmax)}', 'note', 'middle', BL))
    s.append(T(X0 + bw / 2, Y0 + dh + 66, '3-16φ, A' + sub('st') + ' = 603 mm²', 'note', 'middle'))
    # strain diagram
    ax = 962; ke = 5600
    s.append(L(ax, Y0 - 6, ax, Y0 + dh + 8, 1.6))
    s.append(PATH(f'M{ax} {Y0} H{ax + 0.0035 * ke:.1f} L{ax - es * ke:.1f} {Y0 + dh:.1f} H{ax}', 2.2))
    s.append(T(ax + 0.0035 * ke + 4, Y0 - 8, '0.0035', 'dim'))
    s.append(T(ax - es * ke - 6, Y0 + dh + 26, f'ε{sub("s")} = {es:.4f}', 'dim', 'middle'))
    s.append(T(ax, Y0 - 34, 'strain', 'lab2', 'middle'))
    # stress block: rectangle over 3/7 xu, parabola to the axis
    sx = 1032; ws = 0.446 * fck * 6.4
    yc = Y0 + 3 / 7 * xh
    par = ' '.join(f'L{sx + ws * (1 - (1 - t) ** 2):.1f} {Y0 + xh - t * (xh - 3 / 7 * xh):.1f}' for t in [i / 12 for i in range(13)])
    s.append(L(sx, Y0 - 6, sx, Y0 + dh + 8, 1.6))
    blk = f'M{sx} {Y0} H{sx + ws:.1f} V{yc:.1f} ' + par.replace('L', 'L', 1)[::-1][::-1]
    pts = [(sx + ws * (1 - (1 - t) ** 2), Y0 + xh - t * (xh - 3 / 7 * xh)) for t in [i / 12 for i in range(13)]]
    blk = f'M{sx} {Y0} H{sx + ws:.1f} V{yc:.1f} ' + ' '.join(f'L{px:.1f} {py:.1f}' for px, py in reversed(pts)) + ' Z'
    s.append(PATH(blk, 2.6, R) + f'<clipPath id="sbk"><path d="{blk}"/></clipPath>'
             + HATCH(sx, Y0, ws, xh, 7, -1, R, 1, .5).replace('<g ', '<g clip-path="url(#sbk)" ', 1))
    s.append(T(sx + ws + 6, Y0 + 2, f'0.446f{sub("ck")}', 'dim', col=R))
    s.append(T(sx, Y0 - 34, 'stress', 'lab2', 'middle'))
    cy = Y0 + 0.42 * xh
    s.append(ARR(sx + 112, cy, sx + 64, cy, R, 2.6) + T(sx + 118, cy + 6, 'C', 'lab', col=R))
    s.append(ARR(sx + 64, Y0 + dh, sx + 112, Y0 + dh, BL, 2.6) + T(sx + 118, Y0 + dh + 6, 'T', 'lab', col=BL))
    s.append(DIMV(sx + 70, cy + 8, Y0 + dh - 8, f'z = {f1(z)}', None, 'r'))
    s.append(T(X0 + bw / 2, Y0 + xh / 2 + 7, f'x{sub("u")} = {f1(xu)}', 'dim', 'middle', R))
    n = NOTES(668, 580, 438, ['C = 0.36 f<sub>ck</sub> b x<sub>u</sub> = T = 0.87 f<sub>y</sub> A<sub>st</sub>',
                              f'x<sub>u</sub> = <span class="r">{f1(xu)} mm</span> &lt; 216;  M<sub>u</sub> = T z = <span class="b">{f1(Mu)} kN·m</span>'])
    return spec('ce-rcc-u1-L3', 'The<br>Stress<br>Block',
                f'x<sub>u</sub> = 105 &lt; 216 mm:<br><span class="hl">under-reinforced</span>', s, n, 'STRESS BLOCK')


# ================================================================ unit 2
def u2_l1():
    """Balanced, under- and over-reinforced: 300 x 500 (d), M30, Fe500, Ast 1500 and 2500 (worked examples 2.2)"""
    b, d, fck, fy = 300, 500, 30, 500
    xmax = 0.46 * d; chk(xmax, 230)
    Mlim = 0.36 * fck * b * xmax * (d - 0.42 * xmax) / 1e6; chk(Mlim, 300.6, .002)
    xa = 0.87 * fy * 1500 / (0.36 * fck * b); chk(xa, 201.4, .002)
    ea = 0.0035 * (d - xa) / xa; chk(ea, 0.00519, .005)
    Ma = 0.87 * fy * 1500 * (d - 0.42 * xa) / 1e6; chk(Ma, 271.1, .002)
    elim = 0.87 * fy / 200000 + 0.002; chk(elim, 0.00418, .005)
    xb = 302.8; eb = 0.0035 * (d - xb) / xb; chk(eb, 0.00228, .01)
    s = []
    k = .5; X0, Y0 = 704, 176
    bw, dh = b * k, d * k
    s.append(RECT(X0, Y0, bw, dh + 30, 2.6, '#EFEBDF'))
    for xx in (60, 150, 240):
        s.append(BAR(X0 + xx * k, Y0 + dh, 8))
    s.append(DIMH(X0, X0 + bw, Y0 - 24, f'{b}', Y0 - 4))
    s.append(DIMV(X0 - 26, Y0, Y0 + dh, f'd = {d}', X0 - 4, 'l'))
    s.append(T(X0 + bw / 2, Y0 + dh + 62, 'M30 · Fe500', 'lab2', 'middle'))
    ke = 9000
    cases = [(902, xa, ea, BL, 'A_st 1500', 'A' + sub('st') + ' 1500'), (1002, xmax, elim, I, 'limit', 'balanced'), (1100, xb, eb, R, 'A_st 2500', 'A' + sub('st') + ' 2500')]
    for ax, xu, es, col, lab, tag in cases:
        s.append(L(ax, Y0 - 4, ax, Y0 + dh + 6, 1.6))
        s.append(PATH(f'M{ax} {Y0} H{ax + 0.0035 * ke:.1f} L{ax - es * ke:.1f} {Y0 + dh:.1f} H{ax}', 2.4, col))
        s.append(L(ax - 40, Y0 + xu * k, ax + 40, Y0 + xu * k, 1.3, col, '5 4'))
        s.append(T(ax + 6, Y0 + xu * k - 6, f'{g(round(xu, 1))}', 'note'))
        s.append(T(ax - es * ke, Y0 + dh + 24, f'{es:.5f}'.rstrip('0'), 'dim', 'middle', col))
        s.append(T(ax, Y0 + dh + 52, tag, 'lab2', 'middle', col))
    s.append(T(902, Y0 - 12, 'ε' + sub('cu') + ' = 0.0035', 'note'))
    s.append(T(1002, Y0 + dh + 84, 'steel strain at failure', 'note', 'middle'))
    n = NOTES(668, 590, 440, [f'A<sub>st</sub> 1500: x<sub>u</sub> = {f1(xa)} &lt; 230, M<sub>u</sub> = <span class="b">{f1(Ma)} kN·m</span>',
                              f'A<sub>st</sub> 2500: x<sub>u</sub> = {f1(xb)} &gt; 230, M<sub>u,lim</sub> = <span class="r">{f1(Mlim)}</span>'])
    return spec('ce-rcc-u2-L1', 'Singly<br>Reinforced<br>Beams',
                'Over-reinforced beams<br>fail with <span class="hl">no warning</span>', s, n, 'SINGLY REINFORCED')


def u2_l2():
    """Flanged beam: web 300, d 550, slab 120, beams at 3.0 m, span 7 m, Mu 400 kN.m, M25 Fe415"""
    bf = 7000 / 6 + 300 + 6 * 120; chk(bf, 2186.7, .001)
    bf = 2186; fck = 25
    a, bq, c = 0.36 * fck * bf * 0.42, -0.36 * fck * bf * 550, 400e6
    xu = (-bq - math.sqrt(bq * bq - 4 * a * c)) / (2 * a); chk(xu, 38.1, .003)
    Ast = 0.36 * fck * bf * xu / (0.87 * 415); chk(Ast, 2074.6, .003)
    Mf = 0.36 * fck * bf * 120 * (550 - 0.42 * 120) / 1e6; chk(Mf, 1179.5, .002)
    s = []
    fx0, fx1, fy0 = 676, 1124, 196
    fth = 42                    # flange 120 mm drawn 42 px
    wx0, ww, dpx = 868, 64, 196  # web 300, depth to steel 550 (not to scale)
    yb = fy0 + dpx
    s.append(PATH(f'M{fx0} {fy0} H{fx1} V{fy0 + fth} H{wx0 + ww} V{yb + 30} H{wx0} V{fy0 + fth} H{fx0} Z', 2.6, fill='#EFEBDF'))
    s.append(PATH(f'M{fx0 - 30} {fy0} H{fx0} M{fx0 - 30} {fy0 + fth} H{fx0} M{fx1} {fy0} H{fx1 + 0} ', 1.2, F, dash='6 5'))
    xh = xu / 120 * fth
    s.append(HATCH(fx0, fy0, fx1 - fx0, xh, 9, 1, R, 1, .6))
    s.append(L(fx0 - 10, fy0 + xh, fx1 + 10, fy0 + xh, 1.6, R, '7 5'))
    for xx in (8, 24, 40, 56):
        s.append(BAR(wx0 + xx, yb, 6.5))
    s.append(DIMH(fx0, fx1, fy0 - 30, f'b{sub("f")} = {bf} mm', fy0 - 4))
    s.append(DIMV(fx1 + 24, fy0, fy0 + fth, f'D{sub("f")} = 120', fx1 + 4, 'r'))
    s.append(DIMV(wx0 - 26, fy0, yb, 'd = 550', wx0 - 4, 'l'))
    s.append(DIMH(wx0, wx0 + ww, yb + 62, f'b{sub("w")} = 300', yb + 34))
    s.append(LEADER(fx1 - 120, fy0 + xh, fx1 - 60, fy0 + fth + 46, f'N.A.: x{sub("u")} = {f1(xu)} mm', 'start'))
    s.append(LEADER(wx0 + ww - 8, yb, wx0 + ww + 60, yb - 40, '2-28φ + 2-25φ = 2213 mm²'))
    s.append(T(fx1 - 54, fy0 + fth + 74, 'in the 120 mm flange', 'note', 'start', R))
    n = NOTES(668, 566, 438, [f'b<sub>f</sub> = 7000/6 + 300 + 6 × 120 = <span class="b">{bf} mm</span>',
                              f'x<sub>u</sub> = <span class="r">{f1(xu)} mm</span> &lt; 120;  A<sub>st</sub> = {f1(Ast, 0)} mm²'])
    return spec('ce-rcc-u2-L2', 'Doubly &amp;<br>Flanged<br>Beams',
                f'x<sub>u</sub> = {f1(xu)} mm: the axis<br>stays in the <span class="hl">flange</span>', s, n, 'T-BEAM')


def u2_l3():
    """Cracked beam: 300 x 500, d 450, Ast 1200, M25, m = 8, 6 m span, service 60 kN.m"""
    Igr = 300 * 500 ** 3 / 12
    Mr = 3.5 * Igr / 250 / 1e6; chk(Mr, 43.75)
    x = (-9600 + math.sqrt(9600 ** 2 + 4 * 150 * 4320000)) / 300; chk(x, 140.7, .002)
    Icr = 300 * x ** 3 / 3 + 8 * 1200 * (450 - x) ** 2; chk(Icr / 1e6, 1197, .003)
    z = 450 - x / 3
    Ieff = Icr / (1.2 - (Mr / 60) * (z / 450) * (1 - x / 450)); chk(Ieff / 1e6, 1594, .003)
    w = 8 * 60 / 36
    dl = lambda I_: 5 * w * 6000 ** 4 / (384 * 25000 * I_)
    de, dg, dc = dl(Ieff), dl(Igr), dl(Icr)
    chk(de, 5.6, .01); chk(dg, 2.9, .02); chk(dc, 7.5, .01)
    s = []
    x0, x1, yb = 700, 1010, 214
    s.append(RECT(x0, yb, x1 - x0, 34, 2.6, '#ECE7DA'))
    s.append(PIN(x0, yb + 34) + ROLLER(x1, yb + 34))
    for xx in range(4, 14):
        cx = x0 + (x1 - x0) * xx / 17
        h = 22 * math.sin(math.pi * xx / 17) ** 2
        s.append(PATH(f'M{cx:.1f} {yb + 34} l-2 {-h * .4:.1f} l3 {-h * .3:.1f} l-2 {-h * .3:.1f}', 1.4, R))
    pts = ' '.join(f'L{x0 + (x1 - x0) * t:.1f} {yb + 34 + 70 * math.sin(math.pi * t):.1f}' for t in [i / 30 for i in range(31)])
    s.append(PATH(f'M{x0} {yb + 34} ' + pts[pts.index(' L') + 1:] if False else f'M{x0} {yb + 34} {pts}', 2, BL, dash='8 5'))
    s.append(T((x0 + x1) / 2, yb + 34 + 96, f'δ = {f1(de)} mm (drawn ×40)', 'dim', 'middle', BL))
    s.append(DIMH(x0, x1, yb - 34, '6 m', yb - 8))
    s.append(T((x0 + x1) / 2, yb - 66, 'M = 60 kN·m &gt; M' + sub('r') + ' = 43.75: cracked', 'note', 'middle', R))
    s.append(T(x0 + 30, yb + 24, 'cracks', 'note', col=R) if False else '')
    # gauge: deflection 0 .. 24 mm
    gx, gy0, gy1 = 1078, 170, 520
    sc = (gy1 - gy0) / 24
    s.append(L(gx, gy0, gx, gy1, 2.4))
    for v in range(0, 25, 4):
        s.append(L(gx - 8, gy0 + v * sc, gx, gy0 + v * sc, 1.4) + T(gx - 12, gy0 + v * sc + 5, str(v), 'note', 'end'))
    s.append(RECT(gx, gy0, 16, de * sc, 2, 'none', BL) + HATCH(gx, gy0, 16, de * sc, 5, 1, BL, 1, .6))
    for v, lab, col in ((dg, f'I{sub("gr")}: {f1(dg)}', F), (de, f'I{sub("eff")}: {f1(de)} mm', BL), (dc, f'I{sub("cr")}: {f1(dc)}', F)):
        s.append(L(gx, gy0 + v * sc, gx + 28, gy0 + v * sc, 1.6, col) + T(gx + 32, gy0 + v * sc + 5, lab, 'dim' if col == BL else 'note', col=col if col == BL else None))
    s.append(L(gx - 12, gy1, gx + 28, gy1, 3, R) + T(gx + 32, gy1 + 5, 'L/250 = 24', 'dim', col=R))
    s.append(T(gx + 8, gy0 - 14, 'mm', 'lab2', 'middle'))
    n = NOTES(668, 566, 386, [f'x = {f1(x)} mm,  I<sub>eff</sub> = {f1(Ieff / 1e6, 0)} × 10⁶ mm⁴',
                              f'δ = 5wL⁴/384EI = <span class="b">{f1(de)} mm</span> ≤ <span class="r">24 mm</span>'])
    return spec('ce-rcc-u2-L3', 'Deflection<br>&amp; Cracking<br>Moment',
                f'Cracked, yet only<br><span class="hl">{f1(de)} mm</span> of sag', s, n, 'SERVICEABILITY')


# ================================================================ unit 3
def u3_l1():
    """Shear zones: 300 x 550 (d), M25, 3-25, clear span 6 m, wu 80 kN/m, 2-legged 8 mm Fe415 stirrups"""
    Vf = 80 * 6 / 2; Vd = Vf - 80 * 0.55; chk(Vd, 196)
    Vc = 0.61 * 300 * 550 / 1000; chk(Vc, 100.65)
    Asv = 2 * math.pi * 8 ** 2 / 4
    sv = 0.87 * 415 * Asv * 550 / ((Vd - Vc) * 1e3); chk(sv, 209.3, .003)
    V300 = Vc + 0.87 * 415 * Asv * 550 / 300 / 1e3; chk(V300, 167.2, .002)
    xc = (Vf - V300) / 80; chk(xc, 0.91, .01)
    V200 = Vc + 0.87 * 415 * Asv * 550 / 200 / 1e3; chk(V200, 200.4, .002)
    s = []
    x0, x1 = 714, 1110; pxm = (x1 - x0) / 3.0
    yt, yb = 160, 236
    s.append(PATH(f'M{x0} {yt} H{x1} M{x0} {yb} H{x1} M{x0} {yt} V{yb}', 2.6))
    s.append(PATH(f'M{x1} {yt - 8} V{yb + 8}', 1.2, F, dash='10 4 2 4') + T(x1, yb + 26, 'midspan', 'note', 'middle'))
    s.append(HATCH(x0 - 30, yt + 14, 30, yb - yt + 40, 7, 1, I, 1, .5) + RECT(x0 - 30, yt + 14, 30, yb - yt + 40, 2))
    s.append(L(x0 + 6, yb - 8, x1, yb - 8, 2.2, I))
    pos = [0.05 + 0.2 * k for k in range(5)] + [1.0 + 0.3 * k for k in range(1, 7)]
    for p in pos:
        col = R if p < 1.0 else BL
        s.append(L(x0 + p * pxm, yt + 6, x0 + p * pxm, yb - 6, 2, col))
    s.append(T(x0 + 0.5 * pxm, yt - 14, '8φ @ 200', 'dim', 'middle', R))
    s.append(T(x0 + 2.0 * pxm, yt - 14, '8φ @ 300', 'dim', 'middle', BL))
    s.append(L(x0 + pxm, yt - 34, x0 + pxm, yb + 14, 1.2, F, '5 4'))
    # shear diagram
    y0 = 520; kv = 1.05
    s.append(L(x0, y0, x1, y0, 1.8))
    s.append(PATH(f'M{x0} {y0} V{y0 - Vf * kv:.1f} L{x1} {y0} ', 2.4))
    s.append(HATCH(x0, y0 - Vf * kv, x1 - x0, Vf * kv, 9, 1, I, 1, .3).replace('<g ', '<g clip-path="url(#sfd)" ', 1)
             + f'<clipPath id="sfd"><path d="M{x0} {y0} V{y0 - Vf * kv:.1f} L{x1} {y0} Z"/></clipPath>')
    s.append(PATH(f'M{x0} {y0 - V200 * kv:.1f} H{x0 + pxm:.1f} V{y0 - V300 * kv:.1f} H{x1}', 2.6, R, dash='9 5'))
    s.append(T(x0 + 8, y0 - Vf * kv - 8, f'{g(Vf)} kN at the face', 'dim'))
    s.append(LEADER(x0 + 0.55 * pxm, y0 - Vd * kv, x0 + 1.25 * pxm, y0 - Vd * kv - 36, f'V{sub("u")} = {g(Vd)} kN at d'))
    s.append(T(x1, y0 - V300 * kv - 10, f'capacity {f1(V300)} kN', 'dim', 'end', R))
    s.append(LEADER(x0 + xc * pxm, y0 - V300 * kv, x0 + 1.5 * pxm, y0 - 60, f'{f1(xc, 2)} m: change point'))
    s.append(DIMH(x0, x0 + pxm, y0 + 26, '1.0 m', y0 + 4))
    n = NOTES(668, 588, 438, [f's<sub>v</sub> = 0.87 f<sub>y</sub> A<sub>sv</sub> d ÷ 95.35 kN = {f1(sv)} → <span class="r">200</span>',
                              f'at 300 mm: <span class="b">{f1(V300)} kN</span>, reached {f1(xc, 2)} m from the face'])
    return spec('ce-rcc-u3-L1', 'Shear in<br>RC Beams',
                '<span class="hl">200 mm</span> near the supports,<br>300 mm in the middle', s, n, 'SHEAR')


def u3_l2():
    """Torsion: edge beam 300 x 600 (d 550), Vu 120 kN, Tu 30 kN.m from a canopy, M25 Fe415, 10 mm closed stirrups"""
    Ve = 120 + 1.6 * 30 / 0.3; chk(Ve, 280)
    tve = Ve * 1e3 / (300 * 550); chk(tve, 1.70, .003)
    b1, d1 = 300 - 100, 600 - 50 - 46
    sv = 0.87 * 415 * 157.1 / (30e6 / (b1 * d1) + 120e3 / (2.5 * d1)); chk(sv, 144.4, .002)
    s = []
    k = .56; X0, Y0 = 716, 172
    bw, Dh = 300 * k, 600 * k
    s.append(RECT(X0, Y0, bw, Dh, 2.6, '#EFEBDF'))
    # canopy cantilever from the top of the beam
    s.append(PATH(f'M{X0 + bw:.1f} {Y0} H{X0 + bw + 210:.1f} V{Y0 + 40} L{X0 + bw:.1f} {Y0 + 64}', 2.4))
    s.append(HATCH(X0 + bw, Y0, 210, 60, 9, 1, I, 1, .25).replace('<g ', '<g clip-path="url(#cnp)" ', 1)
             + f'<clipPath id="cnp"><path d="M{X0 + bw:.1f} {Y0} H{X0 + bw + 210:.1f} V{Y0 + 40} L{X0 + bw:.1f} {Y0 + 64} Z"/></clipPath>')
    s.append(UDL(X0 + bw + 14, X0 + bw + 200, Y0 - 2, BL, 7, 26) + T(X0 + bw + 108, Y0 - 38, 'canopy load', 'note', 'middle'))
    # closed stirrup with 135 degree hooks
    c = 30 * k; sx0, sy0, sx1, sy1 = X0 + c, Y0 + c, X0 + bw - c, Y0 + Dh - c
    s.append(f'<rect x="{sx0:.1f}" y="{sy0:.1f}" width="{sx1 - sx0:.1f}" height="{sy1 - sy0:.1f}" rx="7" stroke-width="2.6" stroke="{R}"/>')
    s.append(PATH(f'M{sx0 + 8:.1f} {sy0:.1f} l18 18 M{sx0:.1f} {sy0 + 8:.1f} l18 18', 2.4, R))
    bx = [X0 + 50 * k, X0 + bw - 50 * k]
    for xx in (50, 116.7, 183.3, 250):
        s.append(BAR(X0 + xx * k, Y0 + Dh - 50 * k, 6.5))
    for xx in bx:
        s.append(BAR(xx, Y0 + 46 * k, 4.6))
    s.append(BAR(X0 + 50 * k, Y0 + 300 * k, 4.6) + BAR(X0 + bw - 50 * k, Y0 + 300 * k, 4.6))
    s.append(DIMH(X0 + 50 * k, X0 + bw - 50 * k, Y0 + Dh + 34, f'b{sub("1")} = {b1}', Y0 + Dh - 40))
    s.append(DIMV(X0 - 28, Y0 + 46 * k, Y0 + Dh - 50 * k, f'd{sub("1")} = {d1}', X0 + 40 * k, 'l'))
    # torque arrow around the section
    cx, cy, r = X0 + bw / 2, Y0 + Dh / 2, 150
    a0, a1 = math.radians(200), math.radians(330)
    p0 = (cx + r * math.cos(a0), cy + r * .55 * math.sin(a0)); p1 = (cx + r * math.cos(a1), cy + r * .55 * math.sin(a1))
    s.append(PATH(f'M{p0[0]:.1f} {p0[1]:.1f} A{r} {r * .55} 0 0 0 {p1[0]:.1f} {p1[1]:.1f}', 3, BL) if False else '')
    tcx, tcy, tr = X0 + bw + 70, Y0 + 190, 30
    a0, a1 = math.radians(120), math.radians(400)
    q0 = (tcx + tr * math.cos(a0), tcy + tr * math.sin(a0)); q1 = (tcx + tr * math.cos(a1), tcy + tr * math.sin(a1))
    s.append(PATH(f'M{q0[0]:.1f} {q0[1]:.1f} A{tr} {tr} 0 1 1 {q1[0]:.1f} {q1[1]:.1f}', 3, BL)
             + ARR(q1[0] + 2 * math.sin(a1), q1[1] - 2 * math.cos(a1), q1[0] - 14 * math.sin(a1), q1[1] + 14 * math.cos(a1), BL, 3, 14))
    s.append(T(tcx + 44, tcy - 4, f'T{sub("u")} = 30 kN·m', 'dim', col=BL))
    s.append(T(tcx + 44, tcy + 22, f'V{sub("u")} = 120 kN', 'dim'))
    s.append(LEADER(sx1, (sy0 + sy1) / 2 + 60, X0 + bw + 60, Y0 + 330, '10φ closed @ 140', 'start'))
    s.append(T(X0 + bw + 66, Y0 + 356, 'with 135° hooks', 'note'))
    s.append(T(X0 + bw + 66, Y0 + 300, '300 × 600 edge beam', 'note'))
    n = NOTES(668, 588, 438, [f'V<sub>e</sub> = 120 + 1.6 × 30/0.3 = {g(Ve)} kN,  τ<sub>ve</sub> = <span class="b">{f1(tve, 2)}</span>',
                              f's<sub>v</sub> = 56 720 ÷ (297.6 + 95.2) = {f1(sv)} → <span class="r">140 mm</span>'])
    return spec('ce-rcc-u3-L2', 'Torsion<br>&amp; Bond',
                'Closed stirrups at<br><span class="hl">140 mm</span> take the twist', s, n, 'TORSION')


def u3_l3():
    """Curtailment: 6 m span, 300 x 450 (d), 4-16 at midspan, Mu 110 kN.m, two bars stopped (M25 Fe415)"""
    def MR(A):
        xu = 0.87 * 415 * A / (0.36 * 25 * 300)
        return 0.87 * 415 * A * (450 - 0.416 * xu) / 1e6
    M4, M2 = MR(804.2), MR(402.1); chk(M4, 117.7, .002); chk(M2, 62.1, .002)
    xt = (6 - math.sqrt(36 - 4 * M2 * 36 / (110 * 4))) / 2; chk(xt, 1.02, .01)
    xa = xt - 0.45; chk(xa, 0.57, .02)
    s = []
    x0, x1 = 700, 1124; pm = (x1 - x0) / 6
    yt, yb = 168, 224
    s.append(RECT(x0, yt, x1 - x0, yb - yt, 2.6, '#ECE7DA'))
    s.append(PIN(x0, yb) + ROLLER(x1, yb))
    s.append(L(x0 + 8, yb - 9, x1 - 8, yb - 9, 2.6, BL))
    s.append(L(x0 + xa * pm, yb - 17, x1 - xa * pm, yb - 17, 2.6, R))
    s.append(T(x0 + 3 * pm, yt - 12, '2 bars stop, 2 run on (4-16φ at midspan)', 'note', 'middle'))
    # BMD and resistance lines
    y0 = 532; km = 2.0
    pts = ' '.join(f'L{x0 + t * 6 * pm:.1f} {y0 - 110 * 4 * (6 * t) * (6 - 6 * t) / 36 * km:.1f}' for t in [i / 40 for i in range(41)])
    s.append(L(x0, y0, x1, y0, 1.8) + PATH(f'M{x0} {y0} {pts}', 2.6))
    s.append(L(x0, y0 - M4 * km, x1, y0 - M4 * km, 1.6, BL, '9 5') + T(x1 - 8, y0 - M4 * km - 8, f'4 bars: {f1(M4)} kN·m', 'dim', 'end', BL))
    s.append(L(x0, y0 - M2 * km, x1, y0 - M2 * km, 1.6, R, '9 5') + T(x0 + 3 * pm, y0 - M2 * km + 22, f'2 bars: {f1(M2)} kN·m', 'dim', 'middle', R))
    for xx in (xt, 6 - xt):
        s.append(L(x0 + xx * pm, y0 - M2 * km, x0 + xx * pm, yb - 4, 1.2, F, '5 4'))
    for xx in (xa, 6 - xa):
        s.append(L(x0 + xx * pm, yb - 17, x0 + xx * pm, y0 + 8, 1.2, R, '3 4'))
    s.append(DIMH(x0, x0 + xa * pm, y0 + 34, f'{f1(xa, 2)}', y0 + 8))
    s.append(DIMH(x0 + xa * pm, x0 + xt * pm, yb + 78, 'd', yb + 64))
    s.append(T(x0 + xt * pm - 6, y0 - M2 * km - 40, f'{f1(xt, 2)} m', 'dim', 'end'))
    s.append(T(x0 + 3 * pm, y0 - 110 * km + 28, 'M' + sub('u') + ' = 110 kN·m', 'dim', 'middle'))
    n = NOTES(668, 588, 438, [f'cut-off {f1(xt, 2)} m − d (450 mm) → <span class="r">{f1(xa, 2)} m</span>',
                              'V = 59.4 kN ≤ ⅔ × 106.4 = <span class="b">70.9 kN</span>: allowed'])
    return spec('ce-rcc-u3-L3', 'Laps,<br>Cut-offs &amp;<br>Detailing',
                f'Stop the bars at<br><span class="hl">{f1(xa, 2)} m</span>, not {f1(xt, 2)} m', s, n, 'CURTAILMENT')


# ================================================================ unit 4
def u4_l1():
    """Two-way slab 3.4 x 4.4 clear, two adjacent edges discontinuous, corners held down, M20 Fe415"""
    lx, ly = 3.4 + 0.096, 4.4 + 0.088
    r = ly / lx; chk(r, 1.284, .002)
    wu = 1.5 * (0.12 * 25 + 1 + 3); chk(wu, 10.5)
    Mxn = (0.060 + 0.005 * (r - 1.2) / 0.1 * 1) * wu * lx ** 2
    s = []
    x0, y0 = 724, 150; W = 392; H = W * lx / ly
    x1, y1 = x0 + W, y0 + H
    s.append(RECT(x0, y0, W, H, 2.8, '#F3EFE4'))
    # continuous edges (right, bottom): slab carries on, hatched beam strip
    s.append(HATCH(x1, y0, 22, H + 22, 7, 1, I, 1, .5) + HATCH(x0, y1, W, 22, 7, 1, I, 1, .5))
    s.append(PATH(f'M{x1 + 22} {y0 - 10} V{y1 + 22} H{x0 - 10}', 1.2, F, dash='9 5'))
    s.append(T(x1 + 30, y0 + H / 2, 'continuous', 'note', extra=f'transform="rotate(90 {x1 + 30} {y0 + H / 2})"'))
    s.append(T(x0 + W / 2, y1 + 46, 'continuous', 'note', 'middle'))
    s.append(T(x0 - 10, y0 + H / 2, 'discontinuous', 'note', 'middle', extra=f'transform="rotate(-90 {x0 - 10} {y0 + H / 2})"'))
    s.append(T(x0 + W * .72, y0 - 10, 'discontinuous', 'note', 'middle'))
    # bottom bars both ways
    for k in range(1, 8):
        yy = y0 + H * k / 8
        s.append(L(x0 + 10, yy, x1 - 10, yy, 1.4, BL))
    for k in range(1, 10):
        xx = x0 + W * k / 10
        s.append(L(xx, y0 + 10, xx, y1 - 10, 1.4, R))
    # torsion mesh at the corner of the two discontinuous edges
    m = 0.70 * W / ly
    s.append(RECT(x0, y0, m, m, 2.2, 'none', I) + HATCH(x0, y0, m, m, 6, 1, I, 1, .8) + HATCH(x0, y0, m, m, 6, -1, I, 1, .8))
    s.append(LEADER(x0 + m - 6, y0 + m - 6, x0 + m + 40, y0 + m + 40, 'torsion mesh 0.70 m'))
    s.append(DIMH(x0, x0 + W * .45, y0 - 32, f'l{sub("y")} = {f1(ly, 3)} m', None) if False else DIMH(x0, x1, y0 - 40, f'l{sub("y")} = {f1(ly, 3)} m', y0 - 26))
    s.append(DIMV(x0 - 40, y0, y1, f'l{sub("x")} = {f1(lx, 3)} m', None, 'l', rot=True))
    s.append(T(x0 + W * .55, y0 + H * .56, f'8φ @ 260 both ways', 'dim', 'middle'))
    s.append(T(x0 + W * .55, y0 + H * .56 + 24, 'bottom', 'note', 'middle'))
    s.append(T(x1 - 6, y1 - 12, f'8φ @ 190 top', 'note', 'end', R))
    n = NOTES(668, 588, 438, [f'l<sub>y</sub>/l<sub>x</sub> = {f1(ly, 3)}/{f1(lx, 3)} = <span class="r">{f1(r, 3)} ≤ 2</span>: two-way',
                              f'w<sub>u</sub> = {f1(wu, 1)} kN/m²,  D = <span class="b">120 mm</span>,  8φ bars'])
    return spec('ce-rcc-u4-L1', 'One-way &amp;<br>Two-way<br>Slabs',
                f'l<sub>y</sub>/l<sub>x</sub> = {f1(r, 2)}:<br>the slab is <span class="hl">two-way</span>', s, n, 'SLABS')


def u4_l2():
    """Dog-legged stair flight: rise 160, tread 300, 10 risers, landings 1.25 m, waist 180, M20 Fe415"""
    going = 9 * 0.300; chk(going, 2.7)
    span = going + 2 * min(1.25 / 2, 1.0); chk(span, 3.95)
    sf = math.hypot(160, 300) / 300; chk(sf, 1.1333, .001)
    wu = 1.5 * (25 * 0.18 * sf + 25 * 0.16 / 2 + 1 + 3); chk(wu, 16.65, .002)
    Mu = wu * span ** 2 / 8; chk(Mu, 32.47, .002)
    s = []
    k = 88  # px per m
    xl0 = 676; yl = 452
    xs0 = xl0 + 1.25 * k
    xs1 = xs0 + going * k
    ytop = yl - 1.6 * k
    tk = 0.18 * k                 # landing slab thickness = waist
    wv = 0.18 * sf * k            # waist measured vertically
    # bottom landing, nine treads and ten risers, top landing
    p = f'M{xl0} {yl} H{xs0:.1f}'
    for i in range(9):
        p += f' V{yl - (i + 1) * 0.16 * k:.1f} H{xs0 + (i + 1) * 0.3 * k:.1f}'
    p += f' V{ytop:.1f} H{xs1 + 1.25 * k:.1f} V{ytop + tk:.1f}'
    # soffit: parallel to the line through the inner corners, one waist below it
    ya, yb_ = yl + wv, yl - 9 * 0.16 * k + wv
    p += f' H{xs1 + 0.02 * k:.1f} L{xs1:.1f} {yb_:.1f} L{xs0:.1f} {ya:.1f} L{xs0 - 0.1 * k:.1f} {yl + tk:.1f} H{xl0} Z'
    s.append(PATH(p, 2.6, fill='#ECE7DA'))
    ang = math.atan2(9 * 0.16, going)
    s.append(L(xs0 + 4, ya - 6, xs1 - 2, yb_ - 6, 2.6, R))
    mx, my = xs0 + going * k * .5, (ya + yb_) / 2 + 30
    s.append(T(mx, my, '12φ @ 170', 'dim', 'middle', R, f'transform="rotate({-math.degrees(ang):.1f} {mx:.1f} {my:.1f})"'))
    s.append(LEADER(xs0 + 2.0 * k, ya - 2.0 / going * 9 * 0.16 * k - wv / 2, xs0 + 2.3 * k, yl + 30, 'waist 180 mm'))
    s.append(T(xs0 + 3 * 0.3 * k - 8, yl - 3 * 0.16 * k - 10, 'R 160', 'note', 'end'))
    s.append(T(xs0 + 6.5 * 0.3 * k, yl - 7 * 0.16 * k - 12, 'T 300', 'note', 'middle'))
    # supports at the landing mid-widths (effective span)
    for xx, yy in ((xl0 + 0.625 * k, yl + tk), (xs1 + 0.625 * k, ytop + tk)):
        s.append(arrowhead(xx, yy + 2, 'u', BL, 12) + L(xx, yy + 12, xx, yy + 40, 2.4, BL))
    s.append(DIMH(xl0 + 0.625 * k, xs1 + 0.625 * k, ytop - 64, f'effective span {f1(span, 2)} m', ytop - 12))
    s.append(DIMH(xs0, xs1, yl + 84, f'going {f1(going, 1)} m', yl + 30))
    s.append(DIMH(xl0, xs0, yl + 84, '1.25 m'))
    s.append(T(xl0 + 0.6 * k, yl - 12, 'landing', 'note', 'middle'))
    s.append(T(xs1 + 0.62 * k, ytop - 10, 'landing', 'note', 'middle'))
    n = NOTES(668, 588, 438, [f'span = 2.7 + 2 × 0.625 = <span class="b">{f1(span, 2)} m</span>',
                              f'M<sub>u</sub> = {f1(wu, 2)} × {f1(span, 2)}²/8 = <span class="r">{f1(Mu, 2)} kN·m/m</span>'])
    return spec('ce-rcc-u4-L2', 'Cantilevers,<br>Continuous<br>Slabs &amp; Stairs',
                f'The flight spans<br><span class="hl">{f1(span, 2)} m</span>, not 2.7 m', s, n, 'STAIRCASE')


def u4_l3():
    """Yield lines: 10 mm @ 150 both ways, d 100, M20 Fe415; 4 x 4 m square and 4 x 6 m rectangle, simply supported"""
    A = 1000 * 78.54 / 150
    xu = 0.87 * 415 * A / (0.36 * 20 * 1000); chk(xu, 26.26, .002)
    m = 0.87 * 415 * A * (100 - 0.42 * xu) / 1e6; chk(m, 16.82, .002)
    wsq = 24 * m / 16; chk(wsq, 25.23, .002)
    a = 4 / 6
    wr = 24 * m / (4 ** 2 * (math.sqrt(3 + a * a) - a) ** 2); chk(wr, 17.84, .002)
    # b from the minimising pattern: b = (lx/2) / tan, closed form b = l_x/(2 a') ... take the book's 2.38 m and confirm by work
    def wb(bv):  # virtual work, deflection 1 at the ridge, lx = 4, ly = 6
        Ein = m * (2 * 6 / 2 + 2 * 4 / bv) * 1   # long edges: rotation 1/2 over 6 m each; short edges: 1/b over 4 m each
        Eext = 1 * (4 * (6 - 2 * bv) / 2 + 4 * bv * 2 / 3 * 1 / 1 * 1 / 2 * 1)  # ridge prism + end pyramids (volume)
        Eext = 4 * (6 - 2 * bv) / 2 + 2 * (4 * bv / 3) + 0
        return Ein / Eext
    bmin = min((wb(b / 100), b / 100) for b in range(100, 300))
    chk(bmin[0], 17.84, .003); chk(bmin[1], 2.38, .02)
    bb = 2.38
    s = []
    x0, y0, k = 704, 166, 66
    W, H = 6 * k, 4 * k
    s.append(RECT(x0, y0, W, H, 2.8, '#F3EFE4'))
    for (xa, ya, w, h) in ((x0 - 14, y0 - 14, W + 28, 14), (x0 - 14, y0 + H, W + 28, 14), (x0 - 14, y0, 14, H), (x0 + W, y0, 14, H)):
        s.append(HATCH(xa, ya, w, h, 6, 1, I, 1, .55))
    r0, r1, ym = x0 + bb * k, x0 + W - bb * k, y0 + H / 2
    yl = f'M{x0} {y0} L{r0:.1f} {ym} L{x0} {y0 + H} M{x0 + W} {y0} L{r1:.1f} {ym} L{x0 + W} {y0 + H} M{r0:.1f} {ym} H{r1:.1f}'
    s.append(PATH(yl, 3.4, R))
    s.append(DIMH(x0, r0, y0 - 40, f'b = {f1(bb, 2)} m', y0 - 16))
    s.append(DIMH(x0, x0 + W, y0 + H + 52, '6 m', y0 + H + 18))
    s.append(DIMV(x0 + W + 34, y0, y0 + H, '4 m', x0 + W + 16, 'r'))
    s.append(T((r0 + r1) / 2, ym - 12, 'ridge', 'note', 'middle', R))
    # small square slab with its X pattern
    sx, sy, sk = 1010, 486, 18
    s.append(RECT(sx, sy, 4 * sk * 1.2, 4 * sk * 1.2, 2.2) + PATH(f'M{sx} {sy} l{4 * sk * 1.2} {4 * sk * 1.2} M{sx + 4 * sk * 1.2} {sy} l{-4 * sk * 1.2} {4 * sk * 1.2}', 2.4, BL))
    s.append(T(sx - 10, sy + 36, '4 × 4 m:', 'note', 'end') + T(sx - 10, sy + 60, f'{f1(wsq, 2)} kN/m²', 'dim', 'end', BL))
    n = NOTES(668, 566, 300, [f'm = <span class="b">{f1(m, 2)} kN·m/m</span>',
                              f'4 × 6 m: w<sub>u</sub> = <span class="r">{f1(wr, 2)} kN/m²</span>'])
    return spec('ce-rcc-u4-L3', 'Flat Slabs<br>&amp; Yield<br>Lines',
                f'The weakest pattern wins:<br><span class="hl">{f1(wr, 2)} kN/m²</span>', s, n, 'YIELD LINES')


# ================================================================ unit 5
def u5_l1():
    """Short tied column 400 x 400, 3.0 m, Pu 2000 kN, M20 Fe415: 6-25 with 8 mm ties @ 300"""
    Asc = (2e6 - 0.4 * 20 * 160000) / (0.67 * 415 - 0.4 * 20); chk(Asc, 2666, .002)
    Ap = 6 * 490.9
    Pu = (0.4 * 20 * (160000 - Ap) + 0.67 * 415 * Ap) / 1e3; chk(Pu, 2075.3, .002)
    s = []
    k = .62; X0, Y0 = 714, 196
    a = 400 * k
    s.append(RECT(X0, Y0, a, a, 2.8, '#EFEBDF'))
    c = 48 * k
    s.append(f'<rect x="{X0 + c:.1f}" y="{Y0 + c:.1f}" width="{a - 2 * c:.1f}" height="{a - 2 * c:.1f}" rx="6" stroke="{R}" stroke-width="2.4"/>')
    s.append(L(X0 + a / 2, Y0 + c, X0 + a / 2, Y0 + a - c, 2.4, R))
    bc = c + 12.5 * k + 2
    for yy in (Y0 + bc, Y0 + a - bc):
        for xx in (X0 + bc, X0 + a / 2, X0 + a - bc):
            s.append(BAR(xx, yy, 9))
    s.append(DIMH(X0, X0 + a, Y0 - 26, '400', Y0 - 4))
    s.append(DIMV(X0 - 26, Y0, Y0 + a, '400', X0 - 4, 'l'))
    s.append(T(X0 + a / 2, Y0 + a + 30, '6-25φ = 2945 mm² (1.84 %)', 'note', 'middle'))
    s.append(LEADER(X0 + a / 2, Y0 + a / 2 + 30, X0 + a / 2 + 60, Y0 + a / 2 + 70, 'link', 'start'))
    # elevation with ties at 300 mm
    ex, ew, ey0, ey1 = 1048, 54, 170, 520
    s.append(RECT(ex, ey0, ew, ey1 - ey0, 2.6, '#ECE7DA'))
    n_t = 11
    for i in range(n_t):
        yy = ey0 + 10 + (ey1 - ey0 - 20) * i / (n_t - 1)
        s.append(L(ex + 6, yy, ex + ew - 6, yy, 1.8, R))
    s.append(L(ex + 12, ey0 + 4, ex + 12, ey1 - 4, 1.6) + L(ex + ew - 12, ey0 + 4, ex + ew - 12, ey1 - 4, 1.6))
    s.append(ARR(ex + ew / 2, ey0 - 60, ex + ew / 2, ey0 - 4, BL, 3.2, 14) + T(ex + ew / 2 - 12, ey0 - 40, f'P{sub("u")} = 2000 kN', 'dim', 'end', BL))
    s.append(DIMV(ex + ew + 24, ey0, ey1, '3.0 m', ex + ew + 4, 'r'))
    s.append(T(ex + ew / 2, ey1 + 26, '8φ ties @ 300', 'note', 'middle', R))
    n = NOTES(668, 588, 440, [f'A<sub>sc</sub> = 720 000 ÷ 270.05 = {f1(Asc, 0)} mm²',
                              f'6-25φ: P<sub>u</sub> = 1256.4 + 818.9 = <span class="r">{f1(Pu, 0)} kN</span>'])
    return spec('ce-rcc-u5-L1', 'Short<br>Columns',
                f'Six 25 mm bars carry<br><span class="hl">{f1(Pu, 0)} kN</span> ≥ 2000 kN', s, n, 'AXIAL COLUMN')


def column_PM(xu, b=300, D=500, fck=20, dp=58, As1=1256.6, As2=1256.6):
    """axial load and moment about the centroid (kN, kN.m) for a neutral axis depth xu (IS 456 strain compatibility)"""
    if xu <= D:
        C = 0.36 * fck * b * xu; xc = 0.416 * xu
        eps = lambda y: 0.0035 * (xu - y) / xu
    else:
        gg = (4 / (7 * xu / D - 3)) ** 2
        C = 0.446 * fck * b * D * (1 - 4 * gg / 21)
        xc = (0.5 - 8 * gg / 49) / (1 - 4 * gg / 21) * D
        eps = lambda y: 0.002 * (xu - y) / (xu - 3 * D / 7)
    P, M = C, C * (D / 2 - xc)
    for y, A in ((dp, As1), (D - dp, As2)):
        e = eps(y); f = fs415(e)
        if e > 0: f -= 0.446 * fck
        P += f * A; M += f * A * (D / 2 - y)
    return P / 1e3, M / 1e6


def u5_l2():
    """Interaction: 300 x 500 column, 8-20 (4 on each 300 face), d' 58, M20 Fe415, Pu 1200 kN, Mu 150 kN.m"""
    lo, hi = 300.0, 500.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if column_PM(mid)[0] < 1200: lo = mid
        else: hi = mid
    xu = (lo + hi) / 2; chk(xu, 398.9, .002)
    P_, M_ = column_PM(xu); chk(M_, 173.9, .003)
    pts = [column_PM(x) for x in [20 + 5 * i for i in range(97)] + [500 + 20 * i for i in range(1, 60)]]
    Puz = (0.45 * 20 * (150000 - 2513) + 0.75 * 415 * 2513) / 1e3
    lo, hi = 1.0, 300.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if column_PM(mid)[0] < 0: lo = mid
        else: hi = mid
    pts = [(p, max(mm, 0)) for p, mm in pts if 0 <= p < Puz] + [(Puz, 0), (0.0, column_PM((lo + hi) / 2)[1])]
    s = []
    ox, oy, kx, ky = 732, 506, 1.75, 0.152  # M axis right, P axis up
    s.append(ARR(ox, oy, ox + 360, oy, I, 2, 10) + ARR(ox, oy, ox, oy - 360, I, 2, 10))
    s.append(T(ox + 360, oy + 50, 'M (kN·m)', 'lab2', 'end') + T(ox - 10, oy - 352, 'P (kN)', 'lab2', 'end'))
    curve = 'M' + ' L'.join(f'{ox + mm * kx:.1f} {oy - p * ky:.1f}' for p, mm in sorted(pts))
    s.append(PATH(curve, 2.8))
    for v in (50, 100, 150, 200):
        s.append(L(ox + v * kx, oy, ox + v * kx, oy + 6, 1.4) + T(ox + v * kx, oy + 24, str(v), 'note', 'middle'))
    for v in (500, 1000, 1500, 2000):
        s.append(L(ox - 6, oy - v * ky, ox, oy - v * ky, 1.4) + T(ox - 10, oy - v * ky + 5, str(v), 'note', 'end'))
    yP = oy - 1200 * ky
    s.append(L(ox, yP, ox + M_ * kx, yP, 1.3, F, '6 5'))
    s.append(BAR(ox + 150 * kx, yP, 7, R) + T(ox + 150 * kx - 10, yP - 14, '(150, 1200)', 'dim', 'end', R))
    s.append(BAR(ox + M_ * kx, yP, 6, BL) + LEADER(ox + M_ * kx + 4, yP + 4, ox + M_ * kx + 44, yP + 44, f'capacity {f1(M_)} kN·m', 'start'))
    # small section sketch
    sx, sy, kk = 1030, 150, .24
    s.append(RECT(sx, sy, 300 * kk, 500 * kk, 2.2, '#EFEBDF'))
    for yy in (58, 442):
        for i in range(4):
            s.append(BAR(sx + (40 + i * 73.3) * kk, sy + yy * kk, 3.4))
    s.append(T(sx + 150 * kk, sy + 500 * kk + 22, '8-20φ', 'note', 'middle'))
    n = NOTES(668, 588, 330, ['at 1200 kN: x<sub>u</sub> = 398.9 mm',
                              f'M<sub>R</sub> = <span class="b">{f1(M_)}</span> ≥ <span class="r">150 kN·m</span>'])
    return spec('ce-rcc-u5-L2', 'Columns<br>with<br>Moments',
                f'{f1(M_, 0)} kN·m ≥ 150: the<br>point is <span class="hl">inside</span>', s, n, 'INTERACTION')


def u5_l3():
    """Isolated footing: column 300 x 500, 1200 kN service, SBC 200, footing 2.7 x 2.5 x 600 (d 534), M20 Fe415"""
    q = 1.5 * 1200 / 6.75; chk(q, 266.67, .001)
    d = 534
    V1 = q * 2.5 * (1.10 - 0.534); chk(V1, 377.3, .002)
    t1 = V1 * 1e3 / (2500 * d); chk(t1, 0.283, .005)
    Vp = 1800 - q * (0.5 + 0.534) * (0.3 + 0.534); chk(Vp, 1570.0, .002)
    tp = Vp * 1e3 / (2 * (500 + 300 + 2 * 534) * d); chk(tp, 0.787, .003)
    s = []
    k = 148; x0, y0 = 716, 150
    W, H = 2.7 * k, 2.5 * k
    s.append(RECT(x0, y0, W, H, 2.8, '#F3EFE4'))
    cx, cy = x0 + W / 2, y0 + H / 2
    cw, ch = 0.5 * k, 0.3 * k
    # one-way shear sections at d from the column faces; the loaded strips beyond them
    for sgn in (-1, 1):
        xs = cx + sgn * (cw / 2 + 0.534 * k)
        xe = x0 if sgn < 0 else x0 + W
        s.append(HATCH(min(xs, xe), y0, abs(xe - xs), H, 8, sgn, BL, 1, .45))
        s.append(L(xs, y0 - 12, xs, y0 + H + 12, 2.2, BL, '10 5'))
    # punching perimeter at d/2
    pw, ph = (0.5 + 0.534) * k, (0.3 + 0.534) * k
    s.append(RECT(cx - pw / 2, cy - ph / 2, pw, ph, 2.2, 'none', R, '7 5'))
    s.append(RECT(cx - cw / 2, cy - ch / 2, cw, ch, 2.6, '#D9D3C4'))
    s.append(DIMH(x0, x0 + W, y0 - 30, '2.7 m', y0 - 4))
    s.append(DIMV(x0 + W + 26, y0, y0 + H, '2.5 m', x0 + W + 4, 'r'))
    s.append(T(cx, cy + ch / 2 + 22, '300 × 500', 'note', 'middle'))
    s.append(LEADER(cx + pw / 2, cy - ph / 2 + 10, cx + pw / 2 + 28, cy - ph / 2 - 40, f'punching: {f1(tp, 3)} ≤ 1.118', 'start'))
    s.append(T(x0 + 52, y0 + H - 14, f'τ{sub("v")} = {f1(t1, 3)}', 'dim', 'middle', BL))
    s.append(T(cx + cw / 2 + 0.534 * k / 2, y0 + H + 30, 'd', 'dim', 'middle'))
    s.append(DIMH(cx + cw / 2, cx + cw / 2 + 0.534 * k, y0 + H + 14, ''))
    n = NOTES(668, 588, 440, [f'one-way shear: τ<sub>v</sub> <span class="b">{f1(t1, 3)}</span> ≤ τ<sub>c</sub> 0.293 N/mm²',
                              f'punching {f1(tp, 3)} ≤ 1.118;  D = <span class="r">600 mm</span>'])
    return spec('ce-rcc-u5-L3', 'Isolated &amp;<br>Combined<br>Footings',
                f'<span class="hl">One-way shear</span><br>sets D = 600 mm', s, n, 'FOOTING')


def u5_l4():
    """Cantilever retaining wall: 4.5 m, base 2.7 (toe 0.9, heel 1.5) x 0.35, stem 0.3 -> 0.2, gamma 18, phi 30, mu 0.5"""
    Ka = 1 / 3
    Pa = 0.5 * Ka * 18 * 4.5 ** 2; chk(Pa, 60.75)
    W_ = 20.75 + 5.19 + 23.62 + 112.05; chk(W_, 161.61, .001)
    fr = 0.9 * 0.5 * W_; chk(fr, 72.7, .002)
    push = 1.4 * Pa; chk(push, 85.0, .002)
    MR, MO = 278.23, Pa * 1.5
    xr = (MR - MO) / W_; e = 1.35 - xr
    pmax = W_ / 2.7 * (1 + 6 * e / 2.7); pmin = W_ / 2.7 * (1 - 6 * e / 2.7)
    chk(pmax, 85.4, .003); chk(pmin, 34.3, .01)
    s = []
    k = 74; x0, yb = 716, 486   # toe tip, underside of base
    B, tb = 2.7 * k, 0.35 * k
    st0 = x0 + 0.9 * k; st1 = st0 + 0.3 * k
    ytop = yb - 4.5 * k
    s.append(RECT(x0, yb - tb, B, tb, 2.6, '#ECE7DA'))
    s.append(PATH(f'M{st0:.1f} {yb - tb:.1f} L{st1 - 0.2 * k:.1f} {ytop:.1f} H{st1:.1f} V{yb - tb:.1f}', 2.6, fill='#ECE7DA'))
    # backfill over the heel
    s.append(HATCH(st1, ytop, x0 + B - st1, yb - tb - ytop, 12, 1, I, 1, .25) + L(st1, ytop, x0 + B + 30, ytop, 2))
    s.append(T(st1 + 70, ytop + 40, 'backfill', 'note', 'middle') + T(st1 + 70, ytop + 64, 'γ 18, φ 30°', 'note', 'middle'))
    # active pressure triangle at the back of the heel
    xh = x0 + B
    pb = Ka * 18 * 4.5
    s.append(PATH(f'M{xh:.1f} {ytop:.1f} V{yb:.1f} H{xh + pb * 3.2:.1f} Z', 2.2, BL) + HATCH(xh, ytop, pb * 3.2, yb - ytop, 7, 1, BL, 1, .4).replace('<g ', '<g clip-path="url(#ka)" ', 1)
             + f'<clipPath id="ka"><path d="M{xh:.1f} {ytop:.1f} V{yb:.1f} H{xh + pb * 3.2:.1f} Z"/></clipPath>')
    s.append(ARR(xh + 112, yb - 1.5 * k, xh + 4, yb - 1.5 * k, BL, 3, 14) + T(xh + 116, yb - 1.5 * k - 10, f'P{sub("a")} = {f1(Pa, 2)} kN', 'dim', col=BL))
    s.append(T(xh + 116, yb - 1.5 * k + 16, 'at 1.5 m', 'note'))
    # base pressure
    kp = 0.62
    s.append(PATH(f'M{x0} {yb} V{yb + pmax * kp:.1f} L{x0 + B:.1f} {yb + pmin * kp:.1f} V{yb}', 2, I))
    s.append(T(x0 - 6, yb + pmax * kp + 4, f'{f1(pmax)}', 'note', 'end') + T(x0 + B + 6, yb + pmin * kp + 4, f'{f1(pmin)} kN/m²', 'note'))
    # sliding: friction against push, and the key
    s.append(ARR(x0 + B * .15, yb + 74, x0 + B * .6, yb + 74, R, 2.6, 12) + T(x0 + B * .6 + 8, yb + 80, f'friction {f1(fr)} &lt; {f1(push)} kN', 'dim', col=R))
    s.append(RECT(st0 + 4, yb, 0.3 * k - 8, 26, 2, 'none', R, '6 4') + T(st0 - 8, yb + 22, 'key', 'note', 'end', R))
    s.append(DIMV(st0 - 30, ytop, yb - tb, '4.15 m stem', None, 'l', rot=True))
    s.append(DIMH(x0, st0, yb - tb - 18, '0.9'))
    s.append(DIMH(st1, x0 + B, yb - tb - 18, 'heel 1.5'))
    n = NOTES(668, 600, 440, [f'P<sub>a</sub> = ½ × ⅓ × 18 × 4.5² = <span class="b">{f1(Pa, 2)} kN</span>',
                              f'0.9 × 0.5 × {f1(W_, 1)} = <span class="r">{f1(fr)} &lt; {f1(push)} kN</span>: key'])
    return spec('ce-rcc-u5-L4', 'Retaining<br>Walls &amp;<br>Water Tanks',
                f'Friction {f1(fr)} kN<br>&lt; push <span class="hl">{f1(push)} kN</span>', s, n, 'RETAINING WALL')


# ================================================================ unit 6
def u6_l1():
    """Prestress: 200 x 400, P = 400 kN; tendon 100 mm below the centroid; M = 56 kN.m"""
    A, Z = 200 * 400, 200 * 400 ** 2 / 6
    pa, pe, mz = 400e3 / A, 400e3 * 100 / Z, 56e6 / Z
    chk(pa, 5); chk(pe, 7.5); chk(mz, 10.5)
    top0, bot0 = pa - pe, pa + pe
    top1, bot1 = top0 + mz, bot0 - mz; chk(top1, 8); chk(bot1, 2)
    s = []
    k = .62; X0, Y0 = 716, 176
    bw, Dh = 200 * k, 400 * k
    s.append(RECT(X0, Y0, bw, Dh, 2.6, '#EFEBDF'))
    s.append(L(X0 - 14, Y0 + Dh / 2, X0 + bw + 14, Y0 + Dh / 2, 1.2, F, '10 4 2 4'))
    s.append(BAR(X0 + bw / 2, Y0 + Dh / 2 + 100 * k, 8, BL))
    s.append(DIMV(X0 + bw / 2 + 22, Y0 + Dh / 2, Y0 + Dh / 2 + 100 * k, '', None, 'r') + T(X0 + bw / 2 + 4, Y0 + Dh / 2 + 100 * k + 30, 'e = 100', 'note', 'middle'))
    s.append(DIMH(X0, X0 + bw, Y0 - 24, '200', Y0 - 4) + DIMV(X0 - 24, Y0, Y0 + Dh, '400', X0 - 4, 'l'))
    s.append(T(X0 + bw / 2, Y0 + Dh + 30, 'P = 400 kN', 'dim', 'middle', BL))
    ks = 4.2
    def diag(ax, t, b_, col, lab, inner=False):
        p = f'M{ax} {Y0} H{ax + t * ks:.1f} L{ax + b_ * ks:.1f} {Y0 + Dh:.1f} H{ax} Z'
        out = L(ax, Y0 - 8, ax, Y0 + Dh + 8, 1.6) + PATH(p, 2.4, col)
        out += f'<clipPath id="d{ax}"><path d="{p}"/></clipPath>' + HATCH(ax - 70, Y0, 140, Dh, 8, 1, col, 1, .4).replace('<g ', f'<g clip-path="url(#d{ax})" ', 1)
        out += T(ax + t * ks + (6 if t >= 0 else -6), Y0 - 8, f'{g(t)}', 'dim', 'start' if t >= 0 else 'end', col) if not inner else T(ax + t * ks - 6, Y0 - 8, f'{g(t)}', 'dim', 'end', col)
        bx_ = ax - 6 if inner else ax + b_ * ks + (6 if b_ >= 0 else -6)
        out += T(bx_, Y0 + Dh + 22, f'{g(b_)}', 'dim', 'end' if (inner or b_ < 0) else 'start', col)
        out += T(ax, Y0 + Dh + 54, lab, 'lab2', 'middle')
        return out
    s.append(diag(900, top0, bot0, BL, 'prestress', True))
    s.append(T(970, Y0 + Dh / 2 + 8, '+', 'lab', 'middle'))
    s.append(diag(1030, mz, -mz, R, 'load'))
    s.append(T(1086, Y0 + Dh / 2 + 8, '=', 'lab', 'middle'))
    s.append(diag(1104, top1, bot1, I, 'final'))
    s.append(T(1000, Y0 + Dh + 84, 'N/mm², compression +', 'note', 'middle'))
    n = NOTES(668, 588, 440, [f'P/A = {g(pa)},  Pe/Z = {g(pe)},  M/Z = {g(mz)} N/mm²',
                              f'top <span class="b">{g(top1)}</span>, bottom <span class="b">{g(bot1)}</span> (concentric <span class="r">−5.5</span>: cracks)'])
    return spec('ce-rcc-u6-L1', 'Prestressing<br>Principles',
                'Under 56 kN·m there is<br><span class="hl">no tension</span> anywhere', s, n, 'PRESTRESS')


def u6_l2():
    """Friction and draw-in: 20 m girder, parabolic tendon, sag 400, jacked to 1200 kN, mu 0.30, k 0.0020, slip 5 mm"""
    alpha = 8 * 0.4 / 20
    PL = 1200 * math.exp(-(0.30 * alpha + 0.0020 * 20)); chk(PL, 1098.9, .001)
    p = (1200 - PL) / 20; chk(p, 5.054, .002)
    ls = math.sqrt(195000 * 1000 * 5 / p) / 1000; chk(ls, 13.89, .002)
    P0 = 1200 - 2 * p * ls; chk(P0, 1059.6, .001)
    s = []
    x0, x1 = 726, 1116; km = (x1 - x0) / 20
    yt, yb = 168, 236
    s.append(RECT(x0, yt, x1 - x0, yb - yt, 2.6, '#ECE7DA'))
    s.append(L(x0 - 10, (yt + yb) / 2, x1 + 10, (yt + yb) / 2, 1.2, F, '10 4 2 4'))
    tend = ' '.join(f'L{x0 + t * (x1 - x0):.1f} {(yt + yb) / 2 + 26 * 4 * t * (1 - t):.1f}' for t in [i / 30 for i in range(31)])
    s.append(PATH(f'M{x0} {(yt + yb) / 2} {tend}', 2.6, BL))
    s.append(RECT(x0 - 42, (yt + yb) / 2 - 12, 30, 24, 2.2) + L(x0 - 12, (yt + yb) / 2, x0, (yt + yb) / 2, 2.4))
    s.append(T(x0 - 27, yt - 12, 'jack', 'note', 'middle'))
    s.append(DIMH(x0, x1, yt - 38, '20 m', yt - 4))
    s.append(T((x0 + x1) / 2 + 8, yb - 8, 'sag 400', 'note'))
    # force along the tendon
    y0 = 528; fk = 1.55; base = 1040
    Y = lambda P: y0 - (P - base) * fk
    s.append(L(x0, y0, x1, y0, 1.6) + L(x0, Y(1212), x0, y0, 1.6) + T(x1, y0 - 8, 'force along the tendon', 'note', 'end'))
    s.append(PATH(f'M{x0} {Y(1200):.1f} L{x1} {Y(PL):.1f}', 2.6, I))
    s.append(PATH(f'M{x0} {Y(P0):.1f} L{x0 + ls * km:.1f} {Y(1200 - p * ls):.1f}', 2.6, R))
    s.append(HATCH(x0, Y(1200), ls * km, Y(P0) - Y(1200), 7, 1, R, 1, .4).replace('<g ', '<g clip-path="url(#di)" ', 1)
             + f'<clipPath id="di"><path d="M{x0} {Y(1200):.1f} L{x0 + ls * km:.1f} {Y(1200 - p * ls):.1f} L{x0} {Y(P0):.1f} Z"/></clipPath>')
    s.append(T(x0 + 8, Y(1200) - 10, '1200 kN', 'dim'))
    s.append(T(x0 + 8, Y(P0) + 24, f'{f1(P0)} after lock-off', 'dim', col=R))
    s.append(T(x1, Y(PL) + 26, f'{f1(PL)} kN', 'dim', 'end'))
    s.append(L(x0 + ls * km, Y(1200 - p * ls) - 8, x0 + ls * km, y0, 1.2, F, '5 4'))
    s.append(DIMH(x0, x0 + ls * km, y0 + 28, f'setting length {f1(ls, 2)} m', y0 + 4))
    n = NOTES(668, 600, 440, [f'far end: 1200 e<sup>−0.088</sup> = <span class="b">{f1(PL)} kN</span>',
                              f'l<sub>s</sub> = <span class="r">{f1(ls, 2)} m</span>;  jack end {f1(P0)} kN'])
    return spec('ce-rcc-u6-L2', 'Prestress<br>Losses',
                f'1200 kN at the jack,<br><span class="hl">{f1(PL, 0)} kN</span> at the far end', s, n, 'LOSSES')


def u6_l3():
    """End block: 400 wide x 500 deep, 1000 kN through a 200 x 200 plate, f_ci 40, Fe415 links"""
    fb = 1e6 / 40000; chk(fb, 25)
    fbper = min(0.48 * 40 * 2, 0.8 * 40); chk(fbper, 32)
    Fv = (0.32 - 0.3 * 200 / 500) * 1000; chk(Fv, 200)
    Fh = (0.32 - 0.3 * 200 / 400) * 1000; chk(Fh, 170)
    Av = Fv * 1e3 / (0.87 * 415); chk(Av, 554, .002)
    s = []
    # end face (left): 400 x 500 with the plate
    k = .40; fx, fy = 694, 200
    s.append(RECT(fx, fy, 400 * k, 500 * k, 2.6, '#EFEBDF'))
    s.append(RECT(fx + 100 * k, fy + 150 * k, 200 * k, 200 * k, 2.4, '#D9D3C4'))
    s.append(f'<circle cx="{fx + 200 * k:.1f}" cy="{fy + 250 * k:.1f}" r="12" stroke-width="2"/>')
    s.append(DIMH(fx, fx + 400 * k, fy - 24, '400', fy - 4))
    s.append(DIMV(fx - 22, fy, fy + 500 * k, '500', fx - 4, 'l'))
    s.append(T(fx + 200 * k, fy + 500 * k + 28, 'end face', 'lab2', 'middle'))
    s.append(T(fx + 200 * k, fy + 150 * k - 8, '200 × 200', 'note', 'middle'))
    # side view: the bursting zone and the links
    sx, sy, kk = 944, 200, .40
    Dz = 500 * kk
    s.append(PATH(f'M{sx + 260} {sy} H{sx} V{sy + Dz:.1f} H{sx + 260}', 2.6))
    s.append(PATH(f'M{sx + 260} {sy - 6} l-6 8 l6 8 M{sx + 260} {sy + Dz - 10:.1f} l-6 8 l6 8', 1.4))
    s.append(RECT(sx - 8, sy + 150 * kk, 8, 200 * kk, 2.2, '#D9D3C4'))
    s.append(ARR(sx - 64, sy + Dz / 2, sx - 10, sy + Dz / 2, BL, 3, 13) + T(sx - 40, sy + Dz / 2 + 28, '1000 kN', 'dim', 'middle', BL))
    for dd in (50, 190, 330, 470):
        xx = sx + dd * kk
        s.append(L(xx, sy + 8, xx, sy + Dz - 8, 2.6, R))
    # spreading lines (compression fan) and the bursting tension zone
    s.append(PATH(f'M{sx} {sy + 150 * kk:.1f} Q{sx + 120} {sy + 40} {sx + 220} {sy + 8} M{sx} {sy + 350 * kk:.1f} Q{sx + 120} {sy + Dz - 40:.1f} {sx + 220} {sy + Dz - 8:.1f}', 1.6, BL, dash='7 5'))
    s.append(ARR(sx + 87, sy + Dz / 2, sx + 87, sy + Dz / 2 - 40, R, 2.4, 10) + ARR(sx + 87, sy + Dz / 2, sx + 87, sy + Dz / 2 + 40, R, 2.4, 10))
    s.append(T(sx + 105, sy + Dz + 64, f'bursting F{sub("bst")} = {g(Fv)} kN', 'dim', 'middle', R))
    s.append(DIMH(sx, sx + 470 * kk, sy + Dz + 30, '4 links, 50 to 470 mm', sy + Dz + 4))
    s.append(T(sx + 130, sy - 14, 'side view', 'lab2', 'middle'))
    n = NOTES(668, 588, 440, [f'bearing {g(fb)} ≤ {g(fbper)};  F<sub>bst</sub> = 0.2 × 1000 = <span class="r">{g(Fv)} kN</span>',
                              f'{f1(Av, 0)} mm² → <span class="b">4 closed 10φ links</span> (628 mm²)'])
    return spec('ce-rcc-u6-L3', 'Flexure &amp;<br>End Block<br>Design',
                f'A <span class="hl">{g(Fv)} kN</span> bursting force:<br>four closed links', s, n, 'END BLOCK')


def u6_l4():
    """Concordant cable: two spans of 10 m, 300 x 600, straight tendon P = 1000 kN at 100 mm below the centroid"""
    M0 = 1000 * 0.1; Rm = 3 * M0 / 10; chk(Rm, 30)
    Ms = Rm / 2 * 10; chk(Ms, 150)
    ep_mid = 100 - Ms * 1e6 / (1000 * 1e3); chk(ep_mid, -50)
    Z = 300 * 600 ** 2 / 6
    top = 1e6 / 180000 + 1e6 * 50 / Z; chk(top, 8.333, .001)
    s = []
    x0, x1 = 700, 1124; km = (x1 - x0) / 20
    yt, yb = 200, 304; yc = (yt + yb) / 2; ke = .3  # mm of eccentricity -> px
    s.append(RECT(x0, yt, x1 - x0, yb - yt, 2.6, '#ECE7DA'))
    s.append(L(x0 - 14, yc, x1 + 14, yc, 1.2, F, '10 4 2 4') + T(x1 + 4, yc - 8, 'c.g.', 'note', 'end'))
    s.append(L(x0, yc + 100 * ke, x1, yc + 100 * ke, 2.4, BL, '9 6'))
    xm = x0 + 10 * km
    s.append(PATH(f'M{x0} {yc + 100 * ke:.1f} L{xm:.1f} {yc - 50 * ke:.1f} L{x1} {yc + 100 * ke:.1f}', 3, R))
    s.append(PIN(x0, yb) + PIN(xm, yb) + PIN(x1, yb))
    # secondary reactions
    for xx, up, v in ((x0, True, 15), (xm, False, 30), (x1, True, 15)):
        if up:
            s.append(ARR(xx, yb + 110, xx, yb + 44, BL, 2.6, 12) + T(xx + (10 if xx == x0 else -10), yb + 100, f'{v} kN', 'dim', 'start' if xx == x0 else 'end', BL))
        else:
            s.append(ARR(xm, yb + 44, xm, yb + 110, R, 2.6, 12) + T(xm + 10, yb + 100, f'{v} kN', 'dim', 'start', R))
    s.append(DIMH(x0, xm, yt - 34, '10 m', yt - 4) + DIMH(xm, x1, yt - 34, '10 m', yt - 4))
    s.append(LEADER(x0 + 3 * km, yc + 100 * ke, x0 + 2 * km, yb + 52, 'straight tendon, e = 100', 'start') if False else '')
    s.append(T(x0 + 40, yc + 100 * ke + 20, 'straight tendon, 100 below', 'note', col=BL))
    s.append(T(xm + 14, yt + 20, 'pressure line, 50 above', 'note', col=R))
    s.append(T((x0 + x1) / 2, yb + 150, 'secondary reactions', 'lab2', 'middle'))
    n = NOTES(668, 588, 440, [f'R = 3M<sub>0</sub>/L = 3 × 100/10 = <span class="r">{g(Rm)} kN</span>',
                              f'M<sub>s</sub> = {g(Ms)}, resultant 50 kN·m: <span class="b">e<sub>p</sub> = −50 mm</span>'])
    return spec('ce-rcc-u6-L4', 'Concordant<br>Cables',
                'Put the tendon on<br>the <span class="hl">pressure line</span>', s, n, 'CONCORDANT CABLE')


def specs():
    return [u1_l1(), u1_l2(), u1_l3(), u2_l1(), u2_l2(), u2_l3(), u3_l1(), u3_l2(), u3_l3(),
            u4_l1(), u4_l2(), u4_l3(), u5_l1(), u5_l2(), u5_l3(), u5_l4(), u6_l1(), u6_l2(), u6_l3(), u6_l4()]


if __name__ == '__main__':
    for sp in specs():
        print(sp['key'], 'ok')
