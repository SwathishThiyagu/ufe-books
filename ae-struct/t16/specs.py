"""t16 thumbnails for Aircraft Structures (ae-struct), aero look (red-planet blueprint, t16_looks.aero).
One spec per lesson, each drawn from that lesson's own book worked example (books/aero/ae-struct/ae-struct-u<N>.html).
Every number on a drawing or in a calc box is computed here from the example's givens.
Build: python3 t16_split.py build specs.py <out dir>"""
import json, math, os, sys

_here = os.path.dirname(os.path.abspath(__file__))
for _p in (os.environ.get('T16_TOOL', ''), os.path.join(_here, '..', 'tool'), _here):
    if _p and os.path.exists(os.path.join(_p, 't16_looks.py')) and _p not in sys.path:
        sys.path.insert(0, _p)
from t16_looks import aero, arrowhead

LN, ACC, ACC2, BG = aero.LN, aero.ACC, aero.ACC2, aero.BG
SUBJECT = 'AIRCRAFT STRUCTURES'
PI = math.pi
HOOKS = json.load(open(os.path.join(_here, '..', 'thumbs.json'), encoding='utf-8'))['lessons']


# ---------------------------------------------------------------- number text
def n(v, nd=4):
    """up to nd significant digits, thin space thousands, true minus"""
    if v == 0:
        return '0'
    s = f'{v:.{nd}g}'
    if 'e' in s:
        s = f'{v:.{max(nd - 1 - int(math.floor(math.log10(abs(v)))), 0)}f}'
    if '.' not in s and abs(v) >= 10000:
        s = f'{int(round(v)):,}'.replace(',', ' ')
    return s.replace('-', '−')


def f(v, d=1):
    s = f'{v:,.{d}f}'.replace(',', ' ')
    return s.replace('-', '−')


def sub(a, b):
    return f'{a}<tspan baseline-shift="sub" font-size="72%">{b}</tspan>'


def sup(a, b):
    return f'{a}<tspan baseline-shift="super" font-size="72%">{b}</tspan>'


# ---------------------------------------------------------------- drawing helpers (page coordinates)
def T(x, y, s, cls='lbl', anc='start', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anc}"{extra}>{s}</text>'


def L(x0, y0, x1, y1, w=1.6, col=None, dash=None, op=None):
    a = f' stroke="{col}"' if col else ''
    a += f' stroke-dasharray="{dash}"' if dash else ''
    a += f' stroke-opacity="{op}"' if op is not None else ''
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke-width="{w}"{a}/>'


def PL(pts, w=1.6, col=None, fill='none', fo=None, dash=None, close=False, op=None):
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + ('Z' if close else '')
    a = f' stroke="{col}"' if col else ''
    a += f' fill="{fill}"' + (f' fill-opacity="{fo}"' if fo is not None else '')
    a += f' stroke-dasharray="{dash}"' if dash else ''
    a += f' stroke-opacity="{op}"' if op is not None else ''
    return f'<path d="{d}" stroke-width="{w}"{a}/>'


def head(x, y, ang, col=LN, s=9):
    """filled arrowhead, tip at (x, y), pointing along angle ang (radians, page coordinates)"""
    c, sn = math.cos(ang), math.sin(ang)
    bx, by = x - s * c, y - s * sn
    px, py = -sn * s * .45, c * s * .45
    return f'<polygon points="{x:.1f},{y:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{col}" stroke="none"/>'


def AR(x0, y0, x1, y1, col=LN, w=1.6, s=9, both=False):
    a = math.atan2(y1 - y0, x1 - x0)
    o = L(x0, y0, x1 - s * .6 * math.cos(a), y1 - s * .6 * math.sin(a), w, col) + head(x1, y1, a, col, s)
    if both:
        o += head(x0, y0, a + PI, col, s)
    return o


def dimh(x0, x1, y, text, ext=None, above=True, col=LN, cls='dimt'):
    e = ''
    if ext is not None:
        e = L(x0, ext, x0, y + (6 if ext < y else -6), 1, col, op=.7) + L(x1, ext, x1, y + (6 if ext < y else -6), 1, col, op=.7)
    return (e + L(x0, y, x1, y, 1, col, op=.85) + head(x0, y, PI, col, 8) + head(x1, y, 0, col, 8)
            + T((x0 + x1) / 2, y - 7 if above else y + 17, text, cls, 'middle'))


def dimv(x, y0, y1, text, ext=None, side='left', col=LN, cls='dimt'):
    e = ''
    if ext is not None:
        e = L(ext, y0, x + (6 if ext < x else -6), y0, 1, col, op=.7) + L(ext, y1, x + (6 if ext < x else -6), y1, 1, col, op=.7)
    tx = x - 8 if side == 'left' else x + 8
    return (e + L(x, y0, x, y1, 1, col, op=.85) + head(x, y0, -PI / 2, col, 8) + head(x, y1, PI / 2, col, 8)
            + T(tx, (y0 + y1) / 2 + 5, text, cls, 'end' if side == 'left' else 'start'))


def hatch_wall(x, y0, y1, side='left', step=10):
    """a fixed support: a vertical line with hatching behind it"""
    s = L(x, y0, x, y1, 2.4)
    d = -1 if side == 'left' else 1
    for yy in range(int(y0) + 4, int(y1), step):
        s += L(x, yy, x + d * 10, yy + 10, 1, op=.7)
    return s


def pin(x, y, r=11):
    """pin support: triangle under (x, y) with a ground line"""
    return (PL([(x, y), (x - r, y + r * 1.5), (x + r, y + r * 1.5)], 1.6, close=True, fill=BG, fo=.6)
            + L(x - r - 6, y + r * 1.5, x + r + 6, y + r * 1.5, 1.6) + f'<circle cx="{x}" cy="{y}" r="3" fill="{LN}" stroke="none"/>')


def roller(x, y, r=11):
    return (PL([(x, y), (x - r, y + r * 1.3), (x + r, y + r * 1.3)], 1.6, close=True, fill=BG, fo=.6)
            + f'<circle cx="{x - 5}" cy="{y + r * 1.3 + 4}" r="3.5"/><circle cx="{x + 5}" cy="{y + r * 1.3 + 4}" r="3.5"/>'
            + L(x - r - 6, y + r * 1.3 + 8, x + r + 6, y + r * 1.3 + 8, 1.6))


def udl(x0, x1, y, text=None, nar=8, h=26, col=ACC2):
    """uniform load: arrows pointing down onto y"""
    s = L(x0, y - h, x1, y - h, 1.4, col)
    for i in range(nar + 1):
        x = x0 + (x1 - x0) * i / nar
        s += AR(x, y - h, x, y - 2, col, 1.2, 7)
    if text:
        s += T((x0 + x1) / 2, y - h - 8, text, 'lbl', 'middle')
    return s


