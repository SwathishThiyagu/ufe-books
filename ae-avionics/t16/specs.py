"""t16 thumbnails for Avionics and Aircraft Systems (ae-avionics), aero look (red-planet blueprint, t16_looks.py).
One spec per lesson, each drawn from that lesson's own book worked example (books/aero/ae-avionics/ae-avionics-u<N>.html).
Every number on a drawing or in a calc box is computed here from the book's givens.
Build: python3 t16_split.py build specs.py <out dir>   (t16_split.py and t16_looks.py from the data pack, thumbs/t16_split/)"""
import json, math, os, sys

_here = os.path.dirname(os.path.abspath(__file__))
for _p in (os.environ.get('T16_TOOL', ''), os.path.join(_here, '..', 'tool'), _here):
    if _p and os.path.exists(os.path.join(_p, 't16_looks.py')) and _p not in sys.path:
        sys.path.insert(0, _p)
from t16_looks import aero, arrowhead

LN, ACC, ACC2, BG = aero.LN, aero.ACC, aero.ACC2, aero.BG
SUBJECT = 'AVIONICS &amp; AIRCRAFT SYSTEMS'
SKY, GRD = '#2A5C8A', '#7A4A2A'
CSS = f"""
.val{{font:700 17px 'IBM Plex Sans';fill:#FFF7F2;stroke:none}}
.big{{font:800 24px 'IBM Plex Sans';fill:{ACC};stroke:none}}
.mid{{font:700 20px 'IBM Plex Sans';fill:#FFF7F2;stroke:none}}
.mono{{font:600 13px 'IBM Plex Mono';fill:{LN};stroke:none}}
.calc{{padding:8px 12px !important;font:600 15px/1.42 'IBM Plex Sans' !important}}
.calc .f{{font:700 17px/1.4 'IBM Plex Sans' !important}}
.calc .ans{{font:800 18px/1.35 'IBM Plex Sans' !important}}
.calc .sm{{font:600 13px/1.4 'IBM Plex Sans' !important}}
"""

HOOKS = {}
for _f in (os.path.join(_here, '..', 'thumbs.json'), os.path.join(_here, 'thumbs.json')):
    if os.path.exists(_f):
        HOOKS = {k: v['hook'] for k, v in json.load(open(_f, encoding='utf-8'))['lessons'].items()}
        break


# ---------------------------------------------------------------- number text
def n(v, nd=1):
    """fixed decimals with a thin space every three digits: 17775 -> '17 775'"""
    s = f'{v:,.{nd}f}'.replace(',', ' ')
    return s.replace('-', '−')


def sig(v, d=4):
    return f'{v:.{d}g}'


