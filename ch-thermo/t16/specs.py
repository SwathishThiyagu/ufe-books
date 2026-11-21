"""t16 thumbnails for Chemical Engineering Thermodynamics (ch-thermo), chem look (ink schematic, lime) from t16_looks.py.
One spec per lesson, each drawn from that lesson's own book worked example (books/chem/ch-thermo/ch-thermo-u<N>.html).
Every number on a plot, tag or table is computed here and checked against the book's answer (assert).
Steam points use IAPWS-IF97 (pip install iapws); the R-134a dome uses CoolProp (pip install CoolProp).
Build: python3 t16_split.py build specs.py <out dir>"""
import math, os, sys

_here = os.path.dirname(os.path.abspath(__file__))
for _p in (os.environ.get('T16_TOOL', ''), os.path.join(_here, '..', 'tool'), _here):
    if _p and os.path.exists(os.path.join(_p, 't16_looks.py')) and _p not in sys.path:
        sys.path.insert(0, _p)
from t16_looks import chem, arrowhead, hexagon, layer

INK, LIME, LIME_D, LIME_L, GREY, SHELL, PAPER = chem.INK, chem.LIME, chem.LIME_D, chem.LIME_L, chem.GREY, chem.SHELL, chem.PAPER
CARD = '#F7F8F4'
SUBJECT = 'CHEMICAL ENGINEERING THERMODYNAMICS'
R = 8.314

CSS = """
.badge{font-size:15px !important;letter-spacing:.11em !important}
.ax{font:500 14px 'IBM Plex Sans';fill:#5C615A;stroke:none}
.al{font:700 15px 'IBM Plex Sans';fill:#1B1E1A;stroke:none}
.st{font:700 17px 'IBM Plex Sans';fill:#1B1E1A;stroke:none;paint-order:stroke;stroke:#F7F8F4;stroke-width:5px;stroke-linejoin:round}
.sm{font:600 14px 'IBM Plex Sans';fill:#1B1E1A;stroke:none;paint-order:stroke;stroke:#F7F8F4;stroke-width:4px;stroke-linejoin:round}
.big{font:700 22px 'IBM Plex Sans';fill:#1B1E1A;stroke:none}
.ct{font:700 12px 'IBM Plex Sans';letter-spacing:.12em;fill:#1B1E1A;stroke:none}
.tbl td,.tbl th{white-space:nowrap}
"""


def n(v, d=3):
    """fixed decimals with a true minus sign"""
    return f'{v:.{d}f}'.replace('-', '−')


def gs(v, s=4):
    return f'{v:.{s}g}'.replace('-', '−')


def sub(t):
    return f'<tspan baseline-shift="sub" font-size="72%">{t}</tspan>'


def sup(t):
    return f'<tspan baseline-shift="super" font-size="72%">{t}</tspan>'


def T(x, y, t, cls='st', anchor='start', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}" {extra}>{t}</text>'


def poly(pts_, col=INK, w=3, dash='', fill='none', op=1):
    p = ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts_)
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<polyline points="{p}" stroke="{col}" stroke-width="{w}" fill="{fill}" opacity="{op}"{d}/>'


def area(pts_, col=LIME, op=1):
    p = ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts_)
    return f'<polygon points="{p}" fill="{col}" stroke="none" opacity="{op}"/>'


def dot(x, y, r=6, fill=INK):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'


def card(x, y, w, h, title=None):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{CARD}" stroke="{INK}" stroke-width="2"/>'
    if title:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="26" fill="{INK}"/><text x="{x + 12}" y="{y + 18}" class="ct" style="fill:{LIME}">{title}</text>'
    return s


class Ax:
    """a plot on a card: page box (x0, y0, w, h) for the data area, data ranges xr, yr (log optional)"""

    def __init__(s, x0, y0, w, h, xr, yr, logx=False, logy=False):
        s.x0, s.y0, s.w, s.h, s.xr, s.yr, s.lx, s.ly = x0, y0, w, h, xr, yr, logx, logy

    def X(s, v):
        a, b = s.xr
        if s.lx: v, a, b = math.log10(v), math.log10(a), math.log10(b)
        return s.x0 + (v - a) / (b - a) * s.w

    def Y(s, v):
        a, b = s.yr
        if s.ly: v, a, b = math.log10(v), math.log10(a), math.log10(b)
        return s.y0 + s.h - (v - a) / (b - a) * s.h

    def xy(s, x, y):
        return (s.X(x), s.Y(y))

    def clip(s, inner):
        cid = f'cl{int(s.x0)}{int(s.y0)}{abs(hash(inner)) % 100000}'
        return (f'<defs><clipPath id="{cid}"><rect x="{s.x0}" y="{s.y0 - 4}" width="{s.w + 4}" height="{s.h + 4}"/></clipPath></defs>'
                f'<g clip-path="url(#{cid})">{inner}</g>')

    def frame(s, xt, yt, xl, yl, xf=gs, yf=gs, grid=True):
        o = []
        if grid:
            o.append('<g stroke="#1B1E1A" stroke-opacity=".12" stroke-width="1">' + ''.join(
                f'<line x1="{s.X(v):.1f}" y1="{s.y0}" x2="{s.X(v):.1f}" y2="{s.y0 + s.h}"/>' for v in xt) + ''.join(
                f'<line x1="{s.x0}" y1="{s.Y(v):.1f}" x2="{s.x0 + s.w}" y2="{s.Y(v):.1f}"/>' for v in yt) + '</g>')
        o.append(f'<path d="M{s.x0} {s.y0 - 6} V{s.y0 + s.h} H{s.x0 + s.w + 6}" stroke="{INK}" stroke-width="2.4"/>')
        o.append(arrowhead(s.x0, s.y0 - 12, 'u', INK, 10) + arrowhead(s.x0 + s.w + 12, s.y0 + s.h, 'r', INK, 10))
        for v in xt:
            o.append(f'<line x1="{s.X(v):.1f}" y1="{s.y0 + s.h}" x2="{s.X(v):.1f}" y2="{s.y0 + s.h + 6}" stroke="{INK}" stroke-width="2"/>'
                     + T(s.X(v), s.y0 + s.h + 22, xf(v), 'ax', 'middle'))
        for v in yt:
            o.append(f'<line x1="{s.x0 - 6}" y1="{s.Y(v):.1f}" x2="{s.x0}" y2="{s.Y(v):.1f}" stroke="{INK}" stroke-width="2"/>'
                     + T(s.x0 - 10, s.Y(v) + 5, yf(v), 'ax', 'end'))
        o.append(T(s.x0 + s.w, s.y0 + s.h + 42, xl, 'al', 'end'))
        o.append(T(s.x0 + 8, s.y0 - 8, yl, 'al'))
        return ''.join(o)

    def curve(s, f, a, b, col=INK, w=3, dash='', k=120):
        return poly([s.xy(a + (b - a) * i / k, f(a + (b - a) * i / k)) for i in range(k + 1)], col, w, dash)

    def pts(s, xy):
        return [s.xy(a, b) for a, b in xy]


def table(left, top, width, head, rows, cap, out_rows=(-1,)):
    h = ''.join(f'<th>{c}</th>' for c in head)
    body = ''
    for i, r in enumerate(rows):
        cls = ' class="out"' if (i in out_rows or i - len(rows) in out_rows) else ''
        body += f'<tr{cls}>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>'
    return (f'<div class="tbl" style="left:{left}px;top:{top}px;width:{width}px"><table><tr>{h}</tr>{body}</table>'
            f'<div class="cap">{cap}</div></div>')


def tag(left, top, head, text, lime=False):
    return f'<div class="tag{" lime" if lime else ""}" style="left:{left}px;top:{top}px"><b>{head}</b>{text}</div>'


def hl(t):
    return f'<span class="hl">{t}</span>'


def spec(key, title, q, take, drawing, boxes, page_title, h1=None, extra_css=''):
    css = CSS + (f'h1{{font-size:{h1}px !important}}' if h1 else '') + extra_css
    return dict(key=key, dept='chem', subject=SUBJECT, title=title, question=q, takeaway=take, drawing=layer(drawing, stroke=INK),
                boxes=boxes, page_title=page_title + ': Chemical', css=css)


# ============================================================================ the lessons
def u1L1():
    """1.2: two quasi-static paths A -> B on P-V; work = area under each path"""
    A, B_, mA, mB = (1, 3), (3, 1), (2, 1.5), (2, 2)
    seg = lambda p, q: .5 * (p[1] + q[1]) * (q[0] - p[0])
    WA1, WA2, WB1, WB2 = seg(A, mA), seg(mA, B_), seg(A, mB), seg(mB, B_)
    WA, WB = WA1 + WA2, WB1 + WB2
    assert (round(WA, 2), round(WB, 2)) == (3.5, 4.0)
    ax = Ax(736, 96, 360, 300, (0, 3.6), (0, 3.6))
    s = [card(664, 52, 466, 410)]
    s.append(area(ax.pts([(1, 0), A, mA, B_, (3, 0)]), LIME_L))
    s.append(area(ax.pts([A, mB, B_, mA]), LIME))
    s.append(ax.frame([0, 1, 2, 3], [0, 1, 2, 3], 'V (L)', 'P (kPa)'))
    s.append(poly(ax.pts([A, mA, B_]), INK, 3.5))
    s.append(poly(ax.pts([A, mB, B_]), INK, 3.5, '9 6'))
    for p in (A, B_, mA, mB):
        s.append(dot(*ax.xy(*p), 6, CARD if p in (mA, mB) else INK))
    s.append(T(ax.X(1) + 12, ax.Y(3) - 8, 'A (1 L, 3 kPa)') + T(ax.X(3), ax.Y(1) + 28, 'B (3 L, 1 kPa)', anchor='end'))
    s.append(T(ax.X(2) + 12, ax.Y(2) - 10, 'path B (dashed)', 'sm') + T(ax.X(2) - 14, ax.Y(1.5) + 26, 'path A', 'sm', 'end'))
    s.append(T(ax.X(1.5), ax.Y(.35), f'W{sub("A")} = area under A', 'sm', 'middle'))
    b = table(664, 482, 466, ['PATH', 'SEGMENT 1', 'SEGMENT 2', 'WORK'],
              [['A (solid)', f'{WA1:.2f} J', f'{WA2:.2f} J', f'{WA:.2f} J'], ['B (dashed)', f'{WB1:.2f} J', f'{WB2:.2f} J', hl(f'{WB:.2f} J')]],
              f'Book example: same end states, W differs by {WB - WA:.2f} J', out_rows=(1,))
    return spec('ch-thermo-u1-L1', 'Point and<br>Path<br>Functions', 'Why does work depend on the path?',
                f'Same states, {hl("different")} work<br><small>W is a path function, U is not</small>', ''.join(s), b, 'Point and Path Functions')


