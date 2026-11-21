"""t16 thumbnails for Mass Transfer Operations (ch-mass), chem look (ink schematic, acid lime).
Build: python3 t16_split.py build specs.py <out dir>
Every drawing is the lesson's own book worked example, computed here and worked to the answer; no unit or lesson numbers."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t16_looks import chem, layer, g, hexagon

I, L, LD, LL, G, SH = chem.INK, chem.LIME, chem.LIME_D, chem.LIME_L, chem.GREY, chem.SHELL
CARD = '#F7F8F4'
SUBJECT = 'MASS TRANSFER'
CSS = """
.lb{font:600 15px 'IBM Plex Sans';fill:#1B1E1A;stroke:none}
.lbb{font:800 16px 'IBM Plex Sans';fill:#1B1E1A;stroke:none}
.lbs{font:600 13px 'IBM Plex Sans';fill:#5C615A;stroke:none}
.ax{font:500 12px 'IBM Plex Sans';fill:#5C615A;stroke:none}
.axl{font:700 12px 'IBM Plex Sans';fill:#1B1E1A;stroke:none;letter-spacing:.06em}
.bk{font:700 12px 'IBM Plex Sans';fill:#5C615A;stroke:none;letter-spacing:.14em}
.tbl td,.tbl th{white-space:nowrap}
.tbl table{font-size:14.5px}
.tbl td{padding:4px 8px}
.tbl th{padding:5px 8px}
"""


# ------------------------------------------------------------------ helpers
def r(v, n=3):
    """round to n significant figures for display"""
    if v == 0:
        return '0'
    return f'{v:.{n}g}'


def sci(v, n=3):
    """3.65×10⁻² style"""
    e = math.floor(math.log10(abs(v)))
    m = v / 10 ** e
    sup = str(e).replace('-', '⁻').translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹'))
    return f'{m:.{n - 1}f}×10{sup}'


def s3(v):
    """3 significant figures, no exponent: 4687.5 -> 4690"""
    return f'{float(f"{v:.3g}"):g}'


def T(x, y, s, cls='lb', anchor='start'):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{s}</text>'


def tag(left, top, title, text, lime=False):
    return f'<div class="tag{" lime" if lime else ""}" style="left:{left}px;top:{top}px"><b>{title}</b>{text}</div>'


def table(left, top, width, head, rows, out=None, cap=''):
    h = '<tr>' + ''.join(f'<th>{c}</th>' for c in head) + '</tr>'
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    o = ('<tr class="out">' + ''.join(f'<td>{c}</td>' for c in out) + '</tr>') if out else ''
    c = f'<div class="cap">{cap}</div>' if cap else ''
    return f'<div class="tbl" style="left:{left}px;top:{top}px;width:{width}px"><table>{h}{b}{o}</table>{c}</div>'


_n = [0]


def uid(p='c'):
    _n[0] += 1
    return f'{p}{_n[0]}'


def vessel(cx, yt, yb, rx, inner='', fill=SH, ry=None, shade=True, sw=3):
    """vertical vessel with elliptical heads; inner is drawn clipped to it"""
    ry = ry or rx * .32
    cid = uid('v')
    d = f'M{cx - rx} {yt} A{rx} {ry} 0 0 1 {cx + rx} {yt} V{yb} A{rx} {ry} 0 0 1 {cx - rx} {yb}Z'
    s = f'<defs><clipPath id="{cid}"><path d="{d}"/></clipPath></defs><path d="{d}" fill="{fill}" stroke="none"/>'
    s += f'<g clip-path="url(#{cid})">{inner}</g>'
    if shade:
        s += chem.engrave(cid, cx + rx * .3, cx + rx, yt - ry, yb + ry, op=.4)
    s += f'<path d="{d}" stroke-width="{sw}"/>'
    return s


def hvessel(x0, x1, cy, ry, inner='', fill=SH, shade=True):
    """horizontal drum"""
    rx = ry * .32
    cid = uid('h')
    d = f'M{x0} {cy - ry} H{x1} A{rx} {ry} 0 0 1 {x1} {cy + ry} H{x0} A{rx} {ry} 0 0 1 {x0} {cy - ry}Z'
    s = f'<defs><clipPath id="{cid}"><path d="{d}"/></clipPath></defs><path d="{d}" fill="{fill}" stroke="none"/><g clip-path="url(#{cid})">{inner}</g>'
    if shade:
        s += f'<g clip-path="url(#{cid})"><g stroke="{I}" stroke-width="1" opacity=".4">' + ''.join(
            f'<line x1="{x0 - rx}" y1="{cy + ry * (1 - (1 - k / 13) ** 1.8):.1f}" x2="{x1 + rx}" y2="{cy + ry * (1 - (1 - k / 13) ** 1.8):.1f}"/>' for k in range(1, 14)) + '</g></g>'
    s += f'<path d="{d}" stroke-width="3"/>'
    return s


def pipe(d, lime=False, w=16):
    return chem.pipe(d, LL if lime else '#F6F7F3', w)


def flow(x, y, d, n=2):
    """double chevron showing the flow direction"""
    step = {'r': (12, 0), 'l': (-12, 0), 'u': (0, -12), 'd': (0, 12)}[d]
    return ''.join(chem.chev(x + step[0] * k, y + step[1] * k, d) for k in range(n))


def plot(x0, y0, w, h, xr, yr, xt, yt, xl, yl, fx=g, fy=g, grid=True):
    X = lambda v: x0 + (v - xr[0]) / (xr[1] - xr[0]) * w
    Y = lambda v: y0 + h - (v - yr[0]) / (yr[1] - yr[0]) * h
    s = [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{CARD}" stroke-width="2"/>']
    if grid:
        s.append('<g stroke-width=".8" opacity=".25">' + ''.join(f'<line x1="{X(v):.1f}" y1="{y0}" x2="{X(v):.1f}" y2="{y0 + h}"/>' for v in xt[1:-1])
                 + ''.join(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x0 + w}" y2="{Y(v):.1f}"/>' for v in yt[1:-1]) + '</g>')
    s += [f'<line x1="{X(v):.1f}" y1="{y0 + h}" x2="{X(v):.1f}" y2="{y0 + h + 5}" stroke-width="1.4"/>' + T(X(v), y0 + h + 18, fx(v), 'ax', 'middle') for v in xt]
    s += [f'<line x1="{x0 - 5}" y1="{Y(v):.1f}" x2="{x0}" y2="{Y(v):.1f}" stroke-width="1.4"/>' + T(x0 - 8, Y(v) + 4, fy(v), 'ax', 'end') for v in yt]
    s.append(T(x0 + w, y0 + h + 34, xl, 'axl', 'end') + T(x0 + 6, y0 - 8, yl, 'axl'))
    return X, Y, ''.join(s)


def poly(pts, **a):
    at = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in a.items())
    return '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" {at}/>'


def dot(x, y, r_=5, fill=None):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r_}" fill="{fill or I}" stroke="{I}" stroke-width="1.6"/>'


def dimv(x, y0, y1, text, side='r'):
    """vertical dimension line"""
    a = chem.chev(x, y0 + 5, 'u', s=4) + chem.chev(x, y1 - 5, 'd', s=4)
    tx = x + 8 if side == 'r' else x - 8
    return (f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke-width="1.4"/><line x1="{x - 7}" y1="{y0}" x2="{x + 7}" y2="{y0}" stroke-width="1.4"/>'
            f'<line x1="{x - 7}" y1="{y1}" x2="{x + 7}" y2="{y1}" stroke-width="1.4"/>{a}' + T(tx, (y0 + y1) / 2 + 5, text, 'lbb', 'start' if side == 'r' else 'end'))


def dimh(x0, x1, y, text):
    a = chem.chev(x0 + 5, y, 'l', s=4) + chem.chev(x1 - 5, y, 'r', s=4)
    return (f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke-width="1.4"/><line x1="{x0}" y1="{y - 7}" x2="{x0}" y2="{y + 7}" stroke-width="1.4"/>'
            f'<line x1="{x1}" y1="{y - 7}" x2="{x1}" y2="{y + 7}" stroke-width="1.4"/>{a}' + T((x0 + x1) / 2, y - 8, text, 'lbb', 'middle'))


def spec(key, title, takeaway, drawing, boxes, size=None, circle=(930, 330)):
    import json
    here = os.path.dirname(os.path.abspath(__file__))
    tj = os.environ.get('CH_MASS_THUMBS') or next(p for p in (os.path.join(here, 'thumbs.json'), os.path.join(here, '..', 'thumbs.json')) if os.path.exists(p))
    hooks = json.load(open(tj))['lessons']
    css = CSS + (f'h1{{font-size:{size}px}}' if size else '')
    return dict(key=key, dept='chem', subject=SUBJECT, title=title, question=hooks[key]['hook'], takeaway=takeaway,
                drawing=layer(drawing, stroke=I), boxes=boxes, css=css, circle=circle,
                page_title=title.replace('<br>', ' ') + ': Mass Transfer')


# ------------------------------------------------------------------ fluxes and Fick's laws: flue gas, mole vs mass fraction
def u1_l1():
    yC, MC, MA, P, Tk, R = .22, 44, 29, 101325, 300, 8.314
    Mbar = yC * MC + (1 - yC) * MA
    w = yC * MC / Mbar
    c = P / (R * Tk)
    cC = yC * c
    rhoC = cC * MC / 1000
    s = []
    # duct from the left into a stack
    s.append(pipe('M676 250 H1010', w=46))
    s.append(vessel(1050, 168, 286, 34, fill=SH))
    s.append(f'<path d="M1016 294 H1084 L1094 312 H1006Z" fill="{I}"/>')
    s.append(flow(700, 250, 'r', 3) + chem.chev(1050, 200, 'u') + chem.chev(1050, 188, 'u'))
    for k, (dx, dy) in enumerate(((-8, 0), (10, -12), (-4, -26))):
        s.append(f'<circle cx="{1050 + dx}" cy="{140 + dy}" r="{11 - k * 2}" fill="{CARD}" stroke-width="1.6" opacity=".8"/>')
    # sample point: valve and gauge on the duct
    s.append(f'<path d="M840 227 V196" stroke-width="3"/>' + chem.valve(840, 186, vertical=True))
    s.append(f'<path d="M930 227 V186" stroke-width="3"/><circle cx="930" cy="168" r="19" fill="{CARD}" stroke-width="2.6"/>'
             f'<circle cx="930" cy="168" r="12" stroke="{LD}" stroke-width="3" stroke-dasharray="44 40"/><path d="M930 168 L939 160" stroke-width="2"/>')
    s.append(T(930, 132, '1 atm, 300 K', 'lbb', 'middle'))
    # molecules in the duct: 22 of 100 are CO2
    import random
    rnd = random.Random(7)
    for k in range(18):
        x, y = 740 + k * 15 + rnd.uniform(-4, 4), 250 + rnd.uniform(-12, 12)
        big = k % 9 in (2, 6)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{5 if big else 3}" fill="{L if big else G}" stroke="{I}" stroke-width="1"/>')
    # two 100 % bars: moles and mass
    x0, x1 = 760, 1120
    for row, (lab, f) in enumerate((('moles', yC), ('mass', w))):
        y = 330 + row * 70
        xm = x0 + (x1 - x0) * f
        s.append(T(x0 - 10, y + 24, lab, 'lbb', 'end'))
        s.append(f'<rect x="{x0}" y="{y}" width="{xm - x0:.1f}" height="36" fill="{L}" stroke-width="2"/><rect x="{xm:.1f}" y="{y}" width="{x1 - xm:.1f}" height="36" fill="{CARD}" stroke-width="2"/>')
        s.append(T((x0 + xm) / 2, y + 24, f'CO₂ {f * 100:.0f} %', 'lbb', 'middle') + T((xm + x1) / 2, y + 24, f'air {(1 - f) * 100:.0f} %', 'lb', 'middle'))
    boxes = (tag(664, 136, 'FLUE GAS IN', f'{yC * 100:g} mol% CO₂, {(1 - yC) * 100:g} mol% air')
             + table(664, 494, 470, ['QUANTITY', 'WORKING', 'VALUE'],
                     [['mean M', f'0.22 × 44 + 0.78 × 29', f'{Mbar:.1f} g/mol'],
                      ['mass fraction', f'9.68 ÷ {Mbar:.1f}', f'{w:.3f}'],
                      ['total c', f'{P} ÷ (8.314 × 300)', f'{c:.1f} mol/m³']],
                     out=['CO₂ mass conc.', f'0.22 × {c:.1f} × 0.044', f'<span class="hl">{rhoC:.3f} kg/m³</span>'],
                     cap='Book example: 22 % of the moles is 30 % of the mass'))
    return spec('ch-mass-u1-L1', "Fluxes and<br>Fick's Laws", f'Same gas: <span class="hl">22 %</span> by moles,<br><span class="hl">30 %</span> by mass', ''.join(s), boxes, size=84)


# ------------------------------------------------------------------ steady diffusion: the naphthalene ball
def u1_l2():
    R1, R2, D, ps, P, Tk, M, rho = .010, .005, 6.1e-6, 11, 101325, 298, .128, 1140
    c = P / (8.314 * Tk)
    ys = ps / P
    lnf = math.log(1 / (1 - ys))
    k = D * c * lnf * M / rho
    t = (R1 ** 2 - R2 ** 2) / (2 * k)
    days = t / 86400
    cx, cy, Rp = 890, 280, 118
    s = []
    # still air: vapour diffusing out radially
    for a in range(0, 360, 30):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        x0, y0, x1, y1 = cx + (Rp + 14) * ca, cy + (Rp + 14) * sa, cx + (Rp + 70) * ca, cy + (Rp + 70) * sa
        s.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke-width="1.6" stroke-dasharray="6 5"/>')
        s.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="3.5" fill="{LD}" stroke="none"/>')
    cid = uid('b')
    s.append(f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{Rp}"/></clipPath></defs>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{Rp}" fill="{SH}"/><circle cx="{cx}" cy="{cy}" r="{Rp * R2 / R1}" fill="{L}" stroke-width="2"/>')
    s.append(chem.engrave(cid, cx - 10, cx + Rp, cy - Rp, cy + Rp, op=.45))
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{Rp}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{Rp * R2 / R1}" stroke-width="2" stroke-dasharray="7 5"/>')
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx - Rp * .707:.1f}" y2="{cy - Rp * .707:.1f}" stroke-width="2"/>' + dot(cx, cy, 4))
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + Rp * R2 / R1:.1f}" y2="{cy}" stroke-width="2"/>')
    s.append(T(cx - Rp * .707 - 8, cy - Rp * .707 - 6, 'R₁ = 10 mm', 'lbb', 'end') + T(cx - 8, cy + 26, 'R₂ = 5 mm', 'lbb', 'end'))
    s.append(T(cx, cy - Rp - 92, 'still air, 298 K, 1 atm', 'lbs', 'middle'))
    boxes = (tag(664, 410, 'SURFACE', f'y = {sci(ys, 4)} (11 Pa)') + tag(1066, 400, 'FAR AWAY', 'y = 0')
             + table(664, 500, 470, ['STEP', 'BOOK WORKING', 'VALUE'],
                     [['c = P/RT', '101325 ÷ (8.314 × 298)', f'{c:.1f} mol/m³'],
                      ['k = D c y M/ρ', f'6.1×10⁻⁶ × {c:.1f} × … ÷ 1140', f'{sci(k)} m²/s'],
                      ['t = (R₁² − R₂²)/2k', f'7.5×10⁻⁵ ÷ (2 × {sci(k)})', f'{sci(t)} s']],
                     out=['radius halves', '', f'<span class="hl">{days:.0f} days</span>'],
                     cap='Book example: naphthalene ball, pseudo-steady diffusion'))
    return spec('ch-mass-u1-L2', 'Steady<br>Diffusion', f'A tiny <span class="hl">11 Pa</span> keeps it<br>alive for <span class="hl">{days:.0f} days</span>', ''.join(s), boxes)


# ------------------------------------------------------------------ unsteady diffusion: drying a polymer sheet
def u1_l3():
    C0, D, half = .50, 2.0e-10, .010
    def centre(Fo):
        return (4 / math.pi) * math.exp(-math.pi ** 2 * Fo / 4)
    Fo_c = -4 / math.pi ** 2 * math.log(.5 / (4 / math.pi))
    t_c = Fo_c * half ** 2 / D / 3600
    Fo_a = -4 / math.pi ** 2 * math.log(.5 / (8 / math.pi ** 2))
    t_a = Fo_a * half ** 2 / D / 3600
    def prof(z, Fo, terms=40):   # z from -1 to 1, slab dried on both faces
        return sum((4 / math.pi) * (-1) ** n / (2 * n + 1) * math.exp(-(2 * n + 1) ** 2 * math.pi ** 2 * Fo / 4) * math.cos((2 * n + 1) * math.pi * z / 2) for n in range(terms))
    X, Y, ax = plot(730, 96, 380, 300, (-1, 1), (0, .6), [-1, -.5, 0, .5, 1], [0, .1, .2, .3, .4, .5, .6], 'position across the 20 mm sheet', 'C, mol/m³',
                    fx=lambda v: f'{v * 10:+g} mm'.replace('+0 mm', '0'), fy=lambda v: f'{v:.1f}')
    s = [ax]
    # dry faces hatched
    for x in (X(-1), X(1)):
        s.append(f'<line x1="{x}" y1="96" x2="{x}" y2="396" stroke-width="6" stroke="{LD}"/>')
    s.append(T(X(-1) + 10, Y(.565), 'dry face', 'lbs') + T(X(1) - 10, Y(.565), 'dry face', 'lbs', 'end'))
    s.append(f'<line x1="{X(-1)}" y1="{Y(C0)}" x2="{X(1)}" y2="{Y(C0)}" stroke-width="2.4" stroke-dasharray="8 5"/>' + T(X(0), Y(C0) - 8, 'start: 0.50 everywhere', 'lb', 'middle'))
    for Fo, col, w_ in ((Fo_a, G, 2.4), (Fo_c, I, 4)):
        pts = [(X(z / 50), Y(C0 * prof(z / 50, Fo))) for z in range(-50, 51)]
        if col == I:
            s.append(poly(pts, stroke=L, stroke_width=10, opacity=.9))
        s.append(poly(pts, stroke=col, stroke_width=w_))
    s.append(dot(X(0), Y(.25), 6, L) + f'<line x1="{X(0)}" y1="{Y(.25)}" x2="{X(0)}" y2="396" stroke-width="1.2" stroke-dasharray="4 4"/>')
    s.append(T(X(0) + 10, Y(.25) + 44, f'centre 0.25 at {t_c:.0f} h', 'lbb') + T(X(0), Y(C0 * prof(0, Fo_a)) - 10, f'after {t_a:.0f} h', 'lbs', 'middle'))
    boxes = table(664, 470, 470, ['TARGET', 'Fo', 'TIME'],
                  [['average 0.25 mol/m³', f'{Fo_a:.3f}', f'{sci(Fo_a * half ** 2 / D)} s = {t_a:.1f} h']],
                  out=['centre 0.25 mol/m³', f'{Fo_c:.3f}', f'<span class="hl">{sci(Fo_c * half ** 2 / D, 4)} s = {t_c:.1f} h</span>'],
                  cap='Book example: t = Fo L²/D, L = 10 mm, D = 2.0×10⁻¹⁰ m²/s')
    return spec('ch-mass-u1-L3', 'Unsteady<br>Diffusion', f'The centre dries <span class="hl">last</span><br>{t_c:.0f} h, the average {t_a:.0f} h', ''.join(s), boxes)


# ------------------------------------------------------------------ coefficients: the wetted-wall column
def u2_l1():
    d, nu, D = .025, 1.6e-5, 2.6e-5
    rows = []
    for u in (3.0, .30):
        Re = u * d / nu
        Sc = nu / D
        Sh = .023 * Re ** .83 * Sc ** .44 if Re > 2100 else 3.66
        rows.append((u, Re, Sh, Sh * D / d))
    cx, yt, yb, w = 860, 104, 456, 34
    s = []
    cid = uid('t')
    s.append(f'<defs><clipPath id="{cid}"><rect x="{cx - w}" y="{yt}" width="{2 * w}" height="{yb - yt}"/></clipPath></defs>')
    s.append(f'<rect x="{cx - w}" y="{yt}" width="{2 * w}" height="{yb - yt}" fill="{CARD}"/>')
    # falling water film on the wall
    s.append(f'<path d="M{cx - w} {yt} V{yb} H{cx - w + 11} V{yt}Z M{cx + w} {yt} V{yb} H{cx + w - 11} V{yt}Z" fill="{L}" stroke="none"/>')
    s.append(chem.engrave(cid, cx, cx + w, yt, yb, op=.35))
    s.append(f'<path d="M{cx - w + 11} {yt + 10} q4 20 0 40 t0 40 t0 40 t0 40 t0 40 t0 40 t0 40 t0 40" stroke="{LD}" stroke-width="1.6"/>')
    s.append(f'<rect x="{cx - w}" y="{yt}" width="{2 * w}" height="{yb - yt}" stroke-width="3"/>')
    for y in range(150, 440, 70):
        s.append(chem.chev(cx, y, 'u') + chem.chev(cx, y - 12, 'u'))
    for y in range(140, 440, 90):
        s.append(chem.chev(cx - w + 6, y, 'd', LD, 4) + chem.chev(cx + w - 6, y, 'd', LD, 4))
    # water in at top, out at bottom; air in at bottom, out at top
    s.append(pipe(f'M{cx + w} {yt + 26} H1010', lime=True) + chem.valve(970, yt + 26) + flow(1000, yt + 26, 'l'))
    s.append(pipe(f'M{cx + w} {yb - 22} H1010', lime=True) + flow(960, yb - 22, 'r'))
    s.append(pipe(f'M690 {yb + 30} H{cx} V{yb}') + chem.valve(760, yb + 30) + flow(700, yb + 30, 'r'))
    s.append(pipe(f'M{cx} {yt} V{yt - 34} H700') + flow(760, yt - 34, 'l'))
    s.append(dimh(cx - w, cx + w, yb + 70 - 4, 'd = 25 mm'))
    s.append(T(cx - w - 14, 260, 'water film', 'lbs', 'end') + T(cx - w - 14, 278, 'on the wall', 'lbs', 'end') + T(cx - w - 14, 330, 'air rises', 'lbb', 'end'))
    boxes = (tag(1040, 160, 'WATER IN', 'falls as a film', True) + tag(664, 156, 'AIR OUT', 'picks up vapour')
             + table(940, 266, 296, ['AIR', 'Re', 'Sh', 'k<sub>c</sub>, m/s'],
                     [[f'{rows[1][0]:.2f} m/s', s3(rows[1][1]), f'{rows[1][2]:.2f}', sci(rows[1][3])]],
                     out=[f'{rows[0][0]:.1f} m/s', s3(rows[0][1]), f'{rows[0][2]:.1f}', f'<span class="hl">{sci(rows[0][3])}</span>'],
                     cap='Book example: Sc = 0.615, laminar Sh = 3.66')
             + tag(940, 400, 'WATER OUT', 'to drain', True))
    return spec('ch-mass-u2-L1', 'Mass<br>Transfer<br>Coefficients', f'Turbulent air: <span class="hl">Sh = {rows[0][2]:.1f}</span>,<br>k<sub>c</sub> six times higher', ''.join(s), boxes, size=80)



# ------------------------------------------------------------------ film theories and two resistances: the interface
def u2_l2():
    y, x, m, ky, kx = .10, .02, 2, .05, .08
    xi = (ky * y + kx * x) / (ky * m + kx)
    yi = m * xi
    NA = ky * (y - yi)
    Ky = 1 / (1 / ky + m / kx)
    top, bot, xL, xI, xR = 160, 440, 690, 905, 1125
    Yg = lambda v: bot - v / .12 * (bot - top - 20)
    Yl = lambda v: Yg(m * v)   # liquid drawn on the gas scale through y = 2x, so the interface points meet
    s = [f'<rect x="{xL}" y="{top}" width="{xI - xL}" height="{bot - top}" fill="{CARD}" stroke-width="2"/>',
         f'<rect x="{xI}" y="{top}" width="{xR - xI}" height="{bot - top}" fill="{LL}" stroke-width="2"/>',
         f'<rect x="{xI - 95}" y="{top}" width="95" height="{bot - top}" fill="{I}" opacity=".06" stroke="none"/>',
         f'<rect x="{xI}" y="{top}" width="95" height="{bot - top}" fill="{LD}" opacity=".18" stroke="none"/>',
         f'<line x1="{xI}" y1="{top - 18}" x2="{xI}" y2="{bot + 10}" stroke-width="4"/>',
         T(xI, top - 26, 'interface: yᵢ = 2xᵢ', 'lbb', 'middle'),
         T(xL + 12, top + 24, 'GAS', 'bk') + T(xR - 12, top + 24, 'LIQUID', 'bk', 'end'),
         T(xI - 48, bot - 10, 'gas film', 'lbs', 'middle') + T(xI + 48, bot - 10, 'liquid film', 'lbs', 'middle')]
    gp = [(xL, Yg(y)), (xI - 95, Yg(y)), (xI, Yg(yi))]
    lp = [(xI, Yl(xi)), (xI + 95, Yl(x)), (xR, Yl(x))]
    for pts in (gp, lp):
        s.append(poly(pts, stroke=L, stroke_width=10) + poly(pts, stroke=I, stroke_width=3.6))
    s.append(dot(xI, Yg(yi), 7, L))
    s.append(T(xL + 14, Yg(y) - 12, f'y = {y:.2f}', 'lbb') + T(xI - 12, Yg(yi) + 28, f'yᵢ = {yi:.5f}', 'lbb', 'end')
             + T(xI + 14, Yl(xi) - 14, f'xᵢ = {xi:.5f}', 'lbb') + T(xR - 14, Yl(x) - 12, f'x = {x:.2f}', 'lbb', 'end')
             + T(xR - 14, top + 44, 'drawn as 2x', 'lbs', 'end'))
    s.append(f'<line x1="{xL + 40}" y1="{bot - 50}" x2="{xR - 50}" y2="{bot - 50}" stroke-width="3"/>' + chem.chev(xR - 56, bot - 50, 'r', s=7) + chem.chev(xR - 70, bot - 50, 'r', s=7))
    s.append(T(xL + 44, bot - 60, 'solute A moves gas → liquid', 'lb'))
    boxes = table(664, 494, 470, ['STEP', 'BOOK WORKING', 'VALUE'],
                  [['equal fluxes', '0.05(0.10 − 2xᵢ) = 0.08(xᵢ − 0.02)', f'xᵢ = {xi:.5f}'],
                   ['equilibrium', f'yᵢ = 2 × {xi:.5f}', f'yᵢ = {yi:.5f}'],
                   ['overall check', f'K<sub>y</sub> = 1/(1/0.05 + 2/0.08)', f'{Ky:.4f}']],
                  out=['flux N<sub>A</sub>', f'0.05 × (0.10 − {yi:.5f})', f'<span class="hl">{sci(NA, 4)}</span>'],
                  cap='Book example: k<sub>y</sub> = 0.05, k<sub>x</sub> = 0.08 kmol/(m²·s); flux in kmol/(m²·s)')
    return spec('ch-mass-u2-L2', 'Two<br>Resistances', f'Same flux on <span class="hl">both sides</span><br>of the interface', ''.join(s), boxes)


# ------------------------------------------------------------------ absorption with reaction: the Hatta number
def u2_l3():
    k, D, kL, Ci = 10, 2e-9, 1.0e-5, .05
    Ha = math.sqrt(k * D) / kL
    E = Ha / math.tanh(Ha)
    N0 = kL * Ci
    N = E * N0
    X, Y, ax = plot(730, 110, 380, 300, (0, 1), (0, 1), [0, .25, .5, .75, 1], [0, .25, .5, .75, 1], 'distance into the liquid film, z/δ', 'C/Cᵢ',
                    fx=lambda v: f'{v:g}', fy=lambda v: f'{v:g}')
    s = [ax]
    rx = [(X(t / 200), Y(math.sinh(Ha * (1 - t / 200)) / math.sinh(Ha))) for t in range(0, 201)]
    s.append(f'<path d="M{X(0)} {Y(0)} ' + ' '.join(f'L{a:.1f} {b:.1f}' for a, b in rx) + f'Z" fill="{L}" opacity=".55" stroke="none"/>')
    s.append(poly(rx, stroke=I, stroke_width=4))
    s.append(f'<line x1="{X(0)}" y1="{Y(1)}" x2="{X(1)}" y2="{Y(0)}" stroke-width="2.4" stroke-dasharray="9 6"/>')
    s.append(T(X(.5) + 10, Y(.5) - 10, 'no reaction: straight line', 'lb'))
    s.append(T(X(.14) + 6, Y(.32), f'with reaction, k = {k} s⁻¹', 'lbb'))
    s.append(T(X(.14) + 6, Y(.32) + 18, 'A is used up near the surface', 'lbs'))
    # steep slope at the surface = E times the flux
    s.append(f'<line x1="{X(0)}" y1="{Y(1)}" x2="{X(1 / Ha * 1.1):.1f}" y2="{Y(1 - 1.1):.1f}" stroke="{LD}" stroke-width="2.4" opacity="0"/>')
    s.append(f'<rect x="710" y="{Y(1) - 8}" width="18" height="16" fill="{L}" stroke-width="1.6"/>')
    boxes = (tag(1000, 160, 'GAS SIDE', f'Cᵢ = {Ci} mol/m³')
             + table(664, 470, 470, ['STEP', 'BOOK WORKING', 'VALUE'],
                     [['Hatta number', f'√({k} × 2×10⁻⁹) ÷ 1.0×10⁻⁵', f'Ha = {Ha:.2f}'],
                      ['enhancement', f'Ha/tanh(Ha), Ha &gt; 3', f'E = {E:.2f}'],
                      ['no reaction', 'k<sub>L</sub> Cᵢ = 1.0×10⁻⁵ × 0.05', f'{sci(N0, 2)}']],
                     out=['with reaction', f'E × N⁰', f'<span class="hl">{sci(N)}</span>'],
                     cap='Book example: fast pseudo-first-order; fluxes in mol/(m²·s)'))
    return spec('ch-mass-u2-L3', 'Reactive<br>Absorption', f'A fast reaction lifts<br>the flux <span class="hl">{E:.1f} times</span>', ''.join(s), boxes)


# ------------------------------------------------------------------ Henry's law and absorber lines: the minimum liquid rate
def u3_l1():
    G, Yin, Yout, m = 95, .0526, .00503, 2
    Xs = Yin / m
    LGmin = (Yin - Yout) / Xs
    LG = 1.5 * LGmin
    Lr = LG * G
    Xout = G * (Yin - Yout) / Lr
    X, Y, ax = plot(720, 92, 390, 320, (0, .03), (0, .06), [0, .01, .02, .03], [0, .02, .04, .06], 'X, kmol acetone/kmol water', 'Y, kmol acetone/kmol air',
                    fx=lambda v: f'{v:g}', fy=lambda v: f'{v:g}')
    s = [ax]
    s.append(f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(.03)}" y2="{Y(.06)}" stroke-width="3"/>' + T(X(.022) + 10, Y(.044) + 14, 'Y* = 2X', 'lbb'))
    s.append(f'<line x1="{X(0)}" y1="{Y(Yout)}" x2="{X(Xs)}" y2="{Y(Yin)}" stroke-width="2.4" stroke-dasharray="9 6"/>')
    s.append(f'<line x1="{X(0)}" y1="{Y(Yout)}" x2="{X(Xout)}" y2="{Y(Yin)}" stroke="{L}" stroke-width="11"/>'
             f'<line x1="{X(0)}" y1="{Y(Yout)}" x2="{X(Xout)}" y2="{Y(Yin)}" stroke-width="3.6"/>')
    s.append(f'<line x1="{X(0)}" y1="{Y(Yin)}" x2="{X(.03)}" y2="{Y(Yin)}" stroke-width="1.2" stroke-dasharray="4 4"/>')
    s.append(dot(X(0), Y(Yout), 5) + dot(X(Xout), Y(Yin), 6, L) + dot(X(Xs), Y(Yin), 6, CARD))
    s.append(f'<line x1="{X(Xs)}" y1="{Y(Yin) + 6}" x2="{X(.026)}" y2="{Y(.034) - 16}" stroke-width="1.4"/>' + T(X(.03) - 4, Y(.034), f'pinch X* = {Xs:.4f}', 'lbb', 'end'))
    s.append(T(X(Xout) - 10, Y(Yin) - 10, f'X<tspan baseline-shift="sub" font-size="11">out</tspan> = {Xout:.4f}', 'lbb', 'end'))
    s.append(T(X(.0008), Y(.045), 'design, 1.5 × min', 'lb') + T(X(.0125), Y(.0215) + 26, 'minimum', 'lbs'))
    boxes = table(664, 486, 470, ['STEP', 'BOOK WORKING', 'VALUE'],
                  [['(L/G)<sub>min</sub>', f'({Yin} − {Yout}) ÷ {Xs:.4f}', f'{LGmin:.3f}'],
                   ['design L/G', f'1.5 × {LGmin:.3f}', f'{LG:.3f}'],
                   ['water rate', f'{LG:.3f} × {G} kmol/h air', f'{Lr:.1f} kmol/h']],
                  out=['outlet liquid', f'{G * (Yin - Yout):.3f} ÷ {Lr:.1f}', f'<span class="hl">X = {Xout:.4f}</span>'],
                  cap='Book example: acetone scrubbed from air with pure water')
    return spec('ch-mass-u3-L1', "Henry's Law<br>and Lines", f'Least water: L/G = <span class="hl">{LGmin:.3f}</span>,<br>design at 1.5 × that', ''.join(s), boxes, size=84)


# ------------------------------------------------------------------ tray absorbers: Kremser and the stage table
def u3_l2():
    YN1, m, LG, f, Eo = .0526, 2, 2.72, .90, .60
    A = LG / m
    Y1 = (1 - f) * YN1
    N = math.log((A - f) / (1 - f)) / math.log(A) - 1
    trays = math.ceil(N / Eo)
    rows, Yn = [], Y1
    for n in range(1, 5):
        Xn = Yn / m
        Yn1 = Y1 + LG * Xn
        rows.append([str(n), f'{Yn:.5f}', f'{Xn:.5f}', f'{Yn1:.5f}'])
        Yn = Yn1
    cx, yt, yb, rx = 800, 150, 450, 54
    gap = (yb - yt) / (trays + 1)
    inner = ''
    for k in range(trays):
        y = yt + gap * (k + 1)
        side = 1 if k % 2 == 0 else -1
        inner += (f'<line x1="{cx - rx}" y1="{y:.1f}" x2="{cx + rx}" y2="{y:.1f}" stroke-width="2.6"/>'
                  f'<line x1="{cx + side * (rx - 18)}" y1="{y:.1f}" x2="{cx + side * (rx - 18)}" y2="{y + gap * .62:.1f}" stroke-width="2"/>'
                  f'<rect x="{cx - rx}" y="{y - 7:.1f}" width="{2 * rx}" height="7" fill="{L}" stroke="none"/>')
    s = [pipe(f'M690 {yb - 10} H{cx - rx}') + chem.valve(730, yb - 10) + flow(700, yb - 10, 'r'),
         pipe(f'M{cx} {yt - 20} V96 H690') + flow(760, 96, 'l'),
         pipe(f'M960 {yt + 14} H{cx + rx}', lime=True) + chem.valve(910, yt + 14) + flow(950, yt + 14, 'l'),
         pipe(f'M{cx} {yb + 20} V{yb + 50} H884', lime=True) + flow(866, yb + 50, 'r'),
         vessel(cx, yt, yb, rx, inner)]
    boxes = (tag(664, 112, 'GAS OUT', f'Y₁ = {Y1:.5f}') + tag(664, 482, 'GAS IN', f'Y = {YN1}') + tag(976, 108, 'SOLVENT IN', 'X₀ = 0', True)
             + table(900, 208, 336, ['STAGE', 'Yₙ', 'Xₙ = Yₙ/2', 'Yₙ₊₁'], rows[:-1], out=rows[-1],
                     cap=f'Book example: stage 4 passes {YN1}, stop')
             + table(900, 430, 336, ['', 'BOOK WORKING', 'VALUE'],
                     [['A', f'{LG} ÷ {m}', f'{A:.2f}'], ['N', f'ln {(A - f) / (1 - f):.2f} ÷ ln {A:.2f} − 1', f'{N:.2f}']],
                     out=['trays', f'{N:.2f} ÷ {Eo}', f'<span class="hl">{trays}</span>']))
    return spec('ch-mass-u3-L2', 'Tray<br>Absorbers', f'<span class="hl">4 stages</span> on paper,<br><span class="hl">{trays} trays</span> in steel', ''.join(s), boxes)


# ------------------------------------------------------------------ packed towers: HTU, NTU and the bed height
def u3_l3():
    Yin, Yout, LG, m, GM, KYa = .0526, .00503, 2.72, 2, .015, .05
    Xout = (Yin - Yout) / LG
    d1, d2 = Yin - m * Xout, Yout
    lm = (d1 - d2) / math.log(d1 / d2)
    NOG = (Yin - Yout) / lm
    HOG = GM / KYa
    Z = HOG * NOG
    lam = m / LG
    HETP = HOG * math.log(lam) / (lam - 1)
    cx, yt, yb, rx = 800, 150, 470, 56
    bt, bb = 196, 420
    inner = f'<rect x="{cx - rx}" y="{bt}" width="{2 * rx}" height="{bb - bt}" fill="{CARD}" stroke="none"/>'
    import random
    rnd = random.Random(3)
    for row in range(int((bb - bt) / 13)):
        for col in range(9):
            xx, yy = cx - rx + 6 + col * 13 + (6 if row % 2 else 0), bt + 7 + row * 13
            inner += f'<ellipse cx="{xx}" cy="{yy}" rx="5.5" ry="{rnd.choice((2.5, 5.5))}" stroke-width="1.4" fill="{L if (row * 9 + col) % 5 == 0 else CARD}"/>'
    inner += (f'<line x1="{cx - rx}" y1="{bb + 4}" x2="{cx + rx}" y2="{bb + 4}" stroke-width="4" stroke-dasharray="6 3"/>'
              f'<path d="M{cx - 40} {bt - 16} H{cx + 40}" stroke-width="3"/>' + ''.join(f'<path d="M{cx - 36 + k * 18} {bt - 16} v8" stroke-width="2"/>' for k in range(5)))
    s = [pipe(f'M690 {yb - 20} H{cx - rx}') + flow(700, yb - 20, 'r'),
         pipe(f'M{cx} {yt - 20} V100 H690') + flow(760, 100, 'l'),
         pipe(f'M{cx} {bt - 16} V{yt - 5}', lime=True),
         vessel(cx, yt, yb, rx, inner),
         pipe(f'M{cx + rx} {yt + 18} H920', lime=True) + flow(906, yt + 18, 'l')]
    # bed height and the transfer units along it
    px = (bb - bt) / Z
    s.append(dimv(cx + rx + 26, bt, bb, ''))
    s.append(f'<text x="{cx + rx + 48}" y="{(bt + bb) / 2}" class="lbb" text-anchor="middle" transform="rotate(-90 {cx + rx + 48} {(bt + bb) / 2})">Z = {Z:.2f} m</text>')
    xr = cx - rx - 26
    s.append(f'<line x1="{xr}" y1="{bt}" x2="{xr}" y2="{bb}" stroke-width="2"/>')
    k = 0
    while HOG * k <= Z + 1e-9:
        yy = bb - HOG * k * px
        s.append(f'<line x1="{xr - 8}" y1="{yy:.1f}" x2="{xr + 8}" y2="{yy:.1f}" stroke-width="2"/>')
        k += 1
    s.append(f'<rect x="{xr - 5}" y="{bb - HOG * px:.1f}" width="10" height="{HOG * px:.1f}" fill="{L}" stroke-width="1.6"/>')
    s.append(T(xr - 14, bb - HOG * px / 2 + 5, f'H<tspan baseline-shift="sub" font-size="11">OG</tspan> {HOG:.2f} m', 'lbb', 'end'))
    s.append(T(xr - 14, bt + 30, f'{NOG:.2f} units', 'lb', 'end'))
    boxes = (tag(664, 112, 'GAS OUT', f'Y = {Yout}') + tag(664, 488, 'GAS IN', f'Y = {Yin}') + tag(948, 120, 'WATER IN', f'L/G = {LG}', True)
             + table(948, 226, 288, ['', 'VALUE'],
                     [['ΔY<sub>lm</sub>', f'{lm:.5f}'], ['N<sub>OG</sub> = 0.04757/ΔY<sub>lm</sub>', f'{NOG:.2f}'],
                      ['H<sub>OG</sub> = 0.015/0.05', f'{HOG:.2f} m'], ['HETP', f'{HETP:.3f} m']],
                     out=['bed height Z', f'<span class="hl">{Z:.2f} m</span>'],
                     cap=f'Book example: + 1.2 m = {Z + 1.2:.2f} m design'))
    return spec('ch-mass-u3-L3', 'Packed<br>Towers', f'Height = <span class="hl">H<sub>OG</sub> × N<sub>OG</sub></span><br>{HOG:.2f} m × {NOG:.2f} = {Z:.2f} m', ''.join(s), boxes)


# ------------------------------------------------------------------ mixtures: the lean-oil absorber
def u3_l4():
    LG, N = 1.0, 4
    comps = [('ethane', 8, 3.6), ('propane', 5, 1.25), ('n-butane', 3, .45), ('n-pentane', 1, .16)]
    res = []
    for nm, f_, mm in comps:
        A = LG / mm
        phi = (A ** (N + 1) - A) / (A ** (N + 1) - 1)
        Ab, A5b = round(A, 3), float(f'{round(A, 3) ** (N + 1):.3g}')   # the book's percentages use A to 3 decimals and A⁵ to 3 figures
        res.append((nm, f_, mm, A, (A5b - Ab) / (A5b - 1), f_ * phi))
    cx, yt, yb, rx = 740, 170, 430, 42
    inner = ''.join(f'<line x1="{cx - rx}" y1="{yt + (yb - yt) * k / 5:.1f}" x2="{cx + rx}" y2="{yt + (yb - yt) * k / 5:.1f}" stroke-width="2.6"/>'
                    f'<rect x="{cx - rx}" y="{yt + (yb - yt) * k / 5 - 6:.1f}" width="{2 * rx}" height="6" fill="{L}" stroke="none"/>' for k in range(1, 5))
    s = [pipe(f'M680 {yb - 14} H{cx - rx}') + flow(686, yb - 14, 'r'),
         pipe(f'M{cx} {yt - 16} V110 H680') + flow(720, 110, 'l'),
         pipe(f'M840 {yt + 16} H{cx + rx}', lime=True) + flow(830, yt + 16, 'l'),
         pipe(f'M{cx} {yb + 16} V{yb + 30} H860', lime=True) + flow(820, yb + 30, 'r'),
         vessel(cx, yt, yb, rx, inner),
         T(cx - rx - 12, (yt + yb) / 2, '4 stages', 'lbs', 'end')]
    x0, w = 980, 240
    s.append(T(x0, 186, 'FRACTION ABSORBED', 'bk'))
    for k, (nm, f_, mm, A, phi, ab) in enumerate(res):
        y = 204 + k * 58
        s.append(f'<rect x="{x0}" y="{y}" width="{w}" height="30" fill="{CARD}" stroke-width="1.6"/>'
                 f'<rect x="{x0}" y="{y}" width="{w * phi:.1f}" height="30" fill="{L if phi > .9 else LL}" stroke-width="2"/>')
        s.append(T(x0 - 10, y + 21, nm, 'lbb', 'end') + T(x0 + w * phi - 8 if phi > .5 else x0 + w * phi + 8, y + 21, f'{phi * 100:.1f} %', 'lbb', 'end' if phi > .5 else 'start'))
    boxes = (tag(664, 476, 'RICH GAS IN', '100 kmol/h, 4 solutes') + tag(870, 122, 'LEAN OIL', f'L/G = {LG:g}', True)
             + table(664, 540, 470, ['', *[r_[0] for r_ in res]],
                     [['m', *[f'{r_[2]:g}' for r_ in res]], ['A = (L/G)/m', *[f'{r_[3]:.3f}' for r_ in res]]],
                     out=['absorbed, kmol/h', *[f'{r_[5]:.2f}' for r_ in res]],
                     cap='Book example: φ = (A⁵ − A)/(A⁵ − 1), N = 4'))
    return spec('ch-mass-u3-L4', 'Absorbing<br>Mixtures', f'One oil, one L/G:<br>only <span class="hl">m</span> decides the catch', ''.join(s), boxes)


# ------------------------------------------------------------------ flash distillation: one drum
def u4_l1():
    F, z, KA, KB = 100, .50, 2.0, .5
    psi = -(z * (KA - 1) + (1 - z) * (KB - 1)) / ((KA - 1) * (KB - 1))
    V = psi * F
    Lq = F - V
    xA = z / (1 + psi * (KA - 1))
    yA = KA * xA
    cx, yt, yb, rx = 880, 180, 420, 66
    lvl = 320
    inner = (f'<rect x="{cx - rx}" y="{lvl}" width="{2 * rx}" height="{yb - lvl + 40}" fill="{L}" stroke="none"/>'
             f'<path d="M{cx - rx} {lvl} H{cx + rx}" stroke-width="1.6"/><path d="M{cx - 50} {lvl + 10} q12 -5 24 0 t24 0M{cx + 6} {lvl + 18} q10 -4 20 0 t20 0" stroke="{LD}" stroke-width="1.6"/>'
             f'<path d="M{cx - rx} {yt + 30} H{cx + rx}" stroke-width="2" stroke-dasharray="5 4"/>')
    for k in range(7):
        inner += f'<circle cx="{cx - 40 + k * 13}" cy="{lvl - 30 - (k % 3) * 22}" r="4" fill="{CARD}" stroke-width="1.4"/>'
    s = [pipe(f'M680 290 H{cx - rx}', lime=True) + chem.valve(760, 290) + flow(700, 290, 'r'),
         pipe(f'M{cx} {yt - 18} V110 H1080') + flow(1000, 110, 'r'),
         pipe(f'M{cx} {yb + 18} V470 H1100', lime=True) + chem.valve(1000, 470) + flow(1050, 470, 'r'),
         vessel(cx, yt, yb, rx, inner),
         T(cx, yt + 22, 'mist pad', 'lbs', 'middle'), T(cx - rx - 10, 270, '', 'lbs', 'end')]
    boxes = (tag(664, 318, 'FEED', f'F = {F} kmol/h<br>z = {z:.2f}', True) + tag(910, 134, 'VAPOUR', f'V = {V:.0f} kmol/h, y = {yA:.3f}')
             + tag(964, 490, 'LIQUID', f'L = {Lq:.0f} kmol/h, x = {xA:.3f}', True)
             + table(978, 222, 258, ['', 'VALUE'],
                     [['Σ zK', f'{z * KA + (1 - z) * KB:.2f} &gt; 1'], ['Σ z/K', f'{z / KA + (1 - z) / KB:.2f} &gt; 1'],
                      ['x<sub>A</sub> = z/(1 + ψ(K−1))', f'{xA:.3f}'], ['y<sub>A</sub> = K x<sub>A</sub>', f'{yA:.3f}']],
                     out=['V/F', f'<span class="hl">{psi:.2f}</span>'], cap='Book example: K<sub>A</sub> = 2.0, K<sub>B</sub> = 0.5'))
    return spec('ch-mass-u4-L1', 'Flash<br>Distillation', f'K = 2 and K = 0.5 split<br>it <span class="hl">50 : 50</span>', ''.join(s), boxes)


# ------------------------------------------------------------------ McCabe-Thiele: the staircase
def u4_l2():
    a, xF, xD, xB, R = 2.5, .40, .95, .05, 2.0
    eq = lambda x: a * x / (1 + (a - 1) * x)
    inv = lambda y: y / (a - (a - 1) * y)
    rect = lambda x: R / (R + 1) * x + xD / (R + 1)
    yF = rect(xF)
    sl = (yF - xB) / (xF - xB)
    strip = lambda x: xB + sl * (x - xB)
    X, Y, ax = plot(720, 74, 400, 400, (0, 1), (0, 1), [0, .2, .4, .6, .8, 1], [0, .2, .4, .6, .8, 1], 'x, liquid mole fraction', 'y, vapour mole fraction',
                    fx=lambda v: f'{v:g}', fy=lambda v: f'{v:g}')
    s = [ax, f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(1)}" y2="{Y(1)}" stroke-width="1.4"/>']
    s.append(poly([(X(t / 100), Y(eq(t / 100))) for t in range(101)], stroke=I, stroke_width=3.4))
    s.append(f'<line x1="{X(xF)}" y1="{Y(yF)}" x2="{X(xD)}" y2="{Y(xD)}" stroke-width="2.4"/><line x1="{X(xB)}" y1="{Y(xB)}" x2="{X(xF)}" y2="{Y(yF)}" stroke-width="2.4"/>')
    s.append(f'<line x1="{X(xF)}" y1="{Y(xF)}" x2="{X(xF)}" y2="{Y(eq(xF)) - 10}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    x, y, n, feed, pts = xD, xD, 0, None, [(X(xD), Y(xD))]
    while True:
        n += 1
        xs = inv(y)
        pts.append((X(xs), Y(y)))
        if xs <= xB:
            break
        if feed is None and xs < xF:
            feed = n
        y = rect(xs) if xs > xF else strip(xs)
        pts.append((X(xs), Y(y)))
    s.append(poly(pts, stroke=L, stroke_width=9) + poly(pts, stroke=I, stroke_width=2.4))
    for v, lab in ((xB, 'x<tspan baseline-shift="sub" font-size="10">B</tspan>'), (xF, 'x<tspan baseline-shift="sub" font-size="10">F</tspan>'), (xD, 'x<tspan baseline-shift="sub" font-size="10">D</tspan>')):
        s.append(dot(X(v), Y(v), 4.5, L) + T(X(v) + 6, Y(v) + 18, lab, 'lbb'))
    s.append(T(X(.62), Y(eq(.62)) - 12, 'equilibrium, α = 2.5', 'lbb', 'end'))
    boxes = (tag(966, 300, 'COUNT', f'<span style="font-size:24px;font-weight:800">{n} stages</span><br>feed on stage {feed}', True)
             + table(664, 530, 470, ['LINE', 'EQUATION'],
                     [['rectifying, R = 2.0', f'y = {R / (R + 1):.4f}x + {xD / (R + 1):.4f}'], ['q-line, saturated liquid', f'x = {xF}']],
                     out=['stripping', f'y = {sl:.4f}x − {sl * xB - xB:.4f}'],
                     cap=f'Book example: {n - 1} ideal trays + the partial reboiler'))
    return spec('ch-mass-u4-L2', 'McCabe-<br>Thiele', f'Step the staircase:<br><span class="hl">{n} stages</span> at R = 2.0', ''.join(s), boxes)


# ------------------------------------------------------------------ multicomponent shortcuts: Fenske, Underwood, Gilliland
def u4_l3():
    F = 100
    z = {'benzene': .40, 'toluene': .35, 'o-xylene': .25}
    al = {'benzene': 2.5, 'toluene': 1.0, 'o-xylene': .45}
    dLK, bLK = .98 * 40, .02 * 40
    bHK, dHK = .98 * 35, .02 * 35
    Nmin = math.log10((dLK / bLK) * (bHK / dHK)) / math.log10(2.5)
    dX = 25 * (dHK / bHK) * .45 ** Nmin / (1 + (dHK / bHK) * .45 ** Nmin)
    Dt, Bt = dLK + dHK + dX, bLK + bHK + 25 - dX
    f = lambda th: sum(al[c] * z[c] / (al[c] - th) for c in z)
    lo, hi = 1.0001, 2.4999
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if f(mid) > 0 else (mid, hi)   # f rises from -inf to +inf between the keys
    th = (lo + hi) / 2
    xd = {'benzene': dLK / Dt, 'toluene': dHK / Dt}
    Rmin = sum(al[c] * xd[c] / (al[c] - th) for c in xd) - 1
    Rr = 1.3 * Rmin
    Xg = (Rr - Rmin) / (Rr + 1)
    Yg = 1 - math.exp((1 + 54.4 * Xg) / (11 + 117.2 * Xg) * (Xg - 1) / math.sqrt(Xg))
    N = (Nmin + Yg) / (1 - Yg)
    cx, yt, yb, rx = 800, 150, 430, 40
    inner = ''.join(f'<line x1="{cx - rx}" y1="{yt + (yb - yt) * k / 20:.1f}" x2="{cx + rx}" y2="{yt + (yb - yt) * k / 20:.1f}" stroke-width="1.6"/>' for k in range(1, 20))
    s = [pipe(f'M{cx} {yt - 14} V92 H930 V112'),
         f'<circle cx="930" cy="134" r="22" fill="{CARD}" stroke-width="3"/><path d="M914 134 q8 -14 16 0 t16 0" stroke-width="2.4"/>',
         pipe('M930 156 V176'), hvessel(900, 1010, 196, 20, f'<rect x="880" y="200" width="160" height="30" fill="{L}" stroke="none"/>'),
         pipe(f'M904 206 H870 V178 H{cx + rx}', lime=True) + flow(880, 178, 'l'),
         pipe('M1016 210 H1110', lime=True) + flow(1060, 210, 'r'),
         pipe(f'M680 290 H{cx - rx}', lime=True) + chem.valve(730, 290) + flow(690, 290, 'r'),
         pipe(f'M{cx} {yb + 14} V474 H1110', lime=True) + flow(1060, 474, 'r'),
         pipe(f'M{cx + rx} 410 H920 V452'), f'<circle cx="920" cy="474" r="20" fill="{CARD}" stroke-width="3"/><path d="M906 474 h28 M920 460 v28" stroke-width="2"/>',
         vessel(cx, yt, yb, rx, inner),
         T(960, 140, 'condenser', 'lbs'), T(964, 498, 'reboiler', 'lbs')]
    boxes = (tag(664, 196, 'FEED', f'{F} kmol/h, B/T/X', True) + tag(1036, 230, 'DISTILLATE', f'D = {Dt:.1f} kmol/h') + tag(1036, 400, 'BOTTOMS', f'B = {Bt:.1f} kmol/h')
             + table(664, 506, 470, ['', 'BOOK WORKING', 'VALUE'],
                     [['Fenske', 'log(49 × 49) ÷ log 2.5', f'N<sub>min</sub> = {Nmin:.2f}'],
                      ['Underwood', f'θ = {th:.3f}', f'R<sub>min</sub> = {Rmin:.2f}'],
                      ['Gilliland', f'R = {Rr:.3f}, Y = {Yg:.3f}', f'N = {N:.1f}']],
                     out=['stages', 'incl. reboiler', f'<span class="hl">{math.ceil(N)}</span>'],
                     cap='Book example: benzene and toluene keys, 98 % each'))
    return spec('ch-mass-u4-L3', 'Multicomponent<br>Shortcuts', f'Fenske, Underwood,<br>Gilliland: <span class="hl">{math.ceil(N)} stages</span>', ''.join(s), boxes, size=70)


# ------------------------------------------------------------------ extraction: one stage on the triangle
def u5_l1():
    F, S, xF = 100, 120, .30
    M = F + S
    xAM, xSM = F * xF / M, S / M
    R_, E_ = (.100, .030), (.1543, .800)
    E = (F * xF - R_[0] * M) / (E_[0] - R_[0])
    Rm = M - E
    rec = E_[0] * E / (F * xF)
    K = E_[0] / R_[0]
    beta = (E_[0] / .0457) / (R_[0] / .870)
    x0, yb, side = 730, 446, 370
    Px = lambda xs, xa: (x0 + xs * side, yb - xa * side)
    s = [f'<path d="M{x0} {yb} H{x0 + side} L{x0} {yb - side}Z" fill="{CARD}" stroke-width="3"/>',
         '<g stroke-width=".8" opacity=".25">' + ''.join(f'<line x1="{x0}" y1="{yb - side * t}" x2="{x0 + side * (1 - t)}" y2="{yb - side * t}"/>'
                                                       f'<line x1="{x0 + side * t}" y1="{yb}" x2="{x0 + side * t}" y2="{yb - side * (1 - t)}"/>' for t in (.2, .4, .6, .8)) + '</g>',
         T(x0 - 8, yb - side + 4, 'A acid', 'lbb', 'end'), T(x0 - 8, yb + 18, 'B water', 'lbb', 'end'),
         T(x0 + side, yb + 40, 'x<tspan baseline-shift="sub" font-size="10">S</tspan>, solvent', 'axl', 'end'),
         T(x0 + 10, yb - side - 10, 'x<tspan baseline-shift="sub" font-size="10">A</tspan>, acid', 'axl')]
    pF, pS, pM, pR, pE = Px(0, xF), Px(1, 0), Px(xSM, xAM), Px(R_[1], R_[0]), Px(E_[1], E_[0])
    s.append(f'<line x1="{pF[0]}" y1="{pF[1]}" x2="{pS[0]}" y2="{pS[1]}" stroke-width="2" stroke-dasharray="8 5"/>')
    s.append(f'<line x1="{pR[0]}" y1="{pR[1]}" x2="{pE[0]}" y2="{pE[1]}" stroke="{L}" stroke-width="10"/><line x1="{pR[0]}" y1="{pR[1]}" x2="{pE[0]}" y2="{pE[1]}" stroke-width="3.4"/>')
    for p, lab, dx, dy, anc in ((pF, 'F', -12, 5, 'end'), (pS, 'S', 0, -14, 'middle'), (pM, 'M', 4, 26, 'middle'), (pR, 'R', -4, -14, 'middle'), (pE, 'E', 8, -12, 'start')):
        s.append(dot(*p, 6, L if lab in 'ER' else CARD) + T(p[0] + dx, p[1] + dy, lab, 'lbb', anc))
    s.append(T(pE[0] - 40, pE[1] - 34, 'tie line', 'lbs', 'middle'))
    boxes = (tag(960, 190, 'FEED + SOLVENT', f'{F} kg at 30 % acid<br>+ {S} kg solvent S')
             + table(664, 512, 470, ['', 'BOOK WORKING', 'VALUE'],
                     [['mixture', f'M = {F} + {S}', f'{M} kg'], ['acid balance', '0.1543E + 0.100R = 30', f'E = {E:.1f}, R = {Rm:.1f} kg'],
                      ['K, selectivity', f'0.1543/0.100', f'{K:.2f}, β = {beta:.1f}']],
                     out=['acid recovered', f'0.1543 × {E:.1f} ÷ 30', f'<span class="hl">{rec * 100:.1f} %</span>'], cap='Book example: one ideal stage, tie line R–E through M'))
    return spec('ch-mass-u5-L1', 'Liquid<br>Extraction', f'One stage pulls<br><span class="hl">{rec * 100:.1f} %</span> of the acid', ''.join(s), boxes)


# ------------------------------------------------------------------ counter-current extraction: three mixer-settlers
def u5_l2():
    Fs, B, Sv, K = 300, 700, 500, 1.5
    X0 = Fs / B
    e = K * Sv / B
    X3 = round(X0 * (e - 1) / (e ** 4 - 1), 4)   # the book carries X3 = 0.0963 forward
    Y1 = round((B / Sv) * (X0 - X3), 4)
    Xs, Ys = [], []
    X = round(Y1 / K, 4)   # the book's stage check, carried at 4 decimals
    Xs.append(X)
    Ys.append(Y1)
    for _ in range(2):
        Yn = round((B / Sv) * (X - X3), 4)
        Ys.append(Yn)
        X = round(Yn / K, 4)
        Xs.append(X)
    rec = (Fs - B * X3) / Fs
    ec = K * (Sv / 3) / B
    rec_x = 1 - 1 / (1 + ec) ** 3
    s = []
    xs = [700, 880, 1060]
    yr, ye = 330, 170
    for k, x in enumerate(xs):
        # mixer (small tank, agitator) feeding a settler (two layers)
        s.append(vessel(x + 24, 236, 286, 22, f'<rect x="{x}" y="240" width="48" height="60" fill="{LL}" stroke="none"/>', shade=False, sw=2.4))
        s.append(f'<path d="M{x + 24} 206 V276 M{x + 12} 274 h24" stroke-width="2.6"/><rect x="{x + 17}" y="196" width="14" height="10" fill="{I}"/>')
        s.append(f'<rect x="{x + 60}" y="234" width="80" height="58" fill="{CARD}" stroke-width="2.6"/><rect x="{x + 60}" y="263" width="80" height="29" fill="{L}" stroke="none"/>'
                 f'<rect x="{x + 60}" y="234" width="80" height="58" stroke-width="2.6"/><path d="M{x + 60} 263 h80" stroke-width="1.4" stroke-dasharray="5 4"/>')
        s.append(f'<path d="M{x + 46} 262 H{x + 60}" stroke-width="3"/>')
        s.append(T(x + 100, 228, f'stage {k + 1}', 'lbs', 'middle'))
    # raffinate runs left to right along the bottom, extract right to left along the top
    s.append(pipe(f'M680 {yr} H1210', lime=True) + flow(686, yr, 'r') + flow(1180, yr, 'r'))
    s.append(pipe(f'M1210 {ye} H680') + flow(1190, ye, 'l') + flow(700, ye, 'l'))
    for k, x in enumerate(xs):
        s.append(f'<path d="M{x + 140} 280 V{yr - 8}" stroke-width="2.4"/><path d="M{x + 140} 244 V{ye + 8}" stroke-width="2.4"/>')
    boxes = (tag(664, 352, 'FEED IN', f'{Fs} kg/h A in {B} kg/h B', True) + tag(1010, 352, 'RAFFINATE OUT', f'X = {X3:.4f}', True)
             + tag(664, 96, 'EXTRACT OUT', f'Y = {Y1:.4f}') + tag(996, 96, 'SOLVENT IN', f'{Sv} kg/h')
             + table(664, 436, 470, ['STAGE', 'EXTRACT Yₙ', 'RAFFINATE Xₙ'],
                     [['1', f'{Ys[0]:.4f}', f'{Xs[0]:.4f}'], ['2', f'{Ys[1]:.4f}', f'{Xs[1]:.4f}']],
                     out=['3', f'{Ys[2]:.4f}', f'<span class="hl">{Xs[2]:.4f}</span>'],
                     cap=f'Book example: same solvent cross-current: {rec_x * 100:.1f} %'))
    return spec('ch-mass-u5-L2', 'Counter-<br>Current<br>Extraction', f'Opposite flows recover<br><span class="hl">{rec * 100:.1f} %</span>, not {rec_x * 100:.0f} %', ''.join(s), boxes, size=80)


# ------------------------------------------------------------------ Shanks leaching: the counter-current battery
def u5_l3():
    Fd, sol, W, r_ = 1000, 250, 600, .6
    Bi = Fd - sol
    Lr = r_ * Bi
    V1 = W + sol - Lr
    E = W / Lr
    def run(N):
        ratio = (E - 1) / (E ** N - 1)
        y1 = sol / (V1 + Lr * ratio)
        return y1, y1 * ratio, V1 * y1 / sol
    y1, y3, rec = run(3)
    Nneed = next(N for N in range(3, 20) if run(N)[2] >= .95)
    s = []
    for k, x in enumerate((710, 850, 990)):
        inner = (f'<rect x="{x - 50}" y="160" width="100" height="160" fill="{LL}" stroke="none"/>'
                 + ''.join(f'<circle cx="{x - 40 + (j % 9) * 10 + (5 if (j // 9) % 2 else 0)}" cy="{200 + (j // 9) * 10}" r="3.6" fill="{G}" stroke="none"/>' for j in range(9 * 11)))
        s.append(vessel(x, 150, 310, 44, inner))
        s.append(f'<path d="M{x - 44} 304 H{x + 44}" stroke-width="3" stroke-dasharray="6 3"/>')
    # liquor flows from tank to tank against the solid (water enters the most washed tank)
    s.append(pipe('M1110 120 H990 V130', lime=True) + flow(1080, 120, 'l'))
    s.append(pipe('M990 336 V362 H920 V124 H850 V136', lime=True) + pipe('M850 336 V380 H780 V124 H710 V136', lime=True))
    s.append(pipe('M710 336 V450', lime=True) + chem.chev(710, 432, 'd') + chem.chev(710, 420, 'd'))
    s.append(chem.chev(920, 200, 'u') + chem.chev(780, 200, 'u'))
    s.append(T(1050, 104, 'fresh water', 'lbs', 'middle') + T(710, 104, 'freshest solid', 'lbs', 'middle') + T(990, 104 - 0, '', 'lbs'))
    s.append(T(760, 676, 'Book example: 1000 kg/h solid, 25 % solute, 600 kg/h water', 'lbs'))
    # recovery against the number of tanks
    Xp, Yp, ax = plot(760, 470, 360, 150, (2, 9), (.7, 1.0), [3, 4, 5, 6, 7, 8], [.7, .8, .9, 1.0], 'ideal stages', 'recovery',
                      fx=lambda v: f'{v:g}', fy=lambda v: f'{v * 100:.0f} %')
    s.append(ax + f'<line x1="760" y1="{Yp(.95):.1f}" x2="1120" y2="{Yp(.95):.1f}" stroke-width="1.6" stroke-dasharray="7 5"/>' + T(1116, Yp(.95) - 6, '95 %', 'lbs', 'end'))
    pts = [(Xp(N), Yp(run(N)[2])) for N in range(3, 9)]
    s.append(poly(pts, stroke=I, stroke_width=3) + ''.join(dot(x, y, 5, L if k in (0, 5) else CARD) for k, (x, y) in enumerate(pts)))
    boxes = (tag(730, 390, 'STRONG LIQUOR', f'{V1:.0f} kg/h at {y1 * 100:.1f} %', True) + tag(1050, 190, 'LOST', f'{Lr * y3:.1f} kg/h<br>in the underflow')
             + tag(1050, 300, 'THREE TANKS', f'recovery <span class="hl">{rec * 100:.1f} %</span>'))
    return spec('ch-mass-u5-L3', 'Shanks<br>Leaching', f'3 tanks: {rec * 100:.1f} %.<br>95 % needs <span class="hl">{Nneed} tanks</span>', ''.join(s), boxes)


# ------------------------------------------------------------------ adsorption: the breakthrough curve
def u6_l1():
    H, W, Q, C0 = .60, 1500, 2, 80
    t = [0, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110]
    c = [0, .01, .05, .15, .35, .60, .80, .92, .97, .99, 1.00]
    tb = 30
    area = lambda upto: sum((t[k + 1] - t[k]) * ((1 - c[k]) + (1 - c[k + 1])) / 2 for k in range(len(t) - 1) if t[k + 1] <= upto)
    ab, ts = area(tb), area(999)
    qb, qs = C0 * Q * ab / W, C0 * Q * ts / W
    LUB = H * (1 - tb / ts)
    tb2 = 2 * ts * (1.2 - LUB) / 1.2
    cx, yt, yb, rx = 740, 150, 440, 40
    zf = yt + (yb - yt) * tb / ts
    inner = (f'<rect x="{cx - rx}" y="{yt - 20}" width="{2 * rx}" height="{zf - yt + 20:.1f}" fill="{L}" stroke="none"/>'
             f'<defs><linearGradient id="mtz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{L}"/><stop offset="1" stop-color="{SH}"/></linearGradient></defs>'
             f'<rect x="{cx - rx}" y="{zf:.1f}" width="{2 * rx}" height="{(yb - yt) * LUB / H:.1f}" fill="url(#mtz)" stroke="none"/>'
             + ''.join(f'<circle cx="{cx - 32 + (j % 7) * 10.5 + (5 if (j // 7) % 2 else 0)}" cy="{yt + 6 + (j // 7) * 11}" r="3" fill="none" stroke-width="1" opacity=".5"/>' for j in range(7 * 27)))
    s = [pipe(f'M680 110 H{cx} V{yt - 14}', lime=True) + flow(700, 110, 'r'),
         pipe(f'M{cx} {yb + 14} V480 H690') + flow(720, 480, 'l'),
         vessel(cx, yt, yb, rx, inner),
         dimv(cx - rx - 22, yt, yb, '', 'l'), T(cx - rx - 30, (yt + yb) / 2 + 5, '0.60 m', 'lbb', 'end'),
         T(cx + rx + 10, zf - 6, 'used', 'lbs'), T(cx + rx + 10, zf + 16, 'zone', 'lbs')]
    X, Y, ax = plot(870, 190, 360, 230, (0, 110), (0, 1), [0, 30, 60, 90], [0, .5, 1], 't, min', 'C/C₀', fx=lambda v: f'{v:g}', fy=lambda v: f'{v:g}')
    s.append(ax)
    pts = [(X(a), Y(b)) for a, b in zip(t, c)]
    s.append(f'<path d="M{X(0)} {Y(1)} ' + ' '.join(f'L{x:.1f} {y:.1f}' for x, y in pts) + f' L{X(110)} {Y(1)}Z" fill="{LL}" stroke="none"/>')
    s.append(poly(pts, stroke=I, stroke_width=3.4) + ''.join(dot(x, y, 3.5) for x, y in pts))
    s.append(f'<line x1="{X(tb)}" y1="{Y(1)}" x2="{X(tb)}" y2="{Y(0)}" stroke-width="2" stroke-dasharray="6 4"/>' + dot(X(tb), Y(.05), 6, L))
    s.append(f'<line x1="{X(ts)}" y1="{Y(1)}" x2="{X(ts)}" y2="{Y(0)}" stroke-width="1.4" stroke-dasharray="3 4"/>')
    s.append(T(X(tb) - 6, Y(.62), 'break', 'lbb', 'end') + T(X(tb) - 6, Y(.62) + 18, f'{tb} min', 'lbb', 'end') + T(X(ts) + 6, Y(.9), f't<tspan baseline-shift="sub" font-size="10">s</tspan> = {ts:.2f}', 'lbs'))
    boxes = (tag(664, 60, 'DYE WATER IN', f'{Q} L/min at {C0} mg/L', True)
             + table(664, 520, 470, ['', 'BOOK WORKING', 'VALUE'],
                     [['loading at break', f'80 × 2 × {ab:.1f} ÷ 1500', f'{qb:.2f} mg/g'], ['saturation loading', f'80 × 2 × {ts:.2f} ÷ 1500', f'{qs:.2f} mg/g'],
                      ['unused bed, LUB', f'0.60 × (1 − 30/{ts:.2f})', f'{LUB:.2f} m']],
                     out=['1.2 m bed breaks', f'{2 * ts:.1f} × (1.2 − {LUB:.2f}) ÷ 1.2', f'<span class="hl">{tb2:.1f} min</span>'],
                     cap='Book example: 1500 g carbon, break point at C/C₀ = 0.05'))
    return spec('ch-mass-u6-L1', 'Adsorption<br>Beds', f'Double the bed: break at<br><span class="hl">{tb2:.0f} min</span>, not {tb}', ''.join(s), boxes)


# ------------------------------------------------------------------ ion exchange: the water softener
def u6_l2():
    Q, h, hard, cap, salt = 500, 8, 4.0, 1.0, 150
    eq = Q * h * hard / 1000
    Vr = eq / cap
    NaCl = salt * Vr / 1000
    stoich = eq * 58.44
    cx, yt, yb, rx = 820, 150, 400, 62
    import random
    rnd = random.Random(5)
    beads = ''.join(f'<circle cx="{cx - rx + 4 + rnd.uniform(0, 2 * rx - 8):.1f}" cy="{rnd.uniform(yt + 40, yb + 10):.1f}" r="{rnd.uniform(3.5, 6):.1f}" '
                    f'fill="{L if rnd.random() < .35 else CARD}" stroke-width="1.1"/>' for _ in range(260))
    inner = f'<rect x="{cx - rx}" y="{yt + 36}" width="{2 * rx}" height="{yb - yt}" fill="{LL}" stroke="none"/>' + beads
    s = [pipe(f'M680 110 H{cx} V{yt - 16}') + chem.valve(740, 110) + flow(690, 110, 'r'),
         pipe(f'M{cx} {yb + 18} V452 H1000', lime=True) + chem.valve(940, 452) + flow(980, 452, 'r'),
         vessel(cx, yt, yb, rx, inner),
         f'<path d="M{cx - rx} {yt + 36} H{cx + rx}" stroke-width="1.6" stroke-dasharray="6 4"/>',
         T(cx, yt + 24, 'freeboard', 'lbs', 'middle')]
    # brine tank with salt
    bx = 1040
    s.append(pipe(f'M{bx} 250 V210 H{cx + rx + 2}', w=12) + chem.valve(950, 210))
    s.append(vessel(bx, 250, 370, 46, f'<rect x="{bx - 46}" y="290" width="92" height="100" fill="{CARD}" stroke="none"/>'
                    + ''.join(f'<rect x="{bx - 40 + (j % 8) * 10}" y="{334 + (j // 8) * 9}" width="7" height="7" fill="{G}" stroke="none"/>' for j in range(32))))
    s.append(T(bx + 56, 300, 'brine', 'lbb') + T(bx + 56, 318, '150 g NaCl', 'lbs') + T(bx + 56, 334, 'per L resin', 'lbs'))
    boxes = (tag(664, 44, 'HARD WATER', f'{Q} L/h, {hard} meq/L Ca²⁺') + tag(1020, 424, 'SOFT WATER', f'{h} h run', True)
             + table(664, 500, 470, ['', 'VALUE'],
                     [['exchanged', f'{Q} × {h} × {hard} = {eq:g} eq'], ['NaCl, 150 g/L', f'{NaCl:.1f} kg'], ['stoichiometric', f'{stoich:.0f} g']],
                     out=['resin volume', f'<span class="hl">{Vr:g} L</span>'], cap=f'Book example: salt used {NaCl * 1000 / stoich:.2f} × stoichiometric'))
    return spec('ch-mass-u6-L2', 'Ion<br>Exchange', f'{eq:g} eq of hardness needs<br><span class="hl">{Vr:g} L</span> of resin', ''.join(s), boxes)


# ------------------------------------------------------------------ crystallizers: the cooling crystallizer
def u6_l3():
    F, xs, T1, T2, sol, cp, Hc = 1000, .30, 50, 20, .20, 3.8, 120
    solute, water = F * xs, F * (1 - xs)
    P = solute - water * sol
    Qs = F * cp * (T1 - T2)
    Qc = P * Hc
    Q = Qs + Qc
    mw = Q / (4.18 * 10)
    d1, d2 = T1 - 25, T2 - 15
    lm = (d1 - d2) / math.log(d1 / d2)
    A = Q / 3600 / (.5 * lm)
    cx, yt, yb, rx = 900, 200, 400, 96
    import random
    rnd = random.Random(9)
    xt = ''.join(f'<path d="M{x:.0f} {y:.0f} l5 -7 l5 7 l-5 7z" fill="{CARD}" stroke-width="1.2"/>' for x, y in
                 ((cx - rx + 12 + rnd.uniform(0, 2 * rx - 30), rnd.uniform(yt + 70, yb + 10)) for _ in range(46)))
    inner = f'<rect x="{cx - rx}" y="{yt + 40}" width="{2 * rx}" height="{yb - yt}" fill="{L}" stroke="none"/>' + xt
    s = [vessel(cx, yt - 10, yb + 10, rx + 16, '', fill=CARD, shade=False, sw=2.6),
         vessel(cx, yt, yb, rx, inner),
         f'<path d="M{cx - rx} {yt + 40} H{cx + rx}" stroke-width="1.6"/>',
         f'<line x1="{cx}" y1="{yt - 60}" x2="{cx}" y2="{yb - 30}" stroke-width="5"/><path d="M{cx} {yb - 34} l-46 -12 l-2 14 z M{cx} {yb - 34} l46 8 l-2 14z" fill="{I}"/>',
         f'<rect x="{cx - 24}" y="{yt - 116}" width="48" height="52" rx="6" fill="{CARD}" stroke-width="3"/><rect x="{cx - 32}" y="{yt - 64}" width="64" height="10" fill="{I}"/>',
         pipe(f'M680 {yt + 10} H{cx - rx - 16}', lime=True) + chem.valve(740, yt + 10) + flow(690, yt + 10, 'r'),
         pipe(f'M{cx} {yb + 26} V470 H1110', lime=True) + flow(1060, 470, 'r'),
         pipe(f'M1110 {yb - 20} H{cx + rx + 16}') + flow(1090, yb - 20, 'l'),
         pipe(f'M{cx + rx + 16} {yt + 20} H1110') + flow(1060, yt + 20, 'r'),
         T(cx - rx - 22, yt + 120, 'jacket', 'lbs', 'end')]
    boxes = (tag(664, 118, 'FEED', f'{F} kg/h<br>30 %, {T1} °C', True) + tag(1000, 290, 'COOLING WATER', '15 → 25 °C')
             + tag(950, 490, 'SLURRY OUT', f'{T2} °C', True)
             + table(664, 548, 470, ['CRYSTALS', 'HEAT', 'WATER', 'ΔT<sub>lm</sub>', 'AREA'],
                     [[f'{solute:.0f} − {water * sol:.0f}', f'{Qs / 1000:g}k + {Qc / 1000:g}k', '÷ 41.8', '25 / 5 K', 'Q/UΔT']],
                     out=[f'<span class="hl">{P:.0f} kg/h</span>', f'{Q / 3600:.1f} kW', f'{mw:.0f} kg/h', f'{lm:.2f} K', f'{A:.2f} m²'],
                     cap='Book example: solubility 20 g per 100 g water at 20 °C'))
    return spec('ch-mass-u6-L3', 'Cooling<br>Crystallizers', f'Cool 50 → 20 °C:<br><span class="hl">{P:.0f} kg/h</span> of crystals', ''.join(s), boxes, size=84)


# ------------------------------------------------------------------ humidity: the psychrometric chart
def u7_l1():
    P = 101.3
    ps = lambda Tc: .61094 * math.exp(17.625 * Tc / (Tc + 243.04))
    Ys = lambda Tc, rh=1: .622 * rh * ps(Tc) / (P - rh * ps(Tc))
    T0, RH = 40, .20
    pA = round(RH * 7.38, 2)   # the book carries 1.48 kPa
    Y = .622 * pA / (P - pA)
    lo, hi = 0, 40
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ps(mid) < pA else (lo, mid)
    Td = (lo + hi) / 2
    cs = 1.005 + 1.88 * Y
    H = cs * T0 + Y * 2500
    Tw = 22
    X, Yp, ax = plot(700, 110, 380, 330, (0, 45), (0, .03), [0, 10, 20, 30, 40], [0, .01, .02, .03], 'dry-bulb temperature, °C', 'Y, kg/kg dry air',
                     fx=lambda v: f'{v:g}', fy=lambda v: f'{v:g}')
    s = [ax]
    sat = [(X(t / 2), Yp(Ys(t / 2))) for t in range(0, 91) if Ys(t / 2) <= .03]
    s.append(f'<path d="M{X(0)} {Yp(0)} ' + ' '.join(f'L{a:.1f} {b:.1f}' for a, b in sat) + f' L{X(0)} {Yp(.03)}Z" fill="{I}" opacity=".07" stroke="none"/>')
    s.append(poly(sat, stroke=I, stroke_width=3.6) + T(sat[-1][0] - 6, sat[-1][1] + 18, '100 %', 'lbb', 'end'))
    rh20 = [(X(t / 2), Yp(Ys(t / 2, RH))) for t in range(0, 91)]
    s.append(poly(rh20, stroke=G, stroke_width=2, stroke_dasharray='7 5') + T(X(30), Yp(Ys(30, RH)) + 20, 'RH 20 %', 'lbs', 'middle'))
    s.append(f'<line x1="{X(T0)}" y1="{Yp(Y)}" x2="{X(Td)}" y2="{Yp(Y)}" stroke="{L}" stroke-width="9"/><line x1="{X(T0)}" y1="{Yp(Y)}" x2="{X(Td)}" y2="{Yp(Y)}" stroke-width="3"/>')
    s.append(f'<line x1="{X(T0)}" y1="{Yp(Y)}" x2="{X(Tw)}" y2="{Yp(Ys(Tw))}" stroke-width="2.4" stroke-dasharray="8 5"/>')
    s.append(dot(X(T0), Yp(Y), 7, L) + dot(X(Td), Yp(Y), 6, CARD) + dot(X(Tw), Yp(Ys(Tw)), 5, CARD))
    s.append(f'<line x1="{X(Td)}" y1="{Yp(Y)}" x2="{X(Td)}" y2="{Yp(0)}" stroke-width="1.4" stroke-dasharray="4 4"/>')
    s.append(T(X(T0) + 6, Yp(Y) - 14, '40 °C, 20 %', 'lbb') + T(X(Td) + 10, Yp(Y) + 26, f'dew point {Td:.1f} °C', 'lbb')
             + T(X(Tw) + 10, Yp(Ys(Tw)) - 6, f'wet bulb ≈ {Tw} °C', 'lbs'))
    boxes = table(664, 500, 470, ['QUANTITY', 'BOOK WORKING', 'VALUE'],
                  [['partial pressure', '0.20 × 7.38 kPa', f'{pA:.2f} kPa'], ['humidity Y', f'0.622 × 1.48 ÷ (101.3 − 1.48)', f'{Y:.5f}'],
                   ['enthalpy', f'{cs:.3f} × 40 + {Y:.5f} × 2500', f'{H:.1f} kJ/kg']],
                  out=['dew point', 'saturation T at 1.48 kPa', f'<span class="hl">{Td:.1f} °C</span>'],
                  cap='Book example: air at 40 °C, 20 % relative humidity, 101.3 kPa')
    return spec('ch-mass-u7-L1', 'Humidity<br>and the Chart', f'Cool this air below<br><span class="hl">{Td:.1f} °C</span> and it condenses', ''.join(s), boxes, size=84)


# ------------------------------------------------------------------ cooling towers: heat load and evaporation
def u7_l2():
    Lw, cp, Th, Tc, G, h1, Y1, Y2 = 1.0, 4.187, 40, 30, .9, 72.2, .0189, .031
    Q = Lw * cp * (Th - Tc)
    h2 = h1 + Q / G
    hm = h1 + Q / G / 2
    dfs = [99.7 - h1, 129.0 - hm, 166.9 - h2]
    KaV = cp * (Th - Tc) / 6 * (1 / dfs[0] + 4 / dfs[1] + 1 / dfs[2])
    Ev = G * (Y2 - Y1)
    x0, x1, yt, yb = 770, 1010, 150, 420
    s = [f'<path d="M{x0} {yb} L{x0 + 20} {yt} H{x1 - 20} L{x1} {yb}Z" fill="{SH}" stroke="none"/>']
    cid = uid('ct')
    s.append(f'<defs><clipPath id="{cid}"><path d="M{x0} {yb} L{x0 + 20} {yt} H{x1 - 20} L{x1} {yb}Z"/></clipPath></defs>')
    s.append(f'<g clip-path="url(#{cid})"><rect x="{x0}" y="230" width="{x1 - x0}" height="110" fill="{CARD}"/>'
             + ''.join(f'<path d="M{x0 + k * 16} 230 l16 110" stroke-width="1.2"/><path d="M{x0 + k * 16 + 16} 230 l-16 110" stroke-width="1.2"/>' for k in range(16)) + '</g>')
    s.append(chem.engrave(cid, x0 + 150, x1, yt, yb, op=.4))
    s.append(f'<path d="M{x0} {yb} L{x0 + 20} {yt} H{x1 - 20} L{x1} {yb}" stroke-width="3"/><path d="M{x0 - 10} {yb} H{x1 + 10}" stroke-width="3"/>')
    s.append(f'<rect x="{x0 + 6}" y="{yb - 10}" width="{x1 - x0 - 12}" height="34" fill="{L}" stroke-width="2.4"/>')
    for k in range(4):
        s.append(f'<path d="M{x0 + 4} {356 + k * 13} l-14 6 M{x1 - 4} {356 + k * 13} l14 6" stroke-width="2"/>')
    # fan stack
    cxs = (x0 + x1) / 2
    s.append(f'<path d="M{cxs - 60} {yt} L{cxs - 50} {yt - 70} H{cxs + 50} L{cxs + 60} {yt}" fill="{CARD}" stroke-width="3"/>'
             f'<path d="M{cxs - 46} {yt - 40} H{cxs + 46}" stroke-width="5"/><circle cx="{cxs}" cy="{yt - 40}" r="6" fill="{I}"/>')
    for k in range(3):
        s.append(f'<path d="M{cxs - 30 + k * 30} {yt - 76} q6 -7 0 -14 q-6 -7 0 -14" stroke-width="1.6" opacity=".6"/>')
    s.append(f'<path d="M{x0 + 30} 214 H{x1 - 30}" stroke-width="3"/>' + ''.join(f'<path d="M{x0 + 44 + k * 30} 214 v8" stroke="{LD}" stroke-width="3"/>' for k in range(6)))
    s.append(pipe(f'M1110 214 H{x1 - 24}', lime=True) + flow(1080, 214, 'l'))
    s.append(pipe(f'M{x1 - 6} {yb + 10} H1110', lime=True) + flow(1070, yb + 10, 'r'))
    s.append(f'<path d="M680 380 H{x0 - 14}" stroke-width="2.4"/>' + flow(700, 380, 'r'))
    s.append(T(cxs, 290, 'fill', 'lbb', 'middle') + T(cxs, yb + 13, 'cold basin', 'lbs', 'middle'))
    boxes = (tag(1034, 150, 'HOT WATER', f'{Lw:g} kg/s at {Th} °C', True) + tag(1034, 440 - 0, 'COLD WATER', f'{Tc} °C', True)
             + tag(664, 456, 'AIR IN', f'{G} kg/s, h = {h1}') + tag(664, 96, 'AIR OUT', f'h = {h2:.1f} kJ/kg')
             + table(664, 520, 470, ['', 'BOOK WORKING', 'VALUE'],
                     [['heat load', '1.0 × 4.187 × (40 − 30)', f'{Q:.2f} kW'], ['tower characteristic', 'Simpson on 1/(h* − h)', f'KaV/L = {KaV:.2f}']],
                     out=['evaporation', f'0.9 × ({Y2} − {Y1})', f'<span class="hl">{Ev:.4f} kg/s</span>'],
                     cap=f'Book example: about 40 kg/h, {Ev / Lw * 100:.1f} % of the circulating water'))
    return spec('ch-mass-u7-L2', 'Cooling<br>Towers', f'Cool 1 kg/s by 10 K,<br>lose only <span class="hl">{Ev / Lw * 100:.1f} %</span>', ''.join(s), boxes)


# ------------------------------------------------------------------ rotary dryer design
def u7_l3():
    Fw, w1, w2, Y1, Y2, Gs, LD_ = 1000, .25, .02, .010, .035, 2.0, 6
    S = Fw * (1 - w1)
    W1 = Fw * w1
    Pp = S / (1 - w2)
    W2 = Pp - S
    Wv = W1 - W2
    ma = Wv / (Y2 - Y1)
    A = ma / 3600 / Gs
    D = math.sqrt(4 * A / math.pi)
    Dd = round(D, 1)
    Ls = LD_ * Dd
    # inclined drum
    x0, y0, x1, y1, h = 720, 230, 1110, 300, 92
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    ln = math.hypot(x1 - x0, y1 - y0)
    inner = ''.join(f'<path d="M{24 + k * 38} {h - 12} l10 -24 l12 0" stroke-width="1.6" opacity=".6"/>' for k in range(10))
    inner += ''.join(f'<circle cx="{30 + k * 23 + (k % 3) * 4}" cy="{h - 10 - (k % 2) * 7}" r="3.5" fill="{G}" stroke="none"/>' for k in range(17))
    drum = (f'<g transform="translate({x0} {y0}) rotate({ang:.2f})">'
            f'<rect x="0" y="0" width="{ln:.1f}" height="{h}" fill="{SH}" stroke="none"/>'
            f'<g stroke="{I}" stroke-width="1" opacity=".4">' + ''.join(f'<line x1="0" y1="{h * (1 - (1 - k / 12) ** 1.8):.1f}" x2="{ln:.1f}" y2="{h * (1 - (1 - k / 12) ** 1.8):.1f}"/>' for k in range(1, 13)) + '</g>'
            + inner + f'<rect x="0" y="0" width="{ln:.1f}" height="{h}" stroke-width="3"/>'
            + ''.join(f'<rect x="{p}" y="-8" width="22" height="{h + 16}" fill="{I}"/>' for p in (80, ln - 110))
            + f'<rect x="{ln * .5 - 18:.1f}" y="-12" width="36" height="{h + 24}" fill="{L}" stroke-width="2.4"/>'
            '</g>')
    s = [drum]
    for p in (80, ln - 110):
        px, py = x0 + (p + 11) * math.cos(math.radians(ang)), y0 + (p + 11) * math.sin(math.radians(ang))
        s.append(f'<circle cx="{px - 18:.1f}" cy="{py + h + 22:.1f}" r="12" fill="{CARD}" stroke-width="2.4"/><circle cx="{px + 18:.1f}" cy="{py + h + 22:.1f}" r="12" fill="{CARD}" stroke-width="2.4"/>'
                 f'<path d="M{px - 34:.1f} {py + h + 36:.1f} H{px + 34:.1f}" stroke-width="3"/>')
    s.append(f'<path d="M690 118 H770 L752 150 H708Z" fill="{L}" stroke-width="2.6"/><path d="M730 150 V{y0 + 20}" stroke-width="10"/>' + chem.chev(730, 196, 'd'))
    s.append(pipe(f'M1110 {y1 + 46} H1210') + flow(1200, y1 + 46, 'l'))
    s.append(pipe(f'M{x0} {y0 + 30} H680') + flow(696, y0 + 30, 'l'))
    s.append(f'<path d="M1100 {y1 + h - 4} V{y1 + h + 60}" stroke-width="10"/>' + chem.chev(1100, y1 + h + 50, 'd'))
    s.append(dimh(x0 + 40, x1 - 30, 182, f'L = {Ls:.1f} m'))
    boxes = (tag(790, 96, 'WET SOLID', f'{Fw} kg/h, 25 % water', True) + tag(1018, 470, 'DRY PRODUCT', f'{Pp:.1f} kg/h, 2 %', True)
             + tag(1116, 276, 'HOT AIR IN', f'Y = {Y1:.3f}') + tag(664, 290, 'AIR OUT', f'Y = {Y2}')
             + table(664, 520, 470, ['STEP', 'BOOK WORKING', 'VALUE'],
                     [['water evaporated', f'{W1:.0f} − {W2:.1f}', f'{Wv:.1f} kg/h'], ['dry air', f'{Wv:.1f} ÷ (0.035 − 0.010)', f'{ma:.0f} kg/h'],
                      ['shell area', f'{ma / 3600:.3f} ÷ {Gs}', f'{A:.3f} m²']],
                     out=['diameter, length', f'√(4A/π) = {D:.3f}; L/D = 6', f'<span class="hl">{Dd} m × {Ls:.1f} m</span>'],
                     cap='Book example: air mass velocity 2.0 kg/(m²·s)'))
    return spec('ch-mass-u7-L3', 'Rotary<br>Dryers', f'Dry 1000 kg/h in a<br><span class="hl">{Dd} m × {Ls:.1f} m</span> shell', ''.join(s), boxes)


def specs():
    return [f() for f in (u1_l1, u1_l2, u1_l3, u2_l1, u2_l2, u2_l3, u3_l1, u3_l2, u3_l3, u3_l4, u4_l1, u4_l2, u4_l3,
                          u5_l1, u5_l2, u5_l3, u6_l1, u6_l2, u6_l3, u7_l1, u7_l2, u7_l3)]
