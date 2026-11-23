"""t16 split-blueprint thumbnails for ECE Signals and Systems (ec-signals), 18 lessons.
Every number is the lesson's own book worked example (library unit books, books/ece/ec-signals), computed here.
Build: python3 tool/t16_split.py build specs.py out"""
import cmath, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'tool'))
import t16_split as T
B = T.B
P, pts, box = B.P, B.pts, B.box
g = lambda v, n=4: f'{round(v, n):g}'
D = 'ece'
VI, MI = T.DEPTS[D]['acc'], T.DEPTS[D]['acc2']          # violet, mint
AX = '#6B7B8A'
SUBJ = 'SIGNALS AND SYSTEMS'


def origin():
    B.U, B.OX, B.OY = 33, 952, 318


# ---------------------------------------------------------------- board pieces (ECE: a green PCB with ICs, copper and glowing traces)
PCB_DEFS = ('<defs><linearGradient id="pcb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#17463C"/><stop offset="1" stop-color="#0D2A24"/></linearGradient>'
            '<linearGradient id="ic" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2A2E36"/><stop offset="1" stop-color="#121418"/></linearGradient></defs>')


def board(parts):
    return T.iso_board(D, [PCB_DEFS] + parts, top='url(#pcb)', left='#0A1F1A', right='#0E2822')


def copper(*paths):
    s = ''.join(f'<polyline points="{pts(*[P(a, b, .01) for a, b in p])}"/>' for p in paths)
    return f'<g fill="none" stroke="#D9B45A" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" opacity=".8">{s}</g>'