def u1L2():
    """1.4: 27 C on four scales"""
    tc = 27.0
    tk, tf = tc + 273.15, tc * 1.8 + 32
    tr = tf + 459.67
    assert (round(tk, 2), round(tf, 1), round(tr, 2)) == (300.15, 80.6, 540.27)
    rows = [('steam point', 373.15, 100, 212, 671.67), ('the reading', tk, tc, tf, tr), ('ice point', 273.15, 0, 32, 491.67), ('absolute zero', 0, -273.15, -459.67, 0)]
    ys = {'steam point': 120, 'the reading': 250, 'ice point': 300, 'absolute zero': 430}
    xs = [736, 842, 948, 1054]
    names = ['KELVIN', 'CELSIUS', 'FAHRENHEIT', 'RANKINE']
    s = [card(664, 52, 466, 456)]
    for x, nm in zip(xs, names):
        s.append(T(x, 82, nm, 'ct', 'middle'))
        s.append(f'<rect x="{x - 11}" y="96" width="22" height="352" rx="11" fill="{CARD}" stroke="{INK}" stroke-width="2.6"/>')
        s.append(f'<rect x="{x - 6}" y="{ys["the reading"]}" width="12" height="{448 - ys["the reading"]}" rx="5" fill="{LIME}" stroke="{INK}" stroke-width="1.6"/>')
        s.append(f'<circle cx="{x}" cy="462" r="18" fill="{LIME}" stroke="{INK}" stroke-width="2.6"/>')
        s.append(f'<path d="M{x - 18} 404 L{x + 18} 396 M{x - 18} 412 L{x + 18} 404" stroke="{INK}" stroke-width="2"/>')
    fmt = [lambda v: f'{v:.2f} K' if v else '0 K', lambda v: f'{v:g} °C', lambda v: f'{v:g} °F', lambda v: f'{v:.2f} R' if v else '0 R']
    for lab, *vals in rows:
        y = ys[lab]
        bold = lab == 'the reading'
        s.append(f'<line x1="690" y1="{y}" x2="1110" y2="{y}" stroke="{INK}" stroke-width="{2.6 if bold else 1.2}" {"" if bold else "stroke-dasharray=\"5 5\""}/>')
        for x, v, f in zip(xs, vals, fmt):
            t = f(v).replace('-', '−')
            w = len(t) * 8.4 + 10
            s.append(f'<rect x="{x - w / 2:.1f}" y="{y - 12}" width="{w:.1f}" height="24" fill="{LIME if bold else CARD}" stroke="{INK}" stroke-width="1.4"/>'
                     + T(x, y + 5, t, 'sm' if not bold else 'al', 'middle', 'style="paint-order:normal;stroke:none"'))
    s.append(T(676, 110, 'steam', 'ax') + T(676, 290, 'ice', 'ax') + T(676, 422, '0 K', 'ax'))
    b = table(664, 526, 466, ['FROM 27 °C', 'RULE', 'RESULT'],
              [['to K', '27 + 273.15', f'{tk:.2f} K'], ['to °F', '27 × 1.8 + 32', f'{tf:.1f} °F'], ['to R', f'{tf:.1f} + 459.67', hl(f'{tr:.2f} R')]],
              'Book example: one temperature, four scales', out_rows=(2,))
    return spec('ch-thermo-u1-L2', 'Temperature<br>Scales', 'What is 27 °C in K, °F and R?',
                f'{hl("Kelvin")} and Rankine start<br>at absolute zero', ''.join(s), b, 'Temperature Scales', h1=78)


def u1L3():
    """1.6: steam turbine as a control volume"""
    m, h1, c1, h2, c2, Q = 2.0, 3200, 60, 2600, 120, -50
    Ein = m * (h1 + c1 ** 2 / 2000)
    Eout = m * (h2 + c2 ** 2 / 2000)
    W = Ein - Eout + Q
    assert (round(Ein, 1), round(Eout, 1), round(W, 1)) == (6403.6, 5214.4, 1139.2)
    s = []
    cx, cy = 900, 270
    # turbine: a trapezoid widening from inlet (left) to outlet (right), with blades and a shaft
    tp = [(810, 210), (990, 150), (990, 390), (810, 330)]
    s.append('<defs><clipPath id="tb"><polygon points="' + ' '.join(f'{a},{b}' for a, b in tp) + '"/></clipPath></defs>')
    s.append(area(tp, SHELL))
    s.append(chem.engrave('tb', 900, 990, 140, 400))
    for i, x in enumerate(range(830, 990, 22)):
        hh = 60 + (x - 810) / 180 * 60
        s.append(f'<line x1="{x}" y1="{cy - hh:.0f}" x2="{x + 10}" y2="{cy + hh:.0f}" stroke="{INK}" stroke-width="2" opacity=".55" clip-path="url(#tb)"/>')
    s.append(poly(tp + [tp[0]], INK, 3.4))
    s.append(f'<rect x="990" y="{cy - 9}" width="96" height="18" fill="{LIME}" stroke="{INK}" stroke-width="2.4"/>')
    s.append(f'<path d="M1096 {cy - 26} a26 26 0 1 1 -8 -2" stroke="{LIME_D}" stroke-width="3.4"/>' + arrowhead(1086, cy - 27, 'l', LIME_D, 11))
    s.append(chem.pipe('M690 230 H812', LIME_L) + chem.pipe('M988 360 H1060 V470', LIME_L))
    s.append(chem.chev(720, 230, 'r') + chem.chev(732, 230, 'r') + chem.chev(1060, 430, 'd') + chem.chev(1060, 442, 'd'))
    s.append(f'<rect x="782" y="120" width="236" height="300" fill="none" stroke="{INK}" stroke-width="1.6" stroke-dasharray="8 6"/>')
    s.append(T(1018, 112, 'control volume', 'sm', 'end'))
    for k in range(3):
        s.append(f'<path d="M{850 + k * 40} 420 q6 18 0 36" stroke="{LIME_D}" stroke-width="3"/>')
    s.append(arrowhead(890, 474, 'd', LIME_D, 10))
    b = (tag(664, 52, 'STEAM IN', f'h₁ = {h1} kJ/kg, c₁ = {c1} m/s<br>ṁ = {m:.1f} kg/s')
         + tag(1074, 480, 'OUT', f'h₂ = {h2}<br>c₂ = {c2} m/s')
         + tag(1030, 302, 'SHAFT', f'{W:.1f} kW', lime=True)
         + tag(810, 482, 'HEAT LOSS', f'{-Q} kW')
         + table(664, 534, 392, ['ENERGY RATE', 'kW'],
                 [['in: ṁ(h₁ + c₁²/2)', f'{Ein:.1f}'], ['out: ṁ(h₂ + c₂²/2)', f'{Eout:.1f}'], ['shaft: in − out − loss', hl(f'{W:.1f}')]],
                 'Book example: about 1.14 MW', out_rows=(2,)))
    return spec('ch-thermo-u1-L3', 'First Law,<br>Open<br>Systems', 'What power does the turbine give?',
                f'Energy {hl("in")} = energy {hl("out")}<br><small>steady flow, per second</small>', ''.join(s), b, 'First Law for Open Systems', h1=86)


def u1L4():
    """1.7: 2.0 mol heated 300 -> 400 K in a rigid vessel and under a piston"""
    nm, Cv, T1, T2 = 2.0, 20.8, 300, 400
    dU = nm * Cv * (T2 - T1)
    dH = nm * (Cv + R) * (T2 - T1)
    W = dH - dU
    assert (round(dU), round(dH, 1), round(W, 1)) == (4160, 5822.8, 1662.8)
    s = [card(664, 52, 466, 400)]
    def vessel(x, piston):
        o = [f'<rect x="{x}" y="150" width="150" height="190" fill="{CARD}" stroke="{INK}" stroke-width="3.4"/>']
        top = 150 if not piston else 200
        o.append(f'<rect x="{x + 4}" y="{top + (12 if piston else 0)}" width="142" height="{336 - top - (12 if piston else 0)}" fill="{LIME_L}"/>')
        import random
        rr = random.Random(x)
        o.append(''.join(f'<circle cx="{rr.uniform(x + 18, x + 132):.0f}" cy="{rr.uniform(top + 34, 322):.0f}" r="4" fill="{INK}"/>' for k in range(9)))
        if piston:
            o.append(f'<rect x="{x + 3}" y="{top}" width="144" height="14" fill="{INK}"/><rect x="{x + 66}" y="{top - 56}" width="18" height="56" fill="{GREY}" stroke="{INK}" stroke-width="2"/>')
            o.append(f'<path d="M{x + 75} {top - 64} V{top - 86}" stroke="{LIME_D}" stroke-width="4"/>' + arrowhead(x + 75, top - 96, 'u', LIME_D, 12))
            o.append(f'<line x1="{x}" y1="150" x2="{x}" y2="200" stroke="{INK}" stroke-width="3.4"/>')
        for k in range(4):
            o.append(f'<path d="M{x + 25 + k * 33} 384 q-7 -10 0 -20 q7 -10 0 -20" stroke="{INK}" stroke-width="2.4"/>')
        o.append(f'<rect x="{x - 4}" y="340" width="158" height="10" fill="{INK}"/>')
        return ''.join(o)
    s.append(vessel(700, False) + vessel(940, True))
    s.append(T(775, 86, 'RIGID VESSEL', 'ct', 'middle') + T(1015, 86, 'FREE PISTON', 'ct', 'middle'))
    s.append(T(775, 420, f'Q = ΔU = {dU:.0f} J', 'st', 'middle') + T(1015, 420, f'Q = ΔH = {dH:.1f} J', 'st', 'middle'))
    s.append(T(1004, 120, f'W = {W:.1f} J', 'sm', 'end'))
    b = table(664, 470, 466, ['2.0 mol, 300 → 400 K', 'Q', 'W', 'ΔU'],
              [['constant volume', f'{dU:.0f} J', '0', f'{dU:.0f} J'], ['constant pressure', f'{dH:.1f} J', f'{W:.1f} J', f'{dU:.0f} J']],
              f'Book example: extra heat {W:.1f} J = nRΔT, so C{sub("p") if False else "p"} − C<sub>v</sub> = R'.replace('Cp', 'C<sub>p</sub>'), out_rows=(1,))
    return spec('ch-thermo-u1-L4', 'Heat<br>Capacities', 'Why is Cp bigger than Cv?',
                f'The extra heat does {hl("piston work")}<br><small>C<sub>p</sub> − C<sub>v</sub> = R for an ideal gas</small>', ''.join(s), b, 'Heat Capacities')


def u2L1():
    """2.1: water at 1 bar on the P-T diagram (log P): 25 C liquid, 99.6 C on the curve, 120 C vapour; v of the vapour"""
    from iapws import IAPWS97
    from iapws._iapws import _Sublimation_Pressure, _Melting_Pressure
    Tsat1 = IAPWS97(P=0.1, x=0).T - 273.15
    assert round(Tsat1, 1) == 99.6
    v = R * (120 + 273.15) / (0.018015 * 1e5)
    assert round(v, 4) == 1.8144
    ax = Ax(744, 96, 352, 300, (-40, 400), (0.001, 1000), logy=True)
    s = [card(664, 52, 466, 410)]
    vap = [(t, IAPWS97(T=t + 273.15, x=0).P * 10) for t in [0.01 + k * (373.946 - 0.01) / 80 for k in range(81)]]
    vap[-1] = (373.946, 220.64)
    sbl = [(t, _Sublimation_Pressure(t + 273.15) * 10) for t in [-40 + k * 40.01 / 20 for k in range(21)]]
    mlt = [(0.01 - 0.0074 * math.log10(p / 0.00611) * 0, p) for p in (0.00611, 1000)]
    mlt = [(0.01, 0.00611), (-0.007 * (1000 / 10), 1000)]   # fusion line, slope about -135 bar/K, drawn up to 1000 bar
    s.append(ax.clip(area(ax.pts(sbl + [(0.01, 0.00611)] + [mlt[1]] + [(-40, 1000), (-40, 0.0001)]), '#E3E6DE')))
    s.append(area(ax.pts([(0.01, 0.00611)] + vap + [(373.946, 1000), mlt[1]]), LIME_L))
    s.append(ax.frame([0, 100, 200, 300, 400], [0.001, 0.01, 0.1, 1, 10, 100, 1000], 'T (°C)', 'P (bar, log)',
                      xf=lambda v: f'{v:g}', yf=lambda v: f'{v:g}'))
    s.append(ax.clip(poly(ax.pts(vap), INK, 3.4) + poly(ax.pts(sbl), INK, 3) + poly(ax.pts(mlt), INK, 3)))
    s.append(f'<line x1="{ax.X(-40)}" y1="{ax.Y(1):.1f}" x2="{ax.X(400)}" y2="{ax.Y(1):.1f}" stroke="{LIME_D}" stroke-width="3" stroke-dasharray="10 6"/>')
    s.append(dot(*ax.xy(0.01, 0.00611), 5) + dot(*ax.xy(373.946, 220.64), 6))
    s.append(T(ax.X(0.01) + 10, ax.Y(0.00611) + 4, 'triple point', 'sm') + T(ax.X(373.9) - 8, ax.Y(220.64) - 12, 'critical point', 'sm', 'end'))
    for t, lab, f in ((25, '25 °C', CARD), (Tsat1, f'{Tsat1:.1f} °C', LIME), (120, '120 °C', INK)):
        s.append(dot(*ax.xy(t, 1), 6, f))
    s.append(T(ax.X(25) - 4, ax.Y(1) - 14, '25', 'sm', 'end') + T(ax.X(Tsat1), ax.Y(1) + 26, f'{Tsat1:.1f}', 'sm', 'middle') + T(ax.X(120) + 6, ax.Y(1) - 14, '120', 'sm'))
    s.append(T(ax.X(40), ax.Y(150), 'LIQUID', 'ct') + T(ax.X(-36), ax.Y(30), 'SOLID', 'ct') + T(ax.X(250), ax.Y(0.08), 'VAPOUR', 'ct'))
    s.append(T(ax.X(330), ax.Y(1) - 10, '1 bar', 'sm', 'middle'))
    b = table(664, 482, 466, ['AT 1 bar', 'PHASE', ''],
              [['25 °C', 'liquid', ''], [f'{Tsat1:.1f} °C', 'liquid + vapour', 'on the curve'], ['120 °C', 'vapour', f'v = RT/PM = {hl(f"{v:.4f}")} m³/kg']],
              'Book example: vaporisation curve from IAPWS-IF97', out_rows=(2,))
    return spec('ch-thermo-u2-L1', 'Phase<br>Diagrams', 'Liquid, boiling or vapour at 1 bar?',
                f'Read the {hl("phase")} off<br>the P–T map', ''.join(s), b, 'Phase Diagrams')