def frame(x0, y0, x1, y1, title, subt=None, anc='end'):
    tx = x1 - 8 if anc == 'end' else x0 + 8
    s = PL([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 1, close=True, dash='4 4', op=.45)
    s += T(tx, y0 + 20, title, 'det', anc)
    if subt:
        s += T(tx, y0 + 36, subt, 'lbl2', anc)
    return s


def axes(x0, y0, w, h, xl, yl, ox=None):
    """plot axes: origin (x0, y0) bottom-left in page coordinates; ox moves the x axis up"""
    oy = y0 if ox is None else ox
    return (AR(x0, oy, x0 + w + 10, oy, LN, 1.2, 8) + AR(x0, y0, x0, y0 - h - 10, LN, 1.2, 8)
            + T(x0 + w + 8, oy + 18, xl, 'lbl2', 'end') + T(x0 + 6, y0 - h - 4, yl, 'lbl2'))


def dot(x, y, col=ACC, r=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="none"/>'


def calc(left, top, width, lines, title='BOOK EXAMPLE'):
    """the calc box: lines are (class, html) pairs; class '' = plain"""
    body = ''.join(f'<div class="{c}">{h}</div>' if c else f'<div>{h}</div>' for c, h in lines)
    return f'<div class="calc" style="left:{left}px;top:{top}px;width:{width}px"><div class="ct">{title}</div>{body}</div>'


def spec(key, title, takeaway, s, boxes, page, css=''):
    return dict(key=key, dept='aero', subject=SUBJECT, title=title, question=HOOKS[key]['hook'], takeaway=takeaway,
                drawing=aero.lines(''.join(s)), boxes=boxes, page_title=f'{page}: Aircraft Structures', css=css)


# ================================================================ unit 1
def u1L1():
    """spar root: caps as a couple, web in shear"""
    M, V, h, t, sig = 288e3, 72e3, .40, .003, 400e6
    F = M / h; A = F / sig * 1e6; tau = V / (h * t) / 1e6
    s = []
    x0, x1, yt, yb = 770, 1110, 180, 340
    s.append(PL([(x0, yt), (x1, yt), (x1, yb), (x0, yb)], 1.4, fill=ACC, fo=.12, close=True))
    for x in range(840, 1100, 62):
        s.append(L(x, yt + 4, x, yb - 4, 1, op=.55))
    s.append(L(x0, yt, x1, yt, 7) + L(x0, yb, x1, yb, 7))
    s.append(L(x0, yt - 22, x0, yb + 22, 1.2, ACC2, '10 4 2 4'))
    s.append(T(x0 + 6, yt - 26, 'A', 'cut') + T(x0 + 6, yb + 38, 'A', 'cut'))
    s.append(AR(680, yt, x0 - 6, yt, ACC, 3.2, 14) + T(676, yt - 14, f'{n(F / 1e3)} kN', 'lift') + T(676, yt + 26, 'compression', 'lbl2'))
    s.append(AR(x0 - 6, yb, 680, yb, ACC, 3.2, 14) + T(676, yb - 14, f'{n(F / 1e3)} kN', 'lift') + T(676, yb + 26, 'tension', 'lbl2'))
    s.append(AR(x0 + 22, 222, x0 + 22, 300, ACC2, 2.4, 11) + T(x0 + 32, 268, f'V = {n(V / 1e3)} kN', 'lbl'))
    s.append(dimv(1150, yt, yb, f'h = {h:.2f} m', ext=x1 + 4, side='right'))
    for x in range(830, 1100, 40):
        s.append(AR(x, 432, x, yb + 12, ACC2, 1.2, 7))
    s.append(T(960, 456, 'lift on the spar', 'lbl2', 'middle'))
    s.append(aero.leader(960, yt - 3, [(940, 120), (880, 120)], 800, 113, 'SPAR CAP'))
    s.append(aero.leader(1020, 260, [(1060, 230)], 1066, 226, 'WEB'))
    s.append(T(900, 296, f'M = {n(M / 1e3)} kN·m at the root', 'lbl', 'start'))
    # DETAIL A: the root section
    s.append(frame(656, 490, 930, 684, 'DETAIL A', 'section A–A'))
    cx = 750
    s.append(PL([(cx - 60, 548), (cx + 60, 548), (cx + 60, 562), (cx - 60, 562)], 1.6, fill=ACC, fo=.35, close=True))
    s.append(PL([(cx - 60, 650), (cx + 60, 650), (cx + 60, 664), (cx - 60, 664)], 1.6, fill=ACC, fo=.35, close=True))
    s.append(PL([(cx - 3, 562), (cx + 3, 562), (cx + 3, 650), (cx - 3, 650)], 1.2, fill=LN, fo=.25, close=True))
    s.append(dimv(676, 555, 657, '', ext=cx - 62))
    s.append(T(684, 610, '0.40 m', 'lbl2', 'start'))
    s.append(T(cx + 70, 584, f'cap {n(A)} mm²', 'lbl2') + T(cx + 70, 614, 'web 3 mm', 'lbl2') + T(cx + 70, 632, f'τ = {n(tau)} MPa', 'lbl2'))
    boxes = calc(948, 470, 282, [('f', 'F = M ÷ h'), ('', f'= {n(M / 1e3)} ÷ {h:.2f}'), ('ans', f'= {n(F / 1e3)} kN per cap'),
                                 ('', f'A = 720 000 ÷ 400 = {n(A)} mm²'), ('sm', f'web τ = 72 000 ÷ (400 × 3) = {n(tau)} MPa')])
    return spec('ae-struct-u1-L1', 'Aircraft<br>Components', 'Caps take bending,<br>the <span class="hl">web</span> takes shear', s, boxes,
                'Aircraft components and construction')


def u1L2():
    """sandwich floor panel against a solid sheet of the same mass"""
    E, tf, c = 70e9, .0005, .020
    d = c + tf
    Ds = E * tf * d ** 2 / 2; D1 = E * .001 ** 3 / 12; ratio = Ds / D1
    s = []
    # oblique view of the sandwich: faces and a honeycomb core
    ox, oy, W, Hc, dx, dy = 730, 300, 330, 96, 110, -110
    top = [(ox, oy), (ox + W, oy), (ox + W + dx, oy + dy), (ox + dx, oy + dy)]
    s.append(PL(top, 1.8, fill=ACC, fo=.18, close=True))
    s.append(PL([(ox, oy), (ox, oy + 8), (ox + W, oy + 8), (ox + W, oy)], 1.6, close=True))
    s.append(PL([(ox, oy + 8 + Hc), (ox, oy + 16 + Hc), (ox + W, oy + 16 + Hc), (ox + W, oy + 8 + Hc)], 1.6, close=True, fill=ACC, fo=.18))
    s.append(PL([(ox + W, oy), (ox + W + dx, oy + dy), (ox + W + dx, oy + dy + 16 + Hc), (ox + W, oy + 16 + Hc)], 1.4, fill=BG, fo=.4))
    s.append(L(ox + W + dx, oy + dy + 8, ox + W, oy + 8, 1) + L(ox + W + dx, oy + dy + 8 + Hc, ox + W, oy + 8 + Hc, 1))
    # honeycomb cells cut by the front face
    r = 16
    for k in range(int((W - 8) / (2 * r * .866))):
        cx = ox + 16 + k * 2 * r * .866
        s.append(PL([(cx - r * .866, oy + 8), (cx - r * .866, oy + 8 + Hc)], .9, op=.7))
        for j in range(3):
            yy = oy + 8 + j * Hc / 3
            s.append(PL([(cx - r * .866, yy), (cx, yy + Hc / 6), (cx + r * .866, yy)], .9, op=.7))
    s.append(L(ox - 6, oy + 4, ox - 50, oy + 4, .8, op=.6) + L(ox - 6, oy + 12 + Hc, ox - 50, oy + 12 + Hc, .8, op=.6))
    s.append(dimv(ox - 34, oy + 4, oy + 12 + Hc, ''))
    s.append(T(654, oy - 30, f'd = {d * 1000:.1f} mm', 'lbl'))
    s.append(T(654, oy - 14, 'between faces', 'lbl2'))
    s.append(aero.leader(ox + 200, oy + 3, [(ox + 230, 140), (ox + 260, 140)], ox + 266, 146, 'FACE 0.5 mm'))
    s.append(aero.leader(ox + 120, oy + 60, [(ox + 90, 440), (ox + 40, 440)], ox - 70, 434, 'CORE 20 mm', 'start'))
    s.append(aero.leader(ox + 330, oy + 16 + Hc, [(ox + 350, 440), (ox + 380, 440)], ox + 386, 446, 'FACE 0.5 mm'))
    # stiffness bars, D per metre width on a log scale
    # DETAIL: the two sections side by side to scale (faces 0.5 mm, sheet 1.0 mm)
    s.append(frame(656, 500, 930, 684, 'SAME MASS', 'sections at 4× scale'))
    s.append(PL([(676, 562), (790, 562), (790, 564), (676, 564)], 1, fill=LN, fo=.7, close=True))
    s.append(PL([(676, 644), (790, 644), (790, 646), (676, 646)], 1, fill=LN, fo=.7, close=True))
    for x in range(682, 790, 16):
        s.append(L(x, 564, x + 8, 644, .7, op=.45) + L(x + 8, 564, x, 644, .7, op=.45))
    s.append(PL([(816, 600), (916, 600), (916, 604), (816, 604)], 1, fill=LN, fo=.8, close=True))
    s.append(T(733, 670, f'D = {n(Ds)} N·m', 'lbl2', 'middle') + T(866, 590, 'solid 1.0 mm', 'lbl2', 'middle')
             + T(866, 626, f'D = {D1:.2f} N·m', 'lbl2', 'middle'))
    boxes = calc(940, 480, 292, [('f', 'D = ½ E t d²'), ('', '= ½ × 70 × 10⁹ × 0.0005'), ('', f'&nbsp;&nbsp;× {d:.4f}²'), ('ans', f'= {n(Ds)} N·m per metre'),
                                 ('sm', f'{n(Ds)} ÷ {D1:.2f} ≈ {n(ratio)} times stiffer')])
    return spec('ae-struct-u1-L2', 'Sandwich<br>Structures', f'Same mass,<br><span class="hl">{n(ratio)}×</span> stiffer', s, boxes,
                'Wing, fuselage and sandwich structures')


def u1L3():
    """single lap joint, one row of three rivets: shear, bearing, net section"""
    t, w, nr, d = 2, 60, 3, 5
    tau, brg, ten = 180, 500, 300
    Ar = PI * d ** 2 / 4
    Ps = nr * tau * Ar; Pb = nr * d * t * brg; Pn = (w - nr * d) * t * ten; P0 = w * t * ten
    eff = Ps / P0
    s = []
    # plan view: two strips overlapping, rivets in one row across the width
    k = 3.4
    y0, y1 = 130, 130 + w * k
    xa0, xa1, xb0, xb1 = 670, 960, 880, 1130
    s.append(PL([(xa0, y0), (xa1, y0), (xa1, y1), (xa0, y1)], 1.6, fill=ACC, fo=.10, close=True))
    s.append(PL([(xb0, y0 + 6), (xb1, y0 + 6), (xb1, y1 + 6), (xb0, y1 + 6)], 1.6, fill=ACC, fo=.16, close=True))
    xr = (xb0 + xa1) / 2
    for i in range(nr):
        yy = y0 + (i + .5) * w * k / nr + 3
        s.append(f'<circle cx="{xr}" cy="{yy:.1f}" r="{d * k / 2:.1f}" fill="{ACC}" fill-opacity=".6" stroke-width="1.8"/>')
    s.append(L(xr, y0 - 26, xr, y1 + 30, 1, ACC2, '10 4 2 4'))
    s.append(dimv(xa0 - 0 + 0, y0, y1, '', ext=None))
    s.append(T(xa0 + 10, (y0 + y1) / 2 - 4, '60 mm', 'dimt') + T(xa0 + 10, (y0 + y1) / 2 + 14, 'wide', 'lbl2'))
    s.append(AR(xa0 + 70, (y0 + y1) / 2, xa0 + 16 + 70 - 70, (y0 + y1) / 2, ACC, 0, 1) if False else '')
    s.append(AR(xa0 + 120, y1 + 40, xa0 + 40, y1 + 40, ACC, 3, 13) + T(xa0 + 128, y1 + 46, 'P', 'lift'))
    s.append(AR(xb1 - 120, y0 - 26, xb1 - 40, y0 - 26, ACC, 3, 13) + T(xb1 - 140, y0 - 20, 'P', 'lift', 'end'))
    s.append(aero.leader(xr, y0 + w * k / 6 + 3, [(xr + 40, y0 - 50), (xr + 70, y0 - 50)], xr + 76, y0 - 44, 'RIVET 5 mm'))
    s.append(T(xb1 - 4, y1 + 30, '2 mm sheets', 'lbl2', 'end'))
    # failure loads, bars to scale
    bx, by, sc = 700, 410, 240 / 27000
    for i, (lab, P, gov) in enumerate((('rivet shear', Ps, True), ('bearing', Pb, False), ('net section', Pn, False))):
        yy = by + i * 30
        s.append(PL([(bx + 120, yy), (bx + 120 + P * sc, yy), (bx + 120 + P * sc, yy + 18), (bx + 120, yy + 18)], 1.2,
                    fill=ACC if gov else LN, fo=.7 if gov else .18, close=True))
        s.append(T(bx + 112, yy + 14, lab, 'lbl2', 'end') + T(bx + 128 + P * sc, yy + 14, f'{n(P)} N', 'lbl'))
    s.append(T(bx + 128 + Ps * sc + 74, by + 14, '← governs', 'cut'))
    # DETAIL: side view through a rivet
    s.append(frame(656, 512, 930, 684, 'DETAIL', 'side view'))
    s.append(PL([(676, 600), (830, 600), (830, 612), (676, 612)], 1.4, fill=ACC, fo=.12, close=True))
    s.append(PL([(740, 612), (900, 612), (900, 624), (740, 624)], 1.4, fill=ACC, fo=.18, close=True))
    s.append(PL([(781, 590), (791, 590), (791, 634), (781, 634)], 1.4, fill=ACC, fo=.6, close=True))
    s.append(f'<path d="M772 590 Q786 576 800 590Z" stroke-width="1.4"/><path d="M772 634 Q786 648 800 634Z" stroke-width="1.4"/>')
    s.append(L(756, 612, 820, 612, 1.2, ACC2, '5 3'))
    s.append(T(824, 660, 'shear plane', 'lbl2'))
    boxes = calc(948, 500, 282, [('f', 'P = 3 τ πd²/4'), ('', f'= 3 × 180 × {Ar:.2f} mm²'), ('ans', f'= {n(Ps)} N, rivet shear'),
                                 ('sm', f'η = {n(Ps)} ÷ {n(P0)} ≈ {eff * 100:.0f} %')])
    return spec('ae-struct-u1-L3', 'Materials &amp;<br>Fabrication', 'The <span class="hl">rivets</span><br>shear first', s, boxes,
                'Materials and fabrication')


def u1L4():
    """V-n diagram: stall, manoeuvre corner and the two gust lines"""
    WS, CL, rho, nmax, nmin, a = 3000, 1.5, 1.225, 2.5, -1.0, 5.0
    Vs = math.sqrt(2 * WS / (rho * CL)); Va = Vs * math.sqrt(nmax)
    Vc, Uc, Vd, Ud = 120, 15, 160, 7.5
    dnc = rho * Vc * a * Uc / (2 * WS); dnd = rho * Vd * a * Ud / (2 * WS)
    s = []
    X0, Y0, kx, ky = 700, 330, 2.6, 78     # V = 0 at X0; n = 0 at Y0
    X = lambda v: X0 + v * kx
    Y = lambda nn: Y0 - nn * ky
    s.append(AR(X0, Y0, X(176), Y0, LN, 1.2, 8) + AR(X0, Y(-1.5), X0, Y(3.4), LN, 1.2, 8))
    s.append(T(X(176), Y0 + 20, 'V (m/s)', 'lbl2', 'end') + T(X0 + 8, Y(3.4) + 2, 'load factor n', 'lbl2'))
    for nn in (-1, 1, 2, 3):
        s.append(L(X0 - 5, Y(nn), X0, Y(nn), 1) + T(X0 - 9, Y(nn) + 5, n(nn), 'lbl2', 'end'))
    stall = [(X(v), Y((v / Vs) ** 2)) for v in [Va * i / 40 for i in range(41)]]
    env = stall + [(X(Vd), Y(nmax)), (X(Vd), Y(0))]
    s.append(PL(env + [(X(Vd), Y(0)), (X(0), Y(0))], 0, fill=ACC, fo=.12, close=True))
    s.append(PL(env, 2.4))
    s.append(L(X(0), Y(nmin), X(Vd), Y(nmin), 1.6, dash='9 5') + L(X(Vd), Y(0), X(Vd), Y(nmin), 1.6, dash='9 5'))
    s.append(L(X(0), Y(1), X(Vc), Y(1 + dnc), 1.4, ACC2, '7 4') + L(X(0), Y(1), X(Vc), Y(1 - dnc), 1.4, ACC2, '7 4'))
    s.append(L(X(Vc), Y(1 + dnc), X(Vd), Y(1 + dnd), 1.4, ACC2, '7 4') + L(X(Vc), Y(1 - dnc), X(Vd), Y(1 - dnd), 1.4, ACC2, '7 4'))
    s.append(L(X(Vs), Y0, X(Vs), Y(1), .8, dash='3 3', op=.7) + L(X(Va), Y0, X(Va), Y(nmax), .8, dash='3 3', op=.7))
    s.append(L(X(Vc), Y0 + 0, X(Vc), Y(1 + dnc), .8, dash='3 3', op=.7))
    s.append(dot(X(Vs), Y(1), LN, 4) + dot(X(Va), Y(nmax), LN, 5) + dot(X(Vc), Y(1 + dnc), ACC, 7))
    s.append(T(X(Vs) - 4, Y0 + 18, f'{Vs:.1f}', 'lbl2', 'middle') + T(X(Va), Y0 + 18, f'{Va:.1f}', 'lbl2', 'middle')
             + T(X(Vc), Y0 + 18, f'{Vc}', 'lbl2', 'middle') + T(X(Vd), Y0 - 8, f'{Vd}', 'lbl2', 'start'))
    s.append(T(X(Va) - 8, Y(nmax) - 12, f'A ({Va:.1f}, {nmax})', 'lbl', 'end'))
    s.append(T(X(Vc) + 10, Y(1 + dnc) - 12, f'gust n = {1 + dnc:.2f}', 'lift', 'middle'))
    s.append(T(X(Vd) + 8, Y(nmax) + 18, f'n = {nmax}', 'lbl2') + T(X(Vd) + 8, Y(nmin) + 5, f'n = {n(nmin)}', 'lbl2'))
    s.append(T(X(30), Y(1.9), 'stall', 'lbl2', 'middle'))
    s.append(T(X(146), Y(1 + dnd) + 26, '15 and 7.5 m/s gusts', 'lbl2', 'middle'))
    # DETAIL: the gust increment
    s.append(frame(656, 474, 930, 684, 'GUST LOAD', f'at V = {Vc} m/s', 'start'))
    s.append(T(668, 540, f'Δn = ρ V a U ÷ 2(W/S)', 'lbl') + T(668, 566, f'= 1.225 × 120 × 5.0 × 15 ÷ 6000', 'lbl2')
             + T(668, 592, f'= {dnc:.4f}', 'lbl') + T(668, 626, f'n = 1 + {dnc:.4f} = {1 + dnc:.2f} > {nmax}', 'cut')
             + T(668, 654, f'{(1 + dnc) / nmax:.3f}: about {((1 + dnc) / nmax - 1) * 100:.1f} % more bending', 'lbl2'))
    boxes = calc(948, 474, 282, [('f', 'V<sub>S1</sub> = √(2(W/S) ÷ ρC<sub>L</sub>)'), ('', f'= √(6000 ÷ 1.8375) = {Vs:.2f} m/s'),
                                 ('', f'V<sub>A</sub> = {Vs:.2f} × √2.5'), ('ans', f'= {Va:.1f} m/s, corner A'), ('sm', 'the upward gust at V<sub>C</sub> sizes the wing')])
    return spec('ae-struct-u1-L4', 'The V-n<br>Diagram', f'The <span class="hl">gust</span> beats<br>the pull-up', s, boxes,
                'Aircraft loads and the V-n diagram')


def u1L5():
    """wing semi-span with an engine: shear force and bending moment"""
    Ls, w, xe, We = 8, 9, 3, 40
    Vx = lambda x: w * (Ls - x) - (We if x < xe else 0)
    Mx = lambda x: w * (Ls - x) ** 2 / 2 - (We * (xe - x) if x < xe else 0)
    s = []
    X0, kx = 700, 52
    X = lambda x: X0 + x * kx
    # wing front view: root wall at the left, net upward load, engine at 3 m
    yw = 140
    s.append(hatch_wall(X0, yw - 34, yw + 34, 'left'))
    s.append(PL([(X0, yw - 10), (X(Ls), yw - 4), (X(Ls), yw + 4), (X0, yw + 10)], 1.8, fill=ACC, fo=.16, close=True))
    for i in range(17):
        x = X(.25 + i * 7.5 / 16)
        s.append(AR(x, yw + 50, x, yw + 14, ACC2, 1.2, 7))
    s.append(T(X(5.8), yw + 70, f'net {w} kN/m up', 'lbl2', 'middle'))
    ex = X(xe)
    s.append(L(ex, yw + 8, ex, yw + 22, 2) + f'<ellipse cx="{ex}" cy="{yw + 34}" rx="34" ry="12" fill="{BG}" fill-opacity=".7" stroke-width="1.8"/>')
    s.append(AR(ex, yw + 50, ex, yw + 96, ACC, 3, 12) + T(ex + 12, yw + 92, f'{We} kN', 'lift'))
    s.append(dimh(X0, ex, yw - 40, f'{xe} m') + dimh(X0, X(Ls), yw - 70, f'semi-span {Ls} m'))
    # shear force and bending moment diagrams
    def plot(fn, y0, k, lab, unit, marks):
        o = L(X0, y0, X(Ls) + 10, y0, 1)
        pts = [(X(x), y0 - fn(x) * k) for x in [i * Ls / 160 for i in range(161)]]
        o += PL([(X0, y0)] + pts + [(X(Ls), y0)], 2, fill=ACC, fo=.16)
        o += T(X(Ls) + 14, y0 + 5, lab, 'det')
        for x, v, anc, dy in marks:
            o += T(X(x) + (6 if anc == 'start' else -6), y0 - v * k + dy, f'{n(v)} {unit}', 'lbl', anc)
        return o
    s.append(plot(Vx, 340, 1.3, 'V', 'kN', [(0, Vx(0), 'start', -8), (xe, Vx(xe), 'start', -8), (xe - 1e-9, Vx(xe - 1e-9), 'end', -8)]))
    s.append(plot(Mx, 488, .55, 'M', 'kN·m', [(0, Mx(0), 'start', -8), (xe, Mx(xe), 'start', -8)]))
    s.append(L(ex, yw + 104, ex, 490, .8, dash='3 3', op=.6))
    boxes = calc(948, 500, 282, [('f', 'root: V = 72 − 40'), ('ans', f'= {n(Vx(0))} kN'), ('f', 'M = 288 − 40 × 3'),
                                 ('ans', f'= {n(Mx(0))} kN·m')])
    return spec('ae-struct-u1-L5', 'Wing Shear<br>&amp; Bending', 'The engine <span class="hl">relieves</span><br>the root', s, boxes,
                'Wing loads and fuselage stresses')


# ================================================================ unit 2
def u2L1():
    """Castigliano: a steel cantilever with a tip load"""
    L_, E, I, P = 2.0, 200e9, 8e-6, 1000.0
    EI = E * I; U = P ** 2 * L_ ** 3 / (6 * EI); dU = P * L_ ** 3 / (3 * EI)
    s = []
    x0, x1, y0, dpx = 710, 1080, 190, 70
    s.append(hatch_wall(x0, y0 - 40, y0 + 40, 'left'))
    s.append(PL([(x0, y0 - 9), (x1, y0 - 9), (x1, y0 + 9), (x0, y0 + 9)], 1.8, fill=ACC, fo=.14, close=True))
    curve = [(x0 + (x1 - x0) * u, y0 + dpx * u * u * (3 - u) / 2) for u in [i / 40 for i in range(41)]]
    s.append(PL(curve, 1.6, ACC2, dash='8 5'))
    s.append(AR(x1, y0 - 80, x1, y0 - 12, ACC, 3, 13) + T(x1 - 12, y0 - 50, f'P = {n(P / 1e3)} kN', 'lift', 'end'))
    s.append(dimv(x1 + 40, y0, y0 + dpx, f'Δ = {dU * 1e3:.3f} mm', ext=x1 + 4, side='right'))
    s.append(dimh(x0, x1, y0 + 42 + dpx, f'L = {n(L_)} m', above=False))
    s.append(T(x0 + 30, y0 - 30, 'E = 200 GPa, I = 8 × 10⁻⁶ m⁴', 'lbl2'))
    s.append(T((x0 + x1) / 2, y0 + 58, 'exaggerated', 'lbl2', 'middle'))
    # U against P, with the tangent at P = 1 kN
    ox, oy, kx, ky = 700, 650, 150, 118
    s.append(axes(ox, oy, 220, 210, 'P (kN)', 'U (J)'))
    s.append(PL([(ox + p_ * kx, oy - U * p_ ** 2 * ky) for p_ in [i * 1.45 / 40 for i in range(41)]], 2.2))
    px, py = ox + kx, oy - U * ky
    m = dU * 1e3 * ky / kx
    s.append(L(px - 70, py + 70 * m, px + 45, py - 45 * m, 1.4, ACC2, '6 4'))
    s.append(dot(px, py) + L(px, py, px, oy, .8, dash='3 3', op=.6) + L(ox, py, px, py, .8, dash='3 3', op=.6))
    s.append(T(px, oy + 18, '1', 'lbl2', 'middle') + T(ox - 6, py + 5, f'{U:.3f}', 'lbl2', 'end'))
    s.append(T(ox + 60, oy - 196, 'slope at 1 kN = ∂U/∂P', 'lbl'))
    s.append(T(ox + 60, oy - 178, f'= {dU * 1e3:.3f} mm', 'lbl2'))
    boxes = calc(948, 470, 282, [('f', 'U = P²L³ ÷ 6EI'), ('', f'= {U / P ** 2:.3e} P² J'.replace('e-07', ' × 10⁻⁷')),
                                 ('', f'= {U:.3f} J at 1 kN'), ('ans', f'Δ = ∂U/∂P = {dU * 1e3:.3f} mm'), ('sm', '= PL³ ÷ 3EI ✓')])
    return spec('ae-struct-u2-L1', 'Strain Energy<br>&amp; Castigliano', 'Deflection is the<br><span class="hl">slope</span> of energy', s, boxes,
                'Strain energy and Castigliano')


def u2L2():
    """unit load method on a three-bar truss"""
    AE = 400e-6 * 200e9
    Lab, Lac = 4.0, math.hypot(2, 2)
    N = {'AB': 5000, 'AC': -10000 / (2 * math.sin(PI / 4)), 'BC': -10000 / (2 * math.sin(PI / 4))}
    nC = {'AB': .5, 'AC': -1 / (2 * math.sin(PI / 4)), 'BC': -1 / (2 * math.sin(PI / 4))}
    Lm = {'AB': Lab, 'AC': Lac, 'BC': Lac}
    dC = sum(nC[k] * N[k] * Lm[k] for k in N) / AE
    dB = 1 * N['AB'] * Lab / AE
    s = []
    k = 92
    A, B, C = (720, 400), (720 + 4 * k, 400), (720 + 2 * k, 400 - 2 * k)
    for (p, q) in ((A, B), (A, C), (B, C)):
        s.append(L(*p, *q, 5))
    for p in (A, B, C):
        s.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="7" fill="{BG}" stroke-width="2"/>')
    s.append(pin(A[0], A[1] + 8) + roller(B[0], B[1] + 8))
    s.append(AR(C[0], C[1] - 86, C[0], C[1] - 12, ACC, 3, 13) + T(C[0] + 12, C[1] - 56, '10 kN', 'lift'))
    s.append(T((A[0] + B[0]) / 2, A[1] + 24, f'AB = +{N["AB"] / 1e3:.2f} kN', 'lbl', 'middle'))
    s.append(T((A[0] + C[0]) / 2 - 14, (A[1] + C[1]) / 2 - 6, f'{n(N["AC"] / 1e3, 3)} kN', 'lbl', 'end'))
    s.append(T((B[0] + C[0]) / 2 + 14, (B[1] + C[1]) / 2 - 6, f'{n(N["BC"] / 1e3, 3)} kN', 'lbl', 'start'))
    s.append(T(A[0] - 6, A[1] - 16, 'A', 'cut', 'end') + T(B[0] + 8, B[1] - 16, 'B', 'cut') + T(C[0] - 14, C[1] - 8, 'C', 'cut', 'end'))
    s.append(AR(C[0] + 40, C[1] + 8, C[0] + 40, C[1] + 58, ACC2, 2, 10) + T(C[0] + 50, C[1] + 44, f'Δ{sub("", "C")} = {dC * 1e3:.3f} mm', 'lbl'))
    s.append(AR(B[0] + 30, B[1] + 44, B[0] + 80, B[1] + 44, ACC2, 2, 10) + T(B[0] + 26, B[1] + 70, f'Δ{sub("", "B")} = {dB * 1e3:.2f} mm', 'lbl', 'start'))
    s.append(dimh(A[0], B[0], A[1] + 76, '4 m', above=False))
    s.append(T(A[0] + 10, 150, 'A = 400 mm², E = 200 GPa', 'lbl2'))
    # DETAIL: unit load at C
    s.append(frame(656, 500, 930, 684, 'UNIT LOAD', 'at C: forces n'))
    kk = 46
    a, b, c = (690, 650), (690 + 4 * kk, 650), (690 + 2 * kk, 650 - 2 * kk)
    for (p, q) in ((a, b), (a, c), (b, c)):
        s.append(L(*p, *q, 2.4))
    s.append(AR(c[0], c[1] - 46, c[0], c[1] - 6, ACC, 2, 10) + T(c[0] + 8, c[1] - 30, '1', 'lift'))
    s.append(T((a[0] + b[0]) / 2, a[1] + 20, '+0.5', 'lbl2', 'middle') + T((a[0] + c[0]) / 2 - 8, (a[1] + c[1]) / 2, f'{n(nC["AC"])}', 'lbl2', 'end')
             + T((b[0] + c[0]) / 2 + 8, (b[1] + c[1]) / 2, f'{n(nC["BC"])}', 'lbl2'))
    boxes = calc(948, 500, 282, [('f', 'Δ = Σ nNL ÷ AE'), ('', f'= {n(sum(nC[k] * N[k] * Lm[k] for k in N))} ÷ 8 × 10⁷'),
                                 ('ans', f'Δ<sub>C</sub> = {dC * 1e3:.3f} mm down'), ('sm', f'unit load at B: Δ<sub>B</sub> = {dB * 1e3:.2f} mm')])
    return spec('ae-struct-u2-L2', 'Unit Load<br>Method', 'Add up <span class="hl">nNL/AE</span><br>member by member', s, boxes,
                'Unit load method and trusses')


def u2L3():
    """propped cantilever under a uniform load: the prop as the redundant"""
    L_, w = 4.0, 6.0
    dload = w * L_ ** 4 / 8; d11 = L_ ** 3 / 3
    R = dload / d11; RA = w * L_ - R; MA = w * L_ ** 2 / 2 - R * L_
    Mx = lambda x: -MA + RA * x - w * x * x / 2
    xp = RA / w; Mp = Mx(xp)
    s = []
    x0, k, y0 = 720, 92, 230
    X = lambda x: x0 + x * k
    s.append(hatch_wall(x0, y0 - 40, y0 + 40, 'left'))
    s.append(PL([(x0, y0 - 8), (X(L_), y0 - 8), (X(L_), y0 + 8), (x0, y0 + 8)], 1.8, fill=ACC, fo=.14, close=True))
    s.append(udl(x0 + 6, X(L_) - 6, y0 - 9, f'w = {n(w)} kN/m', 10))
    s.append(roller(X(L_), y0 + 9))
    s.append(AR(X(L_) + 36, y0 + 70, X(L_) + 36, y0 + 16, ACC, 3, 13) + T(X(L_) + 46, y0 + 58, f'R = {n(R)} kN', 'lift'))
    s.append(T(x0 + 10, y0 + 40, f'R{sub("", "A")} = {n(RA)} kN', 'lbl') + T(x0 + 10, y0 + 60, f'M{sub("", "A")} = {n(MA)} kN·m', 'lbl'))
    s.append(T(x0 - 4, y0 - 52, 'A', 'cut', 'start') + T(X(L_) - 4, y0 - 52, 'B', 'cut', 'start'))
    s.append(dimh(x0, X(L_), y0 + 92, f'{n(L_)} m', above=False))
    yb, km = 470, 7.5
    s.append(L(x0, yb, X(L_) + 10, yb, 1))
    pts = [(X(x), yb - Mx(x) * km) for x in [i * L_ / 80 for i in range(81)]]
    s.append(PL([(x0, yb)] + pts + [(X(L_), yb)], 2, fill=ACC, fo=.16))
    s.append(T(x0 + 6, yb + MA * km + 18, f'−{n(MA)} kN·m', 'lbl') + T(X(xp), yb - Mp * km - 10, f'+{n(Mp)} kN·m at {n(xp)} m', 'lbl', 'middle'))
    s.append(T(X(L_) + 16, yb + 5, 'M', 'det'))
    s.append(dot(X(xp), yb - Mp * km, ACC, 4))
    boxes = calc(948, 490, 282, [('f', 'prop removed: Δ = wL⁴ ÷ 8EI'), ('', f'R × L³ ÷ 3EI = {n(dload)} ÷ EI'),
                                 ('ans', f'R = {n(dload)} × 3 ÷ {n(L_ ** 3)} = {n(R)} kN'), ('sm', f'R<sub>A</sub> = {n(RA)} kN, M<sub>A</sub> = {n(MA)} kN·m')])
    return spec('ae-struct-u2-L3', 'Indeterminate<br>Beams', f'The prop takes<br><span class="hl">{n(R)} kN</span> of 24', s, boxes,
                'Beam deflection and redundants')


def u2L4():
    """continuous beam over three supports: three-moment equation and moment distribution"""
    L1, L2, w = 6.0, 4.0, 10.0
    MB = -(w * L1 ** 3 + w * L2 ** 3) / 4 / (2 * (L1 + L2))
    kBA, kBC = .75 / L1, .75 / L2
    dfA, dfC = kBA / (kBA + kBC), kBC / (kBA + kBC)
    FA, FC = w * L1 ** 2 / 8, -w * L2 ** 2 / 8
    Ub = FA + FC
    s = []
    x0, k, y0 = 700, 40, 210
    X = lambda x: x0 + x * k
    xb, xc = X(L1), X(L1 + L2)
    s.append(PL([(x0, y0 - 7), (xc, y0 - 7), (xc, y0 + 7), (x0, y0 + 7)], 1.8, fill=ACC, fo=.14, close=True))
    s.append(udl(x0 + 4, xc - 4, y0 - 8, f'w = {n(w)} kN/m on both spans', 14))
    s.append(pin(x0, y0 + 8) + roller(xb, y0 + 8) + roller(xc, y0 + 8))
    s.append(T(x0 - 4, y0 + 58, 'A', 'cut', 'middle') + T(xb, y0 + 58, 'B', 'cut', 'middle') + T(xc, y0 + 58, 'C', 'cut', 'middle'))
    s.append(dimh(x0, xb, y0 + 80, f'{n(L1)} m', above=False) + dimh(xb, xc, y0 + 80, f'{n(L2)} m', above=False))
    # BMD: free parabolas less the support-moment line (sagging up)
    yb, km = 420, 2.6
    def M(x):
        if x <= L1:
            return w * x * (L1 - x) / 2 + MB * x / L1
        u = x - L1
        return w * u * (L2 - u) / 2 + MB * (1 - u / L2)
    pts = [(X(x), yb - M(x) * km) for x in [i * (L1 + L2) / 200 for i in range(201)]]
    s.append(L(x0, yb, xc + 10, yb, 1) + PL([(x0, yb)] + pts + [(xc, yb)], 2, fill=ACC, fo=.16))
    s.append(L(x0, yb, xb, yb - MB * km, 1, ACC2, '5 4') + L(xb, yb - MB * km, xc, yb, 1, ACC2, '5 4'))
    s.append(dot(xb, yb - MB * km, ACC, 5) + T(xb + 10, yb - MB * km + 22, f'M{sub("", "B")} = {n(MB)} kN·m', 'lift'))
    s.append(T(xc + 16, yb + 5, 'M', 'det') + T(X(2.6), yb - 90, 'sagging', 'lbl2', 'middle') + T(xb - 12, yb + 40, 'hogging', 'lbl2', 'end'))
    # DETAIL: moment distribution at B
    s.append(frame(656, 520, 930, 684, 'MOMENT', 'DISTRIBUTION AT B'))
    rows = [('DF', f'{dfA:.2f}', f'{dfC:.2f}'), ('FEM', f'+{n(FA)}', f'{n(FC)}'), ('balance', f'{n(-Ub * dfA)}', f'{n(-Ub * dfC)}'),
            ('final', f'+{n(FA - Ub * dfA)}', f'{n(FC - Ub * dfC)}')]
    s.append(T(760, 578, 'BA', 'lbl2', 'middle') + T(840, 578, 'BC', 'lbl2', 'middle'))
    for i, (a, b, c) in enumerate(rows):
        yy = 600 + i * 22
        cls = 'cut' if a == 'final' else 'lbl'
        s.append(T(668, yy, a, 'lbl2') + T(760, yy, b, cls, 'middle') + T(840, yy, c, cls, 'middle'))
    boxes = calc(948, 500, 282, [('f', 'three-moment equation'), ('', '20 M<sub>B</sub> = −(2160 + 640) ÷ 4'),
                                 ('ans', f'M<sub>B</sub> = {n(MB)} kN·m'), ('sm', 'hogging over B: same by both methods')])
    return spec('ae-struct-u2-L4', 'Continuous<br>Beams', f'<span class="hl">{n(-MB)} kN·m</span><br>hogging over B', s, boxes,
                'Continuous beams')


# ================================================================ unit 3
def _fp_mode(npt=60):
    """fixed (x = 0) to pinned (x = L) buckled shape, kL = 4.4934"""
    kL = 4.4934
    c1, c2 = 1.0, -math.sin(kL) / math.cos(kL)
    w = [c1 * math.sin(kL * u) + c2 * math.cos(kL * u) - kL * u - c2 for u in [i / npt for i in range(npt + 1)]]
    m = max(abs(v) for v in w)
    return [v / m for v in w]


def u3L1():
    """Euler loads of one strut under four end conditions"""
    E, L_, I, A = 70e9, 2.0, 2.0e-7, 500e-6
    EI = E * I; P1 = PI ** 2 * EI / L_ ** 2
    r = math.sqrt(I / A); lam = L_ / r; sig = P1 / A / 1e6
    cases = [('pinned', 1.0), ('fixed–pinned', .7), ('fixed–fixed', .5), ('fixed–free', 2.0)]
    npt = 60
    fp = _fp_mode(npt)
    shapes = {'pinned': [math.sin(PI * i / npt) for i in range(npt + 1)],
              'fixed–pinned': fp,
              'fixed–fixed': [(1 - math.cos(2 * PI * i / npt)) / 2 for i in range(npt + 1)],
              'fixed–free': [1 - math.cos(PI * i / (2 * npt)) for i in range(npt + 1)]}
    s = []
    yt, yb, amp = 170, 460, 30
    for j, (nm, K) in enumerate(cases):
        x = 712 + j * 96
        P = P1 / K ** 2
        s.append(L(x, yt, x, yb, 1, dash='6 4', op=.5))
        sh = shapes[nm]
        pts = [(x + amp * sh[i], yb - (yb - yt) * i / npt) for i in range(npt + 1)]
        s.append(PL(pts, 3, ACC if nm == 'fixed–free' else LN))
        top = pts[-1]
        s.append(AR(top[0], yt - 50, top[0], yt - 6, ACC2, 2.4, 11))
        # ends: base always at yb; fixed = hatched block, pinned = triangle
        if nm == 'pinned':
            s.append(pin(x, yb + 4, 9))
        else:
            s.append(PL([(x - 20, yb + 2), (x + 20, yb + 2)], 3) + ''.join(L(x - 20 + q, yb + 2, x - 28 + q, yb + 12, 1, op=.7) for q in range(0, 44, 8)))
        if nm in ('pinned', 'fixed–pinned'):
            s.append(f'<circle cx="{top[0]:.1f}" cy="{yt}" r="5" fill="{BG}" stroke-width="1.8"/>')
        elif nm == 'fixed–fixed':
            s.append(PL([(x - 20, yt - 2), (x + 20, yt - 2)], 3))
        s.append(T(x + 10, yt - 62, f'K = {n(K)}', 'lbl2', 'middle'))
        s.append(T(x + 10, yb + 44, nm, 'lbl2', 'middle'))
        s.append(T(x + 10, yb + 70, f'{P / 1e3:.1f} kN', 'lift' if nm in ('fixed–free',) else 'lbl', 'middle'))
    s.append(T(712 + 2 * 96 + 10, yb + 92, f'{P1 / .25 / A / 1e6:.0f} MPa > 200:', 'lbl2', 'middle'))
    s.append(T(712 + 2 * 96 + 10, yb + 108, 'not valid', 'lbl2', 'middle'))
    boxes = calc(1036, 186, 200, [('f', 'P<sub>cr</sub> = π²EI ÷ (KL)²'), ('', f'EI = {n(EI)} N·m²'), ('ans', f'pinned: {P1 / 1e3:.1f} kN'),
                                  ('sm', f'λ = {lam:.0f}, σ = {sig:.1f} MPa'), ('sm', f'fixed–free: ¼ of it, {P1 / 4e3:.1f} kN')])
    return spec('ae-struct-u3-L1', 'Euler &amp;<br>Rankine-Gordon', 'A free top keeps<br>just <span class="hl">¼</span> the load', s, boxes,
                'Euler and Rankine-Gordon columns')


def u3L2():
    """pinned strut with an eccentric load: the secant formula"""
    L_, E, A, I, c, P, e = 1.0, 70e9, 200e-6, 2.0e-8, .010, 8000.0, .002
    r = math.sqrt(I / A); PE = PI ** 2 * E * I / L_ ** 2; sm = P / A / 1e6
    ratio = e * c / r ** 2; th = .5 * math.sqrt(P / (E * I)) * L_; sec = 1 / math.cos(th)
    smax = sm * (1 + ratio * sec); amp = smax / sm
    s = []
    xa, yt, yb, ex, bow = 860, 130, 470, 34, 46
    s.append(L(xa, yt - 10, xa, yb + 10, 1, dash='12 4 2 4', op=.6))
    s.append(L(xa + ex, yt - 70, xa + ex, yb + 70, 1, ACC2, '6 4'))
    pts = [(xa - bow * math.sin(PI * i / 40), yt + (yb - yt) * i / 40) for i in range(41)]
    s.append(PL(pts, 3.4))
    s.append(L(xa, yt, xa + ex + 10, yt, 4) + L(xa, yb, xa + ex + 10, yb, 4))
    s.append(f'<circle cx="{xa}" cy="{yt}" r="5" fill="{BG}" stroke-width="1.8"/><circle cx="{xa}" cy="{yb}" r="5" fill="{BG}" stroke-width="1.8"/>')
    s.append(AR(xa + ex, yt - 64, xa + ex, yt - 6, ACC, 3, 13) + T(xa + ex + 12, yt - 36, f'P = {n(P / 1e3)} kN', 'lift'))
    s.append(AR(xa + ex, yb + 64, xa + ex, yb + 6, ACC, 3, 13))
    s.append(dimh(xa, xa + ex, yt + 34, '') + T(xa + ex + 8, yt + 40, f'e = {n(e * 1e3)} mm', 'lbl'))
    s.append(T(xa - bow - 12, (yt + yb) / 2, 'bows away', 'lbl2', 'end') + T(xa - bow - 12, (yt + yb) / 2 + 16, 'from the load', 'lbl2', 'end'))
    s.append(T(xa + 50, 300, f'L = {n(L_)} m, pinned', 'lbl2') + T(xa + 50, 318, f'P{sub("", "E")} = {PE / 1e3:.1f} kN', 'lbl'))
    # DETAIL: stress across the mid-section
    s.append(frame(656, 512, 930, 684, 'DETAIL', 'mid-height stress'))
    bx0, bx1, by = 700, 860, 650
    k = 1.3
    s.append(L(bx0, by, bx1, by, 1.6))
    s.append(PL([(bx0, by), (bx0, by - (2 * sm - smax) * k), (bx1, by - smax * k), (bx1, by)], 1.6, fill=ACC, fo=.3, close=True))
    s.append(L(bx0, by - sm * k, bx1, by - sm * k, 1, ACC2, '5 4'))
    s.append(T(bx0 + 4, by - sm * k - 6, f'P/A = {n(sm)} MPa', 'lbl2') + T(bx1 + 6, by - smax * k + 8, f'{smax:.1f}', 'cut'))
    boxes = calc(948, 440, 282, [('f', 'σ = (P/A)[1 + (ec/r²) sec θ]'), ('', f'θ = ½L√(P/EI) = {th:.3f} rad'), ('', f'sec θ = {sec:.2f}'),
                                 ('', f'= {n(sm)} × (1 + {ratio:.2f} × {sec:.2f})'), ('ans', f'= {smax:.1f} MPa'), ('sm', f'{amp:.2f} × the mean stress')])
    return spec('ae-struct-u3-L2', 'Imperfect<br>Columns', f'A 2 mm offset:<br><span class="hl">+{(amp - 1) * 100:.0f} %</span> stress', s, boxes,
                'Imperfect and inelastic columns')


def u3L3():
    """beam-column: a stringer with end thrust and a central lateral load"""
    L_, P, M0, E, A, I, c = 1.0, 15000.0, 50.0, 70e9, 250e-6, 3.6e-8, .012
    EI = E * I; PE = PI ** 2 * EI / L_ ** 2; rr = P / PE; amp = 1 / (1 - rr)
    Mm = M0 * amp; sa = P / A / 1e6; sb = Mm * c / I / 1e6
    s = []
    x0, x1, y0 = 740, 1080, 200
    s.append(PL([(x0, y0 - 6), (x1, y0 - 6), (x1, y0 + 6), (x0, y0 + 6)], 1.6, fill=ACC, fo=.14, close=True))
    s.append(PL([(x0 + (x1 - x0) * u, y0 + 46 * math.sin(PI * u)) for u in [i / 40 for i in range(41)]], 1.6, ACC2, dash='8 5'))
    s.append(pin(x0, y0 + 7) + roller(x1, y0 + 7))
    s.append(AR(x0 - 80, y0, x0 - 8, y0, ACC, 3, 13) + AR(x1 + 80, y0, x1 + 8, y0, ACC, 3, 13))
    s.append(T(x0 - 86, y0 - 14, f'P = {n(P / 1e3)} kN', 'lift', 'start') + T(x1 + 6, y0 - 14, 'P', 'lift', 'start'))
    xm = (x0 + x1) / 2
    s.append(AR(xm, y0 - 70, xm, y0 - 8, ACC2, 2.4, 11) + T(xm + 10, y0 - 46, 'central W', 'lbl'))
    s.append(dimh(x0, x1, y0 + 80, f'{n(L_)} m', above=False))
    s.append(T(xm, y0 + 70, 'exaggerated', 'lbl2', 'middle'))
    # bending moments: M0 and the amplified moment
    yb, km = 470, 1.0
    s.append(L(x0, yb, x1 + 10, yb, 1))
    s.append(PL([(x0, yb), (xm, yb - Mm * km), (x1, yb)], 2.4, ACC, fill=ACC, fo=.18))
    s.append(PL([(x0, yb), (xm, yb - M0 * km), (x1, yb)], 1.6, dash='6 4'))
    s.append(T(xm + 10, yb - Mm * km - 6, f'{Mm:.1f} N·m', 'lift') + T(xm + 64, yb - M0 * km + 4, f'M{sub("", "0")} = {n(M0)} N·m', 'lbl'))
    s.append(T(x1 + 16, yb + 5, 'M', 'det') + T(xm - 16, yb - (Mm + M0) / 2 * km, f'× {amp:.2f}', 'cut', 'end'))
    boxes = calc(948, 486, 282, [('f', 'M = M<sub>0</sub> ÷ (1 − P/P<sub>E</sub>)'), ('', f'P/P<sub>E</sub> = 15 000 ÷ {n(PE)} = {rr:.3f}'),
                                 ('', f'M = {n(M0)} × {amp:.3f} = {Mm:.1f} N·m'), ('ans', f'σ = {sa:.0f} + {sb:.0f} = {sa + sb:.0f} MPa')])
    return spec('ae-struct-u3-L3', 'Beam-<br>Columns', f'End thrust grows<br>the moment <span class="hl">{amp:.1f}×</span>', s, boxes,
                'Beam-columns and failure theories')


def u3L4():
    """fatigue under a mean stress: Goodman, Soderberg and Gerber"""
    smax, smin, Se, Su, Sy = 300, -100, 400, 800, 600
    sm, sa = (smax + smin) / 2, (smax - smin) / 2
    nG = 1 / (sa / Se + sm / Su); nS = 1 / (sa / Se + sm / Sy)
    a_, b_ = (sm / Su) ** 2, sa / Se
    nGe = (-b_ + math.sqrt(b_ * b_ + 4 * a_)) / (2 * a_)
    s = []
    ox, oy, k = 700, 450, .5
    X = lambda v: ox + v * k
    Y = lambda v: oy - v * k
    s.append(axes(ox, oy, 430, 230, 'σm (MPa)', 'σa (MPa)'))
    s.append(PL([(X(m), Y(Se * (1 - (m / Su) ** 2))) for m in [i * Su / 40 for i in range(41)]], 1.4, ACC2, dash='3 4'))
    s.append(L(X(0), Y(Se), X(Sy), Y(0), 1.4, dash='9 5'))
    s.append(L(X(0), Y(Se), X(Su), Y(0), 2.6))
    s.append(L(X(0), Y(0), X(sm * nG), Y(sa * nG), 1.2, ACC, '4 3'))
    s.append(dot(X(sm), Y(sa), ACC, 7) + dot(X(sm * nG), Y(sa * nG), LN, 4))
    s.append(T(X(sm) + 12, Y(sa) + 6, f'({n(sm)}, {n(sa)})', 'lift'))
    s.append(T(X(0) - 8, Y(Se) + 5, f'{Se}', 'lbl2', 'end') + T(X(Sy), oy + 18, f'{Sy}', 'lbl2', 'middle') + T(X(Su), oy + 18, f'{Su}', 'lbl2', 'middle'))
    s.append(T(X(520), Y(200), 'Goodman', 'lbl') + T(X(300), Y(110), 'Soderberg', 'lbl2', 'end') + T(X(600), Y(280), 'Gerber', 'lbl2'))
    # DETAIL: the stress cycle
    s.append(frame(656, 500, 930, 684, 'DETAIL', 'one cycle'))
    cy, kk = 610, .14
    s.append(L(676, cy, 912, cy, .8, op=.6) + L(676, cy - sm * kk, 912, cy - sm * kk, 1, ACC2, '5 4'))
    s.append(PL([(676 + 236 * u, cy - (sm + sa * math.sin(2 * PI * u * 1.5)) * kk) for u in [i / 80 for i in range(81)]], 2))
    s.append(T(706, cy - smax * kk - 6, f'σmax = {smax}', 'lbl2') + T(810, cy - smin * kk + 16, f'σmin = {n(smin)}', 'lbl2')
             + T(912, cy - sm * kk - 6, f'σm = {n(sm)}', 'lbl2', 'end'))
    boxes = calc(948, 480, 282, [('f', '1/n = σa/Se + σm/Su'), ('', f'= {n(sa)}/{Se} + {n(sm)}/{Su} = {1 / nG:.3f}'),
                                 ('ans', f'Goodman n = {nG:.2f}'), ('sm', f'Soderberg {nS:.2f}, Gerber {nGe:.2f}')])
    return spec('ae-struct-u3-L4', 'Fatigue &amp;<br>Mean Stress', f'Goodman safety<br>factor <span class="hl">{nG:.2f}</span>', s, boxes,
                'Yield criteria and fatigue')


# ================================================================ unit 4
Z_IXX, Z_IYY, Z_IXY = 666667, 166667, 250000      # the book's Z-section: web 100, flanges 50, walls 2 mm


def zsec(cx, cy, k, w=7, fill=ACC, fo=.35, dash=None, col=None):
    """the Z-section (web 100 mm, top flange +x, bottom flange -x) centred at G = (cx, cy), k px per mm"""
    o = ''
    for (x0, y0, x1, y1) in ((0, 50, 50, 50), (0, -50, 0, 50), (0, -50, -50, -50)):
        o += f'<line x1="{cx + x0 * k:.1f}" y1="{cy - y0 * k:.1f}" x2="{cx + x1 * k:.1f}" y2="{cy - y1 * k:.1f}" stroke-width="{w}"' + \
             (f' stroke="{col}"' if col else '') + (f' stroke-dasharray="{dash}"' if dash else '') + ' stroke-linecap="square"/>'
    return o


def u4L1():
    """unsymmetrical bending of a Z-section: the tilted neutral axis"""
    Ixx, Iyy, Ixy, Mx = Z_IXX, Z_IYY, Z_IXY, 1.0e6
    D = Ixx * Iyy - Ixy ** 2
    k1 = -Mx * Ixy / D; k2 = Mx * Iyy / D
    sA = k2 * 50; sB = k1 * 50 + k2 * 50
    al = math.degrees(math.atan(-k1 / k2))
    s = []
    cx, cy, k = 890, 300, 2.9
    s.append(L(cx - 190, cy, cx + 200, cy, 1, dash='8 5', op=.55) + T(cx + 204, cy + 5, 'x', 'lbl2'))
    s.append(L(cx, cy + 190, cx, cy - 190, 1, dash='8 5', op=.55) + T(cx + 6, cy - 186, 'y', 'lbl2'))
    a = math.radians(al); dx, dy = math.cos(a), -math.sin(a)
    s.append(L(cx - 150 * dx, cy - 150 * dy, cx + 175 * dx, cy + 175 * dy, 2.4, ACC, '14 5 3 5'))
    s.append(T(cx - 150 * dx - 8, cy - 150 * dy + 16, 'neutral axis', 'cut', 'end'))
    s.append(zsec(cx, cy, k, 8))
    s.append(f'<path d="M{cx + 70:.1f} {cy:.1f} A70 70 0 0 0 {cx + 70 * dx:.1f} {cy + 70 * dy:.1f}" stroke="{ACC2}" stroke-width="1.6"/>')
    s.append(T(cx + 78, cy - 34, f'α = {al:.1f}°', 'lift'))
    s.append(dot(cx, cy, LN, 4) + T(cx - 10, cy + 20, 'G', 'lbl', 'end'))
    Ax, Ay, Bx, By = cx, cy - 50 * k, cx + 50 * k, cy - 50 * k
    s.append(dot(Ax, Ay, ACC, 6) + dot(Bx, By, ACC2, 6))
    s.append(T(Ax - 12, Ay - 12, f'A: {sA:+.1f} MPa', 'lbl', 'end') + T(Bx + 4, By - 16, f'B: {sB:.1f} MPa', 'lbl', 'middle'))
    s.append(T(cx - 120, cy - 120, 'tension', 'lbl2', 'middle') + T(cx + 140, cy + 120, 'compression', 'lbl2', 'middle'))
    s.append(T(cx - 186, cy - 8, 'I_xy ignored: 0°', 'lbl2').replace('I_xy', 'I' + '<tspan baseline-shift="sub" font-size="72%">xy</tspan>'))
    s.append(frame(656, 510, 930, 684, 'SECTION', 'web 100, flanges 50, t = 2 mm'))
    for j, (nm, v) in enumerate((('xx', Ixx), ('yy', Iyy), ('xy', Ixy))):
        s.append(T(672, 584 + j * 28, f'{sub("I", nm)} = {n(v, 6)} mm⁴', 'lbl'))
    s.append(T(672, 668, f'M{sub("", "x")} = +1.0 kN·m, M{sub("", "y")} = 0', 'lbl2'))
    boxes = calc(948, 500, 282, [('f', 'σ = k₁x + k₂y'), ('', f'k₁ = {k1:.3f}, k₂ = {k2:.3f} N/mm³'), ('', f'tan α = {-k1:.3f} ÷ {k2:.3f} = {-k1 / k2:.3f}'),
                                 ('ans', f'α = {al:.1f}°')])
    return spec('ae-struct-u4-L1', 'Unsymmetrical<br>Bending', f'The axis tilts<br><span class="hl">{al:.1f}°</span>, not 0°', s, boxes,
                'Symmetrical and unsymmetrical bending', css='h1{font-size:72px}')


def u4L2():
    """the Z-section cantilever: its tip moves sideways as well as down"""
    Ixx, Iyy, Ixy, E, L_, W = Z_IXX, Z_IYY, Z_IXY, 70000, 1200, 500
    D = Ixx * Iyy - Ixy ** 2
    v = -W * L_ ** 3 * Iyy / (3 * E * D); u = W * L_ ** 3 * Ixy / (3 * E * D)
    tot = math.hypot(u, v); ang = math.degrees(math.atan2(-v, u)); v0 = -W * L_ ** 3 / (3 * E * Ixx)
    s = []
    # side elevation
    x0, x1, y0 = 700, 1030, 110
    s.append(hatch_wall(x0, y0 - 26, y0 + 26, 'left'))
    s.append(PL([(x0, y0 - 6), (x1, y0 - 6), (x1, y0 + 6), (x0, y0 + 6)], 1.6, fill=ACC, fo=.14, close=True))
    s.append(AR(x1, y0 + 60, x1, y0 + 8, LN, 0, 1) if False else AR(x1 - 26, y0 - 56, x1 - 26, y0 - 8, ACC, 2.6, 11))
    s.append(T(x1 - 38, y0 - 32, f'W = {W} N', 'lift', 'end') + dimh(x0, x1, y0 + 34, f'L = {n(L_ / 1000)} m', above=False))
    # end view at the tip: before and after (displacements 6 px per mm)
    k, sc = 1.5, 6.0
    gx, gy = 820, 300
    g1x, g1y = gx + u * sc, gy - v * sc
    s.append(zsec(gx, gy, k, 5, dash='5 4', col=LN))
    s.append(zsec(g1x, g1y, k, 6, col=ACC))
    s.append(dot(gx, gy, LN, 4) + dot(g1x, g1y, ACC, 5))
    s.append(AR(gx, gy, g1x, g1y, ACC, 3, 13))
    s.append(AR(gx, gy, gx + u * sc, gy, ACC2, 1.4, 9) + AR(gx + u * sc, gy, g1x, g1y, ACC2, 1.4, 9))
    s.append(T(gx + u * sc / 2 + 20, gy - 10, f'u = {u:.2f} mm', 'lbl', 'middle') + T(g1x + 12, gy + (g1y - gy) / 2 + 12, f'v = {v:.2f} mm'.replace('-', '−'), 'lbl'))
    s.append(T(gx - 20, 432, f'{tot:.2f} mm', 'lift', 'end') + T(gx - 20, 450, f'at {ang:.1f}° below', 'lbl2', 'end'))
    s.append(AR(gx - 120, gy, gx - 120, gy - v0 * sc, LN, 1.4, 8) + T(gx - 112, gy + 16, f'{abs(v0):.2f} mm', 'lbl2')
             + T(gx - 112, gy + 32, 'if ' + sub('I', 'xy') + ' = 0', 'lbl2'))
    s.append(T(gx - 20, gy - 95, 'TIP, END VIEW', 'det', 'start'))
    boxes = calc(1010, 440, 220, [('f', 'u = W L³ I<sub>xy</sub> ÷ 3ED'), ('', f'= {u:.2f} mm sideways'), ('', f'v = −W L³ I<sub>yy</sub> ÷ 3ED'), ('', f'= {v:.2f} mm'.replace('-', '−')),
                                 ('ans', f'{tot:.2f} mm at {ang:.1f}°')])
    return spec('ae-struct-u4-L2', 'Unsymmetrical<br>Deflection', f'It moves more<br><span class="hl">sideways</span> than down', s, boxes,
                'Deflection and thin-wall sections', css='h1{font-size:72px}')


def u4L3():
    """a spar warmed on top: free bow and the stresses when held straight"""
    E, a, h, Tt, Tb = 70000, 23e-6, .100, 35, 5
    dT = Tt - Tb
    R = h / (a * dT); sig = E * a * dT / 2
    s = []
    x0, x1, yc, bow, dpt = 700, 1110, 250, 46, 44
    xm = (x0 + x1) / 2
    def arcpts(off):
        return [(x0 + (x1 - x0) * t, yc + off - bow * 4 * t * (1 - t)) for t in [i / 40 for i in range(41)]]
    top, bot = arcpts(-dpt / 2), arcpts(dpt / 2)
    s.append(PL(top + bot[::-1], 1.8, fill=ACC, fo=.2, close=True))
    s.append(PL(top, 4, ACC) + PL(bot, 4, ACC2))
    s.append(L(x0, yc - dpt / 2 - 40, x1, yc - dpt / 2 - 40, 1, dash='6 4', op=.5))
    s.append(T(xm, yc - bow - dpt / 2 - 14, f'top {Tt} °C', 'lift', 'middle') + T(xm, yc - bow + dpt / 2 + 26, f'bottom {Tb} °C', 'lbl', 'middle'))
    s.append(L(xm, yc - bow + dpt / 2 + 34, xm, 470, 1, ACC2, '8 4 2 4') + L(x0 + 30, yc + 30, xm, 470, .8, ACC2, '4 4', .6) + L(x1 - 30, yc + 30, xm, 470, .8, ACC2, '4 4', .6))
    s.append(T(xm + 10, 440, f'R = {R:.1f} m', 'lift') + T(xm + 10, 460, '(free, not to scale)', 'lbl2'))
    s.append(dimv(x1 + 26, yc - dpt / 2, yc + dpt / 2, f'{n(h * 1000)} mm', side='right'))
    # DETAIL: through the depth, temperature and the held-straight stress
    s.append(frame(656, 494, 930, 684, 'HELD STRAIGHT', 'through the depth'))
    yt_, yb_ = 568, 670
    for x, lab in ((690, 'T (°C)'), (880, 'σ (MPa)')):
        s.append(L(x, yt_ - 4, x, yb_ + 4, 1.4) + T(x, yt_ - 10, lab, 'lbl2', 'middle'))
    s.append(PL([(690, yb_), (690 + Tb * 1.5, yb_), (690 + Tt * 1.5, yt_), (690, yt_)], 1.6, fill=ACC, fo=.25, close=True))
    s.append(T(690 + Tt * 1.5 + 6, yt_ + 10, f'{Tt} °C', 'lbl2') + T(690 + Tb * 1.5 + 6, yb_, f'{Tb} °C', 'lbl2'))
    ks = 1.5
    s.append(PL([(880, yt_), (880 - sig * ks, yt_), (880 + sig * ks, yb_), (880, yb_)], 1.6, fill=ACC2, fo=.25))
    s.append(T(880 - sig * ks - 4, yt_ + 12, f'−{sig:.2f}', 'lbl2', 'end') + T(874, yb_ - 4, f'+{sig:.2f}', 'lbl2', 'end'))
    boxes = calc(948, 480, 282, [('f', '1/R = α ΔT ÷ h'), ('', f'= 23 × 10⁻⁶ × {dT} ÷ {h:.1f}'), ('ans', f'R = {R:.1f} m'),
                                 ('sm', f'held straight: ±E α ΔT/2 = ±{sig:.2f} MPa')])
    return spec('ae-struct-u4-L3', 'Thermal<br>Bending', f'Held straight:<br><span class="hl">±{sig:.0f} MPa</span> from heat', s, boxes,
                'Skew loads and thermal bending')


# ================================================================ unit 5
def u5L1():
    """shear flow in a channel and its shear centre"""
    h, b, t, S = 120, 60, 3, 5000
    Ixx = t * h ** 3 / 12 + 2 * b * t * (h / 2) ** 2
    qc = S / Ixx * t * b * h / 2
    qm = qc + S / Ixx * t * (h / 2) ** 2 / 2
    F = qc * b / 2; e = F * h / S
    xbar = b * t * b / 2 * 2 / (2 * b * t + h * t)
    s = []
    k, kq = 2.3, 2.0
    wx, yt, yb = 930, 300 - h / 2 * k, 300 + h / 2 * k
    xt = wx - b * k
    s.append(L(xt, yt, wx, yt, 7) + L(wx, yt, wx, yb, 7) + L(xt, yb, wx, yb, 7))
    s.append(PL([(xt, yt)] + [(wx, yt - qc * kq)] + [(wx, yt)], 1.4, fill=ACC, fo=.25, close=True))
    s.append(PL([(xt, yb)] + [(wx, yb + qc * kq)] + [(wx, yb)], 1.4, fill=ACC, fo=.25, close=True))
    web = [(wx - (qc + (qm - qc) * (1 - (2 * yy / h) ** 2)) * kq, 300 - yy * k) for yy in [h / 2 - i * h / 40 for i in range(41)]]
    s.append(PL([(wx, yt)] + web + [(wx, yb)], 1.4, fill=ACC, fo=.25, close=True))
    s.append(AR(xt + 20, yt + 14, xt + 90, yt + 14, ACC2, 1.6, 9) + AR(wx - 14, yt + 30, wx - 14, yb - 30, ACC2, 1.6, 9)
             + AR(wx - 20, yb - 14, xt + 50, yb - 14, ACC2, 1.6, 9))
    s.append(T(wx - 10, yt - qc * kq - 6, f'{qc:.2f} N/mm', 'lbl', 'end') + T(wx - qm * kq - 8, 305, f'{qm:.2f}', 'lbl', 'end'))
    xs = wx + e * k
    s.append(L(xs, yt - 90, xs, yb + 40, 1, ACC, '8 4 2 4'))
    s.append(AR(xs, yt - 84, xs, yt - 20, ACC, 3, 13) + T(xs + 10, yt - 56, f'S = {n(S / 1e3)} kN', 'lift'))
    s.append(dot(xs, 300, ACC, 6) + T(xs + 10, 296, 'shear', 'lbl2') + T(xs + 10, 312, 'centre', 'lbl2'))
    s.append(dot(wx - xbar * k, 300, LN, 4) + T(wx - xbar * k - 8, 322, 'G', 'lbl', 'end'))
    s.append(dimh(wx, xs, 350, '') + T(xs + 8, 355, f'e = {e:.1f} mm', 'lbl'))
    s.append(T(xt - 6, yt + 5, f'{b} mm', 'lbl2', 'end') + T(690, 540, f'h = {h} mm, b = {b} mm, t = {t} mm', 'lbl2'))
    boxes = calc(990, 470, 240, [('', f'I<sub>xx</sub> = {n(Ixx, 7)} mm⁴'), ('', f'q: {qc:.2f} → {qm:.2f} N/mm'),
                                 ('f', 'e = 937.5 × 120 ÷ 5000'), ('ans', f'e = {e:.1f} mm')])
    return spec('ae-struct-u5-L1', 'Shear Flow &amp;<br>Shear Centre', f'Load it <span class="hl">{e:.1f} mm</span><br>outside the web', s, boxes,
                'Shear flow and the shear centre')


def u5L2():
    """Bredt-Batho: a single-cell wing box in torsion"""
    b, d, ts, tw, T_, G, Ls = 600, 200, 1.5, 3, 30e6, 27000, 4000
    A = b * d; q = T_ / (2 * A)
    dst = 2 * b / ts + 2 * d / tw; J = 4 * A ** 2 / dst
    rate = T_ / (G * J); th = rate * Ls
    s = []
    k = .5
    fx, fy = 700, 380
    W, H = b * k, d * k
    ddx, ddy = 120, -96
    th_draw = th
    # far end, rotated by the true twist about the box centre
    cxf, cyf = fx + W / 2 + ddx, fy - H / 2 + ddy
    c, sn = math.cos(th_draw), math.sin(th_draw)
    rot = lambda x, y: (cxf + (x * c - y * sn), cyf + (x * sn + y * c))
    far = [rot(-W / 2, -H / 2), rot(W / 2, -H / 2), rot(W / 2, H / 2), rot(-W / 2, H / 2)]
    near = [(fx, fy - H), (fx + W, fy - H), (fx + W, fy), (fx, fy)]
    s.append(PL([(fx + ddx, fy - H + ddy), (fx + W + ddx, fy - H + ddy), (fx + W + ddx, fy + ddy), (fx + ddx, fy + ddy)], 1, dash='5 4', close=True, op=.5))
    s.append(PL(far, 1.6, ACC2, close=True))
    for a_, b_ in zip(near, far):
        s.append(L(*a_, *b_, 1.2, op=.8))
    s.append(PL(near, 2.4, fill=ACC, fo=.16, close=True))
    m = 14
    s.append(AR(fx + 30, fy - H + m, fx + W - 30, fy - H + m, ACC, 2, 10) + AR(fx + W - m, fy - H + 20, fx + W - m, fy - 20, ACC, 2, 10)
             + AR(fx + W - 30, fy - m, fx + 30, fy - m, ACC, 2, 10) + AR(fx + m, fy - 20, fx + m, fy - H + 20, ACC, 2, 10))
    s.append(T(fx + W / 2, fy - H / 2 + 6, f'q = {q:.1f} N/mm', 'lift', 'middle'))
    s.append(f'<path d="M{fx - 34} {fy - H + 6} A70 70 0 0 0 {fx - 34} {fy - 6}" stroke="{ACC2}" stroke-width="2.4"/>' + head(fx - 30, fy - 4, 1.2, ACC2, 12))
    s.append(T(fx - 44, fy - H / 2 + 6, f'T = {n(T_ / 1e6)} kN·m', 'lbl', 'end') if False else T(fx - 2, fy + 40, f'T = {n(T_ / 1e6)} kN·m', 'lbl'))
    s.append(T(far[2][0] + 10, far[2][1] + 4, f'θ = {th:.4f} rad', 'lbl') + T(far[2][0] + 10, far[2][1] + 22, f'over {n(Ls / 1000)} m', 'lbl2'))
    s.append(dimh(fx, fx + W, fy + 70, f'{b} mm', above=False) + T(fx + W + 10, fy - H / 2, f'{d}', 'lbl2'))
    # DETAIL: the walls
    s.append(frame(656, 512, 930, 684, 'SECTION', 'mid-line walls'))
    bx, by, kk = 690, 578, .34
    s.append(L(bx, by, bx + b * kk, by, 2) + L(bx, by + d * kk, bx + b * kk, by + d * kk, 2) + L(bx, by, bx, by + d * kk, 4) + L(bx + b * kk, by, bx + b * kk, by + d * kk, 4))
    s.append(T(bx + b * kk / 2, by - 8, f'skins {ts} mm: τ {q / ts:.1f} MPa', 'lbl2', 'middle') + T(bx + b * kk / 2, by + d * kk + 20, f'webs {tw} mm: τ {q / tw:.1f} MPa', 'lbl2', 'middle'))
    boxes = calc(948, 480, 282, [('f', 'q = T ÷ 2A'), ('', f'= 30 × 10⁶ ÷ (2 × {n(A)})'), ('ans', f'= {q:.1f} N/mm'),
                                 ('', f'J = {J / 1e7:.3f} × 10⁷ mm⁴'), ('sm', f'θ = {th:.4f} rad = {math.degrees(th):.2f}° over 4 m')])
    return spec('ae-struct-u5-L2', 'Closed-Box<br>Torsion', f'One <span class="hl">q</span> flows<br>round every wall', s, boxes,
                'Shear and torsion of closed sections')


def u5L3():
    """two-cell box in torsion: equal twist shares the torque"""
    w1, w2, d, to, tsh, T_, G = 200, 125, 200, 1.5, 2, 20e6, 27000
    A1, A2 = w1 * d, w2 * d
    d1 = (2 * w1 + d) / to + d / tsh; d2 = (2 * w2 + d) / to + d / tsh; d12 = d / tsh
    r = (A2 * d1 + A1 * d12) / (A1 * d2 + A2 * d12)
    q1 = T_ / (2 * A1 + 2 * A2 * r); q2 = r * q1
    rate = (d1 * q1 - d12 * q2) / (2 * A1 * G)
    s = []
    k = 1.25
    x0, y0 = 700, 150
    xs, x2 = x0 + w1 * k, x0 + (w1 + w2) * k
    yb = y0 + d * k
    s.append(PL([(x0, y0), (x2, y0), (x2, yb), (x0, yb)], 2.4, close=True, fill=ACC, fo=.1))
    s.append(L(xs, y0, xs, yb, 4.4, ACC2))
    m = 16
    def loop(xa, xb, col):
        return (AR(xa + 24, y0 + m, xb - 24, y0 + m, col, 2, 10) + AR(xb - m, y0 + 24, xb - m, yb - 24, col, 2, 10)
                + AR(xb - 24, yb - m, xa + 24, yb - m, col, 2, 10) + AR(xa + m, yb - 24, xa + m, y0 + 24, col, 2, 10))
    s.append(loop(x0, xs, ACC) + loop(xs, x2, LN))
    s.append(T((x0 + xs) / 2, (y0 + yb) / 2 - 4, f'q₁ = {q1:.1f}', 'lift', 'middle') + T((x0 + xs) / 2, (y0 + yb) / 2 + 18, 'N/mm', 'lbl2', 'middle'))
    s.append(T((xs + x2) / 2, (y0 + yb) / 2 - 4, f'q₂ = {q2:.1f}', 'lbl', 'middle') + T((xs + x2) / 2, (y0 + yb) / 2 + 18, 'N/mm', 'lbl2', 'middle'))
    s.append(aero.leader(xs, y0 + 40, [(xs - 30, y0 - 26), (xs - 60, y0 - 26)], xs - 66, y0 - 20, f'SHARED WALL {q1 - q2:.1f} N/mm', 'end'))
    s.append(dimh(x0, xs, yb + 30, f'{w1} mm', above=False) + dimh(xs, x2, yb + 30, f'{w2} mm', above=False))
    s.append(dimv(x2 + 24, y0, yb, f'{d} mm', side='right'))
    s.append(T(x0, yb + 84, f'outer walls {to} mm, shared wall {tsh} mm', 'lbl2') + T(x2, y0 - 20, f'T = {n(T_ / 1e6)} kN·m', 'lbl', 'end'))
    boxes = calc(948, 470, 282, [('f', 'equal twist in both cells'), ('', f'q₂ = {r:.4f} q₁; 2A₁q₁ + 2A₂q₂ = T'),
                                 ('ans', f'q₁ = {q1:.1f}, q₂ = {q2:.1f}'), ('sm', f'shared wall τ = {(q1 - q2) / tsh:.1f} MPa; {math.degrees(rate) * 1000:.3f}°/m')])
    return spec('ae-struct-u5-L3', 'Multi-Cell<br>Wing Boxes', f'The shared wall<br>carries just <span class="hl">{q1 - q2:.1f}</span>', s, boxes,
                'Multi-cell boxes and structural idealization')


def u5L4():
    """tapered spar: sloping booms carry part of the shear"""
    Lsp, h0, h1, B, W = 2000, 200, 120, 800, 20000
    hp = (h0 - h1) / Lsp
    def at(z):            # z from the root
        h = h0 - hp * z; M = W * (Lsp - z)
        P = M / h; Pv = 2 * P * hp / 2
        return h, M, P, Pv, (W - Pv) / h
    s = []
    x0, k, kz, yc = 700, 1.1, .2, 290
    X = lambda z: x0 + z * kz
    tp = lambda z: yc - (h0 - hp * z) * k / 2
    bt = lambda z: yc + (h0 - hp * z) * k / 2
    s.append(hatch_wall(x0, tp(0) - 30, bt(0) + 30, 'left'))
    s.append(PL([(X(0), tp(0)), (X(Lsp), tp(Lsp)), (X(Lsp), bt(Lsp)), (X(0), bt(0))], 1.4, fill=ACC, fo=.12, close=True))
    s.append(L(X(0), tp(0), X(Lsp), tp(Lsp), 7) + L(X(0), bt(0), X(Lsp), bt(Lsp), 7))
    s.append(AR(X(Lsp), bt(Lsp) - 40 - 70 + 40, X(Lsp), tp(Lsp) - 4, LN, 0, 1) if False else AR(X(Lsp) + 30, tp(Lsp) - 60, X(Lsp) + 30, tp(Lsp) + 30, ACC, 3, 13))
    s.append(T(X(Lsp) + 18, tp(Lsp) - 66, f'{n(W / 1e3)} kN', 'lift', 'end'))
    for z, lab in ((0, 'root'), (1000, 'mid'), (Lsp, 'tip')):
        h, M, P, Pv, q = at(z)
        xx = X(z) + (24 if z == 0 else (-24 if z == Lsp else 0))
        s.append(L(xx, tp(z) + 14, xx, bt(z) - 14, 1, ACC2, '4 3'))
        s.append(T(xx, bt(z) + 30, f'q = {n(q)}', 'lbl', 'middle') + T(xx, bt(z) + 48, f'{lab}, h = {n(h)}', 'lbl2', 'middle'))
    h, M, P, Pv, q = at(0)
    s.append(T(X(0) + 30, tp(0) - 12, f'boom {n(P / 1e3)} kN', 'lbl') + T(X(0) + 30, bt(0) + 80, '', 'lbl2'))
    s.append(dimh(X(0), X(Lsp), 470, f'{n(Lsp / 1000)} m, booms {B} mm²', above=False))
    # DETAIL: the root boom force and its vertical part
    s.append(frame(656, 500, 930, 684, 'DETAIL', 'root booms'))
    ax, ay = 690, 600
    s.append(AR(ax, ay, ax + 200, ay - 200 * hp * 3, ACC, 2.6, 11) + T(ax + 100, ay - 22, f'P = {n(P / 1e3)} kN', 'lbl', 'middle'))
    s.append(L(ax + 200, ay - 200 * hp * 3, ax + 200, ay, 1.4, ACC2) + T(ax + 208, ay - 8, f'{n(P * hp / 2 / 1e3)} kN each', 'lbl2'))
    s.append(T(668, 650, f'slope {hp / 2:.2f} (drawn ×3); two booms: {n(Pv / 1e3)} kN', 'lbl2'))
    boxes = calc(948, 476, 282, [('', f'booms: 2 × {n(P / 1e3)} × {hp / 2:.2f} = {n(Pv / 1e3)} kN'), ('f', 'root q = (20 000 − 8000) ÷ 200'),
                                 ('ans', f'= {n(at(0)[4])} N/mm'), ('sm', f'S/h would give {n(W / h0)}')])
    return spec('ae-struct-u5-L4', 'Tapered<br>Spars', f'Sloping booms take<br><span class="hl">{n(Pv / 1e3)} kN</span> of shear', s, boxes,
                'Tapered beams and mixed sections')


def u5L5():
    """Wagner tension field in a thin web"""
    W, d, AF, t, AS, b, E, nu = 20000, 400, 500, 1, 200, 300, 70000, .33
    q = W / d; tau = q / t
    ks = 7.60; tcr = ks * PI ** 2 * E / (12 * (1 - nu ** 2)) * (t / b) ** 2
    tan4 = (1 + t * d / (2 * AF)) / (1 + t * b / AS)
    ta = tan4 ** .25; al = math.degrees(math.atan(ta))
    st = 2 * W / (d * t * math.sin(2 * math.radians(al)))
    Pst = W * b * ta / d
    z = 1200
    FT = W * z / d - W / (2 * ta); FB = -W * z / d - W / (2 * ta)
    s = []
    k = .31
    x0, y0, H = 690, 180, d * k
    nb = 4
    x1 = x0 + nb * b * k
    s.append(PL([(x0, y0), (x1, y0), (x1, y0 + H), (x0, y0 + H)], 1.2, close=True, fill=ACC, fo=.1))
    s.append(L(x0, y0, x1, y0, 7) + L(x0, y0 + H, x1, y0 + H, 7))
    for j in range(nb + 1):
        s.append(L(x0 + j * b * k, y0, x0 + j * b * k, y0 + H, 3.4 if 0 < j < nb else 2))
    sl = math.tan(math.radians(al))
    dx = H / sl
    xx = x0 - dx
    while xx < x1:
        a0, a1 = max(xx, x0), min(xx + dx, x1)
        if a1 > a0:
            s.append(L(a0, y0 + (a0 - xx) * sl, a1, y0 + (a1 - xx) * sl, 1.1, ACC2, op=.85))
        xx += 14
    s.append(L(x0, y0 - 40, x0, y0 + H + 40, 1.2, ACC2, '10 4 2 4'))
    s.append(AR(x1 + 26, y0 - 50, x1 + 26, y0 + 30, ACC, 3, 13) + T(x1 + 14, y0 - 30, f'W = {n(W / 1e3)} kN', 'lift', 'end'))
    s.append(AR(x0 - 6, y0, x0 - 46, y0, ACC, 2.6, 11) + T(x0 + 4, y0 - 14, f'F{sub("", "T")} = +{FT / 1e3:.1f} kN', 'lbl', 'start'))
    s.append(AR(x0 - 46, y0 + H, x0 - 6, y0 + H, ACC, 2.6, 11) + T(x0 + 4, y0 + H + 26, f'F{sub("", "B")} = {n(FB / 1e3, 3)} kN', 'lbl', 'start'))
    s.append(f'<path d="M{x1 - b * k + 60:.1f} {y0 + H - 4:.1f} A60 60 0 0 0 {x1 - b * k + 60 * math.cos(math.radians(al)):.1f} {y0 + H - 4 - 60 * math.sin(math.radians(al)):.1f}" stroke="{LN}" stroke-width="1.4"/>')
    s.append(T(x1 - b * k + 70, y0 + H - 30, f'α = {al:.1f}°', 'lbl'))
    s.append(aero.leader(x0 + 2 * b * k, y0 + H / 2, [(x0 + 2 * b * k + 40, y0 + H + 70)], x0 + 2 * b * k + 46, y0 + H + 76, f'STIFFENER {Pst / 1e3:.2f} kN'))
    s.append(dimh(x1 - b * k, x1, y0 + H + 30, f'{b} mm', above=False) + T(x0 + 4, y0 + H + 110, f'cut at z = {n(z / 1000)} m; web {t} mm, d = {d} mm', 'lbl2'))
    boxes = calc(948, 480, 282, [('', f'τ = {n(tau)} N/mm² ≫ τ<sub>cr</sub> = {tcr:.2f}'), ('', f'tan⁴α = {tan4:.2f}, α = {al:.1f}°'),
                                 ('ans', f'σ<sub>t</sub> = {st:.1f} N/mm²'), ('sm', f'stiffener P = {Pst / 1e3:.2f} kN')])
    return spec('ae-struct-u5-L5', 'Tension Field<br>Beams', f'The buckled web<br>works in <span class="hl">tension</span>', s, boxes,
                'Tension fields and open-section torsion')


# ================================================================ unit 6
def _navier(q, a, b, D, N=0.0, terms=39):
    w = 0.0
    for m in range(1, terms + 1, 2):
        for k in range(1, terms + 1, 2):
            kk = (m * PI / a) ** 2 + (k * PI / b) ** 2
            w += 16 * q / (PI ** 2 * m * k) / (D * kk ** 2 - N * (m * PI / a) ** 2) * (-1) ** ((m - 1) // 2 + (k - 1) // 2)
    return w


def u6L1():
    """simply supported square plate under pressure, with and without in-plane load"""
    a, t, E, nu, q, Nx = .8, .004, 70e9, .30, 1000.0, 10000.0
    D = E * t ** 3 / (12 * (1 - nu ** 2))
    w0 = _navier(q, a, a, D); wc = _navier(q, a, a, D, Nx); wt = _navier(q, a, a, D, -Nx)
    Mx = .0479 * q * a ** 2; sg = 6 * Mx / t ** 2 / 1e6
    Ncr = 4 * PI ** 2 * D / a ** 2
    s = []
    cx, cy, sc, kz = 900, 170, .42, 14
    c30, s30 = math.cos(math.radians(30)), math.sin(math.radians(30))
    def P(x, y, wv=0.0):
        return (cx + (x - y) * c30 * sc, cy + (x + y) * s30 * sc + wv * kz)
    N = 10
    grid = [i * 800 / N for i in range(N + 1)]
    wv = lambda x, y: w0 * 1e3 * math.sin(PI * x / 800) * math.sin(PI * y / 800)
    s.append(PL([P(0, 0), P(800, 0), P(800, 800), P(0, 800)], 2.2, close=True, fill=ACC, fo=.08))
    for g_ in grid:
        s.append(PL([P(g_, y, wv(g_, y)) for y in grid], .9, ACC2, op=.8) + PL([P(x, g_, wv(x, g_)) for x in grid], .9, ACC2, op=.8))
    for (x, y) in ((200, 200), (600, 200), (200, 600), (600, 600), (400, 400)):
        px, py = P(x, y, wv(x, y))
        s.append(AR(px, py - 60, px, py - 6, LN, 1.4, 8))
    s.append(T(P(400, 400)[0] + 10, P(400, 400)[1] - 66, f'q = {n(q / 1000)} kPa', 'lbl'))
    pc = P(400, 400, wv(400, 400))
    s.append(dot(*pc, ACC, 5) + T(pc[0] + 12, pc[1] + 34, f'w = {w0 * 1e3:.2f} mm', 'lift'))
    e0, e1 = P(0, 800), P(800, 800)
    s.append(T((e0[0] + e1[0]) / 2 - 40, (e0[1] + e1[1]) / 2 + 30, '800 × 800 × 4 mm', 'lbl2', 'middle'))
    s.append(T(P(800, 0)[0] - 10, P(800, 0)[1] + 26, 'simply supported', 'lbl2', 'end'))
    # DETAIL: centre deflection with an in-plane load
    s.append(frame(656, 494, 930, 684, 'ADD N', f'x = {n(Nx / 1000)} kN/m'))
    kb = 26
    for j, (lab, v) in enumerate((('tension', wt), ('none', w0), ('compression', wc))):
        yy = 560 + j * 38
        s.append(PL([(760, yy), (760 + v * 1e3 * kb, yy), (760 + v * 1e3 * kb, yy + 20), (760, yy + 20)], 1.2,
                    fill=ACC if lab == 'compression' else LN, fo=.6 if lab == 'compression' else .2, close=True))
        s.append(T(752, yy + 15, lab, 'lbl2', 'end') + T(766 + v * 1e3 * kb, yy + 15, f'{v * 1e3:.2f} mm', 'lbl2'))
    boxes = calc(948, 494, 282, [('', f'D = Et³ ÷ 12(1 − ν²) = {D:.1f} N·m'), ('ans', f'w = {w0 * 1e3:.2f} mm'), ('', f'M<sub>x</sub> = {Mx:.1f} N·m/m, σ = {sg:.1f} MPa'),
                                 ('sm', f'N<sub>x</sub>/N<sub>cr</sub> = {Nx / Ncr:.3f}: compression {wc * 1e3:.2f} mm')])
    return spec('ae-struct-u6-L1', 'Bending of<br>Thin Plates', f'In-plane push:<br>it sags <span class="hl">more</span>', s, boxes,
                'Bending of thin plates')


def u6L2():
    """stiffened skin after buckling: the effective width"""
    As, p_, t, E, nu, ss = 200, 150, 1.5, 70000, .3, 100
    scr = 3.615 * E * (t / p_) ** 2
    be = 1.90 * t * math.sqrt(E / ss); Ae = As + be * t; P = ss * Ae; P0 = ss * (As + p_ * t)
    s = []
    k = .95
    x0, ys = 686, 380
    xs = [x0 + 50 + j * p_ * k for j in range(4)]
    xe = x0 + 50 + 3 * p_ * k + 50
    sk = []
    for i in range(301):
        x = x0 + (xe - x0) * i / 300
        dmin = min(abs(x - c) for c in xs)
        amp = 0 if dmin < be / 2 * k * .5 else 7 * math.sin(PI * min(1, (dmin - be * k * .25) / (p_ * k / 2 - be * k * .25)) ** 1)
        sk.append((x, ys - amp))
    s.append(PL(sk, 2.2))
    for c in xs:
        s.append(PL([(c - 18, ys), (c - 18, ys + 4), (c - 6, ys + 4), (c - 6, ys + 50), (c + 18, ys + 50)], 3.4, ACC))
        s.append(PL([(c - be / 2 * k, ys - 3), (c + be / 2 * k, ys - 3), (c + be / 2 * k, ys + 3), (c - be / 2 * k, ys + 3)], 0, fill=ACC, fo=.8, close=True))
    yb0, kq = 300, .9
    s.append(L(x0, yb0, xe, yb0, 1, op=.7))
    for c in xs:
        s.append(PL([(c - be / 2 * k, yb0), (c - be / 2 * k, yb0 - ss * kq), (c + be / 2 * k, yb0 - ss * kq), (c + be / 2 * k, yb0)], 1.6, fill=ACC, fo=.25))
    s.append(L(x0, yb0 - scr * kq, xe, yb0 - scr * kq, 1, ACC2, '5 4'))
    s.append(T(xs[0] + be / 2 * k + 8, yb0 - ss * kq + 14, f'σ = {ss} MPa', 'lbl') + T((xs[2] + xs[3]) / 2, yb0 - scr * kq - 6, f'σ{sub("", "cr")} {scr:.1f}', 'lbl2', 'middle'))
    s.append(dimh(xs[1] - be / 2 * k, xs[1] + be / 2 * k, ys + 84, f'b{sub("", "e")} = {be:.1f} mm', above=False))
    s.append(dimh(xs[2], xs[3], ys - 40, f'pitch {p_} mm'))
    s.append(T(x0, ys + 130, f'skin {t} mm, stringers {As} mm²', 'lbl2'))
    s.append(T(x0, 180, 'STRESS CARRIED, IDEALISED', 'det'))
    boxes = calc(948, 470, 282, [('f', 'b<sub>e</sub> = 1.90 t √(E/σ<sub>s</sub>)'), ('', f'= 1.90 × 1.5 × √700 = {be:.1f} mm'),
                                 ('', f'A<sub>e</sub> = {Ae:.1f} mm²'), ('ans', f'P = {P / 1e3:.1f} kN'),
                                 ('sm', f'unbuckled {P0 / 1e3:.1f} kN: {(1 - P / P0) * 100:.0f} % lost')])
    return spec('ae-struct-u6-L2', 'Effective<br>Width', f'Only <span class="hl">{be:.0f} mm</span> of<br>buckled skin works', s, boxes,
                'Plate buckling and effective width')


def u6L3():
    """crippling of an extruded equal angle: Needham and Gerard"""
    b, t, E, nu, scy = 30, 1.5, 72000, .33, 300
    A = 2 * b * t
    fac = PI ** 2 * E / (12 * (1 - nu ** 2))
    sel = .425 * fac * (t / b) ** 2
    bp = (b + b) / 2
    sN = .316 * math.sqrt(E * scy) / (bp / t) ** .75
    g_ = 2
    sG = .56 * scy * (g_ * t ** 2 / A * math.sqrt(E / scy)) ** .85
    s = []
    # oblique view of the angle; free edges wave, the corner stays straight
    k = 3.0
    ox, oy = 720, 400
    ux, uy = math.cos(math.radians(-28)), math.sin(math.radians(-28))
    Lp = 360
    nw = 4
    def path(fn):
        return [fn(i / 120) for i in range(121)]
    corner = path(lambda u: (ox + Lp * u * ux, oy + Lp * u * uy))
    vfree = path(lambda u: (ox + Lp * u * ux + 9 * math.sin(nw * PI * u), oy + Lp * u * uy - b * k))
    hfree = path(lambda u: (ox + Lp * u * ux + b * k, oy + Lp * u * uy + 9 * math.sin(nw * PI * u)))
    s.append(PL(corner + vfree[::-1], 1.2, fill=ACC, fo=.18, close=True))
    s.append(PL(corner + hfree[::-1], 1.2, fill=ACC, fo=.08, close=True))
    s.append(PL(corner, 3) + PL(vfree, 2.2, ACC2) + PL(hfree, 2.2, ACC2))
    s.append(PL([vfree[0], corner[0], hfree[0]], 3) + PL([vfree[-1], corner[-1], hfree[-1]], 2, op=.8))
    e = corner[-1]
    s.append(AR(e[0] + 70 * ux, e[1] + 70 * uy, e[0] + 8 * ux, e[1] + 8 * uy, ACC, 3, 13))
    s.append(AR(ox - 70 * ux, oy - 70 * uy, ox - 8 * ux, oy - 8 * uy, ACC, 3, 13))
    s.append(T(e[0] + 40, e[1] - 26, 'P', 'lift'))
    s.append(aero.leader(*vfree[40], [(vfree[40][0] - 20, vfree[40][1] - 70), (vfree[40][0] - 60, vfree[40][1] - 70)], vfree[40][0] - 150, vfree[40][1] - 76, 'FREE EDGE WAVES', 'start'))
    s.append(aero.leader(*corner[80], [(corner[80][0] + 30, corner[80][1] + 90), (corner[80][0] + 70, corner[80][1] + 90)], corner[80][0] + 76, corner[80][1] + 96, 'CORNER HOLDS'))
    # DETAIL: section and the three stresses
    s.append(frame(656, 494, 930, 684, 'DETAIL', 'legs 30 mm, t = 1.5 mm'))
    sx, sy, kk = 680, 600, 2.0
    s.append(PL([(sx, sy - b * kk), (sx, sy), (sx + b * kk, sy)], 4))
    bx, sc = 760, .55
    for j, (lab, v, col) in enumerate((('local buckling', sel, LN), ('Gerard', sG, LN), ('Needham', sN, ACC))):
        yy = 566 + j * 30
        s.append(PL([(bx, yy), (bx + v * sc, yy), (bx + v * sc, yy + 16), (bx, yy + 16)], 1.2, fill=col, fo=.65 if col == ACC else .2, close=True))
        s.append(T(bx + v * sc + 6, yy + 13, f'{v:.1f}', 'lbl2') + T(bx + 2, yy - 3, lab, 'lbl2'))
    s.append(L(bx + scy * sc, 540, bx + scy * sc, 660, 1, ACC2, '4 3') + T(bx + scy * sc - 4, 676, f'σcy {scy}', 'lbl2', 'end'))
    boxes = calc(948, 480, 282, [('', f'local: σ<sub>el</sub> = {sel:.1f} MPa (k = 0.425)'), ('', f'Needham, b′/t = {n(bp / t)}:'),
                                 ('ans', f'σ<sub>cs</sub> = {sN:.1f} MPa'), ('sm', f'P = {sN * A / 1e3:.1f} kN; Gerard {sG:.1f} MPa, {sG * A / 1e3:.1f} kN')])
    return spec('ae-struct-u6-L3', 'Crippling<br>Stress', f'Corners carry it<br>to <span class="hl">{sN:.0f} MPa</span>', s, boxes,
                'Crippling and flexural-torsional buckling')


def u6L4():
    """an unsymmetric two-ply [0/90] laminate curls when pulled"""
    Q11, Q22, Q12, Q66, tp, Nx = 140.91e3, 10.06e3, 3.02e3, 5.00e3, .125, 10.0
    def Qb(th):
        return [[Q11, Q12, 0], [Q12, Q22, 0], [0, 0, Q66]] if th == 0 else [[Q22, Q12, 0], [Q12, Q11, 0], [0, 0, Q66]]
    plies = [(0, -tp, 0), (90, 0, tp)]
    A = [[sum(Qb(th)[i][j] * (z1 - z0) for th, z0, z1 in plies) for j in range(3)] for i in range(3)]
    B = [[sum(Qb(th)[i][j] * (z1 ** 2 - z0 ** 2) / 2 for th, z0, z1 in plies) for j in range(3)] for i in range(3)]
    Dm = [[sum(Qb(th)[i][j] * (z1 ** 3 - z0 ** 3) / 3 for th, z0, z1 in plies) for j in range(3)] for i in range(3)]
    M = [A[i] + B[i] for i in range(3)] + [B[i] + Dm[i] for i in range(3)]
    rhs = [Nx, 0, 0, 0, 0, 0]
    # solve the 6 x 6 system (Gauss-Jordan)
    m = [row[:] + [rhs[i]] for i, row in enumerate(M)]
    for c in range(6):
        pr = max(range(c, 6), key=lambda r: abs(m[r][c])); m[c], m[pr] = m[pr], m[c]
        for r in range(6):
            if r != c and m[c][c]:
                f_ = m[r][c] / m[c][c]
                m[r] = [m[r][j] - f_ * m[c][j] for j in range(7)]
    x = [m[i][6] / m[i][i] for i in range(6)]
    ex0, kx = x[0], x[3]; R = 1 / kx
    s = []
    # exploded plies in oblique view
    def ply(x0, y0, wdt, dep, fibres_along):
        o = PL([(x0, y0), (x0 + wdt, y0), (x0 + wdt + dep * .8, y0 - dep * .5), (x0 + dep * .8, y0 - dep * .5)], 1.6, close=True, fill=ACC, fo=.12)
        if fibres_along:
            for j in range(1, 12):
                f_ = j / 12
                o += L(x0 + dep * .8 * f_, y0 - dep * .5 * f_, x0 + wdt + dep * .8 * f_, y0 - dep * .5 * f_, .9, ACC2, op=.8)
        else:
            for j in range(1, 16):
                xx = x0 + wdt * j / 16
                o += L(xx, y0, xx + dep * .8, y0 - dep * .5, .9, ACC2, op=.8)
        return o
    s.append(ply(700, 240, 280, 110, False) + T(1020, 214, '90° ply (top)', 'lbl'))
    s.append(ply(700, 330, 280, 110, True) + T(1020, 304, '0° ply (bottom)', 'lbl'))
    s.append(T(700, 360, f'each {tp} mm; Q₁₁ = 140.91, Q₂₂ = 10.06 GPa', 'lbl2'))
    # the strip curls: an arc of radius R (to scale, 1 mm = 1.2 px)
    k = 1.2
    cx_, cy_ = 800, 470
    rr = R * k
    a0, a1 = math.radians(200), math.radians(340)
    arc = [(cx_ + rr * math.cos(a0 + (a1 - a0) * i / 40), 560 + rr * math.sin(a0 + (a1 - a0) * i / 40) + rr * .0) for i in range(41)]
    base = max(p[1] for p in arc)
    arc = [(px, py - (base - 470) + 0) for px, py in arc]
    s.append(PL(arc, 4, ACC))
    s.append(AR(arc[0][0] - 8, arc[0][1] + 10, arc[0][0] - 54, arc[0][1] + 34, ACC2, 2.4, 11) + AR(arc[-1][0] + 8, arc[-1][1] + 10, arc[-1][0] + 54, arc[-1][1] + 34, ACC2, 2.4, 11))
    s.append(T(cx_, min(p[1] for p in arc) - 12, f'pulled by N{sub("", "x")} = {n(Nx)} N/mm: it curls', 'lbl', 'middle'))
    s.append(T(cx_, 620, f'radius ≈ {R:.0f} mm', 'lift', 'middle') + T(cx_, 640, '(to scale)', 'lbl2', 'middle'))
    boxes = calc(948, 470, 282, [('', f'A₁₁ = {A[0][0]:,.0f} N/mm'.replace(',', ' ')), ('', f'B₁₁ = {B[0][0]:,.1f} N: B ≠ 0'.replace(',', ' ').replace('-', '−')),
                                 ('', f'ε<sub>x</sub>⁰ = {ex0 * 1e3:.2f} × 10⁻³'), ('ans', f'κ<sub>x</sub> = {kx * 1e2:.2f} × 10⁻² mm⁻¹')])
    return spec('ae-struct-u6-L4', 'Composite<br>Laminates', f'B ≠ 0: a pull<br>makes it <span class="hl">curl</span>', s, boxes,
                'Composite plies and laminates')


def u6L5():
    """static divergence of a wing section"""
    Kt, e, S, a1, rho = 200e3, .15, 4.0, 5.7, 1.225
    qD = Kt / (e * S * a1); VD = math.sqrt(2 * qD / rho)
    s = []
    # wing section with the flexural axis, the aerodynamic centre ahead of it and the torsion spring
    ox, oy, c = 700, 200, 330
    tt = lambda x: .12 / .2 * (.2969 * math.sqrt(x) - .126 * x - .3516 * x ** 2 + .2843 * x ** 3 - .1015 * x ** 4)
    xs = [(1 - math.cos(PI * i / 40)) / 2 for i in range(41)]
    up = [(ox + x * c, oy - tt(x) * c) for x in xs]; lo = [(ox + x * c, oy + tt(x) * c) for x in xs]
    s.append(PL(up + lo[::-1], 2, close=True, fill=ACC, fo=.18))
    xa, xf = ox + .25 * c, ox + .25 * c + 76
    s.append(L(ox - 20, oy, ox + c + 20, oy, .8, dash='8 4 2 4', op=.6))
    s.append(AR(xa, oy - 6, xa, oy - 96, ACC, 3, 13) + T(xa - 10, oy - 76, 'L', 'lift', 'end') + T(xa - 4, oy + 46, 'AC', 'lbl', 'middle'))
    s.append(dot(xa, oy, ACC, 5) + dot(xf, oy, LN, 6))
    s.append(f'<path d="M{xf + 22} {oy - 10} A24 24 0 1 1 {xf + 6} {oy + 22}" stroke="{ACC2}" stroke-width="2"/>' + T(xf + 30, oy + 40, sub('K', 'θ') + ' = 200 kN·m/rad', 'lbl'))
    s.append(T(xf + 4, oy - 34, 'flexural axis', 'lbl2', 'middle'))
    s.append(dimh(xa, xf, oy + 70, f'e = {e} m', above=False))
    s.append(T(ox + c + 26, oy - 40, 'twist adds lift,', 'lbl2') + T(ox + c + 26, oy - 24, 'lift adds twist', 'lbl2'))
    # twist magnification 1/(1 - q/qD) against speed
    px0, py0, kx, ky = 700, 470, 1.15, 26
    s.append(axes(px0, py0, 380, 160, 'V (m/s)', 'twist × 1/(1 − q/q_D)'.replace('q_D', 'q<tspan baseline-shift="sub" font-size="72%">D</tspan>')))
    pts = []
    for i in range(200):
        V = VD * .985 * i / 199
        mg = 1 / (1 - (V / VD) ** 2)
        if mg > 6.5:
            break
        pts.append((px0 + V * kx, py0 - mg * ky))
    s.append(PL(pts, 2.4))
    s.append(L(px0 + VD * kx, py0, px0 + VD * kx, py0 - 170, 1.6, ACC, '7 4'))
    s.append(T(px0 + VD * kx + 8, py0 - 150, f'V{sub("", "D")} = {VD:.0f} m/s', 'lift'))
    s.append(L(px0 - 4, py0 - ky, px0, py0 - ky, 1) + T(px0 - 8, py0 - ky + 5, '1', 'lbl2', 'end'))
    boxes = calc(948, 486, 282, [('f', 'q<sub>D</sub> = K<sub>θ</sub> ÷ (e S a₁)'), ('', f'= 200 000 ÷ {e * S * a1:.2f} = {n(qD)} N/m²'),
                                 ('', 'V<sub>D</sub> = √(2 q<sub>D</sub> ÷ ρ)'), ('ans', f'= {VD:.0f} m/s')])
    return spec('ae-struct-u6-L5', 'Wing<br>Divergence', f'Past <span class="hl">{VD:.0f} m/s</span><br>the twist runs away', s, boxes,
                'Vibration, flutter and shear buckling')


# ================================================================ all lessons, in order
def specs():
    only = [k for k in os.environ.get('T16_ONLY', '').split(',') if k]
    fns = sorted((k for k, v in globals().items() if callable(v) and k[:1] == 'u' and k[1:2].isdigit()), key=lambda k: (int(k[1]), int(k[3:])))
    return [globals()[k]() for k in fns if not only or k in only]