def glow(p3, col, w=4, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<g filter="url(#gl)"><polyline points="{pts(*[P(*q) for q in p3])}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{d}/></g>'


def ic(x, y, w, d, h=.45, label='', col=MI, size=16, pins=True):
    s = ''
    if pins:
        for k in range(int(w / .5)):
            s += box(x + .25 + k * .5 - .07, y + d, .14, .22, .12, '#C9D0D6', '#7D8792', '#9AA4AE')
            s += box(x + .25 + k * .5 - .07, y - .22, .14, .22, .12, '#C9D0D6', '#7D8792', '#9AA4AE')
    s += box(x, y, w, d, h, 'url(#ic)', '#0B0D10', '#1A1D22')
    if label:
        lx, ly = P(x + w / 2, y + d / 2, h)
        s += f'<text x="{lx:.1f}" y="{ly + size * .35:.1f}" text-anchor="middle" class="capl" fill="{col}" style="font-size:{size}px">{label}</text>'
    return s


def label(x, y, z, text, col='#F1F4F7', size=15):
    lx, ly = P(x, y, z)
    return f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" class="capl" fill="{col}" style="font-size:{size}px">{text}</text>'


SH = {VI: ('#D4C2FF', '#6B4FC8', '#8F6BF0'), MI: ('#8FF5E4', '#1E9C88', '#2BC0A8'),
      'w': ('#E9EDF1', '#8C96A1', '#B4BCC5'), 'r': ('#FF9AA8', '#B5384C', '#D6566A')}


def bar(x, y, h, col=MI, w=.36, z0=0):
    t, l, r = SH[col]
    if h < 0:
        return box(x - w / 2, y - w / 2, w, w, -h, t, l, r, z0=z0 + h)
    return box(x - w / 2, y - w / 2, w, w, max(h, .04), t, l, r, z0=z0)


def wall(xs, y, f, col, z0=.05, w=3.5):
    """a waveform standing on the board in the x-z plane at depth y"""
    return glow([(x, y, z0 + f(x)) for x in xs], col, w)


def rng(a, b, n=120):
    return [a + (b - a) * i / n for i in range(n + 1)]


def pad(x, y):
    px, py = P(x, y)
    return f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="4.5" ry="2.6" fill="#0D2A24" stroke="#D9B45A" stroke-width="1.8"/>'


# ---------------------------------------------------------------- card pieces (470 x 144)
def plot(x0, w, title, col, xr, yr, draw, xt=(), yt=(), x_unit='', zero=True, top=30, bot=112):
    """a small plot in the card: x0..x0+w wide, axes, ticks; draw(X, Y) returns the marks"""
    L, R = x0 + 40, x0 + w - 6
    X = lambda v: L + (v - xr[0]) / (xr[1] - xr[0]) * (R - L)
    Y = lambda v: bot - (v - yr[0]) / (yr[1] - yr[0]) * (bot - top)
    s = f'<text x="{x0 + w / 2 + 16:.0f}" y="18" text-anchor="middle" class="pt" fill="{col}">{title}</text>'
    y0 = Y(0) if zero and yr[0] <= 0 <= yr[1] else bot
    s += f'<line x1="{L}" y1="{y0:.1f}" x2="{R}" y2="{y0:.1f}" stroke="{AX}" stroke-width="1.5"/>'
    s += f'<line x1="{L}" y1="{top - 4}" x2="{L}" y2="{bot + 2}" stroke="{AX}" stroke-width="1.5"/>'
    for v, t in xt:
        s += f'<text x="{X(v):.1f}" y="{bot + 20}" text-anchor="middle" class="ax">{t}</text>'
    for v, t in yt:
        s += f'<text x="{L - 6}" y="{Y(v) + 5:.1f}" text-anchor="end" class="ax">{t}</text>'
    if x_unit:
        s += f'<text x="{R}" y="{y0 - 6:.1f}" text-anchor="end" class="ax">{x_unit}</text>'
    return s + draw(X, Y)


def line(X, Y, xs, f, col, w=3.2, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<polyline points="{" ".join(f"{X(x):.1f},{Y(f(x)):.1f}" for x in xs)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"{d}/>'


def stems(X, Y, pairs, col, vals=False, r=5, fmt=g):
    s = ''
    for n, v in pairs:
        s += f'<line x1="{X(n):.1f}" y1="{Y(0):.1f}" x2="{X(n):.1f}" y2="{Y(v):.1f}" stroke="{col}" stroke-width="3.2"/><circle cx="{X(n):.1f}" cy="{Y(v):.1f}" r="{r}" fill="{col}"/>'
        if vals:
            s += f'<text x="{X(n):.1f}" y="{Y(v) - 9 if v >= 0 else Y(v) + 19:.1f}" text-anchor="middle" class="ax" fill="#E6ECF1">{fmt(v)}</text>'
    return s


def dot(X, Y, x, y, col, r=5.5):
    return f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r}" fill="{col}"/>'


def txt(x, y, t, col='#E6ECF1', anchor='middle', cls='ax'):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" class="{cls}" fill="{col}">{t}</text>'


def card(s):
    return f'<svg width="470" height="144" viewBox="0 0 470 144">{s}</svg>'


def chips(*c):
    out = []
    slots = [('left', 300), ('left', 362), ('left', 536), ('right', 300), ('right', 536)]
    for (side, top), (_, _, kind, text, *rest) in zip(slots, c):
        d = dict(side=side, top=top, kind=kind, text=text)
        if rest:
            d['pointer'] = rest[0]
        out.append(d)
    return out


# three long topics: a little more room on the right of the text column (and 70 px for the longest)
TITLE_CSS = {'ec-signals-u4-L1': '.col{padding-right:28px !important}',
             'ec-signals-u4-L2': '.col{padding-right:28px !important}',
             'ec-signals-u5-L3': '.col{padding-right:28px !important}h1{font-size:70px !important}'}


def spec(key, title, q, take, card_title, card_svg, brd, ch, summ, css=''):
    css += TITLE_CSS.get(key, '')
    return dict(key=key, dept=D, subject=SUBJ, title=title, question=q, takeaway=take, tag='Book example',
                card_title=card_title, card=card_svg, board=brd, chips=ch, summary=summ, css=css,
                page_title=re.sub('<br>', ' ', title) + ': ECE')



# ---------------------------------------------------------------- page-aligned layout: u runs left to right across the page, v runs down it
def Q(u, v, z=0):
    return ((v + u) / 2, (v - u) / 2, z)


def QP(u, v, z=0):
    return P(*Q(u, v, z))


def qglow(uvz, col, w=4, dash=''):
    return glow([Q(*q) for q in uvz], col, w, dash)


def qbar(u, v, h, col=MI, w=.36):
    x, y, _ = Q(u, v); return bar(x, y, h, col, w)


def qic(u, v, w, d, h=.45, lab='', col=MI, size=16):
    x, y, _ = Q(u, v); return ic(x - w / 2, y - d / 2, w, d, h, lab, col, size)


def qlabel(u, v, z, text, col='#F1F4F7', size=15):
    x, y, _ = Q(u, v); return label(x, y, z, text, col, size)


def qwall(us, v, f, col, w=3.5):
    return qglow([(u, v, f(u)) for u in us], col, w)


def qpanel(u0, u1, v, z0, z1, col, op=.35):
    """a flat upright panel in the page plane (a pulse seen side-on)"""
    c = [QP(u0, v, z0), QP(u1, v, z0), QP(u1, v, z1), QP(u0, v, z1)]
    return (f'<polygon points="{pts(*c)}" fill="{col}" fill-opacity="{op}"/>'
            + f'<g filter="url(#gl)"><polyline points="{pts(c[0], c[3], c[2], c[1])}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linejoin="round"/></g>')


def qcyl(u, v, rx, ry, h, body, top):
    cx, cy = QP(u, v); return T.cyl(cx, cy, rx, ry, h, body, top)


def qtext(u, v, z, text, col, size=18):
    cx, cy = QP(u, v, z)
    return f'<text x="{cx:.1f}" y="{cy:.1f}" text-anchor="middle" class="capl" fill="{col}" style="font-size:{size}px">{text}</text>'


CU = lambda: copper([(.4, .9), (1.4, .9), (1.4, .3)], [(6.6, 7.5), (7.6, 7.5)], [(.4, 7.5), (1.9, 7.5)])


def NB_u1L2():
    h = 2
    tu = lambda t: -1.3 + t * 2.3
    o = [CU()]
    for v in (7.4, 11.0):
        o.append(qglow([(tu(-1.3), v, .02), (tu(2.7), v, .02)], '#8C96A1', 2))
        for t in (-1, 0, 1, 2):
            o.append(qlabel(tu(t), v + 1.2, 0, f'{t}'.replace('-', '−'), '#C9D3DB', 14))
    o.append(qpanel(tu(0), tu(2), 7.4, 0, h * .75, VI))
    o.append(qlabel(tu(2.7) + .9, 7.4, .5, 'x(t)', VI, 18))
    o.append(qpanel(tu(.5), tu(1.5), 11.0, 0, h * .75, MI))
    o.append(qlabel(tu(2.7) + 1.9, 11.0, .5, 'x(2t − 1)', MI, 18))
    for t0, t1 in ((0, .5), (2, 1.5)):
        o.append(qglow([(tu(t0), 7.4, h * .75), (tu(t1), 11.0, h * .75)], '#E9EDF1', 2, '6 5'))
    o.append('</svg>')
    return board(o)


def NB_u1L3():
    x = lambda n: max(n, 0)
    o = [CU()]
    for n in range(4):
        o.append(qbar(-6.2 + n * .9, 9.2, x(n) * .45 + .03, VI, .4))
    o.append(qlabel(-4.9, 11.0, 0, 'x[n] = n u[n]', VI, 15))
    o.append(qglow([(-3.2, 9.2, .03), (1.6, 9.2, .03)], VI))
    o.append(qglow([(-2.2, 9.2, .03), (-2.2, 6.6, .03), (-1.2, 6.6, .03)], MI))
    o.append(qic(0, 6.6, 1.5, 1.5, .5, 'z⁻¹', MI, 22))
    o.append(qglow([(1.1, 6.6, .03), (2.3, 6.6, .03), (2.3, 8.6, .03)], MI))
    o.append(qcyl(2.3, 9.2, 26, 15, 16, '#5B4AA8', '#C9B3FF'))
    o.append(qtext(2.3, 9.2, .75, '−', '#17112E', 24))
    o.append(qglow([(3.0, 9.2, .03), (3.6, 9.2, .03)], MI))
    for n in range(4):
        o.append(qbar(4.0 + n * .9, 9.2, (x(n) - x(n - 1)) * .45 + .03, MI, .4))
    o.append(qlabel(5.4, 11.0, 0, 'y[n]', MI, 16))
    o.append('</svg>')
    return board(o)


def NB_u1L4(c):
    tu = lambda t: -5.2 + t / (2 * math.pi) * 10.4
    ts = rng(0, 2 * math.pi, 200)
    sq = lambda t: 1 if t < math.pi else -1
    z0, a = 1.05, .85
    o = [CU()]
    o.append(qglow([(tu(0), 8.4, z0), (tu(2 * math.pi), 8.4, z0)], '#8C96A1', 2))
    sqp = [(tu(0), 8.4, z0), (tu(0), 8.4, z0 + a), (tu(math.pi), 8.4, z0 + a), (tu(math.pi), 8.4, z0 - a), (tu(2 * math.pi), 8.4, z0 - a), (tu(2 * math.pi), 8.4, z0)]
    o.append(qglow(sqp, VI, 4))
    o.append(qwall([tu(t) for t in ts], 8.4, lambda u: z0 + a * c * math.sin((u + 5.2) / 10.4 * 2 * math.pi), MI, 4.5))
    for u in (-5.2, 5.2):
        o.append(qglow([(u, 8.4, .02), (u, 8.4, z0 - a)], '#8C96A1', 2, '4 4'))
    o.append(qlabel(-2.6, 8.4, z0 + a + .35, 'f(t)', VI, 16))
    o.append(qlabel(2.6, 8.4, z0 + a * c + .35, '1.273 sin t', MI, 16))
    o.append(qic(-2.4, 11.0, 2.2, 1.3, .45, '÷ ‖φ‖²', MI, 18))
    o.append(qic(2.4, 11.0, 2.2, 1.3, .45, 'c = 4/π', VI, 18))
    o.append('</svg>')
    return board(o)


def NB_u2L1(p1, p2):
    o = [CU()]
    o.append(qglow([(-6.6, 7.0, .03), (-5.0, 7.0, .03)], VI))
    o.append(qic(-4.2, 7.0, 1.0, 1.0, .4, '+', VI, 22))
    o.append(qglow([(-3.4, 7.0, .03), (-2.3, 7.0, .03)], VI))
    o.append(qic(-1.0, 7.0, 1.7, 1.3, .45, '3x + 2', VI, 16))
    o.append(qglow([(.3, 7.0, .03), (2.5, 7.0, .03)], VI))
    o.append(qbar(3.0, 7.0, p1 / 10, VI, .7))
    o.append(qtext(3.0, 7.0, p1 / 10 + .35, str(p1), VI, 20))
    for v in (9.6, 11.8):
        o.append(qglow([(-6.6, v, .03), (-5.3, v, .03)], MI))
        o.append(qic(-4.0, v, 1.7, 1.3, .45, '3x + 2', MI, 16))
        o.append(qglow([(-2.7, v, .03), (-1.6, v, .03), (-1.6, 10.7, .03), (-.9, 10.7, .03)], MI))
    o.append(qic(-.2, 10.7, 1.0, 1.0, .4, '+', MI, 22))
    o.append(qglow([(.5, 10.7, .03), (4.6, 10.7, .03)], MI))
    o.append(qbar(5.2, 10.7, p2 / 10, MI, .7))
    o.append(qtext(5.2, 10.7, p2 / 10 + .35, str(p2), MI, 20))
    o.append('</svg>')
    return board(o)


def NB_u2L2():
    o = [CU()]
    for k, (lab, area, col) in enumerate((('h₁', .5, MI), ('h₂', .5, MI), ('h₃', None, VI))):
        u = -3.6 + k * 3.6
        o.append(qglow([(u, 7.0, .03), (u, 9.4, .03)], col, 3))
        cx, cy = QP(u, 10.0)
        o.append(T.cyl(cx, cy, 26, 14, 64, '#2A2E36', '#3A3F48'))
        o.append(T.cyl(cx, cy, 26, 14, 64 * (.5 if area else 1.0), '#1E9C88' if area else '#6B4FC8', '#8FF5E4' if area else '#D4C2FF'))
        if not area:
            o.append(f'<g filter="url(#gl)">{T.arrow(cx, cy - 70, cx, cy - 112, VI, 5)}</g>')
        o.append(f'<text x="{cx + 34:.1f}" y="{cy - 40:.1f}" class="capl" fill="{col}" style="font-size:20px">{lab}</text>')
        o.append(f'<text x="{cx:.1f}" y="{cy + 36:.1f}" text-anchor="middle" class="capl" fill="{col}" style="font-size:19px">{"0.5" if area else "∞"}</text>')
    o.append('</svg>')
    return board(o)


def NB_u2L3():
    o = [CU()]
    o.append(qglow([(-6.6, 8.0, .03), (-5.2, 8.0, .03)], VI))
    o.append(qlabel(-6.3, 7.2, .1, 'u', VI, 16))
    o.append(qcyl(-4.6, 8.0, 24, 14, 16, '#5B4AA8', '#C9B3FF'))
    o.append(qtext(-4.6, 8.0, .72, 'Σ', '#17112E', 18))
    o.append(qglow([(-4.0, 8.0, .03), (-2.9, 8.0, .03)], MI))
    o.append(qic(-2.0, 8.0, 1.3, 1.3, .45, '∫', MI, 24))
    o.append(qglow([(-1.1, 8.0, .03), (.9, 8.0, .03)], MI))
    o.append(qlabel(-.1, 7.2, .1, 'x₂', MI, 16))
    o.append(qic(1.8, 8.0, 1.3, 1.3, .45, '∫', MI, 24))
    o.append(qglow([(2.7, 8.0, .03), (5.6, 8.0, .03)], MI))
    o.append(qlabel(4.6, 7.2, .1, 'y = x₁', MI, 16))
    o.append(qglow([(-.1, 8.0, .03), (-.1, 10.4, .03)], VI, 3))
    o.append(qic(-.1, 10.9, 1.5, 1.1, .4, '−3', VI, 20))
    o.append(qglow([(3.9, 8.0, .03), (3.9, 12.0, .03)], VI, 3))
    o.append(qic(3.9, 12.4, 1.5, 1.1, .4, '−2', VI, 20))
    o.append(qglow([(-.9, 10.9, .03), (-4.6, 10.9, .03), (-4.6, 8.6, .03)], VI, 3))
    o.append(qglow([(3.1, 12.4, .03), (-5.4, 12.4, .03), (-5.4, 10.9, .03), (-4.6, 10.9, .03)], VI, 3))
    o.append('</svg>')
    return board(o)


def NB_u3L2(y):
    o = [CU()]
    o.append(qwall(rng(-6.4, -4.2, 40), 7.6, lambda u: 1.3 * math.exp(-1.4 * (u + 6.4)) + .05, VI))
    o.append(qlabel(-5.6, 7.6, 1.75, 'x(t)', VI, 16))
    o.append(qglow([(-4.0, 7.6, .03), (-3.2, 7.6, .03)], VI))
    o.append(qic(-1.9, 7.6, 2.4, 1.3, .45, '1/(1 + jω)', VI, 15))
    o.append(qglow([(-.6, 7.6, .03), (.9, 7.6, .03), (.9, 8.6, .03)], VI))
    o.append(qcyl(.9, 9.2, 24, 14, 16, '#5B4AA8', '#C9B3FF'))
    o.append(qtext(.9, 9.2, .72, '×', '#17112E', 22))
    o.append(qic(-1.9, 11.4, 2.4, 1.3, .45, '1/(2 + jω)', MI, 15))
    o.append(qglow([(-.6, 11.4, .03), (.9, 11.4, .03), (.9, 9.8, .03)], MI))
    o.append(qglow([(1.6, 9.2, .03), (2.2, 9.2, .03)], MI))
    o.append(qwall([2.2 + t * 1.2 for t in rng(0, 4, 100)], 9.2, lambda u: 5.5 * y((u - 2.2) / 1.2) + .05, MI, 4.5))
    o.append(qlabel(3.4, 9.2, 1.85, 'y(t)', MI, 16))
    o.append('</svg>')
    return board(o)


def NB_u3L3():
    o = [CU()]
    us = rng(-6.4, -2.6, 160)
    o.append(qwall(us, 9.0, lambda u: 1.0 + .5 * math.cos((u + 6.4) / 3.8 * 4 * math.pi), VI))
    o.append(qlabel(-4.5, 10.8, 0, 'cos 1000t', VI, 16))
    o.append(qglow([(-2.5, 9.0, .03), (-1.2, 9.0, .03)], VI))
    o.append(qic(0, 9.0, 2.0, 1.6, .55, 'K = 2', MI, 19))
    o.append(qlabel(0, 11.0, 0, 't<tspan baseline-shift="sub" font-size="11">d</tspan> = 1 ms', MI, 16))
    o.append(qglow([(1.2, 9.0, .03), (2.1, 9.0, .03)], MI))
    us = rng(2.2, 6.2, 160)
    o.append(qwall(us, 9.0, lambda u: 1.25 + 1.0 * math.cos((u - 2.2) / 3.8 * 4 * math.pi - 1), MI, 4.5))
    o.append(qlabel(4.2, 9.0, 2.75, '2 cos(1000t − 1)', MI, 16))
    o.append('</svg>')
    return board(o)


def NB_u4L2(ystep):
    o = [CU()]
    o.append(qwall(rng(-6.6, -3.6, 60), 9.0, lambda u: .05 if u < -5.8 else 1.1, VI))
    o.append(qlabel(-5.0, 9.0, 1.5, 'u(t)', VI, 16))
    o.append(qglow([(-3.6, 9.0, .03), (-2.6, 9.0, .03)], VI))
    o.append(qic(-.9, 9.0, 2.6, 1.8, .55, '', MI))
    for p, du in ((-1, .55), (-2, -.55)):
        cx, cy = QP(-.9 + du, 9.0, .55)
        o.append(f'<path d="M{cx - 8:.1f} {cy - 6:.1f}l16 12M{cx + 8:.1f} {cy - 6:.1f}l-16 12" stroke="#FF8A9C" stroke-width="3.5"/>')
        o.append(f'<text x="{cx:.1f}" y="{cy - 12:.1f}" text-anchor="middle" class="capl" fill="#FFB3BF" style="font-size:15px">{"−1" if p == -1 else "−2"}</text>')
    o.append(qlabel(-.9, 11.0, 0, 'H(s), poles −1, −2', MI, 15))
    o.append(qglow([(.8, 9.0, .03), (1.6, 9.0, .03)], MI))
    o.append(qwall([1.6 + t * .9 for t in rng(0, 5.5, 110)], 9.0, lambda u: 3.0 * ystep((u - 1.6) / .9) + .05, MI, 4.5))
    o.append(qglow([(1.6, 9.0, 1.55), (6.6, 9.0, 1.55)], '#8C96A1', 2, '6 5'))
    o.append(qlabel(6.0, 9.0, 1.9, '½', MI, 20))
    o.append('</svg>')
    return board(o)


def NB_u5L1():
    xw = lambda t: (3 * math.cos(2 * math.pi * 2 * t) + 2 * math.cos(2 * math.pi * 4.5 * t)) / 5
    o = [CU()]
    o.append(qwall(rng(-6.6, -3.4, 160), 8.8, lambda u: 1.0 + .6 * xw((u + 6.6) / 3.2), VI))
    o.append(qlabel(-5.0, 8.8, 1.95, 'x(t)', VI, 16))
    o.append(qglow([(-3.3, 8.8, .03), (-2.4, 8.8, .03)], VI))
    o.append(qic(-1.2, 8.8, 1.9, 1.5, .5, 'ADC', MI, 19))
    o.append(qbox_clock())
    o.append(qglow([(-1.2, 11.0, .03), (-1.2, 9.6, .03)], VI, 3))
    o.append(qglow([(0, 8.8, .03), (.8, 8.8, .03)], MI))
    for k in range(9):
        o.append(qbar(1.2 + k * .55, 8.8, max(.06, .6 * xw(k / 8) + .6), MI, .22))
    o.append(qlabel(5.6, 8.0, 1.4, 'x[n]', MI, 16))
    o.append(qglow([(6.0, 8.8, .03), (6.0, 12.2, .03), (4.6, 12.2, .03)], MI, 3))
    o.append(qic(3.2, 12.2, 2.6, 1.3, .45, 'LPF 500 Hz', VI, 15))
    o.append('</svg>')
    return board(o)


def qbox_clock():
    x, y, _ = Q(-1.2, 11.4)
    return box(x - .5, y - .3, 1.0, .6, .35, '#E9EDF1', '#8C96A1', '#B4BCC5') + label(x + 1.1, y - .2, 0, 'clock 1 kHz', '#E9EDF1', 14)


def NB_u5L2(fL, fH, fs, z0, z1, i0, i1):
    fu = lambda f: -6.2 + f * 1.95
    o = [CU()]
    v = 9.0
    zone = [QP(fu(z0), v - 1.2, .01), QP(fu(min(z1, 6.5)), v - 1.2, .01), QP(fu(min(z1, 6.5)), v + 1.2, .01), QP(fu(z0), v + 1.2, .01)]
    o.append(f'<polygon points="{pts(*zone)}" fill="{VI}" opacity=".2"/>')
    o.append(qglow([(fu(0), v, .02), (fu(6.5), v, .02)], '#8C96A1', 2))
    for k in range(6):
        o.append(qglow([(fu(k * fs / 2), v - .8, .02), (fu(k * fs / 2), v + .8, .02)], '#8C96A1', 1.5, '4 4'))
    o.append(qpanel(fu(fL), fu(fH), v, 0, 1.4, VI, .45))
    o.append(qlabel(fu(5.5), v, 1.75, '5–6 kHz', VI, 16))
    o.append(qpanel(fu(i0), fu(i1), v, 0, 1.4, MI, .45))
    o.append(qlabel(fu(.6) + .2, v + 3.5, 0, '0.1–1.1 kHz', MI, 16))
    o.append(qglow([(fu(fs / 2), v - 1.2, .02), (fu(fs / 2), v + 1.2, .02)], MI, 3))
    o.append(qlabel(fu(fs / 2) + .8, v + 2.0, 0, 'f<tspan baseline-shift="sub" font-size="10">s</tspan>/2', MI, 15))
    o.append(qlabel(fu(5.5), v + 2.1, 0, 'zone 5', VI, 15))
    o.append(qic(0.6, 6.4, 2.4, 1.3, .45, '2.45 kHz', MI, 16))
    o.append('</svg>')
    return board(o)


def NB_u5L3():
    h = lambda n: .5 ** n
    o = [CU()]
    for n in range(7):
        o.append(qbar(-6.2 + n * .85, 9.2, h(n) * 1.6 + .03, MI, .36))
        o.append(qlabel(-6.2 + n * .85, 10.4, 0, str(n), '#C9D3DB', 13))
    o.append(qlabel(-3.6, 11.4, 0, 'h[n] = (0.5)<tspan baseline-shift="super" font-size="10">n</tspan>', MI, 16))
    o.append(qglow([(-.6, 9.2, .03), (.0, 9.2, .03)], MI))
    o.append(qic(1.2, 9.2, 2.2, 1.4, .45, 'Σ |h[n]|', MI, 17))
    o.append(qglow([(2.3, 9.2, .03), (3.3, 9.2, .03)], MI))
    cx, cy = QP(4.4, 9.2)
    o.append(T.cyl(cx, cy, 30, 17, 96, '#2A2E36', '#3A3F48'))
    o.append(T.cyl(cx, cy, 30, 17, 96 * .75, '#1E9C88', '#8FF5E4'))
    o.append(f'<line x1="{cx - 36:.1f}" y1="{cy - 72:.1f}" x2="{cx + 36:.1f}" y2="{cy - 72:.1f}" stroke="{VI}" stroke-width="2.5" stroke-dasharray="5 4"/>')
    o.append(f'<text x="{cx + 42:.1f}" y="{cy - 66:.1f}" class="capl" fill="{VI}" style="font-size:18px">2</text>')
    o.append('</svg>')
    return board(o)


def NB_u6L1(x, mag):
    o = [CU()]
    for n in range(8):
        o.append(qbar(-6.4 + n * .7, 8.6, x[n] * 1.0 + .03, VI, .32))
    o.append(qlabel(-5.0, 10.0, 0, 'x[n]', VI, 16))
    o.append(qglow([(-1.2, 8.6, .03), (.4, 8.6, .03), (.4, 7.2, .03), (1.0, 7.2, .03)], VI, 3))
    o.append(qic(2.2, 7.2, 2.4, 1.3, .45, 'Σ, no 1/N', MI, 15))
    o.append(qglow([(2.2, 7.9, .03), (2.2, 10.8, .03), (2.0, 10.8, .03)], MI, 3))
    for k in range(8):
        o.append(qbar(-2.6 + k * .65, 10.8, mag[k] * .55 + .03, MI, .32))
    o.append(qlabel(-2.6, 10.8, 3 * .55 + .4, '3', MI, 17))
    o.append(qlabel(-.3, 12.4, 0, '|X[k]|', MI, 16))
    o.append('</svg>')
    return board(o)


def NB_u6L2(lin, circ):
    o = [CU()]
    for n, val in enumerate(lin):
        o.append(qbar(-6.0 + n * 1.0, 10.6, val * .28, 'r' if n == 4 else VI, .42))
        o.append(qlabel(-6.0 + n * 1.0, 11.7, 0, str(n), '#C9D3DB', 13))
    o.append(qlabel(-4.0, 12.6, 0, 'linear: 5 points', VI, 15))
    cu, cv, R = 3.4, 6.6, 1.5
    cx, cy, _ = Q(cu, cv)
    ring = [(cx + R * math.cos(a), cy + R * math.sin(a), .02) for a in rng(0, 2 * math.pi, 60)]
    o.append(glow(ring, MI, 3))
    ang = [math.pi * 1.25, math.pi * 1.75, math.pi * .25, math.pi * .75]
    tops = []
    for n in sorted(range(4), key=lambda n: math.sin(ang[n]) + math.cos(ang[n])):
        bx, by = cx + R * math.cos(ang[n]), cy + R * math.sin(ang[n])
        o.append(bar(bx, by, circ[n] * .28, MI, .42))
        o.append(label(bx, by, circ[n] * .28 + .3, str(circ[n]), MI, 17))
    o.append(qlabel(cu, cv + 2.6, 0, 'circular: 4 points', MI, 15))
    tx, ty = QP(-2.0, 10.6, 4 * .28 + .15)
    bx, by = cx + R * math.cos(ang[0]), cy + R * math.sin(ang[0])
    ex, ey = P(bx, by, 5 * .28 + .55)
    o.append(f'<g filter="url(#gl)"><path d="M{tx:.1f},{ty:.1f} Q{(tx + ex) / 2 - 20:.1f},{min(ty, ey) - 70:.1f} {ex - 6:.1f},{ey:.1f}" fill="none" stroke="#FF8A9C" stroke-width="3.5" stroke-dasharray="7 5"/></g>')
    o.append('</svg>')
    return board(o)


# ================================================================ unit 1
def u1L1():
    """1.2 worked examples 1 and 2 (the approved ECE sample, its board and card kept as approved)."""
    A, w, dc = 6, 200 * math.pi, 3
    T0 = 2 * math.pi / w; P_ = A ** 2 / 2 + dc ** 2; Eper = P_ * T0
    xn = [1, 2, 3]; E = sum(v * v for v in xn)
    assert (round(T0 * 1e3, 6), P_, round(Eper, 6), E) == (10, 27, .27, 14)
    s = open(os.path.join(HERE, 'tool', 'ece_right_sample.html'), encoding='utf-8').read()
    brd = s[s.find('<svg class="iso"'):]
    brd = brd[:brd.find('<div class="card scope">')].strip()
    cd = re.search(r'<div class="card scope"><div class="sh">.*?</div>(<svg.*?</svg>)</div>', s, re.S).group(1)
    return spec('ec-signals-u1-L1', 'Signals &amp; How<br>to Sort Them', 'Energy signal or power signal?',
                'Endless wave → <span class="gold">POWER</span><br>Short burst → <span class="cyan">ENERGY</span>',
                'power or energy?', cd, brd,
                chips(('left', 300, 'g', f'T₀ = {g(T0 * 1e3)} ms · f₀ = {g(1 / T0)} Hz'), ('left', 364, 'g', f'P = {g(A ** 2 / 2)} + {g(dc ** 2)} = {g(P_)} W'),
                      ('left', 428, 'g', f'E = {g(Eper)} J per period → ∞'), ('right', 318, 'c', 'x[n] = 1, 2, 3'), ('right', 500, 'c', f'E = {E}, P = 0', False)),
                f'<b class="gl">x(t) = 6 cos(200πt) + 3:</b> P = 6²/2 + 3² = <b class="gl">{g(P_)} W</b>, E = ∞<br>'
                f'<b class="cl">x[n] = 1, 2, 3:</b> E = 1 + 4 + 9 = <b class="cl">{E}</b>, P = 0')


def u1L2():
    """1.4 worked example: x(t) = 2 on 0..2 s; y = x(2t - 1), z = x(-t + 1)."""
    a, b, h = 0, 2, 2
    y0, y1 = (a + 1) / 2, (b + 1) / 2          # 0 <= 2t - 1 <= 2
    z0, z1 = 1 - b, 1 - a                      # 0 <= -t + 1 <= 2
    assert (y0, y1, z0, z1) == (.5, 1.5, -1, 1)
    origin()
    brd = NB_u1L2()
    xs = rng(-1.2, 2.6, 200)
    pulse = lambda lo, hi: (lambda t: h if lo <= t <= hi else 0)
    cd = card(plot(0, 235, 'x(t)', VI, (-1.2, 2.6), (0, 2.6), lambda X, Y: line(X, Y, xs, pulse(a, b), VI),
                   xt=[(-1, '−1'), (0, '0'), (1, '1'), (2, '2 s')], yt=[(2, '2')])
              + plot(235, 235, 'y(t) = x(2t − 1)', MI, (-1.2, 2.6), (0, 2.6),
                     lambda X, Y: line(X, Y, xs, pulse(y0, y1), MI) + txt(X(y0), 26, '0.5', MI) + txt(X(y1), 26, '1.5', MI),
                     xt=[(-1, '−1'), (0, '0'), (1, '1'), (2, '2 s')], yt=[(2, '2')]))
    return spec('ec-signals-u1-L2', 'Standard<br>Signals &amp; How<br>to Edit Them', 'Where does x(2t − 1) start?',
                'Squeeze <span class="gold">FIRST</span>,<br>then shift <span class="cyan">0.5 s</span>',
                'a 2 s pulse, squeezed', cd, brd,
                chips(('left', 300, 'g', 'x(t) = 2 on 0 to 2 s'), ('left', 364, 'c', f'2t − 1 = 0 → t = {g(y0)} s'),
                      ('left', 428, 'c', f'2t − 1 = 2 → t = {g(y1)} s'), ('right', 318, 'g', 'width 2 s → 1 s'),
                      ('right', 500, 'c', f'x(−t + 1): {g(z0)} to {g(z1)} s', False)),
                f'0 ≤ 2t − 1 ≤ 2 → <b class="cl">{g(y0)} ≤ t ≤ {g(y1)} s</b>, height <b class="gl">{h}</b><br>'
                f'x(2(t − 0.5)): squeeze to 0–1 s, shift 0.5 s')


def u1L3():
    """1.5 worked example: y[n] = x[n] - x[n-1] with x[n] = n u[n]; and y(t) = 3x(t) + 2."""
    x = lambda n: n if n >= 0 else 0
    y = lambda n: x(n) - x(n - 1)
    assert y(2) == 1 and 3 * 1 + 2 == 5
    ns = range(-1, 5)
    origin()
    brd = NB_u1L3()
    cd = card(plot(0, 235, 'x[n] = n u[n]', VI, (-1.4, 4.4), (0, 4.2), lambda X, Y: stems(X, Y, [(n, x(n)) for n in ns], VI, True),
                   xt=[(n, str(n).replace('-', '−')) for n in ns])
              + plot(235, 235, 'y[n] = x[n] − x[n − 1]', MI, (-1.4, 4.4), (0, 4.2), lambda X, Y: stems(X, Y, [(n, y(n)) for n in ns], MI, True),
                     xt=[(n, str(n).replace('-', '−')) for n in ns]))
    return spec('ec-signals-u1-L3', 'Sorting &amp;<br>Testing<br>Systems', 'Is y[n] = x[n − 1] causal?',
                'Past samples <span class="gold">ONLY</span>:<br>memory, still <span class="cyan">causal</span>',
                'a first difference', cd, brd,
                chips(('left', 300, 'g', 'x[2] = 2, x[1] = 1'), ('left', 364, 'c', 'z⁻¹: one sample late'),
                      ('left', 428, 'c', 'past only → causal'), ('right', 318, 'g', f'y[2] = 2 − 1 = {y(2)}'),
                      ('right', 500, 'c', 'y(t) = 3x + 2: y(1) = 5', False)),
                f'<b class="cl">x[n − 1]</b> is a past sample → memory, <b class="cl">causal</b><br>'
                f'y[2] = x[2] − x[1] = 2 − 1 = <b class="gl">{y(2)}</b>')


def u1L4():
    """1.7 worked example: square wave on (0, 2pi) approximated by c sin t."""
    num = 4.0; den = math.pi; c = num / den
    Ef = 2 * math.pi; kept = c * c * math.pi; err = Ef - kept; frac = kept / Ef
    assert round(c, 3) == 1.273 and round(err, 3) == 1.190 and round(frac * 100) == 81
    origin()
    brd = NB_u1L4(c)
    sq = lambda t: 1 if (t % (2 * math.pi)) < math.pi else -1
    ts = rng(0, 2 * math.pi, 240)
    tab = [1, 3, 5, 7, 9]; run = []; s_ = 0
    for n in tab:
        s_ += 16 / (n * n * math.pi); run.append(s_ / Ef * 100)
    assert round(run[0], 2) == 81.06 and round(run[1], 2) == 90.06
    def bars(X, Y):
        s = ''
        for n, v in zip(tab, run):
            s += f'<rect x="{X(n) - 12:.1f}" y="{Y(v):.1f}" width="24" height="{Y(0) - Y(v):.1f}" rx="3" fill="{MI}" opacity="{.95 if n == 1 else .55}"/>'
            s += txt(X(n), Y(v) - 6, f'{v:.0f}', '#E6ECF1')
        return s
    cd = card(plot(0, 250, 'f(t) and 1.273 sin t', VI, (0, 2 * math.pi), (-1.45, 1.45),
                   lambda X, Y: line(X, Y, ts, sq, VI) + line(X, Y, ts, lambda t: c * math.sin(t), MI),
                   xt=[(0, '0'), (math.pi, 'π'), (2 * math.pi, '2π')], yt=[(1, '1'), (-1, '−1')])
              + plot(250, 220, 'energy kept, %', MI, (0, 10), (0, 112), bars, xt=[(n, f'n≤{n}') for n in (1, 5, 9)]))
    return spec('ec-signals-u1-L4', 'Signals as<br>Vectors &amp;<br>Parseval', 'Divide by ‖φ‖ or by ‖φ‖²?',
                'Divide by <span class="gold">‖φ‖²</span>,<br>the <span class="cyan">energy</span>',
                'best sine for a square', cd, brd,
                chips(('left', 300, 'g', '⟨f, sin t⟩ = 2 + 2 = 4'), ('left', 364, 'c', '‖sin t‖² = π'),
                      ('left', 428, 'g', f'c = 4/π ≈ {c:.3f}'), ('right', 318, 'c', f'keeps {frac * 100:.0f} %'),
                      ('right', 500, 'c', f'error energy {err:.3f}', False)),
                f'c = ⟨f, sin t⟩ ÷ ‖sin t‖² = 4 ÷ π = <b class="gl">{c:.3f}</b><br>'
                f'keeps 16/π of 2π → <b class="cl">{frac * 100:.0f} %</b> of the energy')


# ================================================================ unit 2
def u2L1():
    """2.1 worked example: y = 3x + 2, x1 = 1, x2 = 2, a = 2, b = 3; delay test at t = 5 s."""
    Tf = lambda v: 3 * v + 2
    p1 = Tf(2 * 1 + 3 * 2); p2 = 2 * Tf(1) + 3 * Tf(2)
    ti = 3 * 5 - 4
    assert (p1, p2, ti) == (26, 34, 11)
    origin()
    brd = NB_u2L1(p1, p2)
    def bars(X, Y):
        s = ''
        for xx, v, col, t in ((1, p1, VI, 'combine first'), (2, p2, MI, 'separately')):
            s += f'<rect x="{X(xx) - 26:.1f}" y="{Y(v):.1f}" width="52" height="{Y(0) - Y(v):.1f}" rx="4" fill="{col}"/>' + txt(X(xx), Y(v) - 7, str(v), '#E6ECF1', cls='pt')
        return s
    def bars2(X, Y):
        s = ''
        for xx, col in ((1, VI), (2, MI)):
            s += f'<rect x="{X(xx) - 26:.1f}" y="{Y(ti):.1f}" width="52" height="{Y(0) - Y(ti):.1f}" rx="4" fill="{col}"/>' + txt(X(xx), Y(ti) - 7, str(ti), '#E6ECF1', cls='pt')
        return s
    cd = card(plot(0, 250, 'linear? 26 ≠ 34', VI, (.4, 2.6), (0, 40), bars, xt=[(1, 'path 1'), (2, 'path 2')])
              + plot(250, 220, 'time-invariant? 11 = 11', MI, (.4, 2.6), (0, 40), bars2, xt=[(1, 'delay in'), (2, 'delay out')]))
    return spec('ec-signals-u2-L1', 'LTI Systems<br>&amp; the Impulse<br>Response', 'Is y = 3x + 2 a linear system?',
                'The <span class="gold">+2</span> breaks it:<br>so it is <span class="cyan">not LTI</span>',
                'the two-path test', cd, brd,
                chips(('left', 300, 'g', 'x₁ = 1, x₂ = 2, a = 2, b = 3'), ('left', 364, 'g', f'combine first: T{{8}} = {p1}'),
                      ('left', 428, 'c', 'T{0} = 2 ≠ 0'), ('right', 318, 'c', f'2·5 + 3·8 = {p2}'),
                      ('right', 500, 'c', f'delay test: {ti} = {ti}', False)),
                f'Linear? <b class="gl">{p1} ≠ {p2}</b> → not linear<br>'
                f'Time-invariant? <b class="cl">{ti} = {ti}</b> at t = 5 s → yes')


def u2L2():
    """2.5 worked example: h1 = e^-2t u(t), h2 = e^2t u(-t), h3 = u(t): areas under |h|."""
    a1 = 1 / 2; a2 = 1 / 2; bound = 5 * a1
    assert (a1, a2, bound) == (.5, .5, 2.5)
    origin()
    brd = NB_u2L2()
    ts = rng(-2, 2.5, 200)
    def area(X, Y, f, col, lo, hi):
        xs = rng(lo, hi, 80)
        return f'<polygon points="{X(lo):.1f},{Y(0):.1f} ' + ' '.join(f'{X(t):.1f},{Y(f(t)):.1f}' for t in xs) + f' {X(hi):.1f},{Y(0):.1f}" fill="{col}" opacity=".22"/>'
    h1 = lambda t: math.exp(-2 * t) if t >= 0 else 0
    h2 = lambda t: math.exp(2 * t) if t <= 0 else 0
    h3 = lambda t: 1 if t >= 0 else 0
    cd = card(plot(0, 160, 'h₁: 0.5', MI, (-2, 2.5), (0, 1.25), lambda X, Y: area(X, Y, h1, MI, 0, 2.5) + line(X, Y, ts, h1, MI), xt=[(0, '0'), (2, '2 s')], yt=[(1, '1')])
              + plot(155, 160, 'h₂: 0.5', MI, (-2, 2.5), (0, 1.25), lambda X, Y: area(X, Y, h2, MI, -2, 0) + line(X, Y, ts, h2, MI), xt=[(-2, '−2'), (0, '0')])
              + plot(310, 160, 'h₃: ∞', VI, (-2, 2.5), (0, 1.25), lambda X, Y: area(X, Y, h3, VI, 0, 2.5) + line(X, Y, ts, h3, VI), xt=[(0, '0'), (2, '2 s')]))
    return spec('ec-signals-u2-L2', 'Convolution,<br>Causality &amp;<br>Stability', 'Is the ideal low-pass stable?',
                'Area under <span class="gold">|h|</span>, not h,<br>must be <span class="cyan">finite</span>',
                'area under |h(t)|', cd, brd,
                chips(('left', 300, 'c', 'h₁ = e⁻²ᵗu(t): causal'), ('left', 364, 'c', 'h₂ = e²ᵗu(−t): noncausal'),
                      ('left', 428, 'g', 'h₃ = u(t): area ∞'), ('right', 318, 'c', f'|x| ≤ 5 V → |y| ≤ {g(bound)} V'),
                      ('right', 500, 'g', 'u(t) in → ramp out', False)),
                f'∫|h| dt: h₁ = h₂ = <b class="cl">{g(a1)}</b> → stable<br>'
                f'h₃ = u(t): ∫|h| dt = <b class="gl">∞</b> → not stable')


def u2L3():
    """2.7 worked examples: y'' + 3y' + 2y = u in phase-variable form; Euler step response at 1 s."""
    A = [[0, 1], [-2, -3]]
    x1 = x2 = 0.0
    for _ in range(1000):
        d1 = A[0][0] * x1 + A[0][1] * x2
        d2 = A[1][0] * x1 + A[1][1] * x2 + 1
        x1, x2 = x1 + .001 * d1, x2 + .001 * d2
    ex = .5 - math.exp(-1) + .5 * math.exp(-2)
    roots = sorted(((-3 + s * math.sqrt(9 - 8)) / 2 for s in (1, -1)), reverse=True)
    assert round(x1, 4) == round(ex, 4) == .1998 and roots == [-1, -2]
    origin()
    brd = NB_u2L3()
    mat = (txt(30, 46, 'A =', '#E6ECF1', 'start', 'pt')
           + f'<path d="M78 26 h-6 v74 h6 M196 26 h6 v74 h-6" stroke="#C9D3DB" stroke-width="2" fill="none"/>'
           + txt(108, 54, '0', '#E6ECF1', cls='pt') + txt(166, 54, '1', '#E6ECF1', cls='pt')
           + f'<rect x="80" y="68" width="114" height="30" rx="6" fill="{VI}" opacity=".22"/>'
           + txt(108, 90, '−2', VI, cls='pt') + txt(166, 90, '−3', VI, cls='pt')
           + txt(30, 132, 'B = [0; 1], C = [1 0]', '#C9D3DB', 'start'))
    ts = rng(0, 4, 160)
    yst = lambda t: .5 - math.exp(-t) + .5 * math.exp(-2 * t)
    cd = card(mat + plot(222, 248, 'step response y(t)', MI, (0, 4), (0, .55),
                         lambda X, Y: line(X, Y, ts, yst, MI) + dot(X, Y, 1, ex, VI) + txt(X(1) + 8, Y(ex) + 20, f'{ex:.4f} at 1 s', VI, 'start'),
                         xt=[(0, '0'), (1, '1'), (2, '2'), (4, '4 s')], yt=[(.5, '½')]))
    return spec('ec-signals-u2-L3', 'Differential<br>Equations &amp;<br>State Models', 'What is the last row of A?',
                'Last row: the <span class="gold">signs</span><br><span class="cyan">FLIP</span>: −2, −3',
                "y″ + 3y′ + 2y = u", cd, brd,
                chips(('left', 300, 'c', 'x₁ = y, x₂ = y′'), ('left', 364, 'g', 'x₂′ = −2x₁ − 3x₂ + u'),
                      ('left', 428, 'c', 'λ = −1, −2'), ('right', 318, 'g', 'A = [0 1; −2 −3]'),
                      ('right', 500, 'c', f'y(1 s) = {ex:.4f}', False)),
                f'y″ = −2y − 3y′ + u → last row <b class="gl">[−2 −3]</b><br>'
                f'1000 Euler steps: y(1 s) = <b class="cl">{x1:.4f}</b>')


# ================================================================ unit 3
def u3L1():
    """3.1 worked example: pulse train, high on |t| < 1 s, T0 = 4 s."""
    T0 = 4; w0 = 2 * math.pi / T0
    c = lambda n: .5 if n == 0 else math.sin(n * math.pi / 2) / (n * math.pi)
    assert round(c(1), 4) == .3183 and round(c(3), 4) == -.1061 and abs(c(2)) < 1e-12 and round(2 * c(1), 4) == .6366
    origin()
    x = lambda t: 1 if ((t + 2) % 4) - 2 < 1 and ((t + 2) % 4) - 2 > -1 else 0
    tx = lambda t: 4.0 + t * .62
    o = [copper([(.4, 7.5), (2.0, 7.5)], [(6.6, .4), (7.6, .4), (7.6, 1.2)])]
    for k in (-1, 0, 1):
        o.append(box(tx(4 * k - 1), 1.6, 2 * .62, .55, 1.1, '#E3DAFF', '#6B4FC8', '#8F6BF0'))
    o.append(glow([(tx(-5.6), 1.9, .02), (tx(5.6), 1.9, .02)], '#8C96A1', 2))
    o.append(label(tx(0), 1.9, 1.45, 'x(t)', '#F1F4F7', 15))
    o.append(ic(2.4, 3.2, 3.2, 1.1, .45, '(1/T₀) ∫', MI, 18))
    for n in range(-5, 6):
        v = c(n)
        o.append(bar(4.0 + n * .55, 6.0, v * 3.0 if abs(v) > 1e-9 else .02, MI if v >= 0 else 'r', w=.3, z0=0 if v >= 0 else 0))
    o.append(label(4.0, 7.4, 0, 'c<tspan baseline-shift="sub" font-size="11">n</tspan>', MI, 16))
    o.append('</svg>')
    brd = board(o)
    ts = rng(-6, 6, 600)
    cd = card(plot(0, 220, 'x(t), T₀ = 4 s', VI, (-6, 6), (0, 1.3), lambda X, Y: line(X, Y, ts, x, VI),
                   xt=[(-4, '−4'), (-1, '−1'), (1, '1'), (4, '4 s')], yt=[(1, '1')])
              + plot(220, 250, 'line spectrum cₙ', MI, (-5.5, 5.5), (-.2, .6),
                     lambda X, Y: stems(X, Y, [(n, c(n)) for n in range(-5, 6)], MI, r=4)
                     + txt(X(0), Y(.5) - 8, '0.5', '#E6ECF1') + txt(X(1) + 4, Y(c(1)) - 8, '1/π', '#E6ECF1', 'start'),
                     xt=[(-5, '−5'), (-3, '−3'), (-1, '−1'), (1, '1'), (3, '3'), (5, '5')]))
    return spec('ec-signals-u3-L1', 'Fourier<br>Series &amp;<br>Transform', '1/T₀ or 2/T₀ in front of cₙ?',
                '<span class="gold">1/T₀</span> for cₙ,<br><span class="cyan">2/T₀</span> for aₙ and bₙ',
                "the pulse train's lines", cd, brd,
                chips(('left', 300, 'c', f'T₀ = 4 s, ω₀ = π/2'), ('left', 364, 'g', 'c₀ = (1/4)(2) = 0.5'),
                      ('left', 428, 'g', f'c₁ = 1/π ≈ {c(1):.4f}'), ('right', 318, 'c', f'c₃ = {c(3):.4f}'.replace('-', '−')),
                      ('right', 500, 'c', 'even n: cₙ = 0', False)),
                f'cₙ = <b class="gl">(1/T₀)</b>∫x e<sup>−jnω₀t</sup>dt = sin(nπ/2)/(nπ)<br>'
                f'aₙ = 2cₙ: a₁ = <b class="cl">{2 * c(1):.4f}</b>, a₃ = {2 * c(3):.4f}'.replace('= -', '= −'))


def u3L2():
    """3.3 worked example 2: x = e^-t u(t), h = e^-2t u(t), Y = XH."""
    y = lambda t: math.exp(-t) - math.exp(-2 * t) if t >= 0 else 0
    tp = math.log(2); yp = y(tp)
    assert round(y(1), 4) == .2325 and round(tp, 3) == .693 and round(yp, 6) == .25
    origin()
    brd = NB_u3L2(y)
    ws = rng(0, 6, 120); ts = rng(0, 4, 160)
    mag = lambda a: (lambda w: 1 / math.sqrt(a * a + w * w))
    cd = card(plot(0, 235, '|X|, |H| and |Y| = |X||H|', VI, (0, 6), (0, 1.05),
                   lambda X, Y: line(X, Y, ws, mag(1), VI, 2.4) + line(X, Y, ws, mag(2), '#8C96A1', 2.4, '5 4') + line(X, Y, ws, lambda w: mag(1)(w) * mag(2)(w), MI),
                   xt=[(0, '0'), (2, '2'), (4, '4'), (6, '6 rad/s')], yt=[(1, '1'), (.5, '0.5')])
              + plot(235, 235, 'y(t) = e⁻ᵗ − e⁻²ᵗ', MI, (0, 4), (0, .3),
                     lambda X, Y: line(X, Y, ts, y, MI) + dot(X, Y, tp, yp, VI) + txt(X(tp) + 8, Y(yp) - 4, f'peak {g(yp)}', VI, 'start'),
                     xt=[(0, '0'), (tp, 'ln 2'), (2, '2'), (4, '4 s')], yt=[(.25, '0.25')]))
    return spec('ec-signals-u3-L2', 'Fourier Rules,<br>Parseval<br>&amp; H(ω)', 'Convolution in time is what in ω?',
                'Convolve in <span class="gold">TIME</span>,<br>multiply in <span class="cyan">ω</span>',
                'e⁻ᵗ convolved with e⁻²ᵗ', cd, brd,
                chips(('left', 300, 'g', 'X(ω) = 1/(1 + jω)'), ('left', 364, 'c', 'H(ω) = 1/(2 + jω)'),
                      ('left', 428, 'g', 'Y(ω) = X(ω)H(ω)'), ('right', 318, 'c', f'y(1) = {y(1):.4f}'),
                      ('right', 500, 'c', f'peak {g(yp)} at {tp:.3f} s', False)),
                f'Y(ω) = <b class="gl">X(ω)H(ω)</b> = 1/(1 + jω) − 1/(2 + jω)<br>'
                f'y(t) = e<sup>−t</sup> − e<sup>−2t</sup>, y(1) = <b class="cl">{y(1):.4f}</b>')


def u3L3():
    """3.6 worked example: ideal filter K = 2, td = 1 ms, pass |w| <= 2000 rad/s, x = cos(1000t)."""
    K, td, wc, w0 = 2, 1e-3, 2000, 1000
    ph = -w0 * td; y0 = K * math.cos(ph)
    assert w0 <= wc and ph == -1 and round(y0, 4) == 1.0806
    origin()
    brd = NB_u3L3()
    ws = rng(-3000, 3000, 300)
    gain = lambda w: K if abs(w) <= wc else 0
    phase = lambda w: -w * td if abs(w) <= wc else None
    def ph_line(X, Y):
        pl = [(w, -w * td) for w in rng(-wc, wc, 50)]
        return (f'<polyline points="{" ".join(f"{X(w):.1f},{Y(p):.1f}" for w, p in pl)}" fill="none" stroke="{MI}" stroke-width="3.2"/>'
                + dot(X, Y, w0, ph, VI) + txt(X(w0) + 8, Y(ph) + 4, '−1 rad', VI, 'start'))
    cd = card(plot(0, 235, '|H(ω)|: flat', VI, (-3000, 3000), (0, 2.6),
                   lambda X, Y: line(X, Y, ws, gain, VI) + dot(X, Y, w0, K, MI),
                   xt=[(-2000, '−2000'), (0, '0'), (2000, '2000')], yt=[(2, '2')])
              + plot(235, 235, '∠H(ω): a straight line', MI, (-3000, 3000), (-2.4, 2.4), ph_line,
                     xt=[(-2000, '−2000'), (0, '0'), (2000, 'ω')], yt=[(2, '2'), (-2, '−2')]))
    return spec('ec-signals-u3-L3', 'Ideal Filters,<br>Correlation<br>&amp; Hilbert', 'Is flat gain enough for no distortion?',
                'Flat <span class="gold">GAIN</span> plus a<br>straight <span class="cyan">PHASE</span>',
                'ideal filter, K = 2', cd, brd,
                chips(('left', 300, 'c', f'ω = {w0} ≤ {wc}: passes'), ('left', 364, 'g', f'|H| = K = {K}'),
                      ('left', 428, 'c', '∠H = −ω·1 ms = −1 rad'), ('right', 318, 'g', '1 rad ÷ 1000 = 1 ms'),
                      ('right', 500, 'c', f'y(0) = {y0:.4f} V', False)),
                f'|H| = <b class="gl">{K}</b> flat, ∠H = −ωt<sub>d</sub> = −1 rad<br>'
                f'y(t) = <b class="cl">2 cos(1000t − 1) V</b>: 1 ms late')


# ================================================================ unit 4
def u4L1():
    """4.1 worked example: x = e^-2t u(t) + e^3t u(-t), X = -5/((s+2)(s-3)), ROC -2 < Re s < 3."""
    X0 = -5 / ((0 + 2) * (0 - 3)); area = 1 / 2 + 1 / 3
    assert abs(X0 - 5 / 6) < 1e-12 and abs(area - 5 / 6) < 1e-12
    origin()
    sx = lambda s: 4.0 + s * .62                       # Re(s) -> board x
    o = [copper([(.4, .9), (1.6, .9)], [(6.6, 7.5), (7.6, 7.5)])]
    o.append(f'<polygon points="{pts(P(sx(-2), .7, .02), P(sx(3), .7, .02), P(sx(3), 7.3, .02), P(sx(-2), .7 + 6.6, .02))}" fill="{MI}" opacity=".22"/>')
    o.append(glow([(sx(-2), .7, .02), (sx(-2), 7.3, .02)], MI, 2.5, '7 5'))
    o.append(glow([(sx(3), .7, .02), (sx(3), 7.3, .02)], MI, 2.5, '7 5'))
    o.append(glow([(.3, 4.0, .02), (7.7, 4.0, .02)], '#8C96A1', 2))
    o.append(glow([(sx(0), .3, .02), (sx(0), 7.7, .02)], VI, 3.5))
    o.append(label(sx(0) + .2, .2, .1, 'jω', VI, 16))
    o.append(label(7.6, 4.4, .1, 'σ', '#C9D3DB', 16))
    for s, t in ((-2, '−2'), (3, '3')):
        x, yb = sx(s), 4.0
        o.append(box(x - .3, yb - .3, .6, .6, .9, '#FF9AA8', '#B5384C', '#D6566A'))
        o.append(label(x, yb, 1.25, '×', '#FFE3E8', 22))
        o.append(label(x + .1, yb + .9, 0, t, '#FFB3BF', 15))
    o.append(label(sx(.5), 6.2, .05, 'ROC', MI, 18))
    o.append('</svg>')
    brd = board(o)
    ts = rng(-3, 3, 240)
    x = lambda t: math.exp(-2 * t) if t >= 0 else math.exp(3 * t)
    def splane(X, Y):
        s = f'<rect x="{X(-2):.1f}" y="28" width="{X(3) - X(-2):.1f}" height="86" fill="{MI}" opacity=".18"/>'
        s += f'<line x1="{X(0):.1f}" y1="26" x2="{X(0):.1f}" y2="116" stroke="{VI}" stroke-width="2.5"/>'
        for p in (-2, 3):
            s += f'<path d="M{X(p) - 7:.1f} {Y(0) - 7:.1f}l14 14M{X(p) + 7:.1f} {Y(0) - 7:.1f}l-14 14" stroke="#FF8A9C" stroke-width="3"/>'
        return s + txt(X(.5), 50, '−2 &lt; σ &lt; 3', MI)
    cd = card(plot(0, 240, 's-plane: poles and ROC', MI, (-4, 4.5), (-1, 1), splane, xt=[(-2, '−2'), (0, '0'), (3, '3'), (4.3, 'σ')])
              + plot(240, 230, 'x(t): two-sided', VI, (-3, 3), (0, 1.2), lambda X, Y: line(X, Y, ts, x, VI), xt=[(-2, '−2'), (0, '0'), (2, '2 s')], yt=[(1, '1')]))
    return spec('ec-signals-u4-L1', 'Laplace<br>Transform, ROC<br>&amp; Properties', 'Is 1/(s + 2) enough without the ROC?',
                'Same <span class="gold">X(s)</span> can mean<br>two signals: give the <span class="cyan">ROC</span>',
                'a two-sided signal', cd, brd,
                chips(('left', 300, 'c', 'e⁻²ᵗu(t): Re s > −2'), ('left', 364, 'c', 'e³ᵗu(−t): Re s < 3'),
                      ('left', 428, 'g', 'ROC: −2 < Re s < 3'), ('right', 318, 'g', 'jω axis inside → FT exists'),
                      ('right', 500, 'c', 'X(0) = 1/2 + 1/3 = 5/6', False)),
                'X(s) = <b class="gl">−5/((s + 2)(s − 3))</b><br>'
                'ROC <b class="cl">−2 &lt; Re(s) &lt; 3</b>, X(0) = 5/6')


def u4L2():
    """4.4 worked example: H(s) = 1/(s^2 + 3s + 2), poles -1, -2, step response."""
    poles = sorted([(-3 + math.sqrt(9 - 8)) / 2, (-3 - math.sqrt(9 - 8)) / 2], reverse=True)
    ystep = lambda t: .5 - math.exp(-t) + .5 * math.exp(-2 * t)
    h = lambda t: math.exp(-t) - math.exp(-2 * t)
    assert poles == [-1, -2] and ystep(0) == 0
    origin()
    brd = NB_u4L2(ystep)
    def splane(X, Y):
        s = f'<rect x="{X(-3):.1f}" y="28" width="{X(0) - X(-3):.1f}" height="86" fill="{MI}" opacity=".14"/>'
        s += f'<line x1="{X(0):.1f}" y1="26" x2="{X(0):.1f}" y2="116" stroke="{VI}" stroke-width="2.5"/>'
        for p in poles:
            s += f'<path d="M{X(p) - 7:.1f} {Y(0) - 7:.1f}l14 14M{X(p) + 7:.1f} {Y(0) - 7:.1f}l-14 14" stroke="#FF8A9C" stroke-width="3"/>'
        return s + txt(X(-1.5), 48, 'left half: stable', MI)
    cd = card(plot(0, 220, 'poles of s² + 3s + 2', MI, (-3, 1), (-1, 1), splane, xt=[(-2, '−2'), (-1, '−1'), (0, '0')])
              + plot(220, 250, 'step response y(t)', VI, (0, 6), (0, .6),
                     lambda X, Y: line(X, Y, rng(0, 6, 150), ystep, VI) + line(X, Y, rng(0, 6, 150), h, MI, 2.4, '5 4'),
                     xt=[(0, '0'), (2, '2'), (4, '4'), (6, '6 s')], yt=[(.5, '½')]))
    return spec('ec-signals-u4-L2', 'Inverse Laplace<br>&amp; Transfer<br>Functions', 'Are positive coefficients stable?',
                'Find the <span class="gold">POLES</span>,<br>not just the <span class="cyan">signs</span>',
                'H(s) = 1/(s² + 3s + 2)', cd, brd,
                chips(('left', 300, 'c', '(s + 1)(s + 2): no zeros'), ('left', 364, 'g', 'poles −1 and −2'),
                      ('left', 428, 'c', 'ROC Re s > −1 holds jω'), ('right', 318, 'g', 'h = e⁻ᵗ − e⁻²ᵗ'),
                      ('right', 500, 'c', 'y(∞) = ½ = H(0)', False)),
                'poles <b class="gl">−1, −2</b>, both in the left half → <b class="cl">stable</b><br>'
                'step: y(t) = ½ − e<sup>−t</sup> + ½e<sup>−2t</sup>')


# ================================================================ unit 5
def u5L1():
    """5.1 worked example: 200 Hz and 450 Hz cosines sampled at 1000 Hz."""
    f1, f2, fs = 200, 450, 1000
    fmax = max(f1, f2); nyq = 2 * fmax; cut = fs / 2
    lines = sorted({f1, f2, fs - f2, fs - f1, fs + f1, fs + f2})
    guard = (fs - fmax) - fmax
    assert nyq == 900 and cut == 500 and lines == [200, 450, 550, 800, 1200, 1450] and guard == 100
    origin()
    brd = NB_u5L1()
    def spec_(X, Y):
        s = f'<rect x="{X(0):.1f}" y="30" width="{X(cut) - X(0):.1f}" height="{Y(0) - 30:.1f}" fill="{VI}" opacity=".12"/>'
        s += f'<line x1="{X(cut):.1f}" y1="26" x2="{X(cut):.1f}" y2="{Y(0):.1f}" stroke="{VI}" stroke-width="2" stroke-dasharray="5 4"/>'
        s += f'<rect x="{X(fmax):.1f}" y="{Y(0) - 8:.1f}" width="{X(fs - fmax) - X(fmax):.1f}" height="8" fill="#FFD36A" opacity=".8"/>'
        amp = {200: 3, 800: 3, 1200: 3, 450: 2, 550: 2, 1450: 2}
        for f in lines:
            col = VI if f < cut else MI
            s += f'<line x1="{X(f):.1f}" y1="{Y(0):.1f}" x2="{X(f):.1f}" y2="{Y(amp[f]):.1f}" stroke="{col}" stroke-width="4"/>'
            s += txt(X(f), Y(amp[f]) - 6, str(f), '#E6ECF1')
        return s + txt(X(cut) + 4, 40, 'cutoff 500', VI, 'start')
    cd = card(plot(0, 470, '', MI, (0, 1520), (0, 3.6), spec_, xt=[(0, '0'), (500, '500'), (1000, '1000'), (1500, '1500 Hz')], top=24))
    return spec('ec-signals-u5-L1', 'Sampling<br>&amp; Aliasing', 'Nyquist rate or Nyquist frequency?',
                '<span class="gold">Rate</span> = 2f<sub>max</sub>;<br><span class="cyan">frequency</span> = f<sub>s</sub>/2',
                'spectrum sampled at 1 kHz', cd, brd,
                chips(('left', 300, 'c', f'f<sub>max</sub> = {fmax} Hz'), ('left', 364, 'g', f'rate 2 × {fmax} = {nyq} Hz'),
                      ('left', 428, 'c', f'f<sub>s</sub> = {fs} Hz > {nyq}'), ('right', 318, 'g', f'cutoff f<sub>s</sub>/2 = {g(cut)} Hz'),
                      ('right', 500, 'c', f'guard {fs - fmax} − {fmax} = {guard} Hz', False)),
                f'Nyquist <b class="gl">rate</b> = 2f<sub>max</sub> = {nyq} Hz<br>'
                f'Nyquist <b class="cl">frequency</b> = f<sub>s</sub>/2 = {g(cut)} Hz')


def u5L2():
    """5.3 worked example: band 5..6 kHz, band-pass sampled at 2.45 kHz (m = 5)."""
    fL, fH = 5.0, 6.0; Bw = fH - fL; m = 5; fs = 2.45
    lo, hi = 2 * fH / m, 2 * fL / (m - 1)
    z0, z1 = (m - 1) * fs / 2, m * fs / 2
    i0, i1 = fL - 2 * fs, fH - (m - 1) * fs / 2 * 1
    i1 = fH - 2 * fs * 1 + 0  # 6 - 4.9 = 1.1
    assert (round(lo, 3), round(hi, 3)) == (2.4, 2.5) and lo <= fs <= hi
    assert (round(z0, 3), round(z1, 3)) == (4.9, 6.125) and (round(i0, 3), round(i1, 3)) == (.1, 1.1)
    origin()
    brd = NB_u5L2(fL, fH, fs, z0, z1, i0, i1)
    def axis(X, Y):
        s = ''
        for k in range(0, 6):
            s += f'<line x1="{X(k * fs / 2):.1f}" y1="34" x2="{X(k * fs / 2):.1f}" y2="{Y(0):.1f}" stroke="#8C96A1" stroke-width="1" stroke-dasharray="3 4"/>'
        s += f'<rect x="{X(z0):.1f}" y="34" width="{X(z1) - X(z0):.1f}" height="{Y(0) - 34:.1f}" fill="{VI}" opacity=".14"/>'
        s += f'<rect x="{X(fL):.1f}" y="{Y(1):.1f}" width="{X(fH) - X(fL):.1f}" height="{Y(0) - Y(1):.1f}" fill="{VI}" opacity=".9" rx="2"/>'
        s += f'<rect x="{X(i0):.1f}" y="{Y(1):.1f}" width="{X(i1) - X(i0):.1f}" height="{Y(0) - Y(1):.1f}" fill="{MI}" opacity=".9" rx="2"/>'
        s += txt((X(z0) + X(z1)) / 2, 30, 'zone 5', VI) + txt(X(fs / 2), 30, 'f<tspan baseline-shift="sub" font-size="10">s</tspan>/2', MI)
        return s
    cd = card(plot(0, 470, '', MI, (0, 6.5), (0, 1.5), axis, xt=[(0, '0'), (fs / 2, '1.225'), (z0, '4.9'), (6, '6 kHz')], top=24))
    return spec('ec-signals-u5-L2', 'Band-pass<br>Sampling &amp;<br>Quantization', 'Can 2.45 kHz sample a 6 kHz band?',
                '<span class="gold">YES</span>: the band fits<br>inside one <span class="cyan">zone</span>',
                '5–6 kHz band, 2.45 kHz', cd, brd,
                chips(('left', 300, 'g', 'f<sub>L</sub> = 5, f<sub>H</sub> = 6 kHz, B = 1'), ('left', 364, 'g', f'm = {m}: {g(lo)} to {g(hi)} kHz'),
                      ('left', 428, 'c', f'zone {g(z0)} to {g(z1)} kHz'), ('right', 318, 'c', f'lands at {g(i0)}–{g(i1)} kHz'),
                      ('right', 500, 'g', 'low-pass needs 12 kHz', False)),
                f'm = 5: 12/5 ≤ f<sub>s</sub> ≤ 10/4 → <b class="gl">{g(lo)} to {g(hi)} kHz</b><br>'
                f'at 2.45 kHz the band lands at <b class="cl">{g(i0)}–{g(i1)} kHz</b>')


def u5L3():
    """5.5 worked examples: h[n] = (0.5)^n u[n], sum |h| = 2; step response 2 - (0.5)^n."""
    h = lambda n: .5 ** n if n >= 0 else 0
    S = 1 / (1 - .5)
    ys = [2 - .5 ** n for n in range(4)]
    assert S == 2 and ys == [1, 1.5, 1.75, 1.875]
    origin()
    brd = NB_u5L3()
    ns = range(-1, 7)
    cd = card(plot(0, 235, 'h[n]: Σ|h| = 2', MI, (-1.5, 6.5), (0, 1.25), lambda X, Y: stems(X, Y, [(n, h(n)) for n in ns], MI, r=4.5),
                   xt=[(n, str(n).replace('-', '−')) for n in (-1, 0, 2, 4, 6)], yt=[(1, '1')])
              + plot(235, 235, 'step response → 2', VI, (-1.5, 6.5), (0, 2.3),
                     lambda X, Y: stems(X, Y, [(n, (2 - .5 ** n) if n >= 0 else 0) for n in ns], VI, r=4.5)
                     + f'<line x1="{X(-1.5):.1f}" y1="{Y(2):.1f}" x2="{X(6.5):.1f}" y2="{Y(2):.1f}" stroke="#8C96A1" stroke-dasharray="4 4"/>',
                     xt=[(n, str(n).replace('-', '−')) for n in (-1, 0, 2, 4, 6)], yt=[(2, '2'), (1, '1')]))
    return spec('ec-signals-u5-L3', 'Convolution Sum<br>&amp; Difference<br>Equations',
                'Is h[n] = u[n] a stable system?',
                'Add up <span class="gold">|h[n]|</span>:<br>finite means <span class="cyan">stable</span>',
                'h[n] = (0.5)ⁿu[n]'.replace('ⁿ', '<sup>n</sup>'), cd, brd,
                chips(('left', 300, 'c', 'zero for n < 0: causal'), ('left', 364, 'g', 'Σ|h| = 1 + 0.5 + 0.25 + …'),
                      ('left', 428, 'g', 'Σ|h| = 1/(1 − 0.5) = 2'), ('right', 318, 'c', 'step: 1, 1.5, 1.75, 1.875'),
                      ('right', 500, 'g', 'u[n]: 1 + 1 + 1 + … = ∞', False)),
                '(0.5)<sup>n</sup>u[n]: Σ|h| = <b class="cl">2</b> → stable<br>'
                'u[n]: Σ|h| = 1 + 1 + 1 + … = <b class="gl">∞</b> → not stable')


# ================================================================ unit 6
def u6L1():
    """6.1 worked example: period N = 8, x = 1, 1, 1, 0, 0, 0, 0, 0."""
    N = 8; x = [1, 1, 1, 0, 0, 0, 0, 0]
    X = [sum(x[n] * cmath.exp(-2j * math.pi * k * n / N) for n in range(N)) for k in range(N)]
    mag = [abs(v) for v in X]
    assert round(X[0].real, 6) == 3 and round(mag[1], 4) == 2.4142 and abs(X[2] - (-1j)) < 1e-9 and abs(X[7] - X[1].conjugate()) < 1e-9
    origin()
    brd = NB_u6L1(x, mag)
    cd = card(plot(0, 235, 'x[n], one period', VI, (-.6, 7.6), (0, 1.3), lambda X_, Y: stems(X_, Y, list(enumerate(x)), VI, r=4.5),
                   xt=[(n, str(n)) for n in range(0, 8, 2)] + [(7, '7')], yt=[(1, '1')])
              + plot(235, 235, '|X[k]|: X[0] = 3', MI, (-.6, 7.6), (0, 3.4), lambda X_, Y: stems(X_, Y, list(enumerate(mag)), MI, True, 4.5, lambda v: f'{v:.2f}'.rstrip('0').rstrip('.')),
                     xt=[(k, str(k)) for k in range(0, 8, 2)] + [(7, '7')]))
    return spec('ec-signals-u6-L1', 'Fourier<br>Analysis in<br>Discrete Time', 'Does 1/N go in X[k] or in x[n]?',
                '<span class="gold">X[k]</span>: plain sum;<br>1/N goes in <span class="cyan">x[n]</span>',
                'a pulse repeating every 8', cd, brd,
                chips(('left', 300, 'c', 'N = 8, x = 1, 1, 1, 0, …'), ('left', 364, 'g', 'X[0] = 1 + 1 + 1 = 3'),
                      ('left', 428, 'c', f'|X[1]| = {mag[1]:.4f}'), ('right', 318, 'g', 'X[2] = −j'),
                      ('right', 500, 'c', 'X[7] = X*[1]', False)),
                'X[k] = Σ x[n]e<sup>−j2πkn/8</sup>: <b class="gl">X[0] = 3</b><br>'
                'x[n] = <b class="cl">(1/8)</b>Σ X[k]e<sup>j2πkn/8</sup>')


def u6L2():
    """6.3 worked example 2: x = [1, 2, 3, 4], h = [1, 1, 0, 0]: circular vs linear convolution."""
    x = [1, 2, 3, 4]; h = [1, 1, 0, 0]
    circ = [sum(x[m] * h[(n - m) % 4] for m in range(4)) for n in range(4)]
    lin = [sum(x[m] * ([1, 1][n - m] if 0 <= n - m < 2 else 0) for m in range(4)) for n in range(5)]
    assert circ == [5, 3, 5, 7] and lin == [1, 3, 5, 7, 4]
    origin()
    brd = NB_u6L2(lin, circ)
    def st(X, Y, vals, col, wrap=False):
        s = stems(X, Y, list(enumerate(vals)), col, True, 4.5)
        if wrap:
            s = s.replace(f'fill="{col}"/><text x="{X(4):.1f}"', f'fill="#FF8A9C"/><text x="{X(4):.1f}"')
        return s
    cd = card(plot(0, 235, 'linear: 4 + 2 − 1 = 5', VI, (-.6, 4.6), (0, 8.8), lambda X, Y: st(X, Y, lin, VI, True), xt=[(n, str(n)) for n in range(5)])
              + plot(235, 235, 'circular, N = 4', MI, (-.6, 4.6), (0, 8.8), lambda X, Y: stems(X, Y, list(enumerate(circ)), MI, True, 4.5)
                     + txt(X(0) + 14, Y(5) + 2, '1 + 4', '#FF8A9C', 'start'), xt=[(n, str(n)) for n in range(4)]))
    return spec('ec-signals-u6-L2', 'The DFT &amp; the<br>Z-transform', 'Circular or linear convolution?',
                'The DFT gives <span class="gold">CIRCULAR</span>;<br>zero-pad for <span class="cyan">linear</span>',
                'the tail that wraps round', cd, brd,
                chips(('left', 300, 'g', 'x = [1, 2, 3, 4]'), ('left', 364, 'g', 'h = [1, 1, 0, 0]'),
                      ('left', 428, 'c', 'linear: 1, 3, 5, 7, 4'), ('right', 318, 'c', 'circular: 5, 3, 5, 7'),
                      ('right', 500, 'g', 'zero-pad to L ≥ 5', False)),
                'circular y[0] = x[0] + x[3] = 1 + 4 = <b class="cl">5</b><br>'
                'linear: 4 + 2 − 1 = 5 points, pad to <b class="gl">L ≥ 5</b>')


def u6L3():
    """6.7 worked example: y[n] - 0.5 y[n-1] = x[n]: H(z) = 1/(1 - 0.5 z^-1), step response."""
    p = .5
    y = [2 - p ** n for n in range(8)]
    final = 1 / (1 - p)
    assert y[:3] == [1, 1.5, 1.75] and final == 2 and abs(p) < 1
    origin()
    o = [copper([(.4, .9), (1.4, .9), (1.4, .3)], [(6.6, 7.5), (7.6, 7.5)], [(.4, 7.5), (2.0, 7.5)])]
    cx, cy, R = 4.0, 4.0, 2.6
    disc = [(cx + R * math.cos(a), cy + R * math.sin(a), .02) for a in rng(0, 2 * math.pi, 80)]
    o.append(f'<polygon points="{pts(*[P(*q) for q in disc])}" fill="{MI}" opacity=".16"/>')
    o.append(glow(disc, MI, 3.5))
    o.append(glow([(cx - 3.4, cy, .02), (cx + 3.4, cy, .02)], '#8C96A1', 2))
    o.append(glow([(cx, cy - 3.4, .02), (cx, cy + 3.4, .02)], '#8C96A1', 2))
    px_ = cx + p * R
    o.append(box(px_ - .28, cy - .28, .56, .56, .9, '#FF9AA8', '#B5384C', '#D6566A'))
    o.append(label(px_, cy, 1.25, '×', '#FFE3E8', 22))
    o.append(label(px_ + .1, cy + .95, 0, '0.5', '#FFB3BF', 15))
    ux = cx + R
    o.append(box(ux - .24, cy - .24, .48, .48, .5, '#E9EDF1', '#8C96A1', '#B4BCC5'))
    o.append(label(ux + .4, cy + 1.0, 0, 'z = 1', '#E9EDF1', 15))
    o.append(label(cx - 1.3, cy - 1.0, .05, '|z| = 1', MI, 15))
    o.append('</svg>')
    brd = board(o)
    def zp(X, Y):
        s = f'<ellipse cx="{X(0):.1f}" cy="{Y(0):.1f}" rx="{X(1) - X(0):.1f}" ry="{Y(0) - Y(1):.1f}" fill="{MI}" fill-opacity=".14" stroke="{MI}" stroke-width="2.5"/>'
        s += f'<path d="M{X(p) - 7:.1f} {Y(0) - 7:.1f}l14 14M{X(p) + 7:.1f} {Y(0) - 7:.1f}l-14 14" stroke="#FF8A9C" stroke-width="3"/>'
        s += f'<circle cx="{X(1):.1f}" cy="{Y(0):.1f}" r="5" fill="#E9EDF1"/>'
        return s + txt(X(p), Y(0) + 22, '0.5', '#FF8A9C') + txt(X(1) + 8, Y(0) - 8, '1', '#E9EDF1', 'start')
    cd = card(plot(0, 200, 'pole inside |z| = 1', MI, (-1.4, 1.6), (-1.15, 1.15), zp, zero=True)
              + plot(200, 270, 'step response → 2', VI, (-.5, 7.5), (0, 2.3),
                     lambda X, Y: stems(X, Y, list(enumerate(y)), VI, r=4.5) + f'<line x1="{X(-.5):.1f}" y1="{Y(2):.1f}" x2="{X(7.5):.1f}" y2="{Y(2):.1f}" stroke="#8C96A1" stroke-dasharray="4 4"/>',
                     xt=[(n, str(n)) for n in (0, 2, 4, 6)], yt=[(2, '2'), (1, '1')]))
    return spec('ec-signals-u6-L3', 'The<br>Z-transform<br>at Work', 'Is a pole at z = 1 BIBO stable?',
                'Poles <span class="gold">INSIDE</span> |z| = 1;<br>on the circle is <span class="cyan">not</span> stable',
                'y[n] − 0.5y[n − 1] = x[n]', cd, brd,
                chips(('left', 300, 'c', 'H(z) = 1/(1 − 0.5z⁻¹)'), ('left', 364, 'g', 'pole z = 0.5, |0.5| < 1'),
                      ('left', 428, 'c', 'h[n] = (0.5)<sup>n</sup>u[n]'), ('right', 318, 'g', 'u[n] adds a pole at z = 1'),
                      ('right', 500, 'c', 'y: 1, 1.5, 1.75 → 2', False)),
                'pole <b class="cl">0.5</b> inside |z| = 1 → <b class="cl">BIBO stable</b><br>'
                'a pole at z = 1 is on the circle → <b class="gl">not BIBO</b>')


def specs():
    return [u1L1(), u1L2(), u1L3(), u1L4(), u2L1(), u2L2(), u2L3(), u3L1(), u3L2(), u3L3(),
            u4L1(), u4L2(), u5L1(), u5L2(), u5L3(), u6L1(), u6L2(), u6L3()]