def u2L2():
    """2.3: CO2 at 300 K, ideal gas vs van der Waals"""
    Rb, a, bb, Tk = 0.08314, 3.640, 0.04267, 300
    Pid = lambda V: Rb * Tk / V
    Pvw = lambda V: Rb * Tk / (V - bb) - a / V ** 2
    assert (round(Pid(1), 2), round(Pvw(1), 2)) == (24.94, 22.41)
    lo, hi = 0.2, 1.0                     # root at 40 bar (vapour-like branch)
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if Pvw(mid) > 40 else (lo, mid)
    V40 = (lo + hi) / 2; Z = 40 * V40 / (Rb * Tk)
    assert (round(V40, 4), round(Z, 3)) == (0.4996, 0.801)
    ax = Ax(744, 96, 352, 300, (0.3, 2.0), (0, 60))
    s = [card(664, 52, 466, 410)]
    s.append(ax.frame([0.5, 1.0, 1.5, 2.0], [0, 20, 40, 60], 'V (L/mol)', 'P (bar)', xf=lambda v: f'{v:g}'))
    s.append(ax.curve(Pid, 0.42, 2.0, INK, 3, '9 6'))
    s.append(ax.curve(Pvw, 0.3, 2.0, LIME_D, 4.4))
    s.append(f'<line x1="{ax.X(1)}" y1="{ax.Y(Pid(1)):.1f}" x2="{ax.X(1)}" y2="{ax.Y(Pvw(1)):.1f}" stroke="{INK}" stroke-width="2"/>')
    s.append(dot(*ax.xy(1, Pid(1)), 7, CARD) + dot(*ax.xy(1, Pvw(1)), 7, LIME))
    s.append(T(ax.X(1) + 10, ax.Y(Pid(1)) - 12, f'ideal {Pid(1):.2f} bar', 'sm') + T(ax.X(1) - 10, ax.Y(Pvw(1)) + 26, f'vdW {Pvw(1):.2f} bar', 'sm', 'end'))
    s.append(f'<line x1="{ax.X(0.3)}" y1="{ax.Y(40):.1f}" x2="{ax.X(0.75)}" y2="{ax.Y(40):.1f}" stroke="{INK}" stroke-width="1.4" stroke-dasharray="4 4"/>')
    s.append(dot(*ax.xy(V40, 40), 7, LIME) + T(ax.X(V40) - 4, ax.Y(40) + 30, f'40 bar: V = {V40:.4f}', 'sm'))
    s.append(T(ax.X(1.9), ax.Y(16), '300 K', 'sm', 'end'))
    b = table(664, 482, 466, ['CO₂, 300 K', 'IDEAL GAS', 'VAN DER WAALS'],
              [['P at 1.00 L/mol', f'{Pid(1):.2f} bar', f'{Pvw(1):.2f} bar'], ['V at 40.0 bar', f'{Rb * Tk / 40:.4f} L/mol', f'{V40:.4f} L/mol'],
               ['Z at 40.0 bar', '1', hl(f'{Z:.3f}')]], 'Book example: a = 3.640, b = 0.04267', out_rows=(2,))
    return spec('ch-thermo-u2-L2', 'Real<br>Gases', 'How far is CO₂ from an ideal gas?',
                f'{hl("Attraction")} pulls the<br>pressure down', ''.join(s), b, 'Real Gases')


def u3L1():
    """3.1: engine between 600 K and 300 K: 100 kJ in, 60 kJ out"""
    QH, QC = 100, 60
    W = QH - QC; eta = W / QH
    assert (W, round(eta * 100)) == (40, 40)
    s = []
    s.append(f'<rect x="760" y="70" width="300" height="70" fill="{LIME}" stroke="{INK}" stroke-width="3"/>' + T(910, 112, 'HOT RESERVOIR  600 K', 'al', 'middle'))
    s.append(f'<rect x="760" y="400" width="300" height="70" fill="{SHELL}" stroke="{INK}" stroke-width="3"/>' + T(910, 442, 'COLD RESERVOIR  300 K', 'al', 'middle'))
    s.append(f'<circle cx="910" cy="270" r="62" fill="{CARD}" stroke="{INK}" stroke-width="3.4"/>' + T(910, 277, 'ENGINE', 'ct', 'middle'))
    s.append('<defs><clipPath id="en"><circle cx="910" cy="270" r="60"/></clipPath></defs>' + chem.engrave('en', 930, 972, 200, 340))
    # arrow widths scale with the energy
    s.append(f'<path d="M910 140 V200" stroke="{INK}" stroke-width="{QH / 5}"/>' + arrowhead(910, 210, 'd', INK, 26))
    s.append(f'<path d="M910 332 V384" stroke="{INK}" stroke-width="{QC / 5}"/>' + arrowhead(910, 396, 'd', INK, 20))
    s.append(f'<path d="M972 270 H1060" stroke="{LIME_D}" stroke-width="{W / 5}"/>' + arrowhead(1076, 270, 'r', LIME_D, 18))
    s.append(T(930, 180, f'Q{sub("H")} = {QH} kJ', 'st') + T(930, 370, f'Q{sub("C")} = {QC} kJ', 'st') + T(1000, 246, f'W = {W} kJ', 'st'))
    # the forbidden engine, small and crossed out
    s.append(f'<g opacity=".8"><circle cx="720" cy="270" r="30" fill="{CARD}" stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/>'
             f'<path d="M720 140 V236" stroke="{INK}" stroke-width="5" stroke-dasharray="6 4"/>{arrowhead(720, 242, "d", INK, 12)}'
             f'<path d="M702 252 L738 288 M738 252 L702 288" stroke="#B3261E" stroke-width="4"/></g>')
    s.append(T(720, 330, 'all 100 kJ', 'sm', 'middle') + T(720, 348, 'to work?', 'sm', 'middle'))
    b = (tag(1076, 300, 'EFFICIENCY', f'η = {W}/{QH} = {hl(f"{eta * 100:.0f} %")}', lime=False)
         + table(664, 500, 466, ['PER CYCLE', 'kJ'], [['heat in from 600 K', f'{QH}'], ['heat out to 300 K', f'{QC}'], ['work W = Q<sub>H</sub> − Q<sub>C</sub>', hl(f'{W}')]],
                 'Book example: rejecting heat keeps Kelvin–Planck', out_rows=(2,)))
    return spec('ch-thermo-u3-L1', 'Heat<br>Engines', 'Can an engine turn all heat to work?',
                f'Some heat must be<br>{hl("rejected")}', ''.join(s), b, 'Heat Engines')


def u3L2():
    """3.3: Carnot engine 600 K / 300 K, 1000 kJ in"""
    TH, TC, QH = 600, 300, 1000
    eta = 1 - TC / TH; W = eta * QH; QC = QH - W; dS = QH / TH
    assert (eta, W, QC, round(dS, 3)) == (0.5, 500, 500, 1.667)
    ax = Ax(744, 96, 352, 300, (0, 3.0), (0, 700))
    s0, s1 = 0.8, 0.8 + dS
    s = [card(664, 52, 466, 410)]
    s.append(area(ax.pts([(s0, 0), (s1, 0), (s1, TC), (s0, TC)]), '#E3E6DE'))
    s.append(area(ax.pts([(s0, TC), (s1, TC), (s1, TH), (s0, TH)]), LIME))
    s.append(ax.frame([], [0, 300, 600], 'S (kJ/K)', 'T (K)'))
    st = [(s0, TH), (s1, TH), (s1, TC), (s0, TC)]
    s.append(poly(ax.pts(st + [st[0]]), INK, 3.6))
    for i, p in enumerate(st, 1):
        s.append(dot(*ax.xy(*p), 7, CARD))
    s.append(T(ax.X(s0) - 10, ax.Y(TH) - 10, '1', 'st', 'end') + T(ax.X(s1) + 10, ax.Y(TH) - 10, '2', 'st') + T(ax.X(s1) + 10, ax.Y(TC) + 22, '3', 'st') + T(ax.X(s0) - 10, ax.Y(TC) + 22, '4', 'st', 'end'))
    s.append(T(ax.X((s0 + s1) / 2), ax.Y(450) + 6, f'W = {W:.0f} kJ', 'big', 'middle'))
    s.append(T(ax.X((s0 + s1) / 2), ax.Y(150) + 6, f'Q{sub("C")} = {QC:.0f} kJ', 'st', 'middle'))
    s.append(T(ax.X((s0 + s1) / 2), ax.Y(TH) - 12, f'Q{sub("H")} = {QH} kJ at {TH} K', 'sm', 'middle'))
    s.append(f'<path d="M{ax.X(s0)} {ax.Y(60)} H{ax.X(s1)}" stroke="{INK}" stroke-width="1.6"/>' + arrowhead(ax.X(s0), ax.Y(60), 'l', INK, 9) + arrowhead(ax.X(s1), ax.Y(60), 'r', INK, 9)
             + T(ax.X((s0 + s1) / 2), ax.Y(60) - 8, f'ΔS = {dS:.3f} kJ/K', 'sm', 'middle'))
    b = table(664, 482, 466, ['CARNOT, 600 K → 300 K', 'VALUE'],
              [['η = 1 − T<sub>C</sub>/T<sub>H</sub>', hl(f'{eta * 100:.0f} %')], ['W = η Q<sub>H</sub>', f'{W:.0f} kJ'], ['Q<sub>C</sub> = Q<sub>H</sub> − W', f'{QC:.0f} kJ']],
              'Book example: 1000 kJ taken from 600 K', out_rows=(0,))
    return spec('ch-thermo-u3-L2', 'Carnot<br>Cycle', 'What is the best possible efficiency?',
                f'η = 1 − {hl("T<sub>C</sub>/T<sub>H</sub>")}<br><small>the rectangle on T–S is the work</small>', ''.join(s), b, 'Carnot Cycle')