# ---------------------------------------------------------------- drawing helpers (page coordinates)
def T(x, y, t, cls='lbl', a='start', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{a}" {extra}>{t}</text>'


def L(x0, y0, x1, y1, sw=1.6, col=None, dash=None, op=None):
    c = f' stroke="{col}"' if col else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' stroke-opacity="{op}"' if op else ''
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke-width="{sw}"{c}{d}{o}/>'


def R(x, y, w, h, sw=1.6, fill=None, fo=None, col=None, rx=0, dash=None):
    f = f' fill="{fill}"' if fill else ''
    o = f' fill-opacity="{fo}"' if fo is not None else ''
    c = f' stroke="{col}"' if col else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" stroke-width="{sw}"{f}{o}{c}{d}/>'


def C(x, y, r, sw=1.6, fill=None, fo=None, col=None, dash=None):
    f = f' fill="{fill}"' if fill else ''
    o = f' fill-opacity="{fo}"' if fo is not None else ''
    c = f' stroke="{col}"' if col else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" stroke-width="{sw}"{f}{o}{c}{d}/>'


def PATH(d, sw=1.6, fill=None, fo=None, col=None, dash=None):
    f = f' fill="{fill}"' if fill else ''
    o = f' fill-opacity="{fo}"' if fo is not None else ''
    c = f' stroke="{col}"' if col else ''
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" stroke-width="{sw}"{f}{o}{c}{dd}/>'


def poly(pts, sw=1.6, fill=None, fo=None, col=None, closed=True):
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + ('Z' if closed else '')
    return PATH(d, sw, fill, fo, col)


def tip(x, y, ang, col=LN, s=9):
    """arrowhead with its point at (x, y), pointing along angle ang (radians, page coordinates)"""
    bx, by = x - s * math.cos(ang), y - s * math.sin(ang)
    px, py = -math.sin(ang) * s * .45, math.cos(ang) * s * .45
    return f'<polygon points="{x:.1f},{y:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{col}" stroke="none"/>'


def AR(x0, y0, x1, y1, col=LN, sw=1.6, s=9, dash=None, both=False):
    a = math.atan2(y1 - y0, x1 - x0)
    bx, by = x1 - s * .8 * math.cos(a), y1 - s * .8 * math.sin(a)
    ax, ay = (x0 + s * .8 * math.cos(a), y0 + s * .8 * math.sin(a)) if both else (x0, y0)
    out = L(ax, ay, bx, by, sw, col, dash) + tip(x1, y1, a, col, s)
    if both:
        out += tip(x0, y0, a + math.pi, col, s)
    return out


def DIM(x0, y0, x1, y1, text, off=14, cls='dimt'):
    """a dimension line with both arrowheads and its text beside the middle"""
    a = math.atan2(y1 - y0, x1 - x0)
    mx, my = (x0 + x1) / 2 - math.sin(a) * off, (y0 + y1) / 2 + math.cos(a) * off
    return AR(x0, y0, x1, y1, LN, 1, 8, both=True) + T(mx, my + 5, text, cls, 'middle')


def BLK(x, y, w, h, t, sub=None, col=None, fill=BG, fo=.6, cls='lbl'):
    s = R(x, y, w, h, 1.8, fill, fo, col)
    if sub:
        s += T(x + w / 2, y + h / 2 - 3, t, cls, 'middle') + T(x + w / 2, y + h / 2 + 15, sub, 'lbl2', 'middle')
    else:
        s += T(x + w / 2, y + h / 2 + 5, t, cls, 'middle')
    return s


def ARC(cx, cy, r, a0, a1, sw=1.2, col=None):
    """arc in degrees, page angles (0 = +x, clockwise positive since y runs down)"""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 1 if a1 > a0 else 0
    return PATH(f'M{x0:.1f} {y0:.1f} A{r} {r} 0 {large} {sweep} {x1:.1f} {y1:.1f}', sw, col=col)


def hatch(x0, y0, x1, step=8, ln=8):
    return ''.join(L(x, y0, x - ln, y0 + ln, 1) for x in range(int(x0) + ln, int(x1) + 1, step))


def leader(px, py, pts, tx, ty, text, anchor='start'):
    return aero.leader(px, py, pts, tx, ty, text, anchor)


def calc(x, y, w, f, lines, ans, sm=None):
    body = f'<div class="ct">BOOK EXAMPLE</div><div class="f">{f}</div>' + ''.join(f'<div>{l}</div>' for l in lines)
    body += f'<div class="ans">{ans}</div>' + (f'<div class="sm">{sm}</div>' if sm else '')
    return f'<div class="calc" style="left:{x}px;top:{y}px;width:{w}px">{body}</div>'


def spec(key, title, take, parts, boxes, page_title):
    return dict(key=key, dept='aero', subject=SUBJECT, title=title, question=HOOKS.get(key, ''), takeaway=take,
                drawing=aero.lines(''.join(parts)), boxes=boxes, css=CSS, page_title=page_title)


# ================================================================ unit 1
def u1_l1():
    """elevator linkage: 120 mm of column for 25 deg, 80 mm horn, 60 N pilot force"""
    travel, ang, horn, F = 120, 25, 80, 60
    rad = math.radians(ang)
    G = travel / 1000 / rad                      # m/rad
    H = F * G                                    # N m
    rod = H / (horn / 1000)                      # N
    arc_mm = horn * rad
    MA = rod / F
    s = []
    # cabin floor and the column, neutral dashed and pulled back solid
    px, py = 730, 470
    s.append(L(660, py + 2, 880, py + 2, 2) + hatch(660, py + 2, 880))
    s.append(T(668, py + 30, 'CABIN FLOOR', 'lbl2'))
    top0 = (px - 40, 205); top1 = (px + 42, 208)
    s.append(L(px, py, *top0, 2, dash='7 5', op=.5))
    s.append(L(px, py, *top1, 3.2) + C(px, py, 6, 2, BG))
    s.append(PATH(f'M{top1[0] - 22} {top1[1] - 4} h44', 5))
    s.append(ARC(px, py, 268, -98.5, -81, 1.2, ACC2))
    s.append(tip(px + 41, 203, math.radians(8), ACC2, 9))
    s.append(T(px - 6, 178, f'{travel} mm', 'val', 'middle'))
    s.append(AR(top1[0] + 34, top1[1] + 6, top1[0] + 94, top1[1] + 6, ACC, 3, 13))
    s.append(T(top1[0] + 36, top1[1] - 8, f'PILOT {F} N', 'lbl'))
    s.append(T(px - 52, 300, 'CONTROL', 'lbl', 'end') + T(px - 52, 318, 'COLUMN', 'lbl', 'end'))
    # rod from the column (above the pivot) aft to the horn
    att = (px + 9, py - 60)
    hx, hy = 1066, 300                           # elevator hinge
    hr = 64                                      # horn arm drawn
    htip = (hx + hr * math.sin(rad), hy + hr * math.cos(rad))
    s.append(L(*att, *htip, 3, ACC))
    s.append(C(*att, 4, 1.6, BG) + C(*htip, 4, 1.6, BG))
    s.append(T(880, 392, 'PUSH-PULL ROD', 'lbl'))
    s.append(T(880, 414, f'{n(rod)} N', 'big'))
    # stabiliser, horn and the elevator raised 25 deg (trailing edge up)
    s.append(PATH(f'M{hx - 4} {hy - 7} L960 {hy - 9} Q920 {hy - 8} 912 {hy} Q920 {hy + 8} 960 {hy + 8} L{hx - 4} {hy + 7}', 2, BG, .55))
    s.append(T(930, hy - 22, 'STABILISER', 'lbl2'))
    ch = 150
    te = (hx + ch * math.cos(rad), hy - ch * math.sin(rad))
    nx, ny = -math.sin(rad), -math.cos(rad)
    s.append(PATH(f'M{hx + 7 * nx:.1f} {hy + 7 * ny:.1f} L{te[0]:.1f} {te[1]:.1f} L{hx - 7 * nx:.1f} {hy - 7 * ny:.1f} Z', 2, ACC, .25))
    s.append(L(hx, hy, hx + ch, hy, 1, dash='6 4', op=.6))
    s.append(L(hx, hy, *htip, 3.4) + C(hx, hy, 6, 2, BG))
    s.append(ARC(hx, hy, 112, -ang, 0, 1.4, ACC2) + T(hx + 122, hy - 18, f'{ang}°', 'mid'))
    s.append(T(te[0] - 4, te[1] - 18, 'ELEVATOR', 'lbl', 'end'))
    s.append(leader((hx + htip[0]) / 2, (hy + htip[1]) / 2, [(1130, 352), (1180, 352)], 1180, 345, f'HORN {horn} mm', 'end'))
    s.append(T(1060, 440, f'HINGE MOMENT  {n(H, 2)} N·m', 'lbl', 'middle'))
    # detail: the work balance
    s.append(R(660, 530, 254, 120, 1, dash='4 4'))
    s.append(T(672, 552, 'WORK CHECK', 'det'))
    for i, (lab, f_, d_, w) in enumerate((('PILOT', F, travel, ACC2), ('HORN', rod, arc_mm, ACC))):
        y = 576 + i * 36
        s.append(T(672, y + 12, lab, 'lbl2') + R(730, y, f_ * 0.2, 14, 1, w, .35, w))
        s.append(T(902, y + 12, f'{n(f_)} N × {n(d_)} mm', 'dimt', 'end'))
    s.append(T(787, 646, f'= {n(F * travel, 0)} N·mm at both ends', 'lbl2', 'middle'))
    boxes = calc(936, 476, 280, 'G = travel ÷ angle', [f'= {travel} mm ÷ {ang}° = {travel / ang:g} mm/deg', f'H = {F} × {G:.4f} = {n(H, 2)} N·m',
                 f'rod = {n(H, 2)} ÷ 0.0{horn} m'], f'= {n(rod)} N, MA {MA:.2f}')
    return spec('ae-avionics-u1-L1', 'Rods &amp;<br>Cables', 'A small hand force,<br><span class="hl">3.44×</span> at the horn', s, boxes,
                'Flight controls: rods and cables')


def u1_l2():
    """fully powered elevator: S 4 m2, c 0.5 m, Ch 0.15 at 100 m/s; pilot 200 N through 0.30 m/rad; actuator arm 0.10 m at 20.7 MPa"""
    rho, V, S, c, Ch = 1.225, 100, 4, .5, .15
    q = .5 * rho * V ** 2
    M = q * S * c * Ch
    pilot = 200 * .30
    boost = M / pilot
    hyd = M - pilot
    Fa = hyd / .10
    A = Fa / 20.7e6
    q2 = .5 * rho * 200 ** 2
    M2 = q2 * S * c * Ch
    s = []
    hx, hy = 1010, 250
    # stabiliser and elevator
    s.append(PATH(f'M{hx - 6} {hy - 9} L820 {hy - 11} Q770 {hy - 10} 760 {hy} Q770 {hy + 10} 820 {hy + 10} L{hx - 6} {hy + 9}', 2, BG, .55))
    a = math.radians(12)
    te = (hx + 170 * math.cos(a), hy + 170 * math.sin(a))
    s.append(PATH(f'M{hx} {hy - 9} L{te[0]:.1f} {te[1]:.1f} L{hx} {hy + 9} Z', 2, ACC, .25) + C(hx, hy, 6, 2, BG))
    s.append(T(te[0] - 10, hy - 34, 'ELEVATOR', 'lbl', 'end') + T(te[0] - 10, hy - 16, 'S = 4 m², c = 0.5 m', 'lbl2', 'end'))
    # airflow
    for y in (150, 176):
        s.append(AR(700, y, 840, y, ACC2, 1.6, 9))
    s.append(T(700, 138, f'V = {V} m/s   q = {n(q, 0)} Pa', 'lbl'))
    # actuator arm down from the hinge, actuator body anchored to structure ahead
    arm = (hx - 6, hy + 70)
    s.append(L(hx, hy, *arm, 4) + C(*arm, 5, 2, BG))
    s.append(T(hx + 12, hy + 74, 'ARM 0.10 m', 'lbl2'))
    bx0, bx1, by = 760, 900, hy + 70
    s.append(R(bx0, by - 20, bx1 - bx0, 40, 2, BG, .6))
    s.append(R(bx0 + 70, by - 18, 10, 36, 1.2, LN, .8))
    s.append(L(bx0 + 80, by, arm[0], arm[1], 5))
    s.append(L(bx0 - 22, by - 30, bx0 - 22, by + 30, 2) + ''.join(L(bx0 - 22, y, bx0 - 32, y + 10, 1) for y in range(int(by - 28), int(by + 24), 8)))
    s.append(L(bx0 - 22, by, bx0, by, 3))
    s.append(T(bx0 + 70, by + 42, f'ACTUATOR  {n(A * 1e4, 2)} cm²', 'lbl', 'middle'))
    # servo valve and lines
    vx, vy = 800, 400
    s.append(BLK(vx, vy, 120, 44, 'SERVO VALVE'))
    s.append(L(vx + 30, vy, vx + 30, by + 20, 2, ACC) + L(vx + 90, vy, vx + 90, by + 20, 2, ACC2))
    s.append(T(vx + 136, vy + 18, 'PRESSURE 20.7 MPa', 'lbl2') + T(vx + 136, vy + 36, '(3000 psi)', 'lbl2'))
    s.append(AR(670, vy + 22, vx - 4, vy + 22, LN, 2, 10))
    s.append(T(672, vy + 50, 'PILOT 200 N', 'lbl') + T(672, vy + 68, 'G = 0.30 m/rad', 'lbl2'))
    # share of the hinge moment
    s.append(T(668, 540, 'HINGE MOMENT SHARE', 'det'))
    W = 250
    s.append(R(668, 556, W, 22, 1.2, ACC, .55, ACC) + R(668, 556, W * pilot / M, 22, 1.2, ACC2, .9, ACC2))
    s.append(T(668, 600, f'pilot {n(pilot, 0)} N·m', 'lbl2') + T(668 + W, 600, f'hydraulics {n(hyd)} N·m', 'lbl2', 'end'))
    s.append(T(668, 630, f'{hyd / M * 100:.1f} % from the actuator', 'val'))
    boxes = calc(940, 470, 284, f'M = q S c C<sub>h</sub> = {n(M)} N·m', [f'= {n(q, 0)} × 4 × 0.5 × 0.15', f'boost = {n(M)} ÷ {pilot:g} = {boost:.1f}',
                 f'A = {n(Fa, 0)} N ÷ 20.7 MPa'], f'= {A * 1e4:.2f} cm² of piston', f'at 200 m/s: {n(M2, 0)} N·m')
    return spec('ae-avionics-u1-L2', 'Powered<br>Controls', 'The actuator does<br><span class="hl">96.7 %</span> of the work', s, boxes,
                'Powered controls and Q-feel')


def u1_l3():
    """roll channel: Kp 3, Kr 0.8; 4 deg bank error, rolling right at 2 deg/s"""
    Kp, Kr, e, p = 3, .8, 4, 2
    prop, rate = Kp * e, Kr * p
    d = prop - rate
    share = rate / prop * 100
    s = []
    y = 250
    def sumj(x, y):
        return C(x, y, 16, 2, BG) + L(x - 10, y, x + 10, y, 1.4) + L(x, y - 10, x, y + 10, 1.4)
    s.append(T(660, y - 30, 'BANK', 'lbl2') + T(660, y - 14, 'COMMAND', 'lbl2'))
    s.append(AR(660, y, 744, y, LN, 2))
    s.append(sumj(760, y) + T(736, y - 8, '+', 'val') + T(768, y + 38, '−', 'val'))
    s.append(AR(776, y, 840, y, ACC2, 2) + T(808, y - 14, f'e = {e}°', 'val', 'middle'))
    s.append(BLK(840, y - 28, 92, 56, f'K<tspan baseline-shift="sub" font-size="10">p</tspan> = {Kp}', cls='mid'))
    s.append(AR(932, y, 994, y, ACC2, 2) + T(962, y - 14, f'{prop}°', 'val', 'middle'))
    s.append(sumj(1010, y) + T(986, y - 8, '+', 'val') + T(1018, y + 38, '−', 'val'))
    s.append(AR(1026, y, 1060, y, ACC, 3) + L(1060, y, 1060, y + 96, 3, ACC))
    s.append(AR(1060, y + 96, 1060, y + 120, ACC, 3, 12))
    s.append(T(1072, y + 60, f'δ = {d:g}°', 'big'))
    s.append(BLK(990, y + 122, 150, 56, 'AIRCRAFT', 'roll'))
    # rate feedback and attitude feedback
    s.append(L(990, y + 150, 900, y + 150, 2) + AR(900, y + 150, 900, y + 128, LN, 2))
    s.append(BLK(856, y + 72, 88, 52, f'K<tspan baseline-shift="sub" font-size="10">r</tspan> = {Kr}', cls='mid'))
    s.append(L(900, y + 72, 900, y + 50, 2, ACC2) + L(900, y + 50, 1010, y + 50, 2, ACC2) + AR(1010, y + 50, 1010, y + 18, ACC2, 2))
    s.append(T(866, y + 168, f'p = {p}°/s', 'val'))
    s.append(T(910, y + 44, f'{rate:g}°', 'val'))
    s.append(L(1065, y + 178, 1065, y + 214, 2) + L(1065, y + 214, 760, y + 214, 2) + AR(760, y + 214, 760, y + 18, LN, 2))
    s.append(T(780, y + 232, 'BANK ANGLE FEEDBACK', 'lbl2'))
    # rear view of the aircraft, 4 deg left of the command
    cx, cy = 820, 120
    r = math.radians(-e)
    def rot(x, y_):
        return (cx + x * math.cos(r) - y_ * math.sin(r), cy + x * math.sin(r) + y_ * math.cos(r))
    s.append(L(cx - 140, cy, cx + 140, cy, 1, dash='8 5', op=.6) + T(cx + 146, cy + 4, 'COMMAND', 'lbl2'))
    s.append(poly([rot(-130, 0), rot(130, 0)], 3, closed=False) + C(cx, cy, 14, 2, BG) + poly([rot(0, -14), rot(0, -46)], 2.4, closed=False))
    s.append(ARC(cx, cy, 120, 180 - e, 180, 1.4, ACC2) + T(cx - 150, cy + 34, f'{e}° left of command', 'val'))
    boxes = calc(940, 488, 270, 'δ = K<sub>p</sub> e − K<sub>r</sub> p', [f'= {Kp} × {e} − {Kr} × {p}', f'= {prop} − {rate:g}'], f'= {d:g}° right aileron',
                 f'rate share {rate:g} ÷ {prop} = {share:.1f} %')
    return spec('ae-avionics-u1-L3', 'Fly-by-Wire<br>&amp; Autopilot', 'Rate feedback<br><span class="hl">damps</span> the roll', s, boxes,
                'Fly-by-wire and the autopilot')


def u1_l4():
    """FADEC: corrected N1 97.0 %, physical limit 100.0 %, N1 = N1c sqrt(T1/288.15)"""
    N1c, lim = 97.0, 100.0
    rows = []
    for t in (-10, 15, 40):
        th = (t + 273.15) / 288.15
        ask = N1c * math.sqrt(th)
        rows.append((t, th, math.sqrt(th), ask, min(ask, lim)))
    hot_c = lim / rows[2][2]
    s = []
    # turbofan section: nacelle, fan, core
    x0, y0 = 690, 110
    s.append(PATH(f'M{x0} {y0} Q{x0 + 30} {y0 - 14} {x0 + 120} {y0 - 12} L{x0 + 300} {y0 - 6} Q{x0 + 330} {y0} {x0 + 340} {y0 + 20}', 2))
    s.append(PATH(f'M{x0} {y0 + 170} Q{x0 + 30} {y0 + 184} {x0 + 120} {y0 + 182} L{x0 + 300} {y0 + 176} Q{x0 + 330} {y0 + 170} {x0 + 340} {y0 + 150}', 2))
    s.append(R(x0 + 120, y0 + 50, 280, 70, 2, BG, .55))
    s.append(L(x0 + 40, y0 + 4, x0 + 40, y0 + 166, 3, ACC2))
    for k in range(7):
        yy = y0 + 14 + k * 23
        s.append(PATH(f'M{x0 + 34} {yy} q10 8 14 18', 1.4, col=ACC2))
    s.append(PATH(f'M{x0 + 400} {y0 + 56} L{x0 + 450} {y0 + 70} L{x0 + 450} {y0 + 100} L{x0 + 400} {y0 + 114}', 2))
    s.append(L(x0 - 20, y0 + 85, x0 + 470, y0 + 85, .8, dash='14 4 2 4', op=.5))
    for i in range(5):
        xx = x0 + 150 + i * 18
        s.append(L(xx, y0 + 56, xx, y0 + 114, 1.2))
    s.append(R(x0 + 250, y0 + 58, 50, 54, 1.4, ACC, .3, ACC) + T(x0 + 275, y0 + 136, 'COMBUSTOR', 'lbl2', 'middle'))
    s.append(T(x0 + 40, y0 - 22, 'FAN (N1)', 'lbl', 'middle'))
    # FADEC box and its signals
    fx, fy = 1000, 330
    s.append(BLK(fx, fy, 130, 56, 'FADEC', 'N1 = N1c √θ', ACC))
    s.append(leader(x0 + 8, y0 + 60, [(x0 + 8, 360), (fx, 360)], 700, 352, 'T1 INLET PROBE'))
    s.append(PATH(f'M{x0 + 40} {y0 + 170} V{fy + 40} H{fx}', 1.2, dash='5 4'))
    s.append(T(x0 + 48, y0 + 200, 'N1 SPEED', 'lbl2'))
    s.append(PATH(f'M{fx + 65} {fy} V{y0 + 150} H{x0 + 290} V{y0 + 116}', 2, col=ACC))
    s.append(tip(x0 + 290, y0 + 114, -math.pi / 2, ACC, 10) + T(fx + 74, y0 + 210, 'FUEL VALVE', 'lbl2'))
    # N1 bars against the limit
    bx, by, bw, bh = 668, 440, 46, 190
    base = 85
    sc = bh / (102 - base)
    yl = by + bh - (lim - base) * sc
    for i, (t, th, sq, ask, held) in enumerate(rows):
        x = bx + 14 + i * 84
        hgt = (held - base) * sc
        s.append(R(x, by + bh - hgt, bw, hgt, 1.4, ACC if t == 40 else ACC2, .45, ACC if t == 40 else ACC2))
        if ask > lim:
            s.append(R(x, by + bh - (ask - base) * sc, bw, (ask - lim) * sc, 1, dash='3 3'))
            s.append(T(x + bw / 2, by + bh - (ask - base) * sc - 8, f'{ask:.1f} asked', 'lbl2', 'middle'))
        else:
            s.append(T(x + bw / 2, by + bh - hgt - 8, f'{held:.1f} %', 'val', 'middle'))
        s.append(T(x + bw / 2, by + bh + 20, f'{t:+d} °C'.replace('+', '').replace('-', '−'), 'lbl2', 'middle'))
    s.append(L(bx, yl, bx + 260, yl, 1.6, ACC, '8 4') + T(bx, yl - 8, 'LIMIT 100.0 %', 'lbl2'))
    s.append(L(bx, by + bh, bx + 262, by + bh, 1.4))
    boxes = calc(950, 480, 270, 'N1 = N1<sub>c</sub> × √θ', [f'θ = 313.15 ÷ 288.15 = {rows[2][1]:.4f}', f'97.0 × {rows[2][2]:.4f} = {rows[2][3]:.1f} % asked'],
                 f'held 100.0 %; N1<sub>c</sub> = {hot_c:.1f} %')
    return spec('ae-avionics-u1-L4', 'FADEC<br>Engine Control', 'Hot day: N1 hits the<br><span class="hl">100 %</span> limit', s, boxes,
                'Active control and FADEC')


# ================================================================ unit 2
def u2_l1():
    """actuator: piston 5 cm, rod 2 cm, 207 bar"""
    p = 207e5
    A = math.pi * .025 ** 2
    Ar = math.pi * .010 ** 2
    An = A - Ar
    Fe, Fr = p * A, p * An
    s = []
    x0, x1, yc, h = 700, 1000, 300, 96
    s.append(R(x0, yc - h / 2, x1 - x0, h, 2.4, BG, .5))
    px = 870
    s.append(R(x0 + 3, yc - h / 2 + 3, px - x0 - 3, h - 6, 0, ACC, .35))
    s.append(R(px, yc - h / 2 + 3, x1 - px - 3, h - 6, 0, ACC2, .18))
    s.append(R(px - 8, yc - h / 2 + 2, 16, h - 4, 2, LN, .85))
    s.append(R(px + 8, yc - 18, 330, 36, 2, BG, .7))
    s.append(L(x0 - 20, yc - 40, x0 - 20, yc + 40, 2.4) + ''.join(L(x0 - 20, y, x0 - 30, y + 10, 1) for y in range(yc - 38, yc + 34, 8)) + L(x0 - 20, yc, x0, yc, 3))
    s.append(DIM(px - 30, yc - h / 2, px - 30, yc + h / 2, 'Ø 5 cm', 44))
    s.append(DIM(1150, yc - 18, 1150, yc + 18, 'Ø 2 cm', 34))
    s.append(T(x0 + 100, yc - h / 2 - 12, 'FULL BORE', 'lbl', 'middle'))
    s.append(T(935, yc - h / 2 - 12, 'ANNULUS', 'lbl', 'middle'))
    # ports and lines to the selector valve
    vx, vy = 800, 120
    s.append(BLK(vx, vy, 130, 50, 'SELECTOR', 'valve'))
    s.append(PATH(f'M{vx + 30} {vy + 50} V{yc - h / 2 - 34} H{x0 + 30} V{yc - h / 2}', 2.4, col=ACC))
    s.append(PATH(f'M{vx + 100} {vy + 50} V{yc - h / 2 - 34} H{x1 - 30} V{yc - h / 2}', 2.4, col=ACC2))
    s.append(PATH(f'M{vx} {vy + 25} H700', 2.4, col=ACC) + C(686, vy + 25, 16, 2, BG) + poly([(678, vy + 33), (694, vy + 33), (686, vy + 15)], 1.4))
    s.append(T(668, vy - 6, 'PUMP 207 bar', 'lbl'))
    # forces
    s.append(AR(1050, yc + 64, 1180, yc + 64, ACC, 4, 14) + T(1050, yc + 92, f'EXTEND {Fe / 1000:.2f} kN', 'val'))
    s.append(AR(1180, yc + 116, 1050, yc + 116, ACC2, 4, 14) + T(1050, yc + 144, f'RETRACT {Fr / 1000:.2f} kN', 'val'))
    # areas detail
    s.append(T(668, 470, 'AREAS', 'det'))
    cx, cy = 720, 560
    s.append(C(cx, cy, 50, 2, ACC, .35) + T(cx, cy + 74, f'{A * 1e4:.2f} cm²', 'dimt', 'middle'))
    cx2 = 860
    s.append(C(cx2, cy, 50, 2, ACC2, .25) + C(cx2, cy, 20, 2, BG, 1) + T(cx2, cy + 74, f'{An * 1e4:.2f} cm²', 'dimt', 'middle'))
    s.append(T(cx2, cy + 5, 'rod', 'lbl2', 'middle'))
    boxes = calc(946, 476, 278, 'F = p × A', [f'A = π × 0.025² = {A * 1e3:.3f} × 10⁻³ m²', f'extend = 2.07 × 10⁷ × A = {n(Fe / 1000, 2)} kN',
                 f'annulus = {An * 1e3:.3f} × 10⁻³ m²'], f'retract = {n(Fr / 1000, 2)} kN')
    return spec('ae-avionics-u2-L1', 'Hydraulic<br>Actuators', 'The rod side gets<br><span class="hl">less</span> area', s, boxes,
                'Hydraulic and pneumatic power')


def u2_l2():
    """60 000 kg at 250 km/h; four main brakes take 60 % of the kinetic energy"""
    m, kmh = 60000, 250
    v = kmh / 3.6
    E = .5 * m * v ** 2 / 1e6
    Eb = .6 * E
    E1 = Eb / 4
    s = []
    # airliner side view on the runway
    gy = 330
    s.append(L(650, gy + 2, 1240, gy + 2, 2) + ''.join(L(x, gy + 10, x + 30, gy + 10, 3, dash=None, op=.5) for x in range(670, 1230, 70)))
    fx0, fx1, fy = 700, 1100, 230
    s.append(PATH(f'M{fx0} {fy + 12} Q{fx0 - 20} {fy + 30} {fx0 + 10} {fy + 50} L{fx1 - 60} {fy + 50} L{fx1 + 20} {fy + 18} L{fx1 + 40} {fy - 60} L{fx1} {fy - 60} L{fx1 - 60} {fy} L{fx0 + 40} {fy} Q{fx0 + 10} {fy} {fx0} {fy + 12}Z', 2, BG, .6))
    s.append(''.join(R(fx0 + 60 + 22 * k, fy + 14, 10, 10, 1) for k in range(14)))
    s.append(PATH(f'M{fx0 + 190} {fy + 38} L{fx0 + 330} {fy + 46} L{fx0 + 250} {fy + 46}Z', 2, ACC, .25))
    for gx in (fx0 + 270,):
        s.append(L(gx, fy + 50, gx, gy - 22, 3) + C(gx - 12, gy - 12, 12, 2.4, BG) + C(gx + 12, gy - 12, 12, 2.4, BG))
    s.append(L(fx0 + 50, fy + 50, fx0 + 50, gy - 14, 2.4) + C(fx0 + 50, gy - 10, 10, 2, BG))
    s.append(AR(fx1 - 40, 136, fx0 - 30, 136, ACC2, 2.4, 12) + T(fx0 + 120, 124, f'{kmh} km/h = {v:.2f} m/s', 'lbl'))
    s.append(T(fx1 + 60, fy + 40, f'{m // 1000} 000 kg', 'val'))
    # brake detail
    s.append(leader(fx0 + 282, gy - 12, [(fx0 + 330, 390), (920, 390)], 920, 383, 'MAIN BRAKES  ×4'))
    cx, cy = 790, 520
    s.append(C(cx, cy, 82, 2.4, BG) + C(cx, cy, 58, 1.4) + C(cx, cy, 16, 2))
    for k in range(5):
        s.append(R(cx - 40 + k * 16, cy - 50, 9, 100, 1.4, ACC, .55 if k % 2 else .2, ACC))
    s.append(T(cx, cy + 108, 'DISC STACK', 'lbl2', 'middle'))
    # energy bar
    bx, by, W = 900, 420, 320
    s.append(T(bx, by - 6, f'KINETIC ENERGY {E:.1f} MJ', 'lbl'))
    for k in range(4):
        s.append(R(bx + k * W * .15, by + 6, W * .15, 30, 1.2, ACC, .55, ACC))
    s.append(R(bx + W * .6, by + 6, W * .4, 30, 1.2, LN, .1))
    s.append(T(bx + W * .3, by + 58, f'brakes 60 % = {Eb:.1f} MJ', 'lbl2', 'middle') + T(bx + W * .8, by + 58, 'other 40 %', 'lbl2', 'middle'))
    boxes = calc(900, 500, 300, 'E = ½ m v²', [f'= ½ × 60 000 × {v:.2f}² = {E:.1f} MJ', f'brakes 0.60 × {E:.1f} = {Eb:.1f} MJ'],
                 f'each brake {Eb:.1f} ÷ 4 = {E1:.1f} MJ')
    return spec('ae-avionics-u2-L2', 'Landing Gear<br>&amp; Brakes', 'Each brake soaks<br><span class="hl">21.7 MJ</span>', s, boxes,
                'Gear, fuel and engine starting')


def u2_l3():
    """cabin 75.3 kPa (8000 ft), outside 23.8 kPa (35 000 ft), plug door 1.2 m2"""
    pc, pa, A = 75.3, 23.8, 1.2
    dp = pc - pa
    psi = dp / 6.895
    F = dp * 1000 * A
    s = []
    cx, cy, r = 880, 290, 190
    s.append(C(cx, cy, r, 3, BG, .55) + C(cx, cy, r - 10, 1.2))
    s.append(L(cx - r + 14, cy + 60, cx + r - 14, cy + 60, 2) + T(cx, cy + 84, 'CABIN FLOOR', 'lbl2', 'middle'))
    s.append(''.join(R(cx - 120 + 44 * k, cy + 30, 28, 30, 1.2) for k in range(6)))
    s.append(T(cx, cy - 40, 'CABIN', 'lbl', 'middle') + T(cx, cy - 10, f'{pc} kPa', 'big', 'middle') + T(cx, cy + 12, '8000 ft cabin', 'lbl2', 'middle'))
    for k in range(12):
        a = math.radians(k * 30 + 15)
        if 330 < (k * 30 + 15) or (k * 30 + 15) < 30:
            continue
        x0, y0 = cx + (r + 8) * math.cos(a), cy + (r + 8) * math.sin(a)
        x1, y1 = cx + (r + 44) * math.cos(a), cy + (r + 44) * math.sin(a)
        s.append(AR(x0, y0, x1, y1, ACC2, 2, 10))
    # plug door on the right side
    a0, a1 = math.radians(-22), math.radians(22)
    dx0, dy0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    dx1, dy1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    s.append(PATH(f'M{dx0:.1f} {dy0:.1f} A{r} {r} 0 0 1 {dx1:.1f} {dy1:.1f}', 7, col=ACC))
    s.append(AR(cx + r + 10, cy, cx + r + 120, cy, ACC, 5, 16))
    s.append(T(cx + r + 14, cy - 20, f'{F / 1000:.1f} kN', 'big'))
    s.append(T(cx + r + 14, cy + 34, f'DOOR {A} m²', 'lbl'))
    s.append(T(668, 74, f'OUTSIDE  {pa} kPa', 'lbl') + T(668, 92, 'at 35 000 ft', 'lbl2'))
    # altitude strip
    s.append(T(668, 540, 'PRESSURE DIFFERENCE', 'det'))
    W = 250
    s.append(R(668, 556, W, 22, 1.2, LN, .1) + R(668, 556, W * pa / pc, 22, 1.2, ACC2, .5, ACC2) + R(668 + W * pa / pc, 556, W * dp / pc, 22, 1.2, ACC, .55, ACC))
    s.append(T(668, 600, f'outside {pa}', 'lbl2') + T(668 + W, 600, f'Δp {dp:.1f} kPa', 'lbl2', 'end'))
    s.append(T(668, 630, f'= {psi:.2f} psi', 'val'))
    boxes = calc(944, 500, 280, 'F = Δp × A', [f'Δp = {pc} − {pa} = {dp:.1f} kPa', f'= {dp:.1f} ÷ 6.895 = {psi:.2f} psi', f'F = {n(dp * 1000, 0)} Pa × {A} m²'],
                 f'= {n(F, 0)} N = {F / 1000:.1f} kN')
    return spec('ae-avionics-u2-L3', 'Cabin<br>Pressure', '51.5 kPa pushes<br>out <span class="hl">61.8 kN</span>', s, boxes,
                'Cabin pressure and cooling')


def u2_l4():
    """50 L cylinder, 124 bar down to 10 bar, 12 passengers at 4 L/min"""
    Vw, Pc, Pr, pax, q = 50, 124, 10, 12, 4
    V1 = Vw * (Pc - Pr) / 1
    flow = pax * q
    t = V1 / flow
    s = []
    # cylinder
    x, y, w, h = 690, 120, 90, 300
    s.append(PATH(f'M{x} {y + 40} Q{x} {y} {x + w / 2} {y} Q{x + w} {y} {x + w} {y + 40} V{y + h} Q{x + w} {y + h + 16} {x + w / 2} {y + h + 16} Q{x} {y + h + 16} {x} {y + h} Z', 2.4, BG, .6))
    fill = (Pc - Pr) / Pc
    s.append(R(x + 6, y + h - (h - 40) * fill, w - 12, (h - 40) * fill, 0, ACC2, .3))
    s.append(R(x + 6, y + h - (h - 40) * (Pr / Pc), w - 12, (h - 40) * Pr / Pc, 0, LN, .15))
    s.append(T(x + w / 2, y + 150, f'{Vw} L', 'big', 'middle') + T(x + w / 2, y + 176, 'water vol.', 'lbl2', 'middle'))
    s.append(T(x + w / 2, y + h - 8, f'{Pr} bar', 'lbl2', 'middle'))
    s.append(L(x + w / 2, y, x + w / 2, y - 30, 4))
    # gauge
    gx, gy, gr = x + w / 2 + 110, 92, 44
    s.append(C(gx, gy, gr, 2.4, BG, .7))
    for k in range(0, 151, 25):
        a = math.radians(135 + k / 150 * 270)
        s.append(L(gx + (gr - 8) * math.cos(a), gy + (gr - 8) * math.sin(a), gx + gr * math.cos(a), gy + gr * math.sin(a), 1.4))
    a = math.radians(135 + Pc / 150 * 270)
    s.append(L(gx, gy, gx + (gr - 12) * math.cos(a), gy + (gr - 12) * math.sin(a), 3, ACC) + C(gx, gy, 4, 1, LN))
    s.append(L(x + w / 2, gy, gx - gr, gy, 2) + T(gx, gy + gr + 20, f'{Pc} bar', 'val', 'middle'))
    # manifold to 12 masks
    mx = 860
    s.append(PATH(f'M{gx + gr} {gy} H{mx + 20} V{y + 100}', 2.4, col=ACC2))
    my0 = y + 100
    s.append(L(mx + 20, my0, 1220, my0, 2.4, ACC2))
    for k in range(pax):
        cx_ = mx + 40 + (k % 6) * 60
        cy_ = my0 + 40 + (k // 6) * 90
        s.append(L(cx_, my0 if k < 6 else my0 + 70, cx_, cy_ - 14, 1.2, ACC2))
        s.append(PATH(f'M{cx_ - 12} {cy_ - 12} Q{cx_} {cy_ - 20} {cx_ + 12} {cy_ - 12} L{cx_ + 10} {cy_ + 8} Q{cx_} {cy_ + 16} {cx_ - 10} {cy_ + 8}Z', 1.6, BG, .7))
    s.append(L(mx + 20, my0 + 70, 1220, my0 + 70, 1.6, ACC2))
    s.append(PATH(f'M{mx + 20} {my0} V{my0 + 70}', 1.6, col=ACC2))
    s.append(T(mx + 40, my0 + 200, f'{pax} MASKS × {q} L/min = {flow} L/min', 'lbl'))
    # duration bar
    s.append(T(668, 500, 'SUPPLY LASTS', 'det'))
    s.append(R(668, 516, 240, 22, 1.2, LN, .08) + R(668, 516, 240 * t / 120, 22, 1.2, ACC2, .55, ACC2) + ''.join(T(668 + 240 * m_ / 120, 556, f'{m_}', 'lbl2', 'middle') for m_ in (0, 60, 120)) + T(916, 532, 'min', 'lbl2'))
    s.append(T(668, 600, f'{t:.2f} min', 'big') + T(668, 624, 'about 1 h 59 min', 'lbl2'))
    s.append(T(gx, gy - gr * .3, 'bar', 'lbl2', 'middle'))
    boxes = calc(940, 500, 280, 'V = V<sub>w</sub> (P<sub>c</sub> − P<sub>r</sub>) ÷ P<sub>1</sub>', [f'= {Vw} × ({Pc} − {Pr}) ÷ 1 = {V1:.0f} L', f'flow = {pax} × {q} = {flow} L/min'],
                 f'{V1:.0f} ÷ {flow} = {t:.2f} min')
    return spec('ae-avionics-u2-L4', 'Oxygen<br>Systems', 'Count only the gas<br>above <span class="hl">10 bar</span>', s, boxes,
                'Oxygen and fire protection')


def u2_l5():
    """turboprop 20 000 kg, S 61 m2, CLmax 1.6 clean; ice adds 100 kg and gives CLmax 1.25"""
    rho, S, g = 1.225, 61, 9.81
    def vs(m, cl):
        return math.sqrt(2 * m * g / (rho * S * cl))
    v0, v1 = vs(20000, 1.6), vs(20100, 1.25)
    k0, k1 = v0 / .5144, v1 / .5144
    s = []
    # wing section with ice horns on the leading edge
    ox, oy, c = 760, 200, 440
    t = lambda x: .15 / .2 * (.2969 * math.sqrt(x) - .126 * x - .3516 * x ** 2 + .2843 * x ** 3 - .1015 * x ** 4)
    cam = lambda x: .03 / .16 * (2 * .4 * x - x * x) if x < .4 else .03 / .36 * ((1 - .8) + 2 * .4 * x - x * x)
    xs = [(1 - math.cos(math.pi * i / 50)) / 2 for i in range(51)]
    P = lambda x, z: (ox + x * c, oy - z * c)
    pts = [P(x, cam(x) + t(x)) for x in xs] + [P(x, cam(x) - t(x)) for x in reversed(xs)]
    s.append(poly(pts, 2.4, ACC, .2))
    ICE = '#DFF3FF'
    s.append(PATH(f'M{ox + 10} {oy - 26} L{ox - 26} {oy - 58} L{ox - 34} {oy - 50} L{ox - 8} {oy - 14} L{ox - 30} {oy - 10} L{ox - 30} {oy + 2} '
                  f'L{ox - 8} {oy + 6} L{ox - 24} {oy + 34} L{ox - 14} {oy + 40} L{ox + 12} {oy + 18} Z', 2, ICE, .45, ICE))
    s.append(leader(ox - 30, oy - 54, [(ox - 50, 96), (680, 96)], 680, 89, 'ICE  +100 kg'))
    for dy in (-30, 30, 60):
        s.append(AR(668, oy + dy + 24, 712, oy + dy + 24, ACC2, 1.2, 8))
    s.append(T(ox + c / 2, oy + 72, 'WING SECTION', 'lbl', 'middle'))
    s.append(T(ox + c, oy + 46, 'C<tspan baseline-shift="sub" font-size="10">Lmax</tspan>  1.6 → 1.25', 'val', 'end'))
    # stall speed bars
    bx, by = 668, 330
    s.append(T(bx, by, 'STALL SPEED', 'det'))
    for i, (lab, k, col) in enumerate((('CLEAN', k0, ACC2), ('ICED', k1, ACC))):
        y = by + 24 + i * 52
        w_ = (k - 90) * 3.6
        s.append(R(bx + 70, y, w_, 26, 1.4, col, .5, col) + T(bx, y + 18, lab, 'lbl'))
        s.append(T(bx + 78 + w_, y + 19, f'{k:.1f} kt', 'val'))
    s.append(T(bx, by + 158, f'+{k1 - k0:.1f} kt ({(v1 / v0 - 1) * 100:.1f} %)', 'mid'))
    s.append(T(bx, by + 186, f'weight alone: +{(math.sqrt(20100 / 20000) - 1) * 100:.2f} %', 'lbl2'))
    s.append(T(bx, by + 206, f'lost lift: +{(math.sqrt(1.6 / 1.25) - 1) * 100:.1f} %', 'lbl2'))
    boxes = calc(952, 330, 272, 'V<sub>S</sub> = √(2W ÷ ρ S C<sub>Lmax</sub>)', [f'clean: √(392 400 ÷ 119.56)', f'= {v0:.2f} m/s = {k0:.1f} kt', f'iced: √(394 362 ÷ 93.406)', f'= {v1:.2f} m/s'],
                 f'{k0:.1f} kt → {k1:.1f} kt', 'almost all from the lost lift')
    return spec('ae-avionics-u2-L5', 'Ice &amp;<br>Stall Speed', 'Ice costs lift,<br>not <span class="hl">weight</span>', s, boxes,
                'Gear, flaps, stall and ice')


# ================================================================ unit 3
def u3_l1():
    """TRU: 200 A at 28 V DC, 92 % efficient, fed from 200 V line-to-line three-phase AC at unity power factor"""
    Pdc = 28 * 200
    Pac = Pdc / .92
    I = Pac / (math.sqrt(3) * 200)
    s = []
    # three-phase bus
    x0, y0 = 670, 150
    for k, ph in enumerate(('A', 'B', 'C')):
        y = y0 + k * 34
        s.append(L(x0, y, 800, y, 2.4, ACC2) + T(x0, y - 8, f'PHASE {ph}', 'lbl2'))
        s.append(AR(745, y, 780, y, ACC2, 1.6, 8))
    s.append(T(x0, y0 - 40, 'AC BUS  115 / 200 V, 3-PHASE', 'lbl'))
    s.append(T(668, y0 + 104, f'{I:.1f} A per line', 'val'))
    # transformer: primary and secondary coils
    tx = 820
    s.append(R(tx, y0 - 30, 130, 130, 2, BG, .6))
    for k in range(3):
        y = y0 + k * 34
        s.append(PATH(f'M{tx + 14} {y} ' + ''.join(f'a6 6 0 0 1 12 0 ' for _ in range(3)), 1.6))
        s.append(PATH(f'M{tx + 76} {y} ' + ''.join(f'a6 6 0 0 1 12 0 ' for _ in range(3)), 1.6))
    s.append(L(tx + 62, y0 - 24, tx + 62, y0 + 94, 1.4) + L(tx + 68, y0 - 24, tx + 68, y0 + 94, 1.4))
    s.append(T(tx + 65, y0 + 124, 'TRANSFORMER', 'lbl2', 'middle'))
    # six-diode bridge
    bx = 990
    s.append(R(bx, y0 - 30, 120, 130, 2, BG, .6))
    for col in range(3):
        for row in range(2):
            cx, cy = bx + 24 + col * 36, y0 - 4 + row * 70
            s.append(poly([(cx - 9, cy - 8), (cx + 9, cy - 8), (cx, cy + 8)], 1.4, LN, .7) + L(cx - 9, cy + 8, cx + 9, cy + 8, 1.6))
            s.append(L(cx, cy - 8, cx, cy - 18, 1.2) + L(cx, cy + 8, cx, cy + 18, 1.2))
    s.append(L(tx + 130, y0 + 35, bx, y0 + 35, 2.4))
    s.append(T(bx + 60, y0 + 124, 'RECTIFIER', 'lbl2', 'middle'))
    # DC bus
    s.append(L(bx + 60, y0 + 100, bx + 60, 330, 2.4, ACC) + L(800, 330, 1200, 330, 5, ACC))
    s.append(T(800, 318, 'DC BUS  28 V', 'lbl'))
    s.append(AR(1100, 330, 1100, 400, ACC, 2.4, 11) + BLK(1050, 402, 100, 40, 'LOADS'))
    s.append(T(1040, 380, '200 A', 'val', 'end'))
    # power flow
    s.append(T(668, 400, 'POWER FLOW', 'det'))
    W = 230
    s.append(R(668, 416, W, 24, 1.2, ACC2, .4, ACC2) + T(668 + W + 8, 434, f'AC in {n(Pac, 0)} W', 'lbl2'))
    s.append(R(668, 448, W * .92, 24, 1.2, ACC, .5, ACC) + T(668 + W + 8, 466, f'DC out {n(Pdc, 0)} W', 'lbl2'))
    boxes = calc(940, 476, 284, 'I<sub>line</sub> = P<sub>ac</sub> ÷ (√3 V<sub>LL</sub> cos φ)', [f'P<sub>dc</sub> = 28 × 200 = {n(Pdc, 0)} W', f'P<sub>ac</sub> = {n(Pdc, 0)} ÷ 0.92 = {n(Pac, 2)} W',
                 f'= {n(Pac, 2)} ÷ (√3 × 200 × 1)'], f'= {I:.2f} A, about {I:.1f} A')
    return spec('ae-avionics-u3-L1', 'Transformer<br>Rectifier Unit', 'AC in, <span class="hl">28 V DC</span><br>out at 92 %', s, boxes,
                'Power, converters and batteries')


def u3_l2():
    """ETOPS 120 at 420 kt; essential bus 2.8 kW at 28 V; 40 Ah battery, 50 % usable"""
    d = 420 * 2
    I = 2800 / 28
    Q = 40 * .5
    t = Q / I * 60
    s = []
    bx, by = 690, 130
    s.append(R(bx, by, 150, 90, 2.4, BG, .6) + R(bx + 24, by - 12, 24, 12, 1.6) + R(bx + 102, by - 12, 24, 12, 1.6))
    s.append(T(bx + 36, by - 18, '+', 'val', 'middle') + T(bx + 114, by - 18, '−', 'val', 'middle'))
    s.append(R(bx + 10, by + 10, 130 * .5, 70, 0, ACC2, .45) + T(bx + 75, by + 52, '40 Ah', 'mid', 'middle'))
    s.append(T(bx + 75, by + 116, 'BATTERY  50 % usable', 'lbl', 'middle'))
    s.append(PATH(f'M{bx + 150} {by + 45} H930', 2.4, col=ACC))
    s.append(AR(870, by + 45, 900, by + 45, ACC, 2, 9) + T(880, by + 30, f'{I:.0f} A', 'val', 'middle'))
    s.append(L(930, 110, 930, 270, 6, ACC) + T(942, 300, 'ESSENTIAL DC BUS 28 V', 'lbl'))
    s.append(AR(930, by + 45, 990, by + 45, ACC, 2.4, 10) + BLK(992, by + 15, 130, 60, 'LOADS', '2.8 kW'))
    # timeline: battery minutes against the 120 min diversion
    x0, x1, y = 680, 1200, 420
    sc = (x1 - x0) / 120
    s.append(T(x0, y - 50, f'DIVERSION  120 min  =  {d} nm at 420 kt', 'lbl'))
    s.append(L(x0, y, x1, y, 2))
    for m_ in range(0, 121, 20):
        s.append(L(x0 + m_ * sc, y - 6, x0 + m_ * sc, y + 6, 1.4) + T(x0 + m_ * sc, y + 24, f'{m_}', 'lbl2', 'middle'))
    s.append(R(x0, y - 10, t * sc, 20, 1.6, ACC, .7, ACC))
    s.append(T(x0 + t * sc + 8, y - 16, f'battery alone {t:.0f} min', 'val'))
    s.append(T(x1, y + 50, 'RAT or APU must take over long before 120 min', 'lbl2', 'end'))
    boxes = calc(680, 500, 260, 't = Q<sub>usable</sub> ÷ I', [f'I = 2800 W ÷ 28 V = {I:.0f} A', f'Q = 40 Ah × 0.50 = {Q:.0f} Ah', f'= {Q:.0f} Ah ÷ {I:.0f} A = {Q / I:.1f} h'],
                 f'= {t:.0f} min')
    return spec('ae-avionics-u3-L2', 'Emergency<br>Power', 'Battery: <span class="hl">12 min</span>,<br>not 120', s, boxes,
                'Emergency power, lights and cooling')


def dial(cx, cy, r, v0, v1, a0, a1, major, val, unit, lab, minor=None, fmt=lambda v: f'{v:g}'):
    s = [C(cx, cy, r, 2.4, BG, .75), C(cx, cy, r - 4, .8)]
    v = v0
    while v <= v1 + 1e-9:
        a = math.radians(a0 + (v - v0) / (v1 - v0) * (a1 - a0))
        s.append(L(cx + (r - 14) * math.cos(a), cy + (r - 14) * math.sin(a), cx + (r - 4) * math.cos(a), cy + (r - 4) * math.sin(a), 1.8))
        s.append(T(cx + (r - 30) * math.cos(a), cy + (r - 30) * math.sin(a) + 5, fmt(v), 'lbl2', 'middle'))
        v += major
    a = math.radians(a0 + (val - v0) / (v1 - v0) * (a1 - a0))
    s.append(L(cx, cy, cx + (r - 16) * math.cos(a), cy + (r - 16) * math.sin(a), 3.4, ACC) + C(cx, cy, 6, 1.4, LN))
    s.append(T(cx, cy + r * .45, unit, 'lbl2', 'middle') + T(cx, cy + r + 24, lab, 'lbl', 'middle'))
    return ''.join(s)


def u3_l3():
    """impact pressure 2500 Pa at sea level; static 950 hPa with 1013.25 set, 27 ft per hPa"""
    q, rho = 2500, 1.225
    V = math.sqrt(2 * q / rho)
    kt = V * 1.94384
    dh = (1013.25 - 950) * 27
    s = []
    # fuselage skin, pitot tube and static port
    s.append(PATH('M660 130 Q700 92 800 90 H1100', 2.4))
    s.append(L(760, 96, 760, 150, 2) + L(760, 150, 700, 150, 3) + PATH('M700 144 H690 V156 H700', 2))
    s.append(AR(670, 150 - 0, 690, 150, ACC2, 1.6, 8))
    s.append(T(668, 186, 'PITOT', 'lbl') + T(668, 204, 'total pressure', 'lbl2'))
    s.append(C(900, 90, 5, 2, BG) + T(900, 72, 'STATIC PORT', 'lbl', 'middle'))
    # lines down to the instruments
    s.append(PATH('M760 96 V240 H770', 2.4, col=ACC))
    s.append(PATH('M900 95 V200 H1060 V240', 2.4, col=ACC2) + PATH('M900 200 H820 V240', 2.4, col=ACC2))
    s.append(T(668, 236, 'pitot', 'lbl2') + T(1072, 220, 'static', 'lbl2'))
    # ASI and altimeter dials
    s.append(dial(800, 330, 82, 40, 200, 135, 405, 40, kt, 'KNOTS', 'AIRSPEED'))
    s.append(dial(1060, 330, 82, 0, 900, -90, 234, 100, dh % 1000, 'FEET', 'ALTIMETER', fmt=lambda v: f'{int(v // 100)}'))
    a = math.radians(-90 + (dh / 10000) * 360)
    s.append(L(1060, 330, 1060 + 36 * math.cos(a), 330 + 36 * math.sin(a), 5, ACC2))
    s.append(R(1090, 322, 44, 18, 1, BG, .9) + T(1112, 336, '1013', 'mono', 'middle'))
    s.append(T(800, 470, f'{kt:.1f} kt', 'big', 'middle') + T(1060, 470, f'{dh:.0f} ft', 'big', 'middle'))
    s.append(T(668, 520, 'q = 2500 Pa', 'mid') + T(668, 548, 'static 950 hPa', 'mid') + T(668, 576, 'set 1013.25 hPa', 'lbl2'))
    boxes = calc(900, 500, 320, 'V = √(2q ÷ ρ)', [f'= √(5000 ÷ 1.225) = {V:.2f} m/s', f'= {V:.2f} × 1.94384 = {kt:.1f} kt', f'(1013.25 − 950) × 27'],
                 f'= {dh:.2f} ft, about 1710 ft')
    return spec('ae-avionics-u3-L3', 'Pitot-Static<br>Instruments', 'Impact pressure<br>gives <span class="hl">airspeed</span>', s, boxes,
                'Air data, engine gauges and regulators')


def u3_l4():
    """two 28.5 V generators in parallel on 300 A; droop 0.4 V and 0.6 V per 100 A"""
    k1, k2, Iload, E = .004, .006, 300, 28.5
    I2 = Iload / (k2 / k1 + 1)
    I1 = Iload - I2
    Vb = E - k1 * I1
    s = []
    # one-line diagram
    for i, (lab, I_, k, x) in enumerate((('G1', I1, 0.4, 720), ('G2', I2, 0.6, 880))):
        s.append(C(x, 120, 34, 2.4, BG, .7) + T(x, 126, lab, 'mid', 'middle'))
        s.append(L(x, 154, x, 220, 2.4, ACC if i == 0 else ACC2))
        s.append(AR(x + 14, 168, x + 14, 210, ACC if i == 0 else ACC2, 2, 9))
        s.append(T(x + 24, 196, f'{I_:.0f} A', 'val'))
        s.append(T(x, 72, f'droop {k} V / 100 A', 'lbl2', 'middle'))
    s.append(L(680, 222, 1060, 222, 6, ACC) + T(1070, 228, f'BUS {Vb:.2f} V', 'lbl'))
    s.append(L(1000, 222, 1000, 270, 2.4) + AR(1000, 230, 1000, 270, LN, 2, 10) + BLK(950, 272, 100, 38, 'LOAD', None) + T(1060, 296, f'{Iload} A', 'val'))
    # droop lines
    gx, gy, gw, gh = 700, 360, 270, 230
    Vmin, Vmax, Imax = 27.0, 28.6, 300
    X = lambda I: gx + I / Imax * gw
    Y = lambda V: gy + (Vmax - V) / (Vmax - Vmin) * gh
    s.append(L(gx, gy, gx, gy + gh, 1.6) + L(gx, gy + gh, gx + gw, gy + gh, 1.6))
    for I_ in range(0, 301, 100):
        s.append(T(X(I_), gy + gh + 20, f'{I_}', 'lbl2', 'middle'))
    s.append(T(gx, gy + gh + 40, 'CURRENT (A)', 'lbl2'))
    for V_ in (27.0, 27.5, 28.0, 28.5):
        s.append(T(gx - 8, Y(V_) + 4, f'{V_:.1f}', 'lbl2', 'end'))
    s.append(T(gx + 8, gy - 6, 'VOLTS', 'lbl2'))
    i2 = (E - Vmin) / k2
    s.append(L(X(0), Y(E), X(300), Y(E - k1 * 300), 2.6, ACC) + L(X(0), Y(E), X(i2), Y(Vmin), 2.6, ACC2))
    s.append(T(X(300) + 6, Y(E - k1 * 300) + 4, 'G1', 'val') + T(X(i2) - 4, Y(Vmin) - 10, 'G2', 'val', 'end'))
    s.append(L(gx, Y(Vb), X(I1), Y(Vb), 1.2, dash='6 4'))
    for I_, col in ((I1, ACC), (I2, ACC2)):
        s.append(L(X(I_), Y(Vb), X(I_), gy + gh, 1.2, col, '4 4') + C(X(I_), Y(Vb), 5, 1.6, col, 1, col))
    s.append(T(gx + 6, Y(Vb) - 8, f'{Vb:.2f} V', 'val'))
    boxes = calc(1010, 400, 220, '28.5 − 0.004 I₁<br>= 28.5 − 0.006 I₂', [f'I₁ = 1.5 I₂;  2.5 I₂ = {Iload}', f'I₂ = {I2:.0f} A,  I₁ = {I1:.0f} A'], f'V = {Vb:.2f} V')
    return spec('ae-avionics-u3-L4', 'Generators<br>in Parallel', 'Less droop takes<br><span class="hl">more</span> load', s, boxes,
                'Wires, protection and bus systems')


def u3_l5():
    """capacitance probe: plates 0.02 m2, gap 5 mm, er 1.0 air and 2.0 fuel"""
    e0, A, d = 8.854e-12, .02, .005
    Ce = e0 * A / d * 1e12
    Cf = 2 * Ce
    Ch = (Ce + Cf) / 2
    s = []
    # three tanks: empty, half, full
    for i, (lab, frac, Cv) in enumerate((('EMPTY', 0, Ce), ('HALF', .5, Ch), ('FULL', 1, Cf))):
        x, y, w, h = 680 + i * 160, 110, 130, 230
        s.append(R(x, y, w, h, 2.4, BG, .55))
        if frac:
            s.append(R(x + 2, y + h - (h - 4) * frac - 2, w - 4, (h - 4) * frac, 0, ACC, .35))
            s.append(L(x + 2, y + h - (h - 4) * frac - 2, x + w - 2, y + h - (h - 4) * frac - 2, 1.4, ACC))
        px = x + w / 2
        s.append(L(px - 10, y - 20, px - 10, y + h - 10, 3) + L(px + 10, y - 20, px + 10, y + h - 10, 3))
        s.append(L(px - 10, y - 20, px - 10, y - 40, 1.4) + L(px + 10, y - 20, px + 10, y - 40, 1.4))
        s.append(T(px, y + h + 26, lab, 'lbl', 'middle') + T(px, y + h + 56, f'{Cv:.1f} pF', 'big', 'middle'))
    s.append(T(680, 62, 'PROBE PLATES  A = 0.02 m², d = 5 mm', 'lbl'))
    # C against fuel height
    gx, gy, gw, gh = 700, 450, 220, 170
    s.append(L(gx, gy, gx, gy + gh, 1.6) + L(gx, gy + gh, gx + gw, gy + gh, 1.6))
    Y = lambda c_: gy + gh - (c_ - 30) / (75 - 30) * gh
    s.append(L(gx, Y(Ce), gx + gw, Y(Cf), 2.6, ACC))
    for f_, c_ in ((0, Ce), (.5, Ch), (1, Cf)):
        s.append(C(gx + f_ * gw, Y(c_), 5, 1.6, ACC, 1, ACC))
        s.append(T(gx - 8, Y(c_) + 4, f'{c_:.1f}', 'lbl2', 'end'))
    s.append(T(gx + gw, gy + gh + 22, 'FUEL HEIGHT', 'lbl2', 'end') + T(gx + 6, gy - 8, 'pF', 'lbl2'))
    boxes = calc(946, 470, 274, 'C = ε<sub>0</sub> ε<sub>r</sub> A ÷ d', [f'empty: 8.854 × 10⁻¹² × 0.02 ÷ 0.005', f'= {Ce:.3f} pF;  full: × 2.0 = {Cf:.3f} pF', f'half: ({Ce:.3f} + {Cf:.3f}) ÷ 2'],
                 f'= {Ch:.3f} pF')
    return spec('ae-avionics-u3-L5', 'Capacitance<br>Fuel Gauging', 'Fuel doubles ε,<br>so C <span class="hl">rises</span>', s, boxes,
                'Power architecture and fuel gauging')


# ================================================================ unit 4
def u4_l1():
    """8 federated LRUs of 2 kg and 40 W against one IMA cabinet of 5 kg and 90 W"""
    mf, pf = 8 * 2, 8 * 40
    mi, pi_ = 5, 90
    dm, dp = mf - mi, pf - pi_
    s = []
    s.append(T(680, 84, 'FEDERATED  8 LRUs', 'lbl'))
    for k in range(8):
        x, y = 680 + (k % 4) * 66, 104 + (k // 4) * 96
        s.append(R(x, y, 54, 80, 2, BG, .6) + ''.join(L(x + 8, y + 12 + j * 8, x + 46, y + 12 + j * 8, .8) for j in range(3)))
        s.append(C(x + 27, y + 56, 5, 1.2, ACC2, .8, ACC2) + T(x + 27, y + 76, '2 kg', 'lbl2', 'middle'))
    s.append(T(680, 316, '40 W each', 'lbl2'))
    s.append(AR(935, 200, 982, 200, ACC, 4, 14))
    cx, cy = 990, 150
    s.append(R(cx, cy, 150, 180, 2.4, BG, .7))
    for k in range(8):
        s.append(R(cx + 9 + k * 17, cy + 14, 13, 120, 1.2, ACC, .25 + .05 * (k % 3), ACC))
    s.append(T(cx + 75, cy + 160, 'IMA CABINET', 'lbl', 'middle') + T(cx + 75, cy + 206, f'{mi} kg · {pi_} W', 'val', 'middle'))
    # bars
    bx, by, W = 690, 370, 380
    for i, (lab, a, b, u) in enumerate((('MASS', mf, mi, 'kg'), ('POWER', pf, pi_, 'W'))):
        y = by + i * 84
        s.append(T(bx, y, lab, 'det'))
        s.append(R(bx, y + 12, W, 22, 1.2, ACC2, .35, ACC2) + T(bx + W + 8, y + 29, f'{a} {u}', 'val'))
        s.append(R(bx, y + 40, W * b / a, 22, 1.2, ACC, .6, ACC) + T(bx + W * b / a + 8, y + 57, f'{b} {u}', 'val'))
    boxes = calc(860, 540, 285, 'saving = (fed − IMA) ÷ fed', [f'mass {mf} − {mi} = {dm} kg  ({dm / mf * 100:.2f} %)', f'power {pf} − {pi_} = {dp} W'],
                 f'{dp} W saved ({dp / pf * 100:.1f} %)')
    return spec('ae-avionics-u4-L1', 'Integrated<br>Modular Avionics', 'One cabinet,<br><span class="hl">11 kg</span> lighter', s, boxes,
                'Avionics domains and architecture')


def u4_l2():
    """PFD: 250 kt, decelerating 1.2 kt/s, trend arrow 10 s ahead; speed bug at 240 kt"""
    v, a, t, bug = 250, -1.2, 10, 240
    pred = v + a * t
    tb = (v - bug) / -a
    s = []
    # display bezel
    X0, Y0, W, H = 690, 70, 390, 420
    s.append(R(X0 - 14, Y0 - 14, W + 28, H + 28, 2.4, '#0B0606', .9, rx=10))
    # attitude: sky and ground with the horizon, aircraft symbol
    ax0, ax1 = X0 + 110, X0 + W - 20
    hy = Y0 + H / 2 + 20
    s.append(R(ax0, Y0 + 10, ax1 - ax0, hy - Y0 - 10, 0, SKY, .85) + R(ax0, hy, ax1 - ax0, Y0 + H - 10 - hy, 0, GRD, .85))
    s.append(L(ax0, hy, ax1, hy, 2.4))
    for p_ in (-10, -5, 5, 10):
        w_ = 60 if p_ % 10 == 0 else 30
        y_ = hy - p_ * 8
        cx_ = (ax0 + ax1) / 2
        s.append(L(cx_ - w_ / 2, y_, cx_ + w_ / 2, y_, 1.4))
    cx_ = (ax0 + ax1) / 2
    s.append(PATH(f'M{cx_ - 80} {hy} H{cx_ - 30} V{hy + 12} M{cx_ + 80} {hy} H{cx_ + 30} V{hy + 12}', 5, col='#FFD24A') + R(cx_ - 4, hy - 4, 8, 8, 0, '#FFD24A', 1, '#FFD24A'))
    # speed tape on the left
    tx, tw = X0 + 10, 84
    s.append(R(tx, Y0 + 10, tw, H - 20, 1.6, '#2B2B33', .9))
    pix = 9                                                  # px per knot
    yc = Y0 + H / 2
    for k_ in range(220, 281, 5):
        y_ = yc - (k_ - v) * pix
        if Y0 + 14 < y_ < Y0 + H - 14:
            s.append(L(tx + tw - 14, y_, tx + tw, y_, 1.4))
            if k_ % 10 == 0:
                s.append(T(tx + tw - 20, y_ + 5, f'{k_}', 'val', 'end'))
    s.append(R(tx - 4, yc - 18, tw - 8, 36, 2, '#000', 1) + T(tx + tw - 18, yc + 7, f'{v}', 'mid', 'end'))
    yb = yc - (bug - v) * pix
    s.append(poly([(tx + tw, yb), (tx + tw + 12, yb - 9), (tx + tw + 12, yb + 9)], 1.6, '#FF5CC8', 1, '#FF5CC8'))
    yp = yc - (pred - v) * pix
    s.append(AR(tx + tw + 4, yc, tx + tw + 4, yp, '#5CFF7A', 3.4, 12))
    s.append(leader(tx + tw + 6, yp, [(tx + tw + 50, yp + 50), (ax0 + 140, yp + 50)], ax0 + 140, yp + 43, f'TREND {pred:.0f} kt'))
    s.append(leader(tx + tw + 12, yb, [(tx + tw + 60, yb - 30), (ax0 + 140, yb - 30)], ax0 + 140, yb - 37, f'BUG {bug} kt'))
    boxes = calc(860, 520, 330, 'Δv = a × t', [f'= −1.2 kt/s × {t} s = −{-a * t:.0f} kt', f'arrow tip {v} − {-a * t:.0f} = {pred:.0f} kt, down the tape'],
                 f'bug in ({v} − {bug}) ÷ 1.2 = {tb:.1f} s')
    return spec('ae-avionics-u4-L2', 'Primary<br>Flight Display', 'The trend arrow<br>looks <span class="hl">10 s</span> ahead', s, boxes,
                'Glass cockpits and flight displays')


def u4_l3():
    """ARINC 429: 12 labels at 50/s and 20 labels at 10/s; 32-bit word plus 4-bit gap"""
    traffic = 12 * 50 + 20 * 10
    Tw_h = 36 / 100000
    max_h = 1 / Tw_h
    load_h = traffic / max_h
    Tw_l = 36 / 12500
    max_l = 1 / Tw_l
    s = []
    # transmitter, twisted pair, receivers
    s.append(BLK(680, 120, 130, 60, 'AIR DATA', 'computer  TX', ACC))
    s.append(PATH('M810 140 ' + ' '.join(f'Q{830 + 20 * k} {130 if k % 2 else 150} {840 + 20 * k} 140' for k in range(17)), 2, col=ACC2))
    s.append(PATH('M810 160 ' + ' '.join(f'Q{830 + 20 * k} {170 if k % 2 else 150} {840 + 20 * k} 160' for k in range(17)), 2, col=ACC2))
    s.append(T(820, 112, 'ONE TRANSMITTER, TWISTED PAIR', 'lbl2'))
    for k in range(3):
        x = 880 + k * 110
        s.append(L(x + 40, 160, x + 40, 214, 1.6, ACC2) + BLK(x, 216, 90, 40, 'RX'))
    s.append(T(1190, 276, 'up to 20 receivers', 'lbl2', 'end'))
    # word format
    y, x0, bw = 320, 680, 14
    fields = ((1, 8, 'LABEL', ACC2), (9, 10, 'SDI', LN), (11, 29, 'DATA', ACC), (30, 31, 'SSM', LN), (32, 32, 'P', '#5CFF7A'))
    s.append(T(x0, y - 16, '32-BIT WORD', 'det'))
    for a, b, lab, col in fields:
        s.append(R(x0 + (a - 1) * bw, y, (b - a + 1) * bw, 34, 1.4, col, .3, col))
        s.append(T(x0 + (a - 1 + (b - a + 1) / 2) * bw, y + 22, lab, 'lbl2', 'middle'))
        s.append(T(x0 + (a - 1) * bw + 2, y + 50, f'{a}', 'mono'))
    s.append(R(x0 + 32 * bw, y, 4 * bw, 34, 1, dash='3 3') + T(x0 + 34 * bw, y + 22, 'gap', 'lbl2', 'middle'))
    s.append(T(x0 + 31.5 * bw, y - 10, 'odd parity', 'lbl2', 'middle'))
    # bus load
    by, W = 420, 300
    s.append(T(x0, by, 'BUS LOAD', 'det'))
    s.append(R(x0, by + 12, W, 26, 1.2, LN, .08) + R(x0, by + 12, W * load_h, 26, 1.2, ACC2, .6, ACC2))
    s.append(T(x0 + W + 10, by + 31, f'100 kbit/s: {load_h * 100:.1f} %', 'val'))
    s.append(R(x0, by + 52, W, 26, 1.2, ACC, .6, ACC) + L(x0 + W, by + 46, x0 + W, by + 84, 3, LN))
    s.append(T(x0 + W + 10, by + 71, f'12.5 kbit/s: {traffic / max_l * 100:.0f} %', 'val'))
    s.append(T(x0, by + 108, 'low speed does not fit', 'lbl2'))
    boxes = calc(680, 548, 300, f'traffic = {traffic} words/s', [f'12 × 50 + 20 × 10 = {traffic}', f'T<sub>w</sub> = 36 ÷ 100 000 = {Tw_h * 1000:.2f} ms'],
                 f'load = {traffic} ÷ {max_h:.0f} = {load_h * 100:.1f} %')
    return spec('ae-avionics-u4-L3', 'ARINC 429<br>Data Bus', 'High speed: only<br><span class="hl">28.8 %</span> busy', s, boxes,
                'Head-up displays, cockpits and data buses')


def u4_l4():
    """AFDX port 100 Mbit/s: VL1 1000 B / 2 ms, VL2 200 B / 1 ms, VL3 1518 B / 8 ms"""
    vls = (('VL1', 1000, 2), ('VL2', 200, 1), ('VL3', 1518, 8))
    bw = [(v, Lb, bag, Lb * 8 / (bag / 1000) / 1e6) for v, Lb, bag in vls]
    tot = sum(b for *_, b in bw)
    wire = (1000 + 20) * 8 / 100e6 * 1e6
    s = []
    s.append(BLK(680, 120, 120, 150, 'CAMERA', 'end system', ACC))
    cols = (ACC, ACC2, '#5CFF7A')
    for k, ((v, Lb, bag, b), col) in enumerate(zip(bw, cols)):
        y = 150 + k * 44
        s.append(L(800, y, 930, y, 4, col) + PATH(f'M930 {y} Q960 {y} 970 195', 4, col=col) + T(808, y - 8, f'{v}  {Lb} B / {bag} ms', 'lbl2'))
    s.append(AR(970, 195, 1110, 195, LN, 6, 18))
    s.append(T(990, 180, 'PORT 100 Mbit/s', 'lbl') + T(990, 226, f'reserved {tot:.3f} Mbit/s', 'lbl2'))
    # VL1 on the wire: one frame per BAG
    y, x0, W = 380, 680, 500
    s.append(T(x0, y - 34, 'VL1 ON THE WIRE', 'det'))
    s.append(L(x0, y + 30, x0 + W, y + 30, 1.6))
    ms = W / 8
    for k in range(5):
        s.append(L(x0 + k * 2 * ms, y + 22, x0 + k * 2 * ms, y + 38, 1.4) + T(x0 + k * 2 * ms, y + 56, f'{2 * k} ms', 'lbl2', 'middle'))
        if k < 4:
            s.append(R(x0 + k * 2 * ms, y, 10, 30, 1.2, ACC, .9, ACC))
    s.append(AR(x0 + 14, y + 12, x0 + 2 * ms - 4, y + 12, LN, 1, 7, both=True) + T(x0 + ms + 5, y + 6, 'BAG 2 ms', 'lbl2', 'middle'))
    s.append(leader(x0 + 4 * ms + 10, y + 6, [(x0 + 4 * ms + 50, y - 20), (x0 + 4 * ms + 90, y - 20)], x0 + 4 * ms + 90, y - 27, f'{wire:.1f} µs per frame'))
    s.append(T(x0, y + 94, 'PORT LOAD', 'det'))
    s.append(R(x0, y + 106, 200, 22, 1.2, LN, .08) + R(x0, y + 106, 200 * tot / 100, 22, 1.2, ACC, .8, ACC) + T(x0 + 210, y + 123, f'{tot:.1f} %', 'val'))
    boxes = calc(680, 540, 300, 'B = L<sub>max</sub> × 8 ÷ BAG', [f'VL1: 8000 bit ÷ 0.002 s = {bw[0][3]:.0f} Mbit/s', f'total {bw[0][3]:.0f} + {bw[1][3]:.1f} + {bw[2][3]:.3f}'],
                 f'= {tot:.3f} Mbit/s, {tot:.1f} %')
    return spec('ae-avionics-u4-L4', 'AFDX<br>Virtual Links', 'Each VL books its<br><span class="hl">bandwidth</span>', s, boxes,
                'AFDX, fibre optics and avionics software')


def u4_l5():
    """bridge 0-20 mV for 0-100 kPa; in-amp R 25 kOhm with RG 249 Ohm; 12-bit ADC, Vref 4.096 V"""
    sens = 20 / 100
    vb = sens * 35
    G = 1 + 50000 / 249
    vo = vb / 1000 * G
    Q = 4.096 / 4096
    code = math.floor(vo / Q + 1e-9)
    fs_codes = 20e-3 * G / Q
    kpa = 100 / fs_codes
    s = []
    # diaphragm and full bridge
    cx, cy, r = 760, 200, 70
    s.append(poly([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], 2.4, BG, .6))
    for (x0, y0, x1, y1) in ((cx, cy - r, cx + r, cy), (cx + r, cy, cx, cy + r), (cx, cy + r, cx - r, cy), (cx - r, cy, cx, cy - r)):
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        s.append(R(mx - 9, my - 9, 18, 18, 1.4, ACC2, .5, ACC2))
    s.append(T(cx, cy - r - 14, '10 V', 'val', 'middle'))
    s.append(T(cx, cy + r + 30, 'FULL BRIDGE', 'lbl', 'middle') + T(cx, cy + r + 48, '4 × 350 Ω, GF 2.0', 'lbl2', 'middle'))
    s.append(L(cx + r, cy, 880, cy, 2, ACC2) + T(850, cy - 12, f'{vb:.1f} mV', 'val', 'middle'))
    s.append(T(680, 92, 'at 35 kPa', 'lbl2'))
    # in-amp
    s.append(poly([(880, cy - 50), (880, cy + 50), (970, cy)], 2.4, BG, .6))
    s.append(T(900, cy + 6, f'G = {G:.1f}', 'lbl2'))
    s.append(T(925, cy + 76, 'R<tspan baseline-shift="sub" font-size="9">G</tspan> = 249 Ω', 'lbl2', 'middle'))
    s.append(L(970, cy, 1040, cy, 2, ACC) + T(1005, cy - 12, f'{vo:.4f} V', 'val', 'middle'))
    # ADC
    s.append(BLK(1040, cy - 46, 110, 92, '12-BIT ADC', 'V<tspan baseline-shift="sub" font-size="9">ref</tspan> 4.096 V', ACC))
    s.append(AR(1095, cy + 46, 1095, cy + 110, ACC, 2.4, 10))
    s.append(R(1040, cy + 112, 110, 44, 2, '#000', .8) + T(1095, cy + 143, f'{code}', 'big', 'middle'))
    s.append(T(1095, cy + 178, f'× {kpa:.4f} kPa', 'lbl2', 'middle') + T(1095, cy + 198, f'= {code * kpa:.1f} kPa', 'val', 'middle'))
    # transfer line of the bridge
    gx, gy, gw, gh = 700, 420, 200, 150
    s.append(L(gx, gy, gx, gy + gh, 1.6) + L(gx, gy + gh, gx + gw, gy + gh, 1.6) + L(gx, gy + gh, gx + gw, gy, 2.4, ACC2))
    s.append(L(gx + gw * .35, gy + gh, gx + gw * .35, gy + gh * (1 - .35), 1, dash='4 4') + L(gx, gy + gh * .65, gx + gw * .35, gy + gh * .65, 1, dash='4 4'))
    s.append(T(gx - 6, gy + 5, '20', 'lbl2', 'end') + T(gx - 6, gy + gh * .65 + 4, '7.0', 'lbl2', 'end') + T(gx + gw * .35, gy + gh + 18, '35', 'lbl2', 'middle'))
    s.append(T(gx + gw, gy + gh + 18, '100 kPa', 'lbl2', 'end') + T(gx + 6, gy - 8, 'mV', 'lbl2'))
    boxes = calc(930, 470, 290, 'code = ⌊V ÷ Q⌋', [f'G = 1 + 50 000 ÷ 249 = {G:.1f}', f'{vb:.1f} mV × {G:.1f} = {vo:.4f} V', f'Q = 4.096 ÷ 4096 = 1 mV'],
                 f'code {code} = {code * kpa:.1f} kPa')
    return spec('ae-avionics-u4-L5', 'Sensor to<br>ADC Code', '7.0 mV in,<br>code <span class="hl">1412</span> out', s, boxes,
                'Transducers and avionics electronics')


# ================================================================ unit 5
def u5_l1():
    """DME fix: A and B 130 nm apart; 50 nm to A, 120 nm to B"""
    a, b, c = 50, 120, 130
    cos_t = (a * a + b * b - c * c) / (2 * a * b)
    th = math.degrees(math.acos(cos_t))
    x = (a * a - b * b + c * c) / (2 * c)
    h = math.sqrt(a * a - x * x)
    k = 3.0
    Ax, Ay = 750, 320
    Bx, By = Ax + c * k, Ay
    Px, Py = Ax + x * k, Ay - h * k
    s = []
    s.append(ARC(Ax, Ay, a * k, -112, 112, 1.6, ACC2))
    s.append(ARC(Bx, By, b * k, 152, 208, 1.6, ACC))
    s.append(C(Px, 2 * Ay - Py, 6, 1.4) + T(Px + 12, 2 * Ay - Py + 5, 'mirror crossing', 'lbl2'))
    s.append(L(Ax, Ay, Bx, By, 2.4) + T((Ax + Bx) / 2 + 60, Ay + 24, f'AB = {c} nm', 'val', 'middle'))
    s.append(L(Ax, Ay, Px, Py, 2.4, ACC2) + L(Bx, By, Px, Py, 2.4, ACC))
    s.append(L(Px, Py, Px, Ay, 1.2, dash='5 4'))
    s.append(C(Ax, Ay, 9, 2.4, BG, 1) + C(Bx, By, 9, 2.4, BG, 1) + T(Ax - 16, Ay + 8, 'A', 'big', 'end') + T(Bx + 16, By + 8, 'B', 'big'))
    u1 = ((Ax - Px) / (a * k), (Ay - Py) / (a * k)); u2 = ((Bx - Px) / (b * k), (By - Py) / (b * k))
    m = 16
    s.append(poly([(Px + u1[0] * m, Py + u1[1] * m), (Px + (u1[0] + u2[0]) * m, Py + (u1[1] + u2[1]) * m), (Px + u2[0] * m, Py + u2[1] * m)], 1.4, closed=False))
    s.append(PATH(f'M{Px} {Py - 16} L{Px + 5} {Py - 4} L{Px + 18} {Py} L{Px + 5} {Py + 3} L{Px} {Py + 14} L{Px - 5} {Py + 3} L{Px - 18} {Py} L{Px - 5} {Py - 4}Z', 1.6, LN, .9))
    s.append(T(Px + 24, Py - 16, f'FIX  θ = {th:.0f}°', 'lbl'))
    s.append(T((Ax + Px) / 2 - 12, (Ay + Py) / 2, f'{a} nm', 'val', 'end'))
    s.append(T((Bx + Px) / 2 + 12, (By + Py) / 2 - 10, f'{b} nm', 'val'))
    s.append(T(Px + 8, Py + 56, f'h = {h:.2f} nm', 'lbl2'))
    s.append(AR(Ax, Ay - 14, Px, Ay - 14, LN, 1, 7, both=True) + T(Px + 6, Ay - 20, f'{x:.2f} nm', 'lbl2'))
    boxes = calc(946, 440, 276, 'Cosine rule at the fix', ['cos θ = (2500 + 14 400 − 16 900)', f'÷ 12 000 = {cos_t:g}, so θ = {th:.0f}°', f'x = 5000 ÷ 260 = {x:.2f} nm', 'h = √(50² − 19.23²)'],
                 f'h = {h:.2f} nm')
    return spec('ae-avionics-u5-L1', 'DME<br>Range Fix', 'Two ranges,<br>a <span class="hl">90°</span> cut', s, boxes,
                'Navigation geometry and radio aids')


def u5_l2():
    """3 deg glide path, 5.0 nm out; DDM 0.05 with 150 Hz stronger, full scale 0.175 = 0.7 deg"""
    R_ = 5.0 * 6076.12
    h0 = R_ * math.tan(math.radians(3))
    dev = .05 / .175 * .7
    h1 = R_ * math.tan(math.radians(3 - dev))
    err = h0 - h1
    s = []
    gx, gy = 1100, 440                 # glide path origin on the runway
    xa = 720                           # the aircraft, 5.0 nm out
    yA, yB = gy - 300, gy - 230        # heights drawn, angles exaggerated so the gap can be seen
    ext = lambda y: (xa - 40, y - (gy - y) * 40 / (gx - xa))
    s.append(L(650, gy, 1240, gy, 2) + R(1060, gy - 4, 170, 8, 1.4, LN, .4) + T(1145, gy + 24, 'RUNWAY', 'lbl2', 'middle'))
    s.append(L(gx, gy, *ext(yA), 2.4, ACC2) + L(gx, gy, *ext(yB), 1.6, ACC, '8 5'))
    s.append(T(840, 228, '3° GLIDE PATH', 'lbl'))
    s.append(T(880, 338, f'{3 - dev:.1f}° line', 'lbl2'))
    s.append(L(xa, gy, xa, yA, 1.2, dash='4 4'))
    s.append(C(xa, yA, 5, 1.6, ACC2, 1, ACC2) + T(xa + 14, yA - 4, f'{h0:.0f} ft on the path', 'val'))
    s.append(PATH(f'M{xa - 22} {yB} L{xa + 18} {yB} L{xa + 26} {yB + 4} L{xa - 22} {yB + 6}Z M{xa - 6} {yB} L{xa - 18} {yB - 14}', 2, LN, .9))
    s.append(T(xa + 34, yB + 22, f'{h1:.0f} ft', 'val'))
    s.append(AR(xa - 30, yA, xa - 30, yB, LN, 1, 7, both=True) + T(xa - 38, (yA + yB) / 2 + 6, f'{err:.0f} ft', 'mid', 'end'))
    s.append(AR(xa, gy + 36, gx, gy + 36, LN, 1, 8, both=True) + T((xa + gx) / 2, gy + 30, f'5.0 nm = {n(R_, 0)} ft', 'dimt', 'middle'))
    s.append(T(668, gy + 70, 'angles exaggerated', 'lbl2'))
    # glide slope indicator: the needle sits above centre, so fly up
    ix, iy = 960, 120
    s.append(R(ix, iy, 160, 170, 2, '#0B0606', .9, rx=8))
    for k in range(-2, 3):
        s.append(C(ix + 124, iy + 85 + k * 28, 4, 1.4))
    yn = iy + 85 - 2 * 28 * .05 / .175
    s.append(L(ix + 108, iy + 85, ix + 140, iy + 85, 1.4))
    s.append(poly([(ix + 114, yn), (ix + 94, yn - 10), (ix + 94, yn + 10)], 1.4, '#FF5CC8', 1, '#FF5CC8'))
    s.append(T(ix + 16, iy + 30, 'GLIDE', 'lbl2') + T(ix + 16, iy + 46, 'SLOPE', 'lbl2') + T(ix + 16, iy + 150, 'FLY UP', 'lbl'))
    boxes = calc(946, 500, 276, 'h = range × tan 3°', [f'= {n(R_, 0)} × 0.05241 = {h0:.0f} ft', f'0.05 ÷ 0.175 × 0.7° = {dev:.2f}° low'],
                 f'{h0:.0f} − {h1:.0f} = {err:.0f} ft low')
    return spec('ae-avionics-u5-L2', 'ILS<br>Glide Path', '150 Hz stronger:<br><span class="hl">fly up</span>', s, boxes,
                'Landing aids and gyroscopes')


def u5_l3():
    """GPS satellite 20 200 km overhead; receiver clock fast by 3 microseconds"""
    c, R_ = 299792458, 2.02e7
    t = R_ / c
    dr = c * 3e-6
    s = []
    s.append(PATH('M650 610 Q900 520 1240 600', 2.4, GRD, .5))
    rx, ry = 860, 560
    s.append(R(rx - 14, ry - 18, 28, 16, 1.6, BG, 1) + L(rx, ry - 18, rx, ry - 34, 1.6) + C(rx, ry - 38, 5, 1.4))
    s.append(T(rx - 24, ry - 10, 'RECEIVER', 'lbl', 'end'))
    sats = ((860, 120, True), (710, 180, False), (1060, 170, False), (1020, 250, False))
    for i, (x, y, top) in enumerate(sats):
        s.append(R(x - 12, y - 10, 24, 20, 1.6, BG, 1) + R(x - 50, y - 6, 34, 12, 1.2, ACC2, .4, ACC2) + R(x + 16, y - 6, 34, 12, 1.2, ACC2, .4, ACC2))
        s.append(L(x, y + 12, rx, ry - 44, 2.6 if top else 1.2, ACC if top else LN, None if top else '6 5'))
    s.append(T(872, 214, '20 200 km', 'big') + T(872, 240, f'signal takes {t * 1000:.1f} ms', 'val'))
    s.append(T(668, 92, 'FOUR SATELLITES:  x, y, z and δt', 'lbl'))
    s.append(T(668, 650, f'receiver clock +3 µs: every range +{dr:.1f} m', 'val'))
    boxes = calc(946, 410, 276, 't = R ÷ c', [f'= 2.02 × 10⁷ ÷ 2.998 × 10⁸', f'= {t:.5f} s = {t * 1000:.1f} ms', 'Δρ = c Δt = 2.998 × 10⁸ × 3 × 10⁻⁶'], f'= {dr:.1f} m on every range')
    return spec('ae-avionics-u5-L3', 'GPS<br>Pseudoranges', '3 µs of clock is<br><span class="hl">899 m</span> of range', s, boxes,
                'Inertial navigation and GPS')


def u5_l4():
    """1-D Kalman: INS 1000 m, P 100 m2; GPS 1050 m, R 25 m2"""
    x, P, z, R_ = 1000, 100, 1050, 25
    K = P / (P + R_)
    xn = x + K * (z - x)
    Pn = (1 - K) * P
    s = []
    gx, gy, gw, gh = 680, 140, 540, 300
    lo, hi = 960, 1080
    X = lambda m: gx + (m - lo) / (hi - lo) * gw
    peak = 1 / math.sqrt(2 * math.pi * Pn)
    Y = lambda pdf: gy + gh - pdf / peak * (gh - 20)
    s.append(L(gx, gy + gh, gx + gw, gy + gh, 1.6))
    for m in range(lo, hi + 1, 20):
        s.append(L(X(m), gy + gh, X(m), gy + gh + 6, 1.2) + T(X(m), gy + gh + 24, f'{m}', 'lbl2', 'middle'))
    s.append(T(gx + gw, gy + gh + 44, 'ALONG TRACK (m)', 'lbl2', 'end'))
    for mu, var, col, lab in ((x, P, ACC2, 'INS'), (z, R_, '#5CFF7A', 'GPS'), (xn, Pn, ACC, 'BLEND')):
        pts = []
        for i in range(161):
            m = lo + (hi - lo) * i / 160
            pts.append((X(m), Y(math.exp(-(m - mu) ** 2 / (2 * var)) / math.sqrt(2 * math.pi * var))))
        s.append(poly(pts, 2.6 if lab == 'BLEND' else 2, col, .18, col, closed=False))
        top = Y(1 / math.sqrt(2 * math.pi * var))
        s.append(L(X(mu), top, X(mu), gy + gh, 1, col, '4 4'))
    s.append(T(X(x), Y(1 / math.sqrt(2 * math.pi * P)) - 12, f'INS {x} m, σ {math.sqrt(P):.0f}', 'lbl', 'middle'))
    s.append(T(X(z) + 8, Y(1 / math.sqrt(2 * math.pi * R_)) - 10, f'GPS {z} m, σ {math.sqrt(R_):.0f}', 'lbl'))
    s.append(T(X(xn) - 10, Y(peak) - 12, f'BLEND {xn:.0f} m, σ {math.sqrt(Pn):.2f}', 'lbl', 'end'))
    boxes = calc(680, 520, 300, 'K = P ÷ (P + R)', [f'= {P} ÷ ({P} + {R_}) = {K:g}', f'x = {x} + {K:g} × {z - x} = {xn:.0f} m'], f'P = {1 - K:.1f} × {P} = {Pn:.0f} m²')
    return spec('ae-avionics-u5-L4', 'The Kalman<br>Filter', 'Weight 0.8 on the<br><span class="hl">GPS</span> fix', s, boxes,
                'Signal errors and the Kalman filter')


def u5_l5():
    """5000 ft, 1500 ft/min down at 240 kt; ridge top 3000 ft starts 8 nm ahead; caution 60 s, warning 30 s"""
    alt0, vs, gs, dr, top = 5000, 1500, 240, 8, 3000
    t_hit = dr / gs * 3600
    alt_hit = alt0 - vs * t_hit / 60
    pts_t = ((t_hit - 60, 'CAUTION TERRAIN'), (t_hit - 30, 'TERRAIN, PULL UP'))
    s = []
    gx, gy, gw, gh = 700, 110, 500, 360
    Xd = lambda d: gx + d / 10 * gw
    Ya = lambda a: gy + gh - a / 5500 * gh
    s.append(L(gx, gy + gh, gx + gw, gy + gh, 1.4))
    for d in range(0, 11, 2):
        s.append(T(Xd(d), gy + gh + 20, f'{d}', 'lbl2', 'middle'))
    s.append(T(gx + gw, gy + gh + 40, 'nm FROM NOW', 'lbl2', 'end'))
    for a in (1000, 3000, 5000):
        s.append(T(gx - 6, Ya(a) + 4, f'{a}', 'lbl2', 'end'))
    s.append(T(gx + 4, gy - 8, 'ft', 'lbl2'))
    # ground at 1000 ft and the ridge face at 8 nm
    ground = f'M{gx} {Ya(1000)} H{Xd(dr)} L{Xd(dr + .5)} {Ya(top)} H{gx + gw} V{gy + gh} H{gx}Z'
    s.append(PATH(ground, 2, GRD, .55))
    s.append(T(Xd(dr + 1), Ya(top) - 10, f'RIDGE {top} ft', 'lbl', 'middle'))
    # flight path
    t_end = t_hit
    s.append(L(Xd(0), Ya(alt0), Xd(gs * t_end / 3600 * 1.02), Ya(alt0 - vs * t_end * 1.02 / 60), 2.6, ACC2))
    s.append(PATH(f'M{Xd(0) + 4} {Ya(alt0)} l26 -3 l8 3 l-34 4z', 2, LN, .9) + T(Xd(0) + 4, Ya(alt0) - 16, f'{alt0} ft, {vs} ft/min down', 'lbl'))
    for t, lab in pts_t:
        d = gs * t / 3600
        a = alt0 - vs * t / 60
        s.append(C(Xd(d), Ya(a), 6, 2, ACC, 1, ACC))
        s.append(T(Xd(d) - 6, Ya(a) + 28, f'{t:.0f} s: {a:.0f} ft', 'val', 'end' if t > 80 else 'middle'))
        s.append(T(Xd(d) - 6, Ya(a) + 46, lab, 'lbl2', 'end' if t > 80 else 'middle'))
    s.append(C(Xd(dr), Ya(alt_hit), 9, 2.4, col=ACC) + T(Xd(dr) - 12, Ya(alt_hit) + 4, f'{t_hit:.0f} s', 'val', 'end'))
    boxes = calc(680, 520, 300, 't = 8 nm ÷ 240 kt', [f'= {t_hit:.0f} s;  {alt0} − {vs} × 2 = {alt_hit:.0f} ft', f'{alt_hit:.0f} ft &lt; {top} ft: the path hits'],
                 f'warning {t_hit - 30:.0f} s: {alt0 - vs * 1.5:.0f} ft, 2.0 nm')
    return spec('ae-avionics-u5-L5', 'Terrain<br>Awareness', 'Pull up <span class="hl">30 s</span><br>before impact', s, boxes,
                'Radar, surveillance and terrain awareness')


# ================================================================ unit 6
def u6_l1():
    """legs 120, 380, 450 NM; TAS 450 kt, 30 kt headwind, 2400 kg/h; cruise 35 000 ft, approach 2000 ft, 3 deg"""
    legs = (120, 380, 450)
    D = sum(legs)
    gs = 450 - 30
    t = D / gs
    fuel = 2400 * t
    dh_m = (35000 - 2000) * .3048
    tod = dh_m / .0524 / 1852
    s = []
    gx, gw = 680, 500
    Xd = lambda d: gx + d / D * gw
    yc, yg = 230, 420
    yapp = yg - 20
    s.append(L(gx, yg, gx + gw + 20, yg, 1.4))
    xt = Xd(D - tod)
    s.append(L(Xd(0), yc, xt, yc, 2.6, ACC2) + L(xt, yc, Xd(D), yapp, 2.6, ACC))
    x = 0
    for i, Lg in enumerate(legs):
        s.append(C(Xd(x), yc, 6, 2, BG, 1))
        s.append(T(Xd(x + Lg / 2), yc - 16, f'{Lg} NM', 'val', 'middle') + T(Xd(x + Lg / 2), yc + 26, f'{Lg / gs * 60:.1f} min', 'lbl2', 'middle'))
        x += Lg
    s.append(C(Xd(D), yapp, 6, 2, BG, 1) + T(Xd(D) + 10, yapp - 10, '2000 ft', 'lbl2'))
    s.append(poly([(xt, yc - 10), (xt - 9, yc - 26), (xt + 9, yc - 26)], 1.4, ACC, 1, ACC))
    s.append(T(xt, yc - 34, 'T/D', 'big', 'middle'))
    s.append(AR(xt, yg + 30, Xd(D), yg + 30, LN, 1, 8, both=True) + T((xt + Xd(D)) / 2, yg + 56, f'{tod:.1f} NM', 'mid', 'middle'))
    s.append(L(xt, yc + 34, xt, yg + 38, 1, dash='4 4'))
    s.append(T(gx, yc - 64, 'CRUISE 35 000 ft', 'lbl'))
    s.append(T(xt - 8, (yc + yapp) / 2 + 10, '3°', 'mid', 'end'))
    s.append(AR(gx + 260, yg - 40, gx + 160, yg - 40, ACC2, 2.4, 11) + T(gx + 270, yg - 34, f'30 kt headwind, GS {gs} kt', 'lbl2'))
    s.append(T(1180, yg + 80, 'descent drawn steeper than 3°', 'lbl2', 'end'))
    boxes = calc(680, 500, 300, 'd = Δh ÷ tan 3°', [f'Δh = 33 000 ft = {n(dh_m, 0)} m', f'{n(dh_m, 0)} ÷ 0.0524 = {n(dh_m / .0524, 0)} m'],
                 f'= {tod:.1f} NM (rule: 99 NM)', f'{D} NM ÷ {gs} kt = {t:.3f} h; fuel {n(fuel, 0)} kg')
    return spec('ae-avionics-u6-L1', 'Flight<br>Management', 'Top of descent<br><span class="hl">103.6 NM</span> out', s, boxes,
                'Flight management and autopilots')


def u6_l2():
    """LEO: 95 min orbit, 35 min eclipse, 500 W; Xe 0.6, Xd 0.8, DoD 30 %, eta 0.9; cells 30 % x 0.9; radiator 450 W at 290 K"""
    P, Te, Tp = 500, 35, 95
    Td = Tp - Te
    Ewh = P * Te / 60
    Cb = Ewh / (.30 * .9)
    Pa = (P * Te / .6 + P * Td / .8) / Td
    q = 1361 * .30 * .9
    Aa = Pa / q
    sig_ = .85 * 5.67e-8 * 290 ** 4
    Ar = 450 / sig_
    orbits = .4 / (2e-5 * 5700)
    s = []
    ex, ey, er, oR = 800, 250, 62, 120
    s.append(C(ex, ey, er, 2.4, '#2A5C8A', .6) + T(ex, ey + 5, 'EARTH', 'lbl2', 'middle'))
    s.append(C(ex, ey, oR, 1.6, dash='6 5'))
    ang = Te / Tp * 360
    s.append(PATH(f'M{ex} {ey - er} H{ex + oR + 10} M{ex} {ey + er} H{ex + oR + 10}', 1, dash='3 4'))
    s.append(PATH(f'M{ex + oR * math.cos(math.radians(-ang / 2)):.1f} {ey + oR * math.sin(math.radians(-ang / 2)):.1f} A{oR} {oR} 0 0 1 {ex + oR * math.cos(math.radians(ang / 2)):.1f} {ey + oR * math.sin(math.radians(ang / 2)):.1f}', 7, col='#000'))
    s.append(T(ex + 40, ey + oR + 30, f'ECLIPSE {Te} of {Tp} min', 'lbl'))
    s.append(T(ex - 60, ey - oR - 14, f'{Tp} min ORBIT, 500 W load', 'lbl'))
    for k in range(3):
        s.append(AR(660, 220 + k * 30, 690, 220 + k * 30, '#FFD24A', 2, 9))
    s.append(T(662, 206, 'SUN', 'lbl2'))
    sx, sy = 1080, 540
    s.append(R(sx - 30, sy - 30, 60, 60, 2.4, BG, .8))
    for side in (-1, 1):
        x0 = sx + side * 40
        s.append(L(sx + side * 30, sy, x0, sy, 2))
        for k in range(3):
            xx = x0 + side * (8 + k * 34) - (34 if side < 0 else 0)
            s.append(R(xx, sy - 46, 30, 92, 1.4, ACC2, .35, ACC2))
    s.append(R(sx - 30, sy + 30, 60, 26, 1.6, LN, .25) + T(sx, sy + 78, f'RADIATOR {Ar:.2f} m²', 'lbl', 'middle'))
    s.append(C(sx, sy, 14, 1.8, ACC, .4, ACC))
    s.append(T(sx, sy - 58, f'ARRAY {Aa:.2f} m²', 'lbl', 'middle') + T(sx, sy - 80, f'{n(Pa, 0)} W', 'big', 'middle'))
    s.append(leader(sx - 8, sy + 8, [(sx - 60, sy + 90), (910, sy + 90)], 910, sy + 83, f'WHEEL: {orbits:.1f} orbits to saturate', 'end'))
    boxes = calc(946, 150, 276, 'P<sub>a</sub> = (P T<sub>e</sub> ÷ X<sub>e</sub> + P T<sub>d</sub> ÷ X<sub>d</sub>) ÷ T<sub>d</sub>', [f'= (29 167 + 37 500) ÷ 60 = {n(Pa, 0)} W', f'÷ {q:.1f} W/m² = {Aa:.2f} m²'],
                 f'array {Aa:.2f} m²', f'battery {n(Cb, 0)} Wh; radiator {Ar:.2f} m²')
    return spec('ae-avionics-u6-L2', 'Spacecraft<br>Power', 'Size the array for<br>the <span class="hl">eclipse</span> too', s, boxes,
                'Autoland and spacecraft systems')


def specs():
    return [f() for f in (u1_l1, u1_l2, u1_l3, u1_l4, u2_l1, u2_l2, u2_l3, u2_l4, u2_l5, u3_l1, u3_l2, u3_l3, u3_l4, u3_l5,
                          u4_l1, u4_l2, u4_l3, u4_l4, u4_l5, u5_l1, u5_l2, u5_l3, u5_l4, u5_l5, u6_l1, u6_l2)]