def u3L3():
    """3.6 ex 2: absolute entropy at 298.15 K built from the third law"""
    S1 = 0.80 / 3                      # Debye: S = Cp/3 at 10 K
    S2 = 60.0
    S3 = 8000 / 200
    S4 = 120 * math.log(298.15 / 200)
    Stot = S1 + S2 + S3 + S4
    assert (round(Stot, 1), S3) == (148.2, 40.0)
    ax = Ax(744, 96, 352, 300, (0, 320), (0, 160))
    pts_ = [(t, 0.80 / 3 * (t / 10) ** 3) for t in [k * 0.5 for k in range(21)]]
    # solid from 10 K to 200 K: the book gives only the integral (60.0); drawn as a smooth rise to that total
    pts_ += [(10 + 190 * k / 40, S1 + S2 * (math.log(1 + 6 * k / 40) / math.log(7))) for k in range(1, 41)]
    pts_ += [(200, S1 + S2 + S3)]
    pts_ += [(t, S1 + S2 + S3 + 120 * math.log(t / 200)) for t in [200 + k * 98.15 / 20 for k in range(1, 21)]]
    s = [card(664, 52, 466, 410)]
    s.append(area(ax.pts(pts_ + [(298.15, 0)]), LIME_L))
    s.append(ax.frame([0, 100, 200, 300], [0, 50, 100, 150], 'T (K)', 'S (J mol⁻¹ K⁻¹)'.replace('⁻¹', '<tspan baseline-shift="super" font-size="70%">−1</tspan>')))
    s.append(poly(ax.pts(pts_), INK, 3.6))
    s.append(dot(*ax.xy(0, 0), 6, LIME) + T(ax.X(0) + 14, ax.Y(0) - 16, 'S = 0 at 0 K', 'sm'))
    s.append(f'<line x1="{ax.X(200)}" y1="{ax.Y(S1 + S2):.1f}" x2="{ax.X(200)}" y2="{ax.Y(S1 + S2 + S3):.1f}" stroke="{LIME_D}" stroke-width="6"/>')
    s.append(T(ax.X(200) - 10, ax.Y(S1 + S2 + S3 / 2) + 5, f'melting +{S3:.1f}', 'sm', 'end'))
    s.append(dot(*ax.xy(298.15, Stot), 8, LIME) + T(ax.X(298.15) - 8, ax.Y(Stot) - 14, f'{Stot:.1f}', 'st', 'end'))
    s.append(T(ax.X(100), ax.Y(S1 + S2 * .55) + 26, 'solid', 'sm', 'middle') + T(ax.X(255), ax.Y(S1 + S2 + S3 + 20) + 30, 'liquid', 'sm', 'middle'))
    b = table(664, 482, 466, ['PIECE', 'J mol<sup>−1</sup> K<sup>−1</sup>'],
              [['0 → 10 K, Debye C<sub>p</sub>/3', f'{S1:.3f}'], ['solid 10 → 200 K', f'{S2:.1f}'], [f'melting {8.00:.2f} kJ ÷ 200 K', f'{S3:.1f}'],
               ['liquid 120 ln(298.15/200)', f'{S4:.1f}'], ['S at 298.15 K', hl(f'{Stot:.1f}')]], 'Book example: add the pieces from 0 K', out_rows=(4,))
    return spec('ch-thermo-u3-L3', 'The Third<br>Law', 'How do you get absolute entropy?',
                f'Start from {hl("S = 0")} at 0 K<br><small>then add every heating step</small>', ''.join(s), b, 'The Third Law', h1=92)


def u3L4():
    """3.8: ideal Rankine 4 MPa, 400 C / 10 kPa on T-s with the IF97 dome"""
    from iapws import IAPWS97
    h3, s3, hf, hfg, sf, sfg, vf = 3214.4, 6.7712, 191.8, 2392.1, 0.6492, 7.4997, 0.001010
    wp = vf * (4000 - 10); h2 = hf + wp
    x4 = (s3 - sf) / sfg; h4 = hf + x4 * hfg
    wt = h3 - h4; qin = h3 - h2; eta = (wt - wp) / qin; qout = h4 - hf
    h4a = h3 - 0.85 * wt; eta_a = (0.85 * wt - wp) / qin; x4a = (h4a - hf) / hfg
    assert (round(wp, 1), round(wt, 1), round(qin, 1), round(eta * 100, 1), round(qout, 1), round(eta_a * 100, 1)) == (4.0, 1069.9, 3018.6, 35.3, 1952.7, 30.0)
    assert (round(x4, 3), round(x4a, 3)) == (0.816, 0.883)
    s4a = sf + x4a * sfg
    ax = Ax(744, 96, 352, 300, (0, 9), (0, 450))
    Ts = [0.01 + k * (373.9 - 0.01) / 60 for k in range(61)]
    domeL = [(IAPWS97(T=t + 273.15, x=0).s, t) for t in Ts]
    domeR = [(IAPWS97(T=t + 273.15, x=1).s, t) for t in Ts]
    Tsat4 = IAPWS97(P=4, x=0).T - 273.15; Tsat10 = IAPWS97(P=0.01, x=0).T - 273.15
    sl, sv = IAPWS97(P=4, x=0).s, IAPWS97(P=4, x=1).s
    sup_ = [(IAPWS97(P=4, T=t + 273.15).s, t) for t in [Tsat4 + 0.01 + k * (400 - Tsat4 - 0.01) / 20 for k in range(21)]]
    liq = [(IAPWS97(P=4, T=t + 273.15).s, t) for t in [Tsat10 + k * (Tsat4 - 0.01 - Tsat10) / 20 for k in range(21)]]
    s = [card(664, 52, 466, 410)]
    cyc = liq + [(sl, Tsat4), (sv, Tsat4)] + sup_ + [(s3, Tsat10), (sf, Tsat10)]
    s.append(area(ax.pts(cyc), LIME_L))
    s.append(ax.frame([0, 3, 6, 9], [0, 100, 200, 300, 400], 's (kJ/kg·K)', 'T (°C)', xf=lambda v: f'{v:g}'))
    s.append(poly(ax.pts(domeL + domeR[::-1]), GREY, 2.4))
    s.append(poly(ax.pts(liq + [(sl, Tsat4), (sv, Tsat4)] + sup_), INK, 3.6))
    s.append(poly(ax.pts([(s3, 400), (s3, Tsat10), (sf, Tsat10), liq[0]]), INK, 3.6))
    s.append(poly(ax.pts([(s3, 400), (s4a, Tsat10)]), LIME_D, 3, '8 5'))
    for p, lab, dx, dy, an in (((sf, Tsat10), '1', -10, 22, 'end'), (liq[0], '2', -12, -8, 'end'), ((s3, 400), '3', 10, -6, 'start'),
                               ((s3, Tsat10), '4', -6, 24, 'end'), ((s4a, Tsat10), '4a', 6, 24, 'start')):
        s.append(dot(*ax.xy(*p), 6, LIME if lab == '4a' else CARD) + T(ax.X(p[0]) + dx, ax.Y(p[1]) + dy, lab, 'st', an))
    s.append(T(ax.X(4.3), ax.Y(Tsat4) - 10, f'4 MPa, {Tsat4:.1f} °C', 'sm', 'middle') + T(ax.X(6.9), ax.Y(400) - 8, '400 °C', 'sm'))
    s.append(T(ax.X(4.3), ax.Y(Tsat10) - 10, '10 kPa', 'sm', 'middle'))
    b = table(664, 482, 466, ['RANKINE, kJ/kg', 'IDEAL', '85 % TURBINE'],
              [['turbine work', f'{wt:.1f}', f'{0.85 * wt:.1f}'], ['pump work', f'{wp:.1f}', f'{wp:.1f}'], ['heat in', f'{qin:.1f}', f'{qin:.1f}'],
               ['efficiency', hl(f'{eta * 100:.1f} %'), f'{eta_a * 100:.1f} %']], 'Book example: x₄ = 0.816, x₄ₐ = 0.883; dome from IAPWS-IF97'.replace('x₄ₐ', 'x<sub>4a</sub>'), out_rows=(3,))
    return spec('ch-thermo-u3-L4', 'Rankine<br>Cycle', 'How efficient is a steam power plant?',
                f'Ideal {hl("35.3 %")}, real 30.0 %<br><small>lost work lives in the turbine</small>', ''.join(s), b, 'Rankine Cycle')


def u3L5():
    """3.9: ideal vapour-compression cycle, R-134a, 0.14 / 0.8 MPa, 0.05 kg/s, on P-h"""
    import CoolProp.CoolProp as CP
    h1, h2, h3, m = 387.3, 423.5, 243.6, 0.05
    Qin = m * (h1 - h3); Win = m * (h2 - h1); Qout = m * (h2 - h3); cop = (h1 - h3) / (h2 - h1)
    TL, TH = -18.8 + 273.15, 31.3 + 273.15
    copc = TL / (TH - TL)
    assert (round(Qin, 2), round(Win, 2), round(Qout, 2), round(cop, 2), round(copc, 2)) == (7.19, 1.81, 9.0, 3.97, 5.08)
    ax = Ax(744, 96, 352, 300, (150, 450), (0.05, 5), logy=True)
    Tc = CP.PropsSI('Tcrit', 'R134a')
    Ts = [230 + k * (Tc - 0.05 - 230) / 50 for k in range(51)]
    dl = [(CP.PropsSI('H', 'T', t, 'Q', 0, 'R134a') / 1e3 + 0.0, CP.PropsSI('P', 'T', t, 'Q', 0, 'R134a') / 1e6) for t in Ts]
    dv = [(CP.PropsSI('H', 'T', t, 'Q', 1, 'R134a') / 1e3 + 0.0, CP.PropsSI('P', 'T', t, 'Q', 1, 'R134a') / 1e6) for t in Ts]
    # CoolProp's default reference (IIR) differs from the book tables (ASHRAE: h = 0... ) by a constant: shift so the dome matches h1
    shift = h1 - CP.PropsSI('H', 'P', 0.14e6, 'Q', 1, 'R134a') / 1e3
    dl = [(h + shift, p) for h, p in dl]; dv = [(h + shift, p) for h, p in dv]
    s = [card(664, 52, 466, 410)]
    s.append(ax.frame([200, 300, 400], [0.1, 1], 'h (kJ/kg)', 'P (MPa, log)', xf=lambda v: f'{v:g}', yf=lambda v: f'{v:g}'))
    s.append(ax.clip(poly(ax.pts(dl + dv[::-1]), GREY, 2.4)))
    cyc = [(h1, 0.14), (h2, 0.8), (h3, 0.8), (h3, 0.14), (h1, 0.14)]
    s.append(area(ax.pts([(h3, 0.14), (h1, 0.14), (h1, 0.11), (h3, 0.11)]), LIME, .9))
    s.append(poly(ax.pts(cyc), INK, 3.6))
    for p, lab, dx, dy, an in (((h1, 0.14), '1', 8, 22, 'start'), ((h2, 0.8), '2', 10, -8, 'start'), ((h3, 0.8), '3', -10, -8, 'end'), ((h3, 0.14), '4', -10, 22, 'end')):
        s.append(dot(*ax.xy(*p), 7, CARD) + T(ax.X(p[0]) + dx, ax.Y(p[1]) + dy, lab, 'st', an))
    s.append(T(ax.X((h1 + h3) / 2), ax.Y(0.14) - 10, f'evaporator {h1 - h3:.1f}', 'sm', 'middle'))
    s.append(T(ax.X((h2 + h3) / 2), ax.Y(0.8) - 10, 'condenser', 'sm', 'middle'))
    s.append(T(ax.X(h3) - 8, ax.Y(0.34), 'throttle', 'sm', 'end') + T(ax.X(h2) + 4, ax.Y(0.30), f'compressor {h2 - h1:.1f}', 'sm', 'middle'))
    b = table(664, 482, 466, ['R-134a, 0.05 kg/s', 'kW'],
              [['refrigerating effect', f'{Qin:.2f}'], ['compressor power', f'{Win:.2f}'], ['condenser duty', f'{Qout:.2f}'],
               ['COP = 143.7 ÷ 36.2', hl(f'{cop:.2f}') + f' (Carnot {copc:.2f})']], 'Book example: dome from CoolProp, shifted to the book table', out_rows=(3,))
    return spec('ch-thermo-u3-L5', 'Refrigeration<br>Cycle', 'What COP does the fridge reach?',
                f'Big {hl("effect")}, small<br>compressor work', ''.join(s), b, 'Refrigeration Cycle', h1=74)


def u4L1():
    """4.1 ex 1: 1 mol ideal gas, 300 K, reversible isothermal 1 -> 5 bar"""
    Tk = 300
    dG = R * Tk * math.log(5) / 1000
    assert round(dG, 2) == 4.01
    ax = Ax(744, 96, 352, 300, (0, 6), (-2, 6))
    G = lambda P: R * Tk * math.log(P) / 1000
    s = [card(664, 52, 466, 410)]
    s.append(ax.frame([0, 1, 2, 3, 4, 5, 6], [-2, 0, 2, 4, 6], 'P (bar)', 'G − G(1 bar) (kJ/mol)', xf=lambda v: f'{v:g}', yf=lambda v: f'{v:g}'.replace('-', '−')))
    s.append(ax.curve(G, 0.4, 6, INK, 3.6))
    s.append(f'<line x1="{ax.X(5)}" y1="{ax.Y(0):.1f}" x2="{ax.X(5)}" y2="{ax.Y(dG):.1f}" stroke="{LIME_D}" stroke-width="6"/>')
    s.append(dot(*ax.xy(1, 0), 7, CARD) + dot(*ax.xy(5, dG), 8, LIME))
    s.append(T(ax.X(1) + 8, ax.Y(0) + 24, '1 bar', 'sm') + T(ax.X(5) - 12, ax.Y(dG) - 12, f'5 bar: ΔG = +{dG:.2f} kJ', 'st', 'end'))
    s.append(T(ax.X(3), ax.Y(-1.2), 'G = G° + RT ln P, 300 K', 'sm', 'middle'))
    b = table(664, 482, 466, ['1 mol, 300 K, 1 → 5 bar', 'kJ'],
              [['ΔG = RT ln(P₂/P₁)', hl(f'+{dG:.2f}')], ['ΔA = −∫P dV = RT ln(V₁/V₂)', f'+{dG:.2f}'], ['ΔU (ideal gas, T fixed)', '0']],
              'Book example: work must be supplied', out_rows=(0,))
    return spec('ch-thermo-u4-L1', 'Gibbs<br>Energy', 'How much work to squeeze a gas?',
                f'{hl("ΔA = ΔG")} at fixed T<br><small>for an ideal gas</small>', ''.join(s), b, 'Gibbs Energy')


def u4L2():
    """4.4 ex 2: CO2 at 350 K, 20 bar, virial + Abbott"""
    Tc, Pc, w, Tk, P = 304.2, 73.83, 0.224, 350, 20
    Tr, Pr = Tk / Tc, P / Pc
    B0 = 0.083 - 0.422 / Tr ** 1.6; B1 = 0.139 - 0.172 / Tr ** 4.2
    dB0 = 0.675 / Tr ** 2.6; dB1 = 0.722 / Tr ** 5.2
    Zf = lambda p: 1 + (B0 + w * B1) * (p / Pc) / Tr
    Z = Zf(P)
    GR = R * Tk * (Z - 1)          # for the two-term virial, GR/RT = BP/RT = Z - 1
    HR = R * Tc * Pr * ((B0 - Tr * dB0) + w * (B1 - Tr * dB1))
    SR = -R * Pr * (dB0 + w * dB1)
    phi = math.exp(GR / (R * Tk))
    assert (round(Z, 4), round(phi, 3), round(GR, 1), round(HR, 1), round(SR, 3)) == (0.9425, 0.944, -167.5, -598.4, -1.231)
    ax = Ax(744, 96, 352, 300, (0, 30), (0.88, 1.01))
    s = [card(664, 52, 466, 410)]
    s.append(ax.frame([0, 10, 20, 30], [0.90, 0.95, 1.00], 'P (bar)', 'Z = PV/RT', yf=lambda v: f'{v:.2f}'))
    s.append(f'<line x1="{ax.X(0)}" y1="{ax.Y(1):.1f}" x2="{ax.X(30)}" y2="{ax.Y(1):.1f}" stroke="{INK}" stroke-width="2.4" stroke-dasharray="9 6"/>')
    s.append(area(ax.pts([(0, 1)] + [(p, Zf(p)) for p in (0, 20)] + [(20, 1)]), LIME_L))
    s.append(ax.curve(Zf, 0, 30, LIME_D, 4.4))
    s.append(dot(*ax.xy(P, Z), 8, LIME) + T(ax.X(P) - 14, ax.Y(Z) + 30, f'Z = {Z:.4f}', 'st', 'end'))
    s.append(T(ax.X(28), ax.Y(1) - 10, 'ideal gas, Z = 1', 'sm', 'end'))
    s.append(T(ax.X(6), ax.Y(0.905), 'Z = 1 + BP/RT, 350 K', 'sm'))
    b = table(664, 482, 466, ['CO₂, 350 K, 20 bar', 'RESIDUAL'],
              [['G<sup>R</sup> = RT(Z − 1)', f'{n(GR, 1)} J/mol'], ['H<sup>R</sup>', f'{n(HR, 1)} J/mol'], ['S<sup>R</sup>', f'{n(SR, 3)} J mol<sup>−1</sup> K<sup>−1</sup>'],
               ['φ = exp(G<sup>R</sup>/RT)', hl(f'{phi:.3f}')]], f'Book example: T<sub>r</sub> = {Tr:.4f}, P<sub>r</sub> = {Pr:.4f}, Abbott B', out_rows=(3,))
    return spec('ch-thermo-u4-L2', 'Residual<br>Properties', 'What are G, H and S of real CO₂?',
                f'Real minus {hl("ideal")}<br><small>at the same T and P</small>', ''.join(s), b, 'Residual Properties', h1=88)


def u4L3():
    """4.6 ex 1: Clausius-Clapeyron for water, ln P vs 1/T, with IF97 points"""
    from iapws import IAPWS97
    dH, Tb, Pb, T2 = 40650, 373, 101.325, 350
    P2 = Pb * math.exp(-dH / R * (1 / T2 - 1 / Tb))
    assert round(P2, 1) == 42.8
    true350 = IAPWS97(T=350, x=0).P * 1000
    assert round(true350, 1) == 41.7
    ax = Ax(744, 96, 352, 300, (2.65e-3, 3.06e-3), (2.8, 4.8))
    line = lambda x: math.log(Pb) - dH / R * (x - 1 / Tb)
    s = [card(664, 52, 466, 410)]
    s.append(ax.frame([2.7e-3, 2.8e-3, 2.9e-3, 3.0e-3], [3, 3.5, 4, 4.5], '1/T (10⁻³ K⁻¹)'.replace('⁻³', sup('−3')).replace('⁻¹', sup('−1')), 'ln P (P in kPa)',
                      xf=lambda v: f'{v * 1000:.1f}', yf=lambda v: f'{v:g}'))
    s.append(ax.clip(ax.curve(line, 2.65e-3, 3.06e-3, INK, 3.4)))
    for t in range(330, 374, 5):
        p = IAPWS97(T=t, x=0).P * 1000
        s.append(dot(*ax.xy(1 / t, math.log(p)), 5, LIME))
    s.append(dot(*ax.xy(1 / Tb, math.log(Pb)), 8, CARD) + T(ax.X(1 / Tb) + 12, ax.Y(math.log(Pb)) - 6, 'normal boiling point', 'sm'))
    s.append(dot(*ax.xy(1 / T2, math.log(P2)), 9, CARD) + f'<line x1="{ax.X(1 / T2):.1f}" y1="{ax.Y(math.log(P2)) + 9:.1f}" x2="{ax.X(1 / T2) - 40:.1f}" y2="{ax.Y(3.25):.1f}" stroke="{INK}" stroke-width="1.4"/>'
             + T(ax.X(1 / T2) - 40, ax.Y(3.25) + 22, f'350 K: line {P2:.1f} kPa', 'st', 'middle') + T(ax.X(1 / T2) - 40, ax.Y(3.25) + 42, f'IF97 table {true350:.1f} kPa', 'sm', 'middle'))
    s.append(T(ax.X(2.95e-3), ax.Y(4.55), f'slope −ΔH/R = −{dH / R:.0f} K', 'sm', 'middle'))
    b = table(664, 482, 466, ['WATER', 'VALUE'],
              [['ΔH<sub>vap</sub>', '40.65 kJ/mol'], ['normal boiling point', '373 K, 101.325 kPa'], ['ln(P/P<sub>b</sub>) = −(ΔH/R)(1/350 − 1/373)', f'{math.log(P2 / Pb):.4f}'.replace('-', '−')],
               ['P at 350 K', hl(f'{P2:.1f} kPa')]], 'Book example: dots are IAPWS-IF97 saturation pressures', out_rows=(2,))
    return spec('ch-thermo-u4-L3', 'Clausius–<br>Clapeyron', 'Can you predict vapour pressure?',
                f'A {hl("straight line")} in<br>ln P against 1/T', ''.join(s), b, 'Clausius-Clapeyron Equation', h1=84)


def u4L4():
    """4.7: Cp - Cv for liquid water and for van der Waals CO2, against R"""
    v, al, kT, Cp, Tk = 18.08e-6, 2.75e-4, 4.51e-10, 75.31, 300
    dw = Tk * v * al ** 2 / kT; gam = Cp / (Cp - dw)
    a, b, V = 0.364, 4.267e-5, 1.00e-3
    dPdT = R / (V - b); dPdV = -R * Tk / (V - b) ** 2 + 2 * a / V ** 3
    dc = -Tk * dPdT ** 2 / dPdV
    assert (round(dw, 3), round(gam, 3), round(dc, 2), round(dc / R, 2)) == (0.910, 1.012, 11.35, 1.37)
    bars = [('liquid water, 300 K', dw, LIME_L), ('ideal gas, R', R, CARD), ('CO₂ gas, van der Waals', dc, LIME), ('CO₂, accurate EOS', 14.6, '#E3E6DE')]
    s = [card(664, 52, 466, 410), T(684, 84, 'C<tspan baseline-shift="sub" font-size="72%">P</tspan> − C<tspan baseline-shift="sub" font-size="72%">V</tspan> (J mol<tspan baseline-shift="super" font-size="70%">−1</tspan> K<tspan baseline-shift="super" font-size="70%">−1</tspan>)', 'al')]
    x0, sc = 684, 26
    for i, (lab, val, col) in enumerate(bars):
        y = 112 + i * 84
        s.append(T(x0, y + 14, lab, 'sm'))
        s.append(f'<rect x="{x0}" y="{y + 24}" width="{max(val * sc, 4):.1f}" height="34" fill="{col}" stroke="{INK}" stroke-width="2.4"/>')
        s.append(T(x0 + max(val * sc, 4) + 10, y + 48, {0.910: '0.91', R: '8.314', 14.6: '14.6'}.get(round(val, 3) if val < 1 else val, f'{val:.2f}'), 'st'))
    s.append(f'<line x1="{x0 + R * sc:.1f}" y1="130" x2="{x0 + R * sc:.1f}" y2="440" stroke="{INK}" stroke-width="1.6" stroke-dasharray="6 5"/>')
    s.append(T(x0 + R * sc + 6, 446, '= R', 'sm'))
    b = table(664, 482, 466, ['FORMULA', 'RESULT'],
              [['water: TVα²/κ<sub>T</sub>', f'{dw:.3f}, γ = {gam:.3f}'], ['CO₂: −T(∂P/∂T)<sub>V</sub>²/(∂P/∂V)<sub>T</sub>', hl(f'{dc:.2f}') + f' = {dc / R:.2f} R']],
              'Book example: liquids barely differ, dense gases exceed R', out_rows=(1,))
    return spec('ch-thermo-u4-L4', 'C<sub>p</sub> − C<sub>v</sub><br>Relations', 'Is Cp − Cv always equal to R?',
                f'Only for an {hl("ideal gas")}<br><small>water 0.91, dense CO₂ 11.35</small>', ''.join(s), b, 'Heat Capacity Relations', h1=92)


def u5L1():
    """5.2: V = 40x1 + 18x2 + 6x1x2, tangent at x1 = 0.25"""
    V = lambda x: 40 * x + 18 * (1 - x) + 6 * x * (1 - x)
    x = 0.25
    slope = 40 - 18 + 6 * (1 - 2 * x)
    V1 = V(x) + (1 - x) * slope; V2 = V(x) - x * slope
    assert (slope, V1, V2) == (25.0, 43.375, 18.375)
    ax = Ax(744, 96, 352, 300, (0, 1), (15, 47))
    s = [card(664, 52, 466, 410)]
    s.append(ax.frame([0, 0.25, 0.5, 0.75, 1], [15, 20, 25, 30, 35, 40, 45], 'x₁', 'V (cm³/mol)', xf=lambda v: f'{v:g}'))
    s.append(ax.curve(lambda t: V2 + slope * t, 0, 1, LIME_D, 3, '9 6'))
    s.append(ax.curve(V, 0, 1, INK, 4))
    s.append(dot(*ax.xy(x, V(x)), 8, LIME) + T(ax.X(x) + 4, ax.Y(V(x)) + 28, f'x₁ = 0.25, V = {V(x):.3f}', 'sm'))
    s.append(dot(*ax.xy(0, V2), 8, LIME) + T(ax.X(0) + 12, ax.Y(V2) - 10, f'V̄₂ = {V2}', 'st'))
    s.append(dot(*ax.xy(1, V1), 8, LIME) + T(ax.X(1) - 12, ax.Y(V1) - 12, f'V̄₁ = {V1}', 'st', 'end'))
    s.append(dot(*ax.xy(1, 40), 6, CARD) + T(ax.X(1) - 14, ax.Y(40) + 30, 'pure 1: 40', 'sm', 'end'))
    b = table(664, 482, 466, ['AT x₁ = 0.25', 'cm³/mol'],
              [['slope dV/dx₁ = 22 + 6(1 − 2x₁)', f'{slope:.1f}'], ['V̄₁ = V + x₂ · slope', hl(f'{V1}')], ['V̄₂ = V − x₁ · slope', hl(f'{V2}')]],
              'Book example: the tangent meets x₁ = 0 and 1 at V̄₂ and V̄₁', out_rows=(1, 2))
    return spec('ch-thermo-u5-L1', 'Partial<br>Molar<br>Volume', 'What volume does one mole really add?',
                f'Draw the {hl("tangent")},<br>read both ends', ''.join(s), b, 'Partial Molar Properties', h1=86)


def u5L2():
    """5.4 ex 1: Z = 0.90 from 1 to 10 bar, ideal below 1 bar: phi = (P/1)^(Z-1)"""
    Z = 0.90
    f = lambda P: P if P <= 1 else P ** Z
    phi = 10 ** (Z - 1); f10 = 10 * phi
    assert (round(phi, 3), round(f10, 2)) == (0.794, 7.94)
    ax = Ax(744, 96, 352, 300, (0, 11), (0, 11))
    s = [card(664, 52, 466, 410)]
    s.append(ax.frame([0, 2, 4, 6, 8, 10], [0, 2, 4, 6, 8, 10], 'P (bar)', 'f (bar)', xf=lambda v: f'{v:g}', yf=lambda v: f'{v:g}'))
    s.append(area(ax.pts([(p, p) for p in (1, 10)] + [(10, f10)] + [(1 + 9 * k / 40, f(1 + 9 * (40 - k) / 40)) for k in range(41)][::-1][::-1]), LIME_L, .0))
    s.append(area(ax.pts([(1, 1), (10, 10)] + [(1 + 9 * k / 40, f(1 + 9 * k / 40)) for k in range(40, -1, -1)]), LIME_L))
    s.append(ax.curve(lambda p: p, 0, 10.6, INK, 2.4, '9 6'))
    s.append(ax.curve(f, 0, 10.6, LIME_D, 4.4))
    s.append(f'<line x1="{ax.X(10)}" y1="{ax.Y(10):.1f}" x2="{ax.X(10)}" y2="{ax.Y(f10):.1f}" stroke="{INK}" stroke-width="2.4"/>')
    s.append(dot(*ax.xy(10, 10), 7, CARD) + dot(*ax.xy(10, f10), 8, LIME))
    s.append(T(ax.X(10) - 12, ax.Y(10) - 6, 'ideal f = P', 'sm', 'end') + T(ax.X(10) + 2, ax.Y(f10) + 34, f'f = {f10:.2f} bar', 'st', 'end'))
    s.append(dot(*ax.xy(1, 1), 5, INK) + T(ax.X(1) + 10, ax.Y(1) + 4, 'ideal below 1 bar', 'sm'))
    b = table(664, 482, 466, ['Z = 0.90 FROM 1 TO 10 bar', 'VALUE'],
              [['ln φ = ∫(Z − 1) dP/P = −0.10 ln 10', f'{math.log(phi):.4f}'], ['φ at 10 bar', hl(f'{phi:.3f}')], ['f = φP', f'{f10:.2f} bar']],
              'Book example: the gas escapes as if at 7.94 bar', out_rows=(1,))
    return spec('ch-thermo-u5-L2', 'Fugacity', 'Why is fugacity below the pressure?',
                f'f = {hl("φ")}P, and φ &lt; 1<br><small>when attraction wins (Z &lt; 1)</small>', ''.join(s), b, 'Fugacity')


def u5L3():
    """5.5: ideal P-x-y at 350 K, P1sat 100, P2sat 40, x1 = 0.30"""
    P1, P2, x = 100, 40, 0.30
    p1, p2 = x * P1, (1 - x) * P2; P = p1 + p2; y = p1 / P
    assert (p1, p2, P, round(y, 4)) == (30, 28, 58, 0.5172)
    ax = Ax(744, 96, 352, 300, (0, 1), (30, 110))
    bub = lambda t: P2 + (P1 - P2) * t
    dew = [(P1 * t / bub(t), bub(t)) for t in [k / 60 for k in range(61)]]
    s = [card(664, 52, 466, 410)]
    s.append(area(ax.pts([(0, P2), (1, P1), (1, 110), (0, 110)]), '#E3E6DE'))
    s.append(area(ax.pts([(0, P2)] + dew + [(1, P1)][::-1] + [(1, P1), (0, P2)]), LIME_L))
    s.append(ax.frame([0, 0.25, 0.5, 0.75, 1], [40, 60, 80, 100], 'x₁, y₁', 'P (kPa)', xf=lambda v: f'{v:g}'))
    s.append(ax.curve(bub, 0, 1, INK, 3.6) + poly(ax.pts(dew), LIME_D, 3.6))
    s.append(f'<line x1="{ax.X(x):.1f}" y1="{ax.Y(P):.1f}" x2="{ax.X(y):.1f}" y2="{ax.Y(P):.1f}" stroke="{INK}" stroke-width="2.4"/>')
    s.append(dot(*ax.xy(x, P), 8, CARD) + dot(*ax.xy(y, P), 8, LIME))
    s.append(T(ax.X(x) - 8, ax.Y(P) - 12, f'x₁ = {x:.2f}', 'st', 'end') + T(ax.X(y) + 10, ax.Y(P) + 24, f'y₁ = {y:.3f}', 'st'))
    s.append(T(ax.X(0.62), ax.Y(bub(0.62)) - 12, 'bubble line', 'sm', 'end') + T(ax.X(0.84), ax.Y(70), 'dew curve', 'sm'))
    s.append(T(ax.X(0.15), ax.Y(100), 'LIQUID', 'ct') + T(ax.X(0.72), ax.Y(42), 'VAPOUR', 'ct'))
    b = table(664, 482, 466, ['350 K, IDEAL', 'kPa'],
              [['p₁ = x₁P₁<sup>sat</sup> = 0.30 × 100', f'{p1}'], ['p₂ = x₂P₂<sup>sat</sup> = 0.70 × 40', f'{p2}'], ['P = p₁ + p₂', f'{P}'],
               ['y₁ = p₁/P', hl(f'{y:.4f}')]], "Book example: Raoult's law, ideal liquid and vapour", out_rows=(3,))
    return spec('ch-thermo-u5-L3', 'Ideal<br>Solutions', 'What vapour leaves an ideal liquid?',
                f"Raoult's law gives a {hl('straight')}<br>bubble line", ''.join(s), b, 'Ideal Solutions')


def u5L4():
    """5.8 ex 1: two-suffix Margules, A = 0.80"""
    A, x = 0.80, 0.30
    g1 = lambda t: math.exp(A * (1 - t) ** 2); g2 = lambda t: math.exp(A * t ** 2)
    assert (round(g1(x), 2), round(g2(x), 3), round(math.exp(A), 2)) == (1.48, 1.075, 2.23)
    ax = Ax(744, 96, 352, 300, (0, 1), (0.8, 2.4))
    s = [card(664, 52, 466, 410)]
    s.append(ax.frame([0, 0.3, 0.5, 1], [1.0, 1.5, 2.0], 'x₁', 'γ', xf=lambda v: f'{v:g}', yf=lambda v: f'{v:.1f}'))
    s.append(f'<line x1="{ax.X(0)}" y1="{ax.Y(1):.1f}" x2="{ax.X(1)}" y2="{ax.Y(1):.1f}" stroke="{INK}" stroke-width="2" stroke-dasharray="9 6"/>')
    s.append(ax.curve(g1, 0, 1, INK, 4) + ax.curve(g2, 0, 1, LIME_D, 4))
    s.append(f'<line x1="{ax.X(x):.1f}" y1="{ax.Y(0.8):.1f}" x2="{ax.X(x):.1f}" y2="{ax.Y(g1(x)):.1f}" stroke="{INK}" stroke-width="1.4" stroke-dasharray="4 4"/>')
    s.append(dot(*ax.xy(x, g1(x)), 8, CARD) + dot(*ax.xy(x, g2(x)), 8, LIME))
    s.append(T(ax.X(x) + 12, ax.Y(g1(x)) - 6, f'γ₁ = {g1(x):.2f}', 'st') + T(ax.X(x) - 12, ax.Y(g2(x)) - 12, f'γ₂ = {g2(x):.3f}', 'st', 'end'))
    s.append(dot(*ax.xy(0, g1(0)), 6, INK) + T(ax.X(0) + 12, ax.Y(g1(0)) - 8, f'γ₁<tspan baseline-shift="super" font-size="70%">∞</tspan> = e<tspan baseline-shift="super" font-size="70%">0.8</tspan> = {g1(0):.2f}', 'sm'))
    s.append(dot(*ax.xy(1, g2(1)), 6, LIME_D) + T(ax.X(1) - 12, ax.Y(g2(1)) - 8, f'γ₂<tspan baseline-shift="super" font-size="70%">∞</tspan> = {g2(1):.2f}', 'sm', 'end'))
    s.append(T(ax.X(0.62), ax.Y(1) + 24, 'ideal solution, γ = 1', 'sm', 'middle'))
    b = table(664, 482, 466, ['MARGULES, A = 0.80', 'AT x₁ = 0.30'],
              [['ln γ₁ = A x₂² = 0.80 × 0.49', f'{A * 0.49:.3f} → γ₁ = {hl(f"{g1(x):.2f}")}'], ['ln γ₂ = A x₁² = 0.80 × 0.09', f'{A * 0.09:.3f} → γ₂ = {g2(x):.3f}']],
              'Book example: mirror-image curves, each largest when dilute', out_rows=(0,))
    return spec('ch-thermo-u5-L4', 'Activity<br>Coefficients', 'How big does γ get when dilute?',
                f'γ climbs to {hl("e<sup>A</sup>")}<br><small>at infinite dilution</small>', ''.join(s), b, 'Activity Coefficients', h1=86)


def u6L1():
    """6.1: gM/RT = x ln x + (1-x) ln(1-x) + 2.5 x(1-x): spinodal and binodal"""
    A = 2.5
    g = lambda x: x * math.log(x) + (1 - x) * math.log(1 - x) + A * x * (1 - x)
    d2 = lambda x: 1 / x + 1 / (1 - x) - 2 * A
    sp = (1 - math.sqrt(1 - 2 / A)) / 2
    lo, hi = 0.01, 0.4                       # binodal by symmetry: dg/dx = 0
    dg = lambda x: math.log(x / (1 - x)) + A * (1 - 2 * x)
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if dg(mid) < 0 else (lo, mid)
    xb = (lo + hi) / 2
    assert (d2(0.5), round(g(0.5), 4), round(sp, 3), round(xb, 3)) == (-1.0, -0.0681, 0.276, 0.145)
    ax = Ax(744, 96, 352, 300, (0, 1), (-0.36, 0.02))
    s = [card(664, 52, 466, 410)]
    s.append(area(ax.pts([(sp, -0.36), (1 - sp, -0.36), (1 - sp, 0.02), (sp, 0.02)]), LIME_L))
    s.append(ax.frame([0, xb, 0.5, 1 - xb, 1], [-0.3, -0.2, -0.1, 0], 'x₁', 'ΔG<tspan baseline-shift="sub" font-size="72%">mix</tspan>/RT',
                      xf=lambda v: f'{v:.3g}', yf=lambda v: f'{v:.1f}'.replace('-', '−'), grid=False))
    s.append(ax.curve(g, 0.004, 0.996, INK, 4, k=200))
    s.append(f'<line x1="{ax.X(0.03):.1f}" y1="{ax.Y(g(xb)):.1f}" x2="{ax.X(0.97):.1f}" y2="{ax.Y(g(xb)):.1f}" stroke="{LIME_D}" stroke-width="3" stroke-dasharray="10 6"/>')
    for xx in (xb, 1 - xb):
        s.append(dot(*ax.xy(xx, g(xx)), 8, LIME))
    for xx in (sp, 1 - sp):
        s.append(dot(*ax.xy(xx, g(xx)), 6, CARD))
    s.append(dot(*ax.xy(0.5, g(0.5)), 7, INK))
    s.append(T(ax.X(0.5), ax.Y(g(0.5)) - 14, f'x₁ = 0.5: {g(0.5):.4f}'.replace('-', '−'), 'sm', 'middle'))
    s.append(T(ax.X(0.5), ax.Y(-0.33) + 6, 'UNSTABLE: SPLITS', 'ct', 'middle'))
    s.append(T(ax.X(xb), ax.Y(g(xb)) + 28, 'layer 1', 'sm', 'middle') + T(ax.X(1 - xb), ax.Y(g(xb)) + 28, 'layer 2', 'sm', 'middle'))
    s.append(T(ax.X(0.5), ax.Y(g(xb)) + 22, 'common tangent', 'sm', 'middle'))
    b = table(664, 482, 466, ['A = 2.5, 300 K', 'x₁'],
              [['curvature at 0.5: 1/x₁ + 1/x₂ − 2A', f'{d2(0.5):.1f}'.replace('-', '−') + ' &lt; 0'], ['spinodal (inflections)', f'{sp:.3f} and {1 - sp:.3f}'],
               ['coexisting layers (binodal)', hl(f'{xb:.3f} and {1 - xb:.3f}')]], 'Book example: the equimolar mixture splits into two liquids', out_rows=(2,))
    return spec('ch-thermo-u6-L1', 'Phase<br>Stability', 'When does a liquid mix split in two?',
                f'A {hl("hump")} in ΔG<sub>mix</sub><br>means two layers', ''.join(s), b, 'Phase Stability')


def u6L2():
    """6.4 ex 2: benzene-toluene bubble T at 101.325 kPa (Antoine), on a T-x-y diagram"""
    Ab = (13.7819, 2726.81, 217.572); At = (13.9320, 3056.96, 217.625); P = 101.325
    ps = lambda c, t: math.exp(c[0] - c[1] / (t + c[2]))
    def bubble(x):
        lo, hi = 60, 130
        for _ in range(80):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if x * ps(Ab, mid) + (1 - x) * ps(At, mid) < P else (lo, mid)
        t = (lo + hi) / 2
        return t, x * ps(Ab, t) / P
    tb, yb = bubble(0.5)
    assert (round(tb, 1), round(tb + 273.15, 1), round(yb, 3)) == (92.0, 365.2, 0.714)
    curve = [bubble(k / 50) for k in range(51)]
    ax = Ax(744, 96, 352, 300, (0, 1), (75, 115))
    s = [card(664, 52, 466, 410)]
    bl = [(k / 50, c[0]) for k, c in enumerate(curve)]
    dl = [(c[1], c[0]) for c in curve]
    s.append(area(ax.pts(bl + dl[::-1]), LIME_L))
    s.append(ax.frame([0, 0.25, 0.5, 0.75, 1], [80, 90, 100, 110], 'x₁, y₁ (benzene)', 'T (°C)', xf=lambda v: f'{v:g}'))
    s.append(poly(ax.pts(bl), INK, 3.6) + poly(ax.pts(dl), LIME_D, 3.6))
    s.append(f'<line x1="{ax.X(0.5):.1f}" y1="{ax.Y(tb):.1f}" x2="{ax.X(yb):.1f}" y2="{ax.Y(tb):.1f}" stroke="{INK}" stroke-width="2.4"/>')
    s.append(dot(*ax.xy(0.5, tb), 8, CARD) + dot(*ax.xy(yb, tb), 8, LIME))
    s.append(T(ax.X(0.5) - 6, ax.Y(tb) + 34, f'x₁ = 0.5, {tb:.1f} °C', 'st', 'end') + T(ax.X(yb) + 6, ax.Y(tb) - 12, f'y₁ = {yb:.3f}', 'st'))
    s.append(T(ax.X(0.08), ax.Y(curve[0][0]) - 10, f'toluene {curve[0][0]:.1f}', 'sm') + T(ax.X(0.98), ax.Y(curve[-1][0]) + 26, f'benzene {curve[-1][0]:.1f}', 'sm', 'end'))
    s.append(T(ax.X(0.3), ax.Y(80), 'LIQUID', 'ct') + T(ax.X(0.6), ax.Y(110), 'VAPOUR', 'ct'))
    b = table(664, 482, 466, ['x₁ = 0.50, 101.325 kPa', 'AT 92.0 °C'],
              [['P₁<sup>sat</sup> (Antoine)', f'{ps(Ab, tb):.1f} kPa'], ['P₂<sup>sat</sup> (Antoine)', f'{ps(At, tb):.1f} kPa'],
               ['x₁P₁<sup>sat</sup> + x₂P₂<sup>sat</sup> = P', f'{0.5 * ps(Ab, tb) + 0.5 * ps(At, tb):.1f} kPa'], ['first vapour y₁', hl(f'{yb:.3f}')]],
              'Book example: guess T until the pressures add to P', out_rows=(3,))
    return spec('ch-thermo-u6-L2', 'Bubble<br>Point', 'When does the mixture start to boil?',
                f'Guess T until the<br>{hl("pressures add up")}', ''.join(s), b, 'Bubble and Dew Points')


def u6L3():
    """6.5 ex 1: CO2 in a soft drink, Henry constant 1670 bar, pCO2 = 3.0 bar"""
    H, p = 1670, 3.0
    x = p / H
    m = x / (1 - x) / 0.018015
    assert (round(x * 1e3, 3), round(m, 4), round(m * 44.01, 1)) == (1.796, 0.0999, 4.4)
    s = []
    cx = 880
    body = f'M{cx - 60} 200 Q{cx - 60} 160 {cx - 30} 140 L{cx - 22} 100 H{cx + 22} L{cx + 30} 140 Q{cx + 60} 160 {cx + 60} 200 V470 Q{cx + 60} 490 {cx + 40} 490 H{cx - 40} Q{cx - 60} 490 {cx - 60} 470 Z'
    s.append(f'<defs><clipPath id="bt"><path d="{body}"/></clipPath></defs>')
    s.append(f'<path d="{body}" fill="{CARD}"/>')
    s.append(f'<rect x="{cx - 62}" y="200" width="124" height="292" fill="{LIME}" clip-path="url(#bt)"/>')
    s.append(chem.engrave('bt', cx + 10, cx + 60, 90, 500, LIME_D, w=1.6, op=1))
    import random
    r = random.Random(7)
    for _ in range(22):
        bx, by = r.uniform(cx - 48, cx + 40), r.uniform(220, 470)
        s.append(f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{r.choice((3, 4, 5))}" fill="{CARD}" stroke="{INK}" stroke-width="1.4"/>')
    s.append(f'<path d="{body}" stroke="{INK}" stroke-width="3.4"/>')
    s.append(f'<rect x="{cx - 26}" y="84" width="52" height="20" fill="{INK}"/>')
    s.append(f'<line x1="{cx - 60}" y1="200" x2="{cx + 60}" y2="200" stroke="{INK}" stroke-width="2"/>')
    s.append(chem.leader_dot(cx + 10, 160, 1010, 160) + chem.leader_dot(cx + 20, 330, 1010, 330))
    # Henry line: p = H x
    ax = Ax(1018, 400, 100, 0, (0, 1), (0, 1))
    b = (tag(1014, 136, 'HEADSPACE', f'p<sub>CO₂</sub> = {p:.1f} bar')
         + tag(1014, 306, 'DISSOLVED CO₂', f'x = {x * 1e3:.3f} × 10<sup>−3</sup>', lime=True)
         + tag(664, 150, 'HENRY CONSTANT', f'H = {H} bar, 298 K')
         + table(664, 520, 466, ['SOFT DRINK, 298 K', 'VALUE'],
                 [['x = p/H = 3.0/1670', f'{x * 1e3:.3f} × 10<sup>−3</sup>'], ['molality = x/(x₂ M<sub>water</sub>)', hl(f'{m:.4f} mol/kg')], ['mass of CO₂', f'about {m * 44.01:.1f} g per kg of water']],
                 'Book example: pressure up, dissolved gas up', out_rows=(1,)))
    return spec('ch-thermo-u6-L3', "Henry's<br>Law", 'How much CO₂ is in a soft drink?',
                f'Dissolved gas rises<br>with {hl("pressure")}<br><small>p = H x for a dilute gas</small>', ''.join(s), b, "Henry's Law")


def u7L1():
    """7.1 ex 1: 10 mol N2 + 30 mol H2 to extent 4 mol"""
    feed = {'N₂': (10, -1), 'H₂': (30, -3), 'NH₃': (0, 2)}
    xi = 4
    out = {k: n0 + nu * xi for k, (n0, nu) in feed.items()}
    nT0, nT = sum(v[0] for v in feed.values()), sum(out.values())
    assert (out['N₂'], out['H₂'], out['NH₃'], nT) == (6, 18, 8, 32)
    s = []
    cx, rx, yt, yb = 900, 70, 150, 400
    bodyp = f'M{cx - rx} {yt} V{yb} A{rx} 18 0 0 0 {cx + rx} {yb} V{yt}'
    s.append(f'<defs><clipPath id="rx"><path d="{bodyp} A{rx} 18 0 0 0 {cx - rx} {yt}Z"/></clipPath></defs>')
    s.append(f'<path d="{bodyp} A{rx} 18 0 0 0 {cx - rx} {yt}Z" fill="{SHELL}"/>')
    # catalyst bed: lime pellets
    for row in range(9):
        for c in range(6):
            s.append(f'<circle cx="{cx - rx + 14 + c * 23 + (row % 2) * 10}" cy="{yt + 40 + row * 24}" r="8" fill="{LIME}" stroke="{INK}" stroke-width="1.4" clip-path="url(#rx)"/>')
    s.append(chem.engrave('rx', cx + 20, cx + rx, yt - 20, yb + 20))
    s.append(f'<path d="{bodyp}" stroke="{INK}" stroke-width="3.4"/><ellipse cx="{cx}" cy="{yt}" rx="{rx}" ry="18" fill="{CARD}" stroke="{INK}" stroke-width="3.4"/>')
    s.append(chem.pipe(f'M690 110 H{cx} V{yt - 16}', LIME_L) + chem.pipe(f'M{cx} {yb + 18} V460 H1110', LIME_L))
    s.append(chem.chev(720, 110, 'r') + chem.chev(732, 110, 'r') + chem.chev(1060, 460, 'r') + chem.chev(1072, 460, 'r'))
    s.append(f'<path d="M1110 444 L1136 460 L1110 476Z" fill="{LIME}" stroke="{INK}" stroke-width="2.4"/>')
    s.append(f'<rect x="{cx - 58}" y="250" width="116" height="34" fill="{CARD}" stroke="{INK}" stroke-width="2.4"/>' + T(cx, 275, 'ξ = 4 mol', 'big', 'middle'))
    b = (tag(664, 136, 'FEED', f'10 mol N₂, 30 mol H₂')
         + tag(990, 210, 'REACTION', 'N₂ + 3H₂ → 2NH₃')
         + tag(990, 380, 'n<sub>i</sub> = n<sub>i0</sub> + ν<sub>i</sub>ξ', 'per species', lime=True)
         + table(664, 500, 466, ['SPECIES', 'FEED', 'ν', 'AT ξ = 4'],
                 [[k, f'{n0}', f'{nu:+d}'.replace('-', '−'), f'{out[k]}'] for k, (n0, nu) in feed.items()] + [['total', f'{nT0}', '−2', hl(f'{nT}')]],
                 'Book example: mole table in mol', out_rows=(3,)))
    return spec('ch-thermo-u7-L1', 'Extent of<br>Reaction', 'How do the moles change as it reacts?',
                f'One number, {hl("ξ")}, tracks<br>every species', ''.join(s), b, 'Extent of Reaction', h1=92)


def u7L2():
    """7.4 ex 1: van't Hoff, dH = -50 kJ/mol, K = 10 at 300 K -> K at 350 K"""
    dH, K1, T1, T2 = -50000, 10.0, 300, 350
    K2 = K1 * math.exp(-dH / R * (1 / T2 - 1 / T1))
    assert round(K2, 3) == 0.571
    lnK = lambda x: math.log(K1) - dH / R * (x - 1 / T1)
    ax = Ax(744, 96, 352, 300, (2.8e-3, 3.4e-3), (-2, 4))
    s = [card(664, 52, 466, 410)]
    s.append(ax.frame([2.8e-3, 3.0e-3, 3.2e-3, 3.4e-3], [-2, 0, 2, 4], '1/T (10⁻³ K⁻¹)'.replace('⁻³', sup('−3')).replace('⁻¹', sup('−1')), 'ln K',
                      xf=lambda v: f'{v * 1000:.1f}', yf=lambda v: f'{v:g}'.replace('-', '−')))
    s.append(ax.curve(lnK, 2.8e-3, 3.4e-3, INK, 4))
    s.append(dot(*ax.xy(1 / T1, lnK(1 / T1)), 8, CARD) + T(ax.X(1 / T1) + 12, ax.Y(lnK(1 / T1)) + 22, f'300 K: K = {K1:g}', 'st'))
    s.append(dot(*ax.xy(1 / T2, lnK(1 / T2)), 8, LIME) + T(ax.X(1 / T2) + 14, ax.Y(lnK(1 / T2)) + 26, f'350 K: K = {K2:.3f}', 'st'))
    s.append(T(ax.X(2.88e-3), ax.Y(3.2), f'slope −ΔH°/R = +{-dH / R:.0f} K', 'sm'))
    s.append(T(ax.X(2.85e-3), ax.Y(-1.6), '← hotter', 'sm'))
    b = table(664, 482, 466, ['ΔH° = −50.0 kJ/mol', 'VALUE'],
              [['ln(K₂/K₁) = −(ΔH°/R)(1/350 − 1/300)', f'{math.log(K2 / K1):.3f}'.replace('-', '−')], ['K at 350 K', hl(f'{K2:.3f}')]],
              'Book example: an exothermic reaction loses K as T rises', out_rows=(1,))
    return spec('ch-thermo-u7-L2', "Van 't Hoff<br>Equation", 'Why does K fall as it gets hotter?',
                f'{hl("Exothermic")}: K falls<br>as T rises', ''.join(s), b, "Van 't Hoff Equation", h1=80)


def u7L3():
    """7.5 ex 1 / 7.6: A = 2B, K = 0.222 at 400 K, 1 bar: Q(xi) crosses K"""
    K = 0.222
    Q = lambda xi: 4 * xi ** 2 / ((1 - xi) * (1 + xi))
    xe = math.sqrt(K / (4 + K))
    yA, yB = (1 - xe) / (1 + xe), 2 * xe / (1 + xe)
    assert (round(xe, 3), round(yA, 3), round(yB, 3), round(Q(0.1), 4), round(Q(0.3), 3)) == (0.229, 0.627, 0.373, 0.0404, 0.396)
    ax = Ax(744, 96, 352, 300, (0, 0.4), (0, 0.6))
    s = [card(664, 52, 466, 410)]
    s.append(area(ax.pts([(0, 0), (xe, 0), (xe, 0.6), (0, 0.6)]), LIME_L))
    s.append(ax.frame([0, 0.1, 0.2, 0.3, 0.4], [0, 0.2, 0.4, 0.6], 'ξ (mol)', 'Q', xf=lambda v: f'{v:g}', yf=lambda v: f'{v:g}'))
    s.append(f'<line x1="{ax.X(0)}" y1="{ax.Y(K):.1f}" x2="{ax.X(0.4)}" y2="{ax.Y(K):.1f}" stroke="{LIME_D}" stroke-width="3" stroke-dasharray="10 6"/>')
    s.append(ax.curve(Q, 0, 0.36, INK, 4))
    s.append(dot(*ax.xy(0.1, Q(0.1)), 6, CARD) + dot(*ax.xy(0.3, Q(0.3)), 6, CARD) + dot(*ax.xy(xe, K), 9, LIME))
    s.append(T(ax.X(0.1), ax.Y(0.12), 'Q &lt; K: forward', 'sm', 'middle') + T(ax.X(0.3) + 12, ax.Y(Q(0.3)) + 6, 'Q &gt; K: back', 'sm'))
    s.append(T(ax.X(0.39), ax.Y(K) - 10, f'K = {K}', 'st', 'end') + T(ax.X(xe) + 10, ax.Y(K) + 28, f'ξ = {xe:.3f}', 'st'))
    b = table(664, 482, 466, ['A ⇄ 2B, 400 K, 1 bar', 'VALUE'],
              [['Q = 4ξ²/(1 − ξ²) = K', f'ξ = {xe:.3f} mol'], ['y<sub>A</sub> = (1 − ξ)/(1 + ξ)', f'{yA:.3f}'], ['y<sub>B</sub> = 2ξ/(1 + ξ)', f'{yB:.3f}'],
               ['conversion of A', hl(f'{xe * 100:.1f} %')]], 'Book example: 1 mol pure A fed', out_rows=(3,))
    return spec('ch-thermo-u7-L3', 'Equilibrium<br>Conversion', 'How far does a reaction really go?',
                f'Until {hl("Q = K")}<br><small>then ΔG = 0</small>', ''.join(s), b, 'Equilibrium Conversion', h1=82)


def u7L4():
    """7.7 ex 2: ammonia, K = 0.100 at 500 K, stoichiometric feed: N2 conversion against pressure"""
    K = 0.100
    def X(P, inert=0.0):
        f = lambda x: (2 * x) ** 2 * (4 - 2 * x + inert) ** 2 / ((1 - x) * (3 - 3 * x) ** 3) - K * P ** 2
        lo, hi = 0.0, 0.999999
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
        return (lo + hi) / 2
    x1, x100, xar = X(1), X(100), X(100, 0.444)
    assert (round(x1 * 100, 1), round(x100 * 100, 1), round(xar * 100, 1)) == (15.8, 84.6, 83.2)
    ax = Ax(744, 96, 352, 300, (1, 300), (0, 1), logx=True)
    s = [card(664, 52, 466, 410)]
    pts_ = [(10 ** (k / 60 * math.log10(300)), X(10 ** (k / 60 * math.log10(300)))) for k in range(61)]
    s.append(area(ax.pts([(1, 0)] + pts_ + [(300, 0)]), LIME_L))
    s.append(ax.frame([1, 10, 100], [0, 0.25, 0.5, 0.75, 1], 'P (bar, log)', 'N₂ conversion', xf=lambda v: f'{v:g}', yf=lambda v: f'{v:g}'))
    s.append(poly(ax.pts(pts_), INK, 4))
    s.append(dot(*ax.xy(1, x1), 8, CARD) + T(ax.X(1) + 12, ax.Y(x1) + 4, f'1 bar: {x1 * 100:.1f} %', 'st'))
    s.append(dot(*ax.xy(100, x100), 8, LIME) + T(ax.X(100) - 12, ax.Y(x100) - 12, f'100 bar: {x100 * 100:.1f} %', 'st', 'end'))
    s.append(dot(*ax.xy(100, xar), 6, INK) + f'<line x1="{ax.X(100):.1f}" y1="{ax.Y(xar) + 6:.1f}" x2="{ax.X(100):.1f}" y2="{ax.Y(0.6):.1f}" stroke="{INK}" stroke-width="1.4"/>'
             + T(ax.X(100), ax.Y(0.6) + 20, f'+10 % argon: {xar * 100:.1f} %', 'sm', 'middle'))
    s.append(T(ax.X(1.2), ax.Y(0.92), '500 K, K = 0.100', 'sm'))
    b = table(664, 482, 466, ['N₂ + 3H₂ ⇄ 2NH₃', 'N₂ CONVERSION'],
              [['1 bar', f'{x1 * 100:.1f} %'], ['100 bar', hl(f'{x100 * 100:.1f} %')], ['100 bar, 0.444 mol argon', f'{xar * 100:.1f} %']],
              'Book example: Σν = −2, so pressure pushes it forward', out_rows=(1,))
    return spec('ch-thermo-u7-L4', 'Pressure<br>and Inerts', 'Why does pressure help ammonia?',
                f'Fewer gas moles: {hl("high P")}<br>wins conversion', ''.join(s), b, 'Pressure, Inerts and Multiple Reactions', h1=90)


ORDER = [u1L1, u1L2, u1L3, u1L4, u2L1, u2L2, u3L1, u3L2, u3L3, u3L4, u3L5, u4L1, u4L2, u4L3, u4L4,
         u5L1, u5L2, u5L3, u5L4, u6L1, u6L2, u6L3, u7L1, u7L2, u7L3, u7L4]


def specs():
    only = os.environ.get('ONLY')
    out = [f() for f in ORDER]
    return [s for s in out if not only or any(o in s['key'] for o in only.split(','))]
