"""t16 thumbnails for Sensors and Transducers (ei-sensor), delivered under Biomedical: the biomed glass-and-leaf look.
One spec per lesson, each drawn from that lesson's own book worked example (books/eie/ei-sensor/ei-sensor-u<N>.html).
Every number on a plot, label or calc box is computed here from the example's givens.
Build: python3 t16_split.py build specs.py <out dir>   (T16_TOOL = the folder holding t16_split.py)"""
import json, math, os, sys

_here = os.path.dirname(os.path.abspath(__file__))
for _p in (os.environ.get('T16_TOOL', ''), os.path.join(_here, '..', '..', 'work', 'pack', 'thumbs', 't16_split'), _here):
    if _p and os.path.exists(os.path.join(_p, 't16_looks.py')) and _p not in sys.path:
        sys.path.insert(0, _p)
from t16_looks import biomed, arrowhead

N, G, LD = biomed.NAVY, biomed.GOLD, biomed.LEAF_D
BLUE, ROSE, W = '#2F6E8E', '#B8466A', '#FFFFFF'
SUBJECT = 'SENSORS AND TRANSDUCERS'
bub, leaf = biomed.bubble, biomed.leaf


def num(v, nd=3):
    """fixed decimals, true minus sign"""
    return f'{v:.{nd}f}'.replace('-', '−')


def sg(v, nd=3):
    return f'{v:.{nd}g}'.replace('-', '−')


def sub(s, size=11):
    return f'<tspan baseline-shift="sub" font-size="{size}">{s}</tspan>'


def sup(s, size=11):
    return f'<tspan baseline-shift="super" font-size="{size}">{s}</tspan>'


def t(x, y, s, cls='lab', anchor='start', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}" {extra}>{s}</text>'


def ln(x1, y1, x2, y2, col=N, w=1.6, dash=None, op=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' stroke-opacity="{op}"' if op else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{d}{o}/>'


def poly(points, col=N, w=1.6, fill='none', dash=None, close=False):
    tag = 'polygon' if close else 'polyline'
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<{tag} points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in points)}" stroke="{col}" stroke-width="{w}" fill="{fill}"{d}/>'


def glowline(points, col=G, w=3.6):
    p = ' '.join(f'{a:.1f},{b:.1f}' for a, b in points)
    return (f'<polyline points="{p}" stroke="#FFE9A8" stroke-width="{w + 5}" stroke-opacity=".55" filter="url(#glow)"/>'
            f'<polyline points="{p}" stroke="{col}" stroke-width="{w}"/>')


def dot(x, y, col=N, r=4.5, glass=11):
    return (bub(x, y, glass) if glass else '') + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}"/>'


def warrow(x1, y1, x2, y2, col=W, w=2):
    a = math.atan2(y2 - y1, x2 - x1); s = 10
    p1 = (x2 - s * math.cos(a - .4), y2 - s * math.sin(a - .4)); p2 = (x2 - s * math.cos(a + .4), y2 - s * math.sin(a + .4))
    return ln(x1, y1, x2, y2, col, w) + f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/>'


def resistor(x1, y1, x2, y2, col=W, w=2, n=6, amp=7):
    """zigzag resistor between two points, the zigzag in the middle 60 %"""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; px, py = -uy, ux
    a, b = .2 * L, .8 * L
    pts_ = [(x1, y1), (x1 + ux * a, y1 + uy * a)]
    for k in range(n):
        s = a + (b - a) * (k + .5) / n; sgn = 1 if k % 2 == 0 else -1
        pts_.append((x1 + ux * s + px * amp * sgn, y1 + uy * s + py * amp * sgn))
    pts_ += [(x1 + ux * b, y1 + uy * b), (x2, y2)]
    return poly(pts_, col, w)


def opamp(x, y, size=60, col=W, fill='url(#gb)', label=''):
    """triangle pointing right, left edge centred at (x, y)"""
    h = size * .55
    s = poly([(x, y - h), (x + size, y), (x, y + h)], col, 2, fill, close=True)
    if label:
        s += t(x + size * .36, y + 5, label, 'wl', 'middle')
    return s


class Plot:
    """axes on the glass panel: X/Y map data to the page"""

    def __init__(self, x0, y0, w, h, xmin, xmax, ymin, ymax, logx=False):
        self.x0, self.y0, self.w, self.h = x0, y0, w, h
        self.xmin, self.xmax, self.ymin, self.ymax, self.logx = xmin, xmax, ymin, ymax, logx

    def X(self, v):
        if self.logx:
            v, a, b = math.log10(v), math.log10(self.xmin), math.log10(self.xmax)
        else:
            a, b = self.xmin, self.xmax
        return self.x0 + (v - a) / (b - a) * self.w

    def Y(self, v):
        return self.y0 + self.h - (v - self.ymin) / (self.ymax - self.ymin) * self.h

    def axes(self, xt=(), yt=(), xlab='', ylab='', yaxis_at=None, xaxis_at=None, xfmt=str, yfmt=str):
        x0, yb = self.x0, self.y0 + self.h
        ya = self.Y(xaxis_at) if xaxis_at is not None else yb
        xa = self.X(yaxis_at) if yaxis_at is not None else x0
        s = [ln(xa, self.y0 - 6, xa, yb, N, 2), ln(x0, ya, x0 + self.w + 8, ya, N, 2),
             f'<path d="M{xa - 5:.1f} {self.y0 + 2:.1f} L{xa:.1f} {self.y0 - 8:.1f} L{xa + 5:.1f} {self.y0 + 2:.1f}" stroke="{N}" stroke-width="2"/>',
             f'<path d="M{x0 + self.w:.1f} {ya - 5:.1f} L{x0 + self.w + 10:.1f} {ya:.1f} L{x0 + self.w:.1f} {ya + 5:.1f}" stroke="{N}" stroke-width="2"/>']
        for v in xt:
            X = self.X(v); s.append(ln(X, ya, X, ya + 5, N, 1.4) + t(X, ya + 19, xfmt(v), 'ax', 'middle'))
        for v in yt:
            Y = self.Y(v); s.append(ln(xa - 5, Y, xa, Y, N, 1.4) + t(xa - 8, Y + 5, yfmt(v), 'ax', 'end'))
        if xlab:
            s.append(t(x0 + self.w + 8, ya - 10 if xaxis_at is None else yb + 19, xlab, 'axl', 'end'))
        if ylab:
            s.append(t(xa + 8, self.y0 + 4, ylab, 'axl'))
        return ''.join(s)

    def curve(self, f, a, b, n=200, col=G, w=3.6, glow=True):
        pts_ = []
        for k in range(n + 1):
            x = a + (b - a) * k / n
            if self.logx:
                x = 10 ** (math.log10(a) + (math.log10(b) - math.log10(a)) * k / n)
            pts_.append((self.X(x), self.Y(f(x))))
        return glowline(pts_, col, w) if glow else poly(pts_, col, w)

    def guides(self, x, y, col=N):
        X, Y = self.X(x), self.Y(y)
        return f'<path d="M{X:.1f} {self.y0 + self.h:.1f} V{Y:.1f} H{self.x0:.1f}" stroke="{col}" stroke-width="1.2" stroke-dasharray="3 4"/>'


# title sizes, fitted so each title keeps its lines and the left panel does not overflow
SIZES = {'ei-sensor-u1-L1': 74, 'ei-sensor-u1-L2': 92, 'ei-sensor-u1-L3': 92, 'ei-sensor-u2-L1': 70, 'ei-sensor-u2-L2': 88, 'ei-sensor-u2-L3': 74, 'ei-sensor-u3-L1': 88, 'ei-sensor-u3-L2': 80, 'ei-sensor-u3-L3': 92, 'ei-sensor-u4-L1': 88, 'ei-sensor-u4-L2': 88, 'ei-sensor-u4-L3': 68, 'ei-sensor-u4-L4': 82, 'ei-sensor-u4-L5': 68, 'ei-sensor-u5-L1': 92, 'ei-sensor-u5-L2': 76, 'ei-sensor-u5-L3': 78, 'ei-sensor-u5-L4': 78, 'ei-sensor-u5-L5': 68, 'ei-sensor-u6-L1': 88, 'ei-sensor-u6-L2': 76, 'ei-sensor-u6-L3': 88, 'ei-sensor-u6-L4': 72, 'ei-sensor-u6-L5': 88}

PANEL = biomed.glass_panel(694, 66, 420, 330)


def bk(left=712, top=80):
    return f'<div class="bk" style="left:{left}px;top:{top}px">Book example</div>'


def calc(left, top, width, lines, align='left'):
    body = ''.join(f'<div{" class=f" if i == 0 else ""}>{l}</div>' for i, l in enumerate(lines))
    return f'<div class="calc" style="left:{left}px;top:{top}px;width:{width}px;text-align:{align}">{body}</div>'


def spec(key, title, takeaway, drawing, boxes, tsize=None, extra_css=''):
    tsize = tsize or SIZES.get(key)
    css = (f'h1{{font-size:{tsize}px !important}}' if tsize else '') + extra_css
    d = dict(key=key, dept='biomed', subject=SUBJECT, title=title, question=HOOKS[key], takeaway=takeaway,
             drawing=biomed.scene(drawing), boxes=boxes, page_title=f'{TOPICS[key]}: Biomedical', css=css)
    # a long title line reaches the faint ring formula beside it: leave that one formula out of the background
    import re as _re
    if max(len(_re.sub(r'&amp;', '&', x)) for x in title.split('<br>')) >= 13:
        glu = f'<g stroke-opacity=".8" stroke-width="1.3">{biomed.formula_glucose(560, 120)}</g>'
        d['art'] = biomed.background().replace(glu, '')
    return d


# =========================================================================================== unit 1
def u1L1():
    """Worked example 2: active sensor e = 25 mV, R_s = 0.5 kOhm into R_in = 1 MOhm and 10 kOhm"""
    e, Rs = 25.0, 500.0
    V = lambda R: e * R / (R + Rs)
    va, vb = V(1e6), V(1e4)
    la, lb = (e - va) / e * 100, (e - vb) / e * 100
    p = Plot(752, 150, 330, 190, 1e3, 1e7, 15, 26, logx=True)
    s = [PANEL, p.axes(xt=[1e3, 1e4, 1e5, 1e6, 1e7], yt=[16, 20, 24], xlab='R<tspan baseline-shift="sub" font-size="10">in</tspan>, Ω',
                       ylab='V<tspan baseline-shift="sub" font-size="10">in</tspan>, mV',
                       xfmt=lambda v: {1e3: '1k', 1e4: '10k', 1e5: '100k', 1e6: '1M', 1e7: '10M'}[v])]
    s.append(ln(p.X(1e3), p.Y(e), p.X(1e7), p.Y(e), N, 1.4, '7 5') + t(p.X(1e5), p.Y(e) - 10, 'e = 25 mV', 'lab', 'middle'))
    s.append(p.curve(V, 1e3, 1e7))
    s.append(p.guides(1e4, vb, BLUE) + dot(p.X(1e4), p.Y(vb)) + t(p.X(1e4) + 14, p.Y(vb) + 22, f'{num(vb, 2)} mV', 'lab2'))
    s.append(dot(p.X(1e6), p.Y(va)) + t(p.X(1e6), p.Y(va) + 28, f'{num(va, 2)} mV', 'lab2', 'middle'))
    # the circuit: source e with R_s feeding the amplifier input R_in
    y0, y1 = 470, 580
    s.append(f'<circle cx="700" cy="525" r="26" fill="url(#gb)" stroke="#fff" stroke-width="2"/>' + t(700, 531, 'e', 'wl', 'middle'))
    s.append(ln(700, 499, 700, y0, W, 2) + resistor(700, y0, 840, y0) + ln(840, y0, 930, y0, W, 2) + ln(700, 551, 700, y1, W, 2) + ln(700, y1, 930, y1, W, 2))
    s.append(resistor(900, y0, 900, y1) + ln(930, y0, 960, y0, W, 2) + opamp(960, y0 + 10, 70, label='amp'))
    s.append(t(770, y0 - 16, 'R' + sub('s') + ' = 0.5 kΩ', 'wl', 'middle') + t(888, y1 + 26, 'R' + sub('in'), 'wl', 'middle'))
    s.append(t(700, 618, '25 mV', 'wl', 'middle') + t(1000, 450, 'sensor + amplifier', 'wl', 'middle'))
    s.append(leaf(1110, 640, 60, -120, -1) + bub(660, 420, 12) + bub(1150, 300, 20, 5, 2) + bub(905, 40, 9))
    boxes = bk() + calc(1000, 520, 210, ['V<sub>in</sub> = e·R<sub>in</sub> ÷ (R<sub>in</sub> + R<sub>s</sub>)',
                                     f'10 kΩ: <b>{num(vb, 2)} mV</b> (−{num(lb, 2)} %)', f'1 MΩ: {num(va, 2)} mV (−{num(la, 2)} %)'], 'right')
    return spec('ei-sensor-u1-L1', 'Sensor Types<br>&amp; Sensing<br>Laws', 'Keep R<sub>in</sub> at least<br><span class="hl">1000 ×</span> the source R', "".join(s), boxes)


def u1L2():
    """Worked example 1: 0-200 kPa sensor, up and down calibration, end-point line, non-linearity and hysteresis"""
    P_ = [0, 50, 100, 150, 200]
    up = [0.02, 1.01, 1.98, 3.02, 4.00]; dn = [0.03, 1.03, 2.02, 3.04, 4.00]
    S = (up[-1] - up[0]) / 200; span = up[-1] - up[0]
    ideal = [up[0] + S * x for x in P_]
    du = [(u - i) * 1000 for u, i in zip(up, ideal)]; dd = [(d - i) * 1000 for d, i in zip(dn, ideal)]
    k = max(range(5), key=lambda i: abs(du[i])); nl = abs(du[k]) / 1000 / span * 100
    h = max(range(5), key=lambda i: dn[i] - up[i]); hy = (dn[h] - up[h]) / span * 100
    p = Plot(752, 150, 330, 190, 0, 200, -40, 62)
    s = [PANEL, p.axes(xt=P_, yt=[-40, -20, 0, 20, 40], xlab='P, kPa', ylab='deviation from end-point line, mV', xaxis_at=0)]
    s.append(glowline([(p.X(x), p.Y(v)) for x, v in zip(P_, du)]))
    s.append(poly([(p.X(x), p.Y(v)) for x, v in zip(P_, dd)], BLUE, 3))
    for x, v in zip(P_, dd):
        s.append(f'<circle cx="{p.X(x):.1f}" cy="{p.Y(v):.1f}" r="4" fill="{BLUE}"/>')
    for x, v in zip(P_, du):
        s.append(f'<circle cx="{p.X(x):.1f}" cy="{p.Y(v):.1f}" r="4" fill="{N}"/>')
    X = p.X(P_[h])
    s.append(ln(X + 14, p.Y(du[h]), X + 14, p.Y(dd[h]), ROSE, 2.4) + ln(X + 9, p.Y(du[h]), X + 19, p.Y(du[h]), ROSE, 2.4) + ln(X + 9, p.Y(dd[h]), X + 19, p.Y(dd[h]), ROSE, 2.4))
    s.append(t(X + 8, p.Y(dd[h]) - 12, f'{(dn[h] - up[h]):.2f} V', 'lab', 'end', f'style="fill:{ROSE}"'))
    s.append(ln(p.X(8), p.Y(46), p.X(22), p.Y(46), BLUE, 3) + t(p.X(25), p.Y(46) + 5, 'down-scale', 'lab2')
             + ln(p.X(95), p.Y(46), p.X(109), p.Y(46), G, 3.6) + t(p.X(112), p.Y(46) + 5, 'up-scale', 'lab'))
    # dead-weight tester: weights on a piston, oil line to the sensor
    cx, top = 760, 470
    for i, wdt in enumerate((96, 84, 72)):
        y = top - i * 18
        s.append(f'<rect x="{cx - wdt / 2}" y="{y}" width="{wdt}" height="16" rx="5" fill="url(#gy)" stroke="#fff" stroke-width="1.2"/>')
    s.append(f'<rect x="{cx - 10}" y="{top + 16}" width="20" height="40" fill="url(#gb)" stroke="#fff" stroke-width="1.4"/>'
             f'<rect x="{cx - 34}" y="{top + 56}" width="68" height="70" rx="8" fill="url(#lq)" stroke="#fff" stroke-width="1.6"/>')
    s.append(f'<rect x="{cx + 34}" y="{top + 96}" width="150" height="14" fill="url(#lq)" stroke="#fff" stroke-width="1.4"/>'
             f'<rect x="{cx + 184}" y="{top + 70}" width="70" height="66" rx="10" fill="url(#gb)" stroke="#fff" stroke-width="1.8"/>')
    s.append(t(cx, top + 150, 'dead-weight tester', 'wl', 'middle') + t(cx + 219, top + 160, 'sensor, 10 V', 'wl', 'middle'))
    s.append(leaf(1130, 600, 60, -60, 1) + bub(1150, 300, 22, 5, 3) + bub(660, 250, 14) + bub(1160, 430, 10))
    boxes = bk() + calc(880, 424, 300, [f'S = {span:.2f} V ÷ 200 kPa = {S * 1000:.1f} mV/kPa',
                                      f'non-linearity <b>{nl:.2f} %FS</b>', f'hysteresis <b>{hy:.1f} %FS</b>'])
    return spec('ei-sensor-u1-L2', 'Calibration<br>&amp; Static<br>Specs', 'Up and down curves<br>part: <span class="hl">hysteresis</span>', ''.join(s), boxes)


def u1L3():
    """Worked example 1: thermocouple bead tau = 2 s dipped from 25 C into a 100 C bath"""
    T0, Tb, tau = 25, 100, 2
    T = lambda x: T0 + (Tb - T0) * (1 - math.exp(-x / tau))
    a, b = T(2), T(6)
    p = Plot(752, 150, 330, 190, 0, 10, 20, 110)
    s = [PANEL, p.axes(xt=[0, 2, 4, 6, 8, 10], yt=[25, 50, 75, 100], xlab='t, s', ylab='reading, °C')]
    s.append(ln(p.X(0), p.Y(Tb), p.X(10), p.Y(Tb), N, 1.4, '7 5') + t(p.X(10) - 2, p.Y(Tb) - 8, 'bath 100 °C', 'lab', 'end'))
    s.append(p.curve(T, 0, 10))
    s.append(p.guides(2, a) + dot(p.X(2), p.Y(a)) + t(p.X(2) + 14, p.Y(a) + 22, f'{a:.1f} °C at τ', 'lab2'))
    s.append(p.guides(6, b) + dot(p.X(6), p.Y(b)) + t(p.X(6) + 6, p.Y(b) + 28, f'{b:.1f} °C at 3τ', 'lab2'))
    by = 520
    s.append(biomed.bowl(760, 1060, by, 100, beads=0))
    s.append(ln(910, 410, 910, by + 50, W, 3) + f'<circle cx="910" cy="{by + 54}" r="8" fill="url(#gy)" stroke="#fff" stroke-width="1.4"/>')
    s.append(biomed.wlabel(910, by + 54, [(1000, by + 110), (1120, by + 110)], 1120, by + 103, 'bead, τ = 2 s', 'end'))
    s.append(biomed.wlabel(800, by + 40, [(700, by + 90), (664, by + 90)], 664, by + 82, 'bath 100 °C'))
    s.append(t(920, 440, 'from 25 °C', 'wl'))
    s.append(leaf(1080, 470, 80, -40, -1) + bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + bub(1170, 430, 11))
    boxes = bk() + calc(912, 244, 180, ['T = 25 + 75(1 − e<sup>−t/τ</sup>)', f't = 2 s: <b>{a:.1f} °C</b>', f't = 6 s: <b>{b:.1f} °C</b>'], 'right')
    return spec('ei-sensor-u1-L3', 'Dynamic<br>Response &amp;<br>Errors', 'After one τ it has<br>covered only <span class="hl">63 %</span>', ''.join(s), boxes)


# =========================================================================================== unit 2
def u2L1():
    """Worked example 2: steel cantilever 50 mm x 1.0 mm, gauges top and bottom, half bridge at 5 V"""
    L, th, d, GF, Vs = 50, 1.0, 1.0, 2.0, 5
    eps = 3 * th * d / (2 * L ** 2)
    Vo = Vs * GF * eps / 2 * 1000
    p = Plot(752, 150, 330, 190, 0, 1.5, 0, 6)
    s = [PANEL, p.axes(xt=[0, 0.5, 1.0, 1.5], yt=[0, 1, 2, 3, 4, 5], xlab='tip deflection, mm', ylab='bridge output, mV')]
    s.append(p.curve(lambda x: Vs * GF * (3 * th * x / (2 * L ** 2)) / 2 * 1000, 0, 1.5))
    s.append(p.guides(d, Vo) + dot(p.X(d), p.Y(Vo)) + t(p.X(d) + 14, p.Y(Vo) + 22, f'{Vo:.1f} mV', 'lab2'))
    # the beam: clamped at the left, bent down at the tip
    xw, xr, y = 700, 1040, 500
    s.append(f'<rect x="{xw - 34}" y="{y - 60}" width="34" height="150" fill="url(#bw)" stroke="#fff" stroke-width="1.6"/>')
    curve_top = [(xw + k * (xr - xw) / 40, y + 46 * (k / 40) ** 2 * (3 - k / 40) / 2) for k in range(41)]
    s.append(poly(curve_top + [(a, b + 14) for a, b in curve_top[::-1]], W, 1.8, 'url(#gb)', close=True))
    s.append(f'<rect x="{xw + 18}" y="{y - 9}" width="58" height="9" rx="2" fill="url(#gy)" stroke="#fff" stroke-width="1"/>'
             f'<rect x="{xw + 18}" y="{y + 14}" width="58" height="9" rx="2" fill="{ROSE}" stroke="#fff" stroke-width="1"/>')
    s.append(t(xw + 47, y - 18, f'+{eps * 1e6:.0f} µε', 'wl', 'middle') + t(xw + 47, y + 44, f'−{eps * 1e6:.0f} µε', 'wl', 'middle'))
    s.append(warrow(xr + 18, y - 8, xr + 18, y + 54) + t(xr + 28, y + 30, 'δ = 1.0 mm', 'wl'))
    s.append(t(870, y + 110, 'L = 50 mm, t = 1.0 mm, GF = 2.0', 'wl', 'middle') + t(870, y + 134, 'half bridge at 5 V', 'wl', 'middle'))
    s.append(leaf(1130, 470, 60, -70, 1) + bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + bub(1060, 640, 10))
    boxes = bk() + calc(768, 168, 170, ['ε = 3tδ ÷ 2L² = ' + f'{eps * 1e6:.0f} µε', f'V<sub>o</sub> = V<sub>s</sub>·GF·ε ÷ 2', f'= <b>{Vo:.1f} mV</b>'])
    return spec('ei-sensor-u2-L1', 'Potentiometers<br>&amp; Strain<br>Gauges', 'Two gauges, one<br>bends each way: <span class="hl">×2</span>', ''.join(s), boxes)


def u2L2():
    """Worked example 1: Pt100 at 50 C (alpha 0.00385) and NTC 10 kOhm at 25 C, beta 3500 K, at 37 C"""
    R0, al = 100, 0.00385
    Rt = lambda T: R0 * (1 + al * T)
    beta, Rn0, T0 = 3500, 10000, 298.15
    Rn = lambda T: Rn0 * math.exp(beta * (1 / (T + 273.15) - 1 / T0))
    r50, r37 = Rt(50), Rn(37)
    sens_n = (Rn0 - r37) / Rn0 / 12 * 100
    a = Plot(744, 156, 150, 170, 0, 60, 100, 125)
    b = Plot(950, 156, 140, 170, 25, 45, 4, 11)
    s = [PANEL, a.axes(xt=[0, 30, 60], yt=[100, 110, 120], xlab='°C', ylab='Pt100, Ω'),
         b.axes(xt=[25, 35, 45], yt=[4, 6, 8, 10], xlab='°C', ylab='NTC, kΩ')]
    s.append(a.curve(Rt, 0, 60, 60) + a.guides(50, r50) + dot(a.X(50), a.Y(r50), glass=9) + t(a.X(50) - 6, a.Y(r50) - 14, f'{r50:.2f} Ω', 'lab2', 'end'))
    s.append(b.curve(lambda T: Rn(T) / 1000, 25, 45, 80, ROSE) + b.guides(37, r37 / 1000) + dot(b.X(37), b.Y(r37 / 1000), glass=9)
             + t(b.X(37) + 8, b.Y(r37 / 1000) - 14, f'{r37 / 1000:.2f} kΩ', 'lab2'))
    # the two elements: an RTD coil in a glass tube and a thermistor bead
    s.append(f'<rect x="700" y="470" width="190" height="44" rx="22" fill="url(#gb)" stroke="#fff" stroke-width="1.8"/>')
    s.append(poly([(718 + k * 6, 480 if k % 2 == 0 else 504) for k in range(27)], G, 2))
    s.append(ln(700, 492, 668, 492, W, 2) + ln(890, 492, 920, 492, W, 2) + t(795, 540, 'Pt100, α = 0.00385 /°C', 'wl', 'middle'))
    s.append(ln(1010, 420, 1010, 560, W, 2) + ln(1040, 420, 1040, 560, W, 2) + bub(1025, 580, 26, 4, 7))
    s.append(t(1025, 630, 'NTC 10 kΩ, β = 3500 K', 'wl', 'middle'))
    s.append(leaf(720, 640, 70, -40, -1) + bub(1150, 300, 22, 5, 2) + bub(668, 250, 12) + bub(1160, 440, 12))
    boxes = bk() + calc(904, 80, 200, [f'Pt100: {al * 100:.3f} %/°C', f'NTC: <b>{sens_n:.2f} %/°C</b>'], 'right')
    return spec('ei-sensor-u2-L2', 'Load Cells,<br>RTDs &amp;<br>Thermistors', f'The thermistor is<br>about <span class="hl">{sens_n / (al * 100):.0f} ×</span> as sensitive', ''.join(s), boxes)


def u2L3():
    """Worked example 3: K-type thermocouple, 11.00 mV with the cold junction at 30 C, E(30, 0) = 1.20 mV"""
    Em, Ec, Th = 11.00, 1.20, 300
    E = Em + Ec; S = E / Th * 1000
    p = Plot(752, 150, 330, 190, 0, 330, 0, 14)
    s = [PANEL, p.axes(xt=[0, 30, 100, 200, 300], yt=[0, 4, 8, 12], xlab='T, °C', ylab='E referred to 0 °C, mV')]
    s.append(glowline([(p.X(0), p.Y(0)), (p.X(30), p.Y(Ec)), (p.X(Th), p.Y(E))]))
    s.append(p.guides(30, Ec) + dot(p.X(30), p.Y(Ec), glass=9) + t(p.X(30) + 10, p.Y(Ec) - 10, f'{Ec:.2f} mV', 'lab2'))
    s.append(p.guides(Th, E) + dot(p.X(Th), p.Y(E)) + t(p.X(Th) - 16, p.Y(E) - 12, f'{E:.2f} mV', 'lab', 'end'))
    X = p.X(Th) + 18
    s.append(ln(X, p.Y(Ec), X, p.Y(E), ROSE, 2.4) + ln(X - 5, p.Y(Ec), X + 5, p.Y(Ec), ROSE, 2.4) + ln(X - 5, p.Y(E), X + 5, p.Y(E), ROSE, 2.4))
    s.append(t(X - 8, p.Y((Ec + E) / 2) + 40, f'meter {Em:.2f} mV', 'lab', 'end', f'style="fill:{ROSE}"'))
    # the junctions: hot junction, two wires, cold junction block at 30 C, meter
    y1, y2 = 470, 500
    s.append(f'<path d="M700 485 Q760 {y1 - 20} 900 {y1}" stroke="{G}" stroke-width="4"/><path d="M700 485 Q760 {y2 + 20} 900 {y2}" stroke="#E8EEF2" stroke-width="4"/>')
    s.append(f'<circle cx="700" cy="485" r="9" fill="#FFE9A8" filter="url(#glow)"/><circle cx="700" cy="485" r="6" fill="url(#gy)"/>')
    s.append(f'<rect x="900" y="450" width="60" height="70" rx="8" fill="url(#gb)" stroke="#fff" stroke-width="1.8"/>')
    s.append(ln(960, y1, 1020, y1, W, 2) + ln(960, y2, 1020, y2, W, 2))
    s.append(f'<circle cx="1062" cy="485" r="40" fill="url(#gb)" stroke="#fff" stroke-width="2"/>' + t(1062, 491, 'mV', 'wl', 'middle'))
    s.append(t(700, 530, 'hot junction', 'wl', 'middle') + t(700, 552, f'≈ {Th} °C', 'wl', 'middle') + t(930, 548, 'cold junction', 'wl', 'middle') + t(930, 570, '30 °C', 'wl', 'middle'))
    s.append(t(1062, 552, f'{Em:.2f} mV', 'wl', 'middle'))
    s.append(leaf(720, 640, 60, -30, -1) + bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + bub(1150, 430, 11))
    boxes = bk() + calc(884, 586, 236, [f'E = {Em:.2f} + {Ec:.2f} = <b>{E:.2f} mV</b>', f'→ T ≈ {Th} °C, {S:.1f} µV/°C'])
    return spec('ei-sensor-u2-L3', 'Hot Wires,<br>Light Sensors &amp;<br>Thermocouples', 'Add the <span class="hl">cold</span><br>junction emf back', ''.join(s), boxes)


# =========================================================================================== unit 3
def u3L1():
    """Worked example 3: LVDT at 5 V rms, V1 = 2.00, V2 = 1.60 V rms, K = 0.50 V/mm"""
    V1, V2, K = 2.00, 1.60, 0.50
    Vo = V1 - V2; x = Vo / K
    p = Plot(752, 150, 330, 190, -2.5, 2.5, 0, 1.4)
    s = [PANEL, p.axes(xt=[-2, -1, 0, 1, 2], yt=[0, 0.4, 0.8, 1.2], xlab='core, mm', ylab='|V₁ − V₂|, V rms', yaxis_at=0)]
    s.append(p.curve(lambda v: K * abs(v), -2.5, 0, 50, BLUE, 3.2, False) + p.curve(lambda v: K * abs(v), 0, 2.5, 50))
    s.append(f'<path d="M{p.X(x):.1f} {p.y0 + p.h:.1f} V{p.Y(Vo):.1f} H{p.X(0):.1f}" stroke="{N}" stroke-width="1.2" stroke-dasharray="3 4"/>'
             + dot(p.X(x), p.Y(Vo)) + t(p.X(x) + 16, p.Y(Vo) + 6, f'{Vo:.2f} V at {x:.2f} mm', 'lab2'))
    s.append(t(p.X(2.4), p.Y(0.22), 'toward S₁ →', 'lab', 'end') + t(p.X(-2.4), p.Y(0.30), '← toward S₂', 'lab2'))
    s.append(t(p.X(-2.4), p.Y(0.12), 'opposite phase', 'ax'))
    # the LVDT: three coils on a tube and the core
    y = 520
    s.append(f'<rect x="690" y="{y - 40}" width="420" height="80" rx="16" fill="url(#gb)" stroke="#fff" stroke-width="1.8"/>')
    for i, (lab, col) in enumerate((('S₁', G), ('P', W), ('S₂', G))):
        x0 = 712 + i * 134
        s.append(f'<rect x="{x0}" y="{y - 30}" width="110" height="60" rx="8" fill="{"url(#gy)" if col == G else "rgba(255,255,255,.35)"}" stroke="#fff" stroke-width="1.2" opacity=".85"/>')
        s.append(t(x0 + 55, y - 48, lab, 'wl', 'middle'))
    s.append(f'<rect x="{830 - x * 40:.1f}" y="{y - 9}" width="140" height="18" rx="9" fill="#4A6274" stroke="#fff" stroke-width="1.4"/>')
    s.append(warrow(860, y + 62, 860 - 60, y + 62) + t(870, y + 68, f'{x:.2f} mm', 'wl'))
    s.append(t(767, y + 98, f'{V1:.2f} V', 'wl', 'middle') + t(901, y + 98, '5 V rms', 'wl', 'middle') + t(1035, y + 98, f'{V2:.2f} V', 'wl', 'middle'))
    s.append(leaf(1140, 470, 60, -70, 1) + bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1))
    boxes = bk() + calc(904, 80, 200, [f'V = {V1:.2f} − {V2:.2f} = {Vo:.2f} V', f'x = {Vo:.2f} ÷ {K:.2f} = <b>{x:.2f} mm</b>'], 'right')
    return spec('ei-sensor-u3-L1', 'Inductive<br>Transducers<br>&amp; the LVDT', 'Size gives distance,<br><span class="hl">phase</span> gives side', ''.join(s), boxes)


def u3L2():
    """Worked example 1: synchro transmitter at 30 deg, 6.81 V max per stator coil; control transformer at 40 deg, 10 V max"""
    KE, th, thR, Em = 6.81, 30, 40, 10
    c = lambda a: math.cos(math.radians(a))
    v = [KE * c(th), KE * c(th - 120), KE * c(th + 120)]
    e = Em * math.sin(math.radians(thR - th))
    p = Plot(752, 150, 330, 190, 0, 360, -8, 8)
    s = [PANEL, p.axes(xt=[0, 90, 180, 270, 360], yt=[-6.81, 0, 6.81], xlab='rotor, °', ylab='stator coil, V rms', xaxis_at=0,
                       yfmt=lambda u: num(u, 2) if u else '0')]
    s.append(p.curve(lambda a: KE * c(a), 0, 360) + p.curve(lambda a: KE * c(a - 120), 0, 360, col=BLUE, w=2.6, glow=False)
             + p.curve(lambda a: KE * c(a + 120), 0, 360, col=ROSE, w=2.6, glow=False))
    s.append(ln(p.X(th), p.y0, p.X(th), p.y0 + p.h, N, 1.2, '3 4'))
    for val, col in zip(v, (N, BLUE, ROSE)):
        s.append(f'<circle cx="{p.X(th):.1f}" cy="{p.Y(val):.1f}" r="5" fill="{col}" stroke="#fff" stroke-width="1.4"/>')
    s.append(t(p.X(th) + 6, p.Y(-7.3), f'rotor at {th}°', 'lab'))
    # transmitter and control transformer
    for cx, ang, lab in ((760, th, f'transmitter {th}°'), (1040, thR, f'control transformer {thR}°')):
        s.append(f'<circle cx="{cx}" cy="520" r="56" fill="url(#gb)" stroke="#fff" stroke-width="2"/>')
        a = math.radians(ang)
        s.append(ln(cx - 40 * math.sin(a), 520 + 40 * math.cos(a), cx + 40 * math.sin(a), 520 - 40 * math.cos(a), G, 6))
        s.append(t(cx, 608, lab, 'wl', 'middle'))
    for dy, lab, val in zip((-22, 0, 22), ('S1', 'S2', 'S3'), v):
        s.append(ln(816, 520 + dy, 984, 520 + dy, W, 1.6) + t(900, 520 + dy - 5, f'{lab} {abs(val):.2f} V' if abs(val) > 1e-9 else f'{lab} 0 V', 'wl', 'middle'))
    s.append(t(900, 572, 'S3 in antiphase', 'wl', 'middle'))
    s.append(leaf(1140, 470, 60, -70, 1) + leaf(700, 650, 60, -30, -1) + bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1))
    boxes = bk() + calc(806, 420, 190, [f'Δθ = {thR}° − {th}° = {thR - th}°', f'e = {Em} sin {thR - th}° = <b>{e:.2f} V</b>'], 'center')
    return spec('ei-sensor-u3-L2', 'Synchros,<br>Eddy Currents<br>&amp; Proximity', 'The error angle<br>drives the <span class="hl">servo</span>', ''.join(s), boxes)


def u3L3():
    """Worked example 1: parallel plates A = 100 mm^2, gap 0.50 mm then 0.40 mm, air"""
    e0, A = 8.854e-12, 100e-6
    C = lambda d: e0 * A / (d * 1e-3) * 1e12
    c1, c2 = C(0.50), C(0.40)
    dc = (c2 - c1) / c1 * 100; dd = (0.50 - 0.40) / 0.50 * 100
    p = Plot(752, 150, 330, 190, 0.3, 0.7, 1.0, 3.2)
    s = [PANEL, p.axes(xt=[0.3, 0.4, 0.5, 0.6, 0.7], yt=[1.0, 2.0, 3.0], xlab='gap d, mm', ylab='C, pF')]
    s.append(p.curve(C, 0.3, 0.7))
    s.append(p.guides(0.50, c1) + dot(p.X(0.50), p.Y(c1)) + t(p.X(0.50) + 14, p.Y(c1) - 12, f'{c1:.2f} pF', 'lab2'))
    s.append(p.guides(0.40, c2) + dot(p.X(0.40), p.Y(c2)) + t(p.X(0.40) + 14, p.Y(c2) - 10, f'{c2:.2f} pF', 'lab2'))
    # the plates
    for y in (470, 560):
        s.append(f'<rect x="720" y="{y}" width="300" height="20" rx="6" fill="url(#gb)" stroke="#fff" stroke-width="1.8"/>')
    s.append(warrow(870, 440, 870, 466) + t(880, 446, 'gap 0.50 → 0.40 mm', 'wl'))
    s.append(ln(1040, 490, 1040, 560, W, 1.4) + arrowhead(1040, 490, 'u', W, 8) + arrowhead(1040, 560, 'd', W, 8) + t(1050, 530, 'd', 'wl'))
    s.append(t(870, 612, 'A = 100 mm², air', 'wl', 'middle'))
    s.append(leaf(1120, 640, 60, -120, 1) + bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + bub(680, 430, 10))
    boxes = bk() + calc(904, 80, 200, [f'gap −{dd:.0f} %', f'C <b>+{dc:.1f} %</b>'], 'right')
    return spec('ei-sensor-u3-L3', 'Capacitive<br>Transducers', 'C follows <span class="hl">1/d</span>,<br>so it is not linear', ''.join(s), boxes)


# =========================================================================================== unit 4
def u4L1():
    """Worked example 2: 40 kHz parking sensor, 343 m/s, echo after 12 ms, 1.0 ms pulse"""
    v, te, f, tp = 343, 12e-3, 40e3, 1.0e-3
    d = v * te / 2; lam = v / f * 1000; res = v * tp / 2
    p = Plot(752, 160, 330, 170, 0, 14, -1.2, 1.2)
    s = [PANEL, p.axes(xt=[0, 2, 4, 6, 8, 10, 12, 14], yt=[], xlab='t, ms', xaxis_at=0)]

    def burst(t0, amp, col, glow):
        return p.curve(lambda x: amp * math.sin(2 * math.pi * 6 * (x - t0)) * math.sin(math.pi * (x - t0) / 1.0) if t0 <= x <= t0 + 1.0 else 0,
                       t0, t0 + 1.0, 160, col, 2.2, glow)
    s.append(burst(0, 1, G, True) + burst(12, .55, BLUE, False))
    s.append(t(p.X(0.5), p.Y(1.12), 'pulse 1.0 ms', 'lab', 'start') + t(p.X(12.5), p.Y(.75), 'echo', 'lab2', 'middle'))
    s.append(ln(p.X(0), p.Y(-1.0), p.X(12), p.Y(-1.0), N, 1.4) + arrowhead(p.X(12), p.Y(-1.0), 'r', N, 8) + t(p.X(6), p.Y(-1.0) - 8, '12 ms there and back', 'lab', 'middle'))
    # car bumper sensor, waves, obstacle
    s.append(f'<rect x="690" y="470" width="56" height="110" rx="14" fill="url(#gb)" stroke="#fff" stroke-width="1.8"/>'
             f'<circle cx="746" cy="525" r="12" fill="url(#gy)" stroke="#fff" stroke-width="1.2"/>')
    for r in (30, 52, 74):
        s.append(f'<path d="M{746 + r * .7:.1f} {525 - r * .7:.1f} A{r} {r} 0 0 1 {746 + r * .7:.1f} {525 + r * .7:.1f}" stroke="#fff" stroke-width="1.6" stroke-opacity=".8"/>')
    s.append(f'<rect x="1060" y="440" width="26" height="170" rx="4" fill="url(#bw)" stroke="#fff" stroke-width="1.6"/>')
    s.append(ln(758, 630, 1060, 630, W, 1.4) + arrowhead(758, 630, 'l', W, 8) + arrowhead(1060, 630, 'r', W, 8) + t(909, 622, f'd = {d:.2f} m', 'wl', 'middle'))
    s.append(t(718, 456, '40 kHz', 'wl', 'middle') + t(1073, 430, 'obstacle', 'wl', 'middle'))
    s.append(leaf(1130, 470, 60, -70, 1) + bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1))
    boxes = bk() + calc(904, 80, 200, [f'2d = 343 × 0.012 = {2 * d:.3f} m', f'd = <b>{d:.2f} m</b>'], 'right')
    return spec('ei-sensor-u4-L1', 'Piezoelectric<br>&amp; Ultrasonic<br>Sensors', 'The echo travels<br>there <span class="hl">and back</span>', ''.join(s), boxes)


def u4L2():
    """Worked example 3: InSb Hall plate R_H = 3.8e-4 m^3/C, t = 0.1 mm, I = 10 mA, B = 0.2 T"""
    RH, th, I, B = 3.8e-4, 1e-4, 0.01, 0.2
    VH = RH * I * B / th * 1000; S = VH / B
    p = Plot(752, 150, 330, 190, 0, 0.3, 0, 12)
    s = [PANEL, p.axes(xt=[0, 0.1, 0.2, 0.3], yt=[0, 4, 8, 12], xlab='B, T', ylab='V' + sub('H', 10) + ', mV')]
    s.append(p.curve(lambda b: RH * I * b / th * 1000, 0, 0.3, 30))
    s.append(p.guides(B, VH) + dot(p.X(B), p.Y(VH)) + t(p.X(B) + 14, p.Y(VH) + 24, f'{VH:.1f} mV', 'lab2'))
    # the plate in perspective, I along it, B through it, V_H across it
    q = [(720, 520), (960, 520), (1040, 460), (800, 460)]
    s.append(poly(q, W, 2, 'url(#gb)', close=True) + poly([(720, 520), (960, 520), (960, 532), (720, 532)], W, 1.6, 'url(#bw)', close=True)
             + poly([(960, 520), (1040, 460), (1040, 472), (960, 532)], W, 1.6, 'url(#bw)', close=True))
    s.append(warrow(700, 490, 1020, 490, G, 3) + t(700, 478, f'I = {I * 1000:.0f} mA', 'wl'))
    for x in (800, 880, 960):
        s.append(warrow(x, 410, x, 470, '#E8EEF2', 1.8))
    s.append(t(1000, 420, f'B = {B} T', 'wl'))
    s.append(f'<circle cx="860" cy="530" r="5" fill="url(#gy)"/><circle cx="900" cy="460" r="5" fill="url(#gy)"/>'
             + ln(860, 530, 860, 600, W, 1.6) + t(860, 620, 'V' + sub('H') + f' = {VH:.1f} mV', 'wl', 'middle'))
    s.append(t(1050, 560, 't = 0.1 mm', 'wl'))
    s.append(leaf(1130, 640, 60, -120, 1) + bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1))
    boxes = bk() + calc(904, 80, 200, ['V<sub>H</sub> = R<sub>H</sub>·I·B ÷ t', f'= <b>{VH:.1f} mV</b>, {S:.0f} mV/T'], 'right')
    return spec('ei-sensor-u4-L2', 'Seismic &amp;<br>Hall Effect<br>Sensors', 'Thin plate, high R<sub>H</sub>:<br>more <span class="hl">mV per tesla</span>', ''.join(s), boxes)


def u4L3():
    """Worked example 4: fibre n1 = 1.50, n2 = 1.45: critical angle, NA, acceptance angle"""
    n1, n2 = 1.50, 1.45
    thc = math.degrees(math.asin(n2 / n1)); NA = math.sqrt(n1 ** 2 - n2 ** 2); tha = math.degrees(math.asin(NA))
    inner = 90 - thc     # ray angle to the axis inside the core
    x0, x1, yc, hc = 800, 1096, 240, 26
    s = [PANEL]
    s.append(f'<rect x="{x0}" y="{yc - hc - 34}" width="{x1 - x0}" height="34" fill="rgba(47,110,142,.18)" stroke="{N}" stroke-width="1"/>'
             f'<rect x="{x0}" y="{yc + hc}" width="{x1 - x0}" height="34" fill="rgba(47,110,142,.18)" stroke="{N}" stroke-width="1"/>'
             f'<rect x="{x0}" y="{yc - hc}" width="{x1 - x0}" height="{2 * hc}" fill="rgba(255,255,255,.30)" stroke="{N}" stroke-width="1.4"/>')
    s.append(ln(712, yc, x1, yc, N, 1, '6 5'))
    # acceptance cone in air and the guided ray
    L = 84
    for sg_ in (1, -1):
        s.append(ln(x0, yc, x0 - L * math.cos(math.radians(tha)), yc - sg_ * L * math.sin(math.radians(tha)), BLUE, 1.6, '4 4'))
    xa, ya = x0 - L * math.cos(math.radians(tha)), yc + L * math.sin(math.radians(tha))
    ray = [(xa, ya), (x0, yc)]
    x, y, dirn = x0, yc, -1
    k = math.tan(math.radians(inner))
    while x < x1:
        ty = yc - hc if dirn < 0 else yc + hc
        nx = x + abs(ty - y) / k
        if nx > x1:
            ray.append((x1, y + dirn * (x1 - x) * k)); break
        ray.append((nx, ty)); x, y, dirn = nx, ty, -dirn
    s.append(glowline(ray, G, 3))
    s.append(f'<path d="M{x0 - 46} {yc} A46 46 0 0 1 {x0 - 46 * math.cos(math.radians(tha)):.1f} {yc + 46 * math.sin(math.radians(tha)):.1f}" stroke="{N}" stroke-width="1.4"/>')
    s.append(t(x0 - 30, yc + 62, f'θ{sub("a")} = {tha:.1f}°', 'lab', 'end'))
    hx, hy = ray[2]
    s.append(ln(hx, hy - 30, hx, hy + 30, ROSE, 1.2, '3 3') + t(hx, hy - 40, f'θ{sub("c")} = {thc:.1f}°', 'lab', 'middle', f'style="fill:{ROSE}"'))
    s.append(t(x1 - 6, yc + hc + 24, f'cladding n{sub("2")} = {n2:.2f}', 'ax', 'end') + t(x0 + 8, yc + hc - 6, f'core n{sub("1")} = {n1:.2f}', 'lab2'))
    s.append(t(x0 - 10, 170, 'air', 'ax', 'end'))
    s.append(leaf(760, 470, 110, -150, 1) + leaf(960, 470, 100, -28, -1) + leaf(820, 466, 70, -112, -1) + leaf(910, 464, 64, -66, 1)
             + f'<path d="M760 470 Q780 500 800 520M960 470 Q940 500 920 520M820 466 Q830 496 840 520M910 464 Q900 496 890 520" stroke="{LD}" stroke-width="3"/>')
    s.append(bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + bub(700, 600, 10))
    boxes = bk() + calc(860, 530, 270, [f'sin θ<sub>c</sub> = {n2:.2f} ÷ {n1:.2f} → {thc:.1f}°', f'NA = √({n1:.2f}² − {n2:.2f}²) = <b>{NA:.3f}</b>', f'θ<sub>a</sub> = sin⁻¹ {NA:.3f} = <b>{tha:.1f}°</b>'])
    return spec('ei-sensor-u4-L3', 'Magnetostrictive<br>&amp; Fibre Optic<br>Sensors', 'Inside the <span class="hl">acceptance</span><br>cone, light is guided', ''.join(s), boxes)


def u4L4():
    """Worked example 1: incremental encoder 1000 slots, x4 quadrature"""
    Ns = 1000
    cpr = 4 * Ns; res = 360 / cpr; c90 = 90 / res
    s = [PANEL]
    x0, xw = 760, 320
    per = xw / 2.5
    for row, (lab, sh, col) in enumerate((('A', 0, G), ('B', .25, BLUE))):
        yb, yt = 200 + row * 90, 150 + row * 90
        pts_ = []
        xs = x0
        lvl = None
        for k in range(400):
            x = x0 + xw * k / 399
            ph = ((x - x0) / per - sh + .875) % 1
            hi = ph < .5
            y = yt if hi else yb
            if lvl is not None and y != lvl:
                pts_.append((x, lvl))
            pts_.append((x, y)); lvl = y
        s.append(glowline(pts_, col, 3) if row == 0 else poly(pts_, col, 3))
        s.append(t(x0 - 14, (yb + yt) / 2 + 6, lab, 'lab', 'end'))
    n = 0
    for k in range(8):
        x = x0 + per * (k // 4) + per * (.125 + .25 * (k % 4))
        n += 1
        s.append(ln(x, 140, x, 300, N, 1, '3 4') + f'<circle cx="{x:.1f}" cy="320" r="11" fill="rgba(255,255,255,.6)" stroke="{N}" stroke-width="1.2"/>' + t(x, 325, str(n), 'ax', 'middle'))
    s.append(ln(x0 + per * .125, 352, x0 + per * 1.125, 352, ROSE, 2) + t(x0 + per * .625, 372, '1 slot = 4 counts', 'lab', 'middle', f'style="fill:{ROSE}"'))
    # encoder disc with a 90 deg sector
    cx, cy, R = 800, 540, 90
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#gb)" stroke="#fff" stroke-width="2"/>')
    s.append(f'<path d="M{cx} {cy} L{cx} {cy - R} A{R} {R} 0 0 1 {cx + R} {cy}Z" fill="rgba(242,204,82,.45)" stroke="{G}" stroke-width="1.6"/>')
    for k in range(72):
        a = math.radians(k * 5)
        s.append(ln(cx + (R - 18) * math.cos(a), cy + (R - 18) * math.sin(a), cx + (R - 4) * math.cos(a), cy + (R - 4) * math.sin(a), W, 1.4))
    s.append(f'<circle cx="{cx}" cy="{cy}" r="12" fill="url(#gy)"/>')
    s.append(t(cx + 34, cy - 30, '90°', 'wl', 'middle'))
    s.append(leaf(1100, 640, 60, -120, 1) + bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1))
    boxes = bk() + calc(920, 470, 250, [f'{Ns} slots × 4 = <b>{cpr} counts/rev</b>', f'360° ÷ {cpr} = <b>{res:.2f}° per count</b>', f'90° → {c90:.0f} counts'])
    return spec('ei-sensor-u4-L4', 'Encoders,<br>Speed &amp;<br>Force Balance', 'Count every <span class="hl">edge</span><br>of A and B', ''.join(s), boxes)


def u4L5():
    """Worked example 4: photodiode 0.45 A/W into a transimpedance amplifier R_f = 100 kOhm; blank 2.00 V, sample 1.00 V"""
    Rf, Rr, Vb, Vs = 100e3, 0.45, 2.00, 1.00
    I0, I = Vb / Rf * 1e6, Vs / Rf * 1e6
    P = I0 / Rr; T = I / I0; A = -math.log10(T)
    s = [PANEL]
    # circuit: photodiode to the op-amp's inverting input, R_f from output back to input
    xi, yi = 820, 250
    s.append(opamp(880, yi + 14, 80, N, 'rgba(255,255,255,.35)'))
    s.append(t(892, yi + 2, '−', 'lab') + t(892, yi + 34, '+', 'lab'))
    s.append(ln(xi, yi, 880, yi, N, 2) + ln(xi, yi, xi, 170, N, 2) + ln(xi, 170, 880, 170, N, 2))
    s.append(resistor(880, 170, 990, 170, N, 2) + ln(990, 170, 1000, 170, N, 2) + ln(1000, 170, 1000, yi + 14, N, 2) + ln(960, yi + 14, 1060, yi + 14, N, 2))
    s.append(t(935, 156, 'R' + sub('f') + ' = 100 kΩ', 'lab', 'middle') + t(1064, yi + 40, 'V', 'lab', 'middle'))
    s.append(poly([(xi - 12, yi + 40), (xi + 12, yi + 40), (xi, yi + 20)], N, 2, 'url(#gy)', close=True) + ln(xi - 12, yi + 20, xi + 12, yi + 20, N, 2)
             + ln(xi, yi, xi, yi + 20, N, 2) + ln(xi, yi + 40, xi, yi + 70, N, 2) + ln(880, yi + 28, 870, yi + 28, N, 2) + ln(870, yi + 28, 870, yi + 70, N, 2)
             + ln(xi, yi + 70, 870, yi + 70, N, 2))
    s.append(warrow(760, yi + 6, xi - 18, yi + 26, G, 2.4) + warrow(760, yi + 30, xi - 18, yi + 38, G, 2.4) + t(xi - 30, yi + 96, 'photodiode 0.45 A/W', 'ax'))
    # bars: blank and sample output
    # cuvette with the light beam to the photodiode
    s.append(f'<rect x="700" y="490" width="380" height="14" rx="7" fill="#FFE9A8" opacity=".55" filter="url(#glow)"/>' + ln(700, 497, 1080, 497, G, 3))
    s.append(f'<rect x="850" y="430" width="80" height="140" rx="6" fill="url(#bw)" stroke="#fff" stroke-width="1.8"/>'
             f'<rect x="854" y="460" width="72" height="106" rx="4" fill="url(#lq)"/>')
    s.append(f'<rect x="1080" y="476" width="22" height="42" rx="4" fill="url(#gy)" stroke="#fff" stroke-width="1.4"/>')
    s.append(t(890, 418, 'cuvette', 'wl', 'middle') + t(1091, 460, 'photodiode', 'wl', 'middle') + t(720, 478, 'light', 'wl'))
    s.append(leaf(720, 640, 70, -40, -1) + bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1))
    boxes = bk() + calc(950, 540, 196, [f'blank {Vb:.2f} V → {I0:.0f} µA', f'T = {I:.0f} ÷ {I0:.0f} = {T:.2f}', f'A = −log {T:.2f} = <b>{A:.3f}</b>'], 'right')
    return spec('ei-sensor-u4-L5', 'Photomultipliers<br>&amp; Photodiodes', 'The photodiode is <span class="hl">linear</span>:<br>current ratio = light ratio', ''.join(s), boxes)


# =========================================================================================== unit 5
def u5L1():
    """Worked example 2: glucose biosensor, standards 2.0 -> 45 nA, 10.0 -> 165 nA; sample 120 nA"""
    c1, i1, c2, i2, Is = 2.0, 45, 10.0, 165, 120
    S = (i2 - i1) / (c2 - c1); I0 = i1 - S * c1; C = (Is - I0) / S; mg = C * 18.0
    p = Plot(752, 150, 330, 190, 0, 12, 0, 200)
    s = [PANEL, p.axes(xt=[0, 2, 4, 6, 8, 10, 12], yt=[0, 50, 100, 150], xlab='glucose, mmol/L', ylab='I, nA')]
    s.append(f'<rect x="{p.X(3.9):.1f}" y="{p.y0}" width="{p.X(5.5) - p.X(3.9):.1f}" height="{p.h}" fill="{LD}" opacity=".16"/>'
             + t((p.X(3.9) + p.X(5.5)) / 2, p.y0 + p.h - 8, 'normal', 'ax', 'middle'))
    s.append(p.curve(lambda c: I0 + S * c, 0, 12, 12))
    for c, i in ((c1, i1), (c2, i2)):
        s.append(f'<circle cx="{p.X(c):.1f}" cy="{p.Y(i):.1f}" r="6" fill="{BLUE}" stroke="#fff" stroke-width="1.4"/>')
    s.append(p.guides(C, Is) + dot(p.X(C), p.Y(Is)) + t(p.X(C) + 14, p.Y(Is) + 26, f'{Is} nA → {C:.1f}', 'lab2'))
    # the sensor layers: sample with glucose, enzyme layer, electrode
    x0, x1 = 690, 900
    s.append(f'<rect x="{x0}" y="560" width="{x1 - x0}" height="30" rx="8" fill="#9AA9B4" stroke="#fff" stroke-width="1.6"/>'
             f'<rect x="{x0}" y="526" width="{x1 - x0}" height="34" rx="8" fill="url(#lf)" stroke="#fff" stroke-width="1.4" opacity=".9"/>'
             f'<rect x="{x0}" y="440" width="{x1 - x0}" height="86" rx="10" fill="url(#lq)" stroke="#fff" stroke-width="1.4"/>')
    for k, (x, y) in enumerate(((720, 470), (760, 500), (800, 462), (840, 494), (870, 470), (880, 508), (740, 508), (820, 486))):
        s.append(f'<circle cx="{x}" cy="{y}" r="6" fill="url(#gy)"/>')
    s.append(t(x1 + 10, 488, 'blood', 'wl') + t(x1 + 10, 548, 'enzyme', 'wl') + t(x1 + 10, 582, 'electrode', 'wl'))
    s.append(warrow(795, 600, 795, 640, G, 2.4) + t(807, 632, f'{Is} nA', 'wl'))
    s.append(bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + leaf(700, 640, 60, -30, -1))
    boxes = bk() + calc(962, 440, 250, [f'S = {i2 - i1} ÷ {c2 - c1:.1f} = {S:.0f} nA per mmol/L', f'I₀ = {i1} − {S:.0f} × {c1:.1f} = {I0:.0f} nA', f'C = ({Is} − {I0:.0f}) ÷ {S:.0f}', f'= <b>{C:.1f} mmol/L</b> = {mg:.0f} mg/dL'])
    return spec('ei-sensor-u5-L1', 'Biosensors<br>&amp; Gas<br>Sensors', 'Two standards fix<br>the <span class="hl">line</span>', ''.join(s), boxes)


def u5L2():
    """Worked example 1: capacitive humidity sensor 100 pF at 20 % RH, 160 pF at 80 % RH; room 145 pF"""
    r1, c1, r2, c2, cr = 20, 100, 80, 160, 145
    m = (c2 - c1) / (r2 - r1); b = c1 - m * r1; RH = (cr - b) / m
    p = Plot(752, 150, 330, 190, 0, 100, 70, 190)
    s = [PANEL, p.axes(xt=[0, 20, 40, 60, 80, 100], yt=[80, 100, 120, 140, 160, 180], xlab='RH, %', ylab='C, pF')]
    s.append(p.curve(lambda r: b + m * r, 0, 100, 10))
    for r, c in ((r1, c1), (r2, c2)):
        s.append(f'<circle cx="{p.X(r):.1f}" cy="{p.Y(c):.1f}" r="6" fill="{BLUE}" stroke="#fff" stroke-width="1.4"/>')
    s.append(p.guides(RH, cr) + dot(p.X(RH), p.Y(cr)) + t(p.X(RH) + 14, p.Y(cr) + 26, f'{cr} pF → {RH:.0f} %', 'lab2'))
    s.append(f'<circle cx="{p.X(0):.1f}" cy="{p.Y(b):.1f}" r="5" fill="none" stroke="{N}" stroke-width="1.6"/>' + t(p.X(0) + 10, p.Y(b) + 18, f'{b:.0f} pF', 'ax'))
    # the capacitor with water vapour around it
    s.append(f'<rect x="700" y="540" width="240" height="18" rx="6" fill="url(#gb)" stroke="#fff" stroke-width="1.8"/>'
             f'<rect x="700" y="500" width="240" height="40" rx="6" fill="rgba(255,255,255,.22)" stroke="#fff" stroke-width="1.2"/>'
             f'<rect x="700" y="482" width="240" height="18" rx="6" fill="url(#gb)" stroke="#fff" stroke-width="1.8"/>')
    for x, y, r in ((720, 440, 12), (780, 420, 9), (840, 446, 14), (900, 424, 10), (940, 450, 9), (760, 606, 10), (880, 612, 12)):
        s.append(bub(x, y, r))
    s.append(t(820, 586, 'capacitive humidity sensor', 'wl', 'middle'))
    s.append(bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + leaf(1100, 640, 60, -120, 1))
    boxes = bk() + calc(966, 470, 230, [f'm = 60 ÷ 60 = {m:.0f} pF per %RH', f'b = {b:.0f} pF', f'RH = ({cr} − {b:.0f}) ÷ {m:.0f} = <b>{RH:.0f} %</b>'])
    return spec('ei-sensor-u5-L2', 'Humidity &amp;<br>Semiconductor<br>Sensors', 'Water raises the<br><span class="hl">capacitance</span>', ''.join(s), boxes)


def u5L3():
    """Worked example 4: square diaphragm 1000 um x 20 um on a 525 um (100) wafer, KOH 1.4 um/min, (111) walls at 54.74 deg"""
    w, tm, tw, r = 1000, 20, 525, 1.4
    d = tw - tm; tmin = d / r; ang = 54.74
    run = d / math.tan(math.radians(ang)); opening = w + 2 * run
    k = 0.15; cx, ytop = 910, 176
    y_bot = ytop + tw * k; y_dia = ytop + tm * k
    half_w, half_o = w / 2 * k, opening / 2 * k
    xl, xr = cx - 1250 * k, cx + 1250 * k
    s = [PANEL]
    wafer = [(xl, ytop), (xr, ytop), (xr, y_bot), (cx + half_o, y_bot), (cx + half_w, y_dia), (cx - half_w, y_dia), (cx - half_o, y_bot), (xl, y_bot)]
    s.append(poly(wafer, N, 1.8, 'rgba(255,255,255,.45)', close=True))
    s.append(ln(cx - half_w, y_dia, cx + half_w, y_dia, G, 3))
    # dimensions
    s.append(ln(cx - half_w, ytop - 22, cx + half_w, ytop - 22, N, 1.2) + arrowhead(cx - half_w, ytop - 22, 'l', N, 7) + arrowhead(cx + half_w, ytop - 22, 'r', N, 7)
             + t(cx, ytop - 30, f'diaphragm {w} µm × {tm} µm', 'lab', 'middle'))
    s.append(ln(cx - half_o, y_bot + 24, cx + half_o, y_bot + 24, ROSE, 1.6) + arrowhead(cx - half_o, y_bot + 24, 'l', ROSE, 7) + arrowhead(cx + half_o, y_bot + 24, 'r', ROSE, 7)
             + t(cx, y_bot + 46, f'mask opening {opening:.0f} µm', 'lab', 'middle', f'style="fill:{ROSE}"'))
    s.append(t(xr - 6, ytop + 18, f'wafer {tw} µm', 'ax', 'end'))
    s.append(t(cx - half_o - 4, y_bot - 8, f'{ang}°', 'lab2', 'end'))
    s.append(t(cx, (y_dia + y_bot) / 2 + 6, f'{d} µm', 'lab2', 'middle'))
    # KOH bath
    by = 470
    s.append(biomed.bowl(760, 1060, by, 110, beads=0))
    s.append(f'<rect x="850" y="{by + 30}" width="120" height="14" rx="3" fill="#C9D3DB" stroke="#fff" stroke-width="1.2"/>')
    s.append(biomed.wlabel(1000, by + 60, [(1080, by + 110), (1150, by + 110)], 1150, by + 103, 'KOH', 'end'))
    s.append(t(910, by - 22, 'wafer, back face down', 'wl', 'middle'))
    s.append(bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + leaf(1120, 460, 60, -70, 1))
    boxes = bk() + calc(712, 600, 260, [f't = {d} ÷ {r} = <b>{tmin:.0f} min</b>', f'{w} + 2 × {run:.1f} = <b>{opening:.0f} µm</b>'])
    return spec('ei-sensor-u5-L3', 'MEMS Sensors<br>&amp; Micro-<br>machining', 'Sloped (111) walls<br>need a <span class="hl">bigger</span> mask', ''.join(s), boxes)


def u5L4():
    """Worked example 3: sensor 1 30.0 C, sigma 0.5; sensor 2 30.8 C, sigma 0.2; inverse-variance fusion"""
    m1, s1, m2, s2 = 30.0, 0.5, 30.8, 0.2
    w1, w2 = 1 / s1 ** 2, 1 / s2 ** 2
    mf = (w1 * m1 + w2 * m2) / (w1 + w2); sf = 1 / math.sqrt(w1 + w2)
    pdf = lambda x, m, sd: math.exp(-.5 * ((x - m) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))
    p = Plot(752, 150, 330, 190, 28.5, 32.5, 0, 2.4)
    s = [PANEL, p.axes(xt=[29, 30, 31, 32], yt=[], xlab='T, °C', ylab='how likely')]
    s.append(p.curve(lambda x: pdf(x, m1, s1), 28.5, 32.5, 200, BLUE, 2.6, False))
    s.append(p.curve(lambda x: pdf(x, m2, s2), 28.5, 32.5, 200, ROSE, 2.6, False))
    s.append(p.curve(lambda x: pdf(x, mf, sf), 28.5, 32.5, 200))
    s.append(t(p.X(29.3), p.Y(pdf(29.3, m1, s1)) - 10, 'sensor 1', 'lab2', 'end'))
    s.append(t(p.X(31.25), p.Y(1.3), 'sensor 2', 'lab', 'start', f'style="fill:{ROSE}"'))
    s.append(ln(p.X(mf), p.Y(pdf(mf, mf, sf)), p.X(mf), p.y0 + p.h, N, 1.2, '3 4') + t(p.X(mf - .22), p.Y(1.7), f'fused {mf:.2f} °C', 'lab', 'end'))
    # two probes at one point
    s.append(f'<circle cx="910" cy="560" r="30" fill="url(#gy)" opacity=".85" filter="url(#glow)"/>' + bub(910, 560, 26))
    for x0, lab, val in ((720, 'sensor 1', f'{m1} ± {s1} °C'), (1100, 'sensor 2', f'{m2} ± {s2} °C')):
        s.append(f'<rect x="{x0 - 14}" y="440" width="28" height="70" rx="10" fill="url(#gb)" stroke="#fff" stroke-width="1.6"/>')
        s.append(ln(x0, 510, 910 + (-24 if x0 < 910 else 24), 548, W, 2))
        s.append(t(x0, 410, lab, 'wl', 'middle') + t(x0, 430, val, 'wl', 'middle'))
    s.append(t(910, 620, 'one point', 'wl', 'middle'))
    s.append(bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + leaf(720, 640, 60, -30, -1))
    boxes = bk() + calc(904, 80, 200, [f'w = 1/σ²: {w1:.0f} and {w2:.0f}', f'σ = 1/√{w1 + w2:.0f} = <b>{sf:.2f} °C</b>'], 'right')
    return spec('ei-sensor-u5-L4', 'Smart Sensors<br>&amp; Data<br>Fusion', 'Trust each sensor<br>by <span class="hl">1/σ²</span>', ''.join(s), boxes)


def u5L5():
    """Worked example 1: SAW delay line 100 MHz, film slows the wave 0.10 %; 13.5 Hz per ng/cm^2, film 7.4 ug/cm^2"""
    f0, dv, ms, film = 100.0, -0.0010, 13.5, 7400
    df = dv * f0 * 1000          # kHz
    dfm = ms * film / 1000       # kHz
    p = Plot(752, 150, 330, 190, 99.80, 100.10, 0, 1.25)
    shape = lambda x, c: (math.sin(math.pi * (x - c) / 0.035) / (math.pi * (x - c) / 0.035)) ** 2 if abs(x - c) > 1e-9 else 1.0
    s = [PANEL, p.axes(xt=[99.8, 99.9, 100.0, 100.1], yt=[], xlab='f, MHz', ylab='transmitted', xfmt=lambda v: f'{v:.1f}')]
    s.append(p.curve(lambda x: shape(x, f0), 99.80, 100.10, 300, BLUE, 2.4, False))
    s.append(p.curve(lambda x: shape(x, f0 + df / 1000), 99.80, 100.10, 300))
    s.append(t(p.X(f0) + 6, p.Y(1.08), 'bare', 'lab2') + t(p.X(f0 + df / 1000) - 6, p.Y(1.08), 'with film', 'lab', 'end'))
    s.append(ln(p.X(f0), p.Y(1.17), p.X(f0 + df / 1000), p.Y(1.17), ROSE, 2) + arrowhead(p.X(f0 + df / 1000), p.Y(1.17), 'l', ROSE, 8))
    s.append(t((p.X(f0) + p.X(f0 + df / 1000)) / 2, p.Y(1.17) - 8, f'{df:.0f} kHz'.replace('-', '−'), 'lab', 'middle', f'style="fill:{ROSE}"'))
    # the chip: quartz with two IDTs and the film between them
    s.append(poly([(700, 560), (1060, 560), (1110, 500), (750, 500)], W, 2, 'url(#gb)', close=True)
             + poly([(700, 560), (1060, 560), (1060, 580), (700, 580)], W, 1.6, 'url(#bw)', close=True))
    for xc in (770, 990):
        for k in range(6):
            x = xc + k * 10
            y0, y1 = (512, 548) if k % 2 == 0 else (508, 544)
            s.append(ln(x, y0, x + 6, y1, G, 3))
        s.append(t(xc + 30, 606, 'IDT', 'wl', 'middle'))
    s.append(poly([(860, 548), (950, 548), (962, 512), (872, 512)], W, 1.2, 'url(#lf)', close=True) + t(910, 470, 'film 7.4 µg/cm²', 'wl', 'middle'))
    s.append(warrow(840, 600, 960, 600, W, 1.6) + t(1000, 640, 'quartz', 'wl', 'middle'))
    s.append(bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + leaf(1120, 470, 60, -70, 1))
    boxes = bk() + calc(904, 80, 200, [f'Δf = −0.0010 × 100 MHz', f'= <b>{df:.0f} kHz</b>'.replace('-', '−'), f'13.5 × 7400 = {dfm:.1f} kHz'], 'right')
    return spec('ei-sensor-u5-L5', 'Solid Electrolyte,<br>SAW &amp;<br>Biosensors', 'A slower wave means<br>a <span class="hl">lower</span> frequency', ''.join(s), boxes)


# =========================================================================================== unit 6
def u6L1():
    """Worked example 1: bridge 2 mV, difference amplifier R_f = 100 kOhm, R_in = 200 Ohm, RC low-pass 10 kOhm, 1 uF"""
    Vin, Rf, Ri, R, C = 2e-3, 100e3, 200, 10e3, 1e-6
    Gn = Rf / Ri; Vout = Vin * Gn; GdB = 20 * math.log10(Gn); fc = 1 / (2 * math.pi * R * C)
    H = lambda f: GdB - 10 * math.log10(1 + (f / fc) ** 2)
    p = Plot(752, 150, 330, 190, 0.1, 1000, 0, 70, logx=True)
    s = [PANEL, p.axes(xt=[0.1, 1, 10, 100, 1000], yt=[0, 20, 40, 60], xlab='f, Hz', ylab='gain, dB',
                       xfmt=lambda v: {0.1: '0.1', 1: '1', 10: '10', 100: '100', 1000: '1k'}[v])]
    s.append(p.curve(H, 0.1, 1000))
    s.append(p.guides(fc, GdB - 3.0103) + dot(p.X(fc), p.Y(GdB - 3.0103)) + t(p.X(fc) + 12, p.Y(GdB - 3.0103) + 26, f'f{sub("c")} = {fc:.1f} Hz', 'lab2'))
    s.append(t(p.X(0.12), p.Y(GdB) - 10, f'{GdB:.1f} dB', 'lab'))
    # chain: bridge -> amplifier -> RC -> output
    y = 520
    s.append(poly([(730, y - 46), (776, y), (730, y + 46), (684, y)], W, 2, 'url(#gb)', close=True) + t(730, y + 76, 'bridge 2 mV', 'wl', 'middle'))
    s.append(ln(776, y, 830, y, W, 2) + opamp(830, y, 80, label='×500'))
    s.append(ln(910, y, 930, y, W, 2) + resistor(930, y, 1010, y) + ln(1010, y, 1010, y + 20, W, 2) + ln(996, y + 20, 1024, y + 20, W, 2.4) + ln(996, y + 28, 1024, y + 28, W, 2.4)
             + ln(1010, y + 28, 1010, y + 48, W, 2) + ln(1010, y, 1060, y, W, 2) + f'<circle cx="1064" cy="{y}" r="5" fill="url(#gy)"/>')
    s.append(t(970, y - 18, '10 kΩ', 'wl', 'middle') + t(1040, y + 30, '1 µF', 'wl') + t(1068, y - 16, f'{Vout:.1f} V', 'wl', 'middle'))
    s.append(bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + leaf(760, 640, 60, -30, -1) + leaf(1110, 640, 60, -120, 1))
    boxes = bk() + calc(904, 80, 200, [f'G = 100 kΩ ÷ 200 Ω = {Gn:.0f}', f'2 mV × {Gn:.0f} = <b>{Vout:.1f} V</b>'], 'right')
    return spec('ei-sensor-u6-L1', 'Signal<br>Conditioning<br>&amp; DAQ', 'Amplify first,<br>then <span class="hl">filter</span>', ''.join(s), boxes)


def u6L2():
    """Worked example 2: Pt100 transmitter ranged 0-150 C on 4-20 mA sends 12.4 mA; 2-wire leads 2 x 0.75 Ohm"""
    lo, hi, I = 4, 20, 12.4
    frac = (I - lo) / (hi - lo); T = frac * 150
    err2 = 2 * 0.75 / 0.385
    p = Plot(752, 150, 330, 190, 0, 150, 0, 22)
    s = [PANEL, p.axes(xt=[0, 50, 100, 150], yt=[4, 12, 20], xlab='T, °C', ylab='loop current, mA')]
    s.append(p.curve(lambda x: lo + (hi - lo) * x / 150, 0, 150, 10))
    s.append(p.guides(T, I) + dot(p.X(T), p.Y(I)) + t(p.X(T) + 14, p.Y(I) + 26, f'{I} mA → {T:.2f} °C', 'lab2'))
    # RTD, 20 m leads, transmitter, loop, receiver
    s.append(f'<rect x="690" y="500" width="60" height="26" rx="13" fill="url(#gb)" stroke="#fff" stroke-width="1.6"/>' + t(720, 552, 'Pt100', 'wl', 'middle'))
    for dy in (-6, 6):
        s.append(f'<path d="M750 {513 + dy} C800 {470 + dy} 830 {560 + dy} 880 {513 + dy}" stroke="#E8EEF2" stroke-width="2"/>')
    s.append(t(815, 470, '20 m leads', 'wl', 'middle'))
    s.append(f'<rect x="880" y="480" width="80" height="66" rx="10" fill="url(#gb)" stroke="#fff" stroke-width="1.8"/>' + t(920, 570, 'transmitter', 'wl', 'middle'))
    s.append(ln(960, 500, 1080, 500, G, 3) + ln(960, 526, 1080, 526, G, 3) + warrow(1000, 500, 1040, 500, G, 3))
    s.append(f'<rect x="1080" y="470" width="56" height="86" rx="10" fill="url(#gb)" stroke="#fff" stroke-width="1.8"/>' + t(1108, 580, 'receiver', 'wl', 'middle'))
    s.append(t(1020, 484, f'{I} mA', 'wl', 'middle'))
    s.append(bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + leaf(760, 640, 60, -30, -1))
    boxes = bk() + calc(904, 80, 200, [f'({I} − 4) ÷ 16 = {frac:.3f}', f'T = {frac:.3f} × 150 = <b>{T:.2f} °C</b>'], 'right')
    return spec('ei-sensor-u6-L2', 'Signal<br>Transmission &amp;<br>Fluid Actuators', '4 mA is <span class="hl">live zero</span>,<br>not zero', ''.join(s), boxes)


def u6L3():
    """Worked example 3: stepper 1.8 deg, 1000 pulses/s, lead screw 5 mm"""
    st, f, pitch = 1.8, 1000, 5
    Nst = 360 / st; n = f / Nst; rpm = n * 60; v = n * pitch; dstep = pitch / Nst
    p = Plot(752, 150, 330, 190, 0, 8, 0, 0.22)
    s = [PANEL, p.axes(xt=list(range(0, 9, 2)), yt=[0, 0.1, 0.2], xlab='t, ms (1 pulse per ms)', ylab='table travel, mm', yfmt=lambda u: f'{u:g}')]
    stair = [(p.X(0), p.Y(0))]
    for k in range(8):
        stair += [(p.X(k + 1), p.Y(k * dstep)), (p.X(k + 1), p.Y((k + 1) * dstep))]
    s.append(glowline(stair))
    s.append(ln(p.X(0), p.Y(0), p.X(8), p.Y(8 * dstep), BLUE, 1.6, '6 5') + t(p.X(4.2), p.Y(5 * dstep) - 6, f'{v:.0f} mm/s', 'lab2', 'end'))
    s.append(ln(p.X(6) + 12, p.Y(5 * dstep), p.X(6) + 12, p.Y(6 * dstep), ROSE, 2.4) + t(p.X(6) + 20, p.Y(5.5 * dstep) + 5, f'{dstep} mm', 'lab', 'start', f'style="fill:{ROSE}"'))
    # motor, lead screw, table
    y = 520
    s.append(f'<rect x="690" y="{y - 46}" width="92" height="92" rx="12" fill="url(#gb)" stroke="#fff" stroke-width="2"/>' + t(736, y + 70, '1.8° stepper', 'wl', 'middle'))
    s.append(ln(782, y, 1110, y, W, 4))
    for k in range(40):
        x = 790 + k * 8
        s.append(ln(x, y - 8, x + 6, y + 8, '#E8EEF2', 1.4))
    s.append(f'<rect x="900" y="{y - 40}" width="110" height="48" rx="8" fill="url(#gy)" stroke="#fff" stroke-width="1.6"/>' + t(955, y - 52, 'table', 'wl', 'middle'))
    s.append(warrow(912, y + 34, 1012, y + 34, W, 2) + t(962, y + 60, f'{v:.0f} mm/s', 'wl', 'middle'))
    s.append(t(1060, y - 16, '5 mm lead', 'wl', 'middle'))
    s.append(bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + leaf(1110, 640, 60, -120, 1))
    boxes = bk() + calc(904, 80, 200, [f'360° ÷ {st}° = {Nst:.0f} steps', f'{n:.0f} rev/s = <b>{rpm:.0f} rpm</b>'], 'right')
    return spec('ei-sensor-u6-L3', 'Electrical<br>Actuators &amp;<br>Steppers', f'One pulse, one <span class="hl">step</span>:<br>{dstep} mm of travel', ''.join(s), boxes)


def u6L4():
    """Worked example 3: Wheatstone R1 = 100 (A-B), R2 = 200 (A-C), R3 = 150 (B-D), Rx (C-D); Maxwell L = R2 R3 C1"""
    R1, R2, R3 = 100, 200, 150
    Rx = R2 * R3 / R1
    L = 1000 * 10000 * 0.1e-6
    cx, cy, r = 905, 236, 120
    A, Bn, Cn, D = (cx, cy - r), (cx - r * 1.2, cy), (cx + r * 1.2, cy), (cx, cy + r)
    s = [PANEL]
    for (p1, p2, lab, side) in ((A, Bn, f'R₁ = {R1} Ω', -1), (A, Cn, f'R₂ = {R2} Ω', 1), (Bn, D, f'R₃ = {R3} Ω', -1), (Cn, D, f'R{sub("x")} = {Rx:.0f} Ω', 1)):
        s.append(resistor(*p1, *p2, N, 2))
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        s.append(t(mx + side * 22, my + (-10 if p1 == A else 24), lab, 'lab' if 'x' not in lab else 'lab', 'start' if side > 0 else 'end',
                   f'style="fill:{ROSE}"' if p2 == D and side > 0 else ''))
    s.append(ln(Bn[0], cy, cx - 26, cy, N, 1.6) + ln(cx + 26, cy, Cn[0], cy, N, 1.6)
             + f'<circle cx="{cx}" cy="{cy}" r="26" fill="url(#gb)" stroke="{N}" stroke-width="2"/>' + t(cx, cy + 6, 'G', 'lab', 'middle'))
    s.append(t(cx, cy + 46, 'reads 0 at balance', 'ax', 'middle'))
    for (x, y), n in ((A, 'A'), (Bn, 'B'), (Cn, 'C'), (D, 'D')):
        s.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{N}"/>' + t(x + (12 if n == 'C' else -12 if n == 'B' else 10), y + (-6 if n == 'A' else 18 if n == 'D' else -10), n, 'axl', 'middle'))
    s.append(leaf(780, 470, 110, -150, 1) + leaf(980, 470, 100, -28, -1) + leaf(840, 466, 70, -112, -1) + leaf(930, 464, 64, -66, 1)
             + f'<path d="M780 470 Q800 500 820 520M980 470 Q960 500 940 520M840 466 Q850 496 860 520M930 464 Q920 496 910 520" stroke="{LD}" stroke-width="3"/>')
    s.append(bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1) + bub(700, 560, 12) + bub(1090, 600, 14, 3, 4))
    boxes = bk() + calc(800, 540, 300, [f'R₁/R₃ = R₂/R<sub>x</sub> → R<sub>x</sub> = R₂R₃ ÷ R₁', f'= {R2} × {R3} ÷ {R1} = <b>{Rx:.0f} Ω</b>', f'Maxwell: L = R₂R₃C₁ = <b>{L:g} H</b>'])
    return spec('ei-sensor-u6-L4', 'Micro Actuators<br>&amp; Measurement<br>Bridges', 'Balance means<br>the detector reads <span class="hl">zero</span>', ''.join(s), boxes)


def u6L5():
    """Worked example 4: CRT plates l = 2 cm, d = 5 mm, L = 20 cm, V_a = 2000 V; one cycle = 4 div at 0.2 ms/div"""
    L_, l, d, Va = 0.20, 0.02, 0.005, 2000
    S = L_ * l / (2 * d * Va) * 1000           # mm/V
    Vd = 10 / S
    divs, tdiv = 4, 0.2
    T = divs * tdiv; f = 1 / (T * 1e-3)
    x0, y0, gw, gh = 744, 112, 340, 238
    dx, dy = gw / 10, gh / 8
    s = [PANEL, f'<rect x="{x0}" y="{y0}" width="{gw}" height="{gh}" rx="6" fill="rgba(16,40,58,.72)" stroke="{N}" stroke-width="1.6"/>']
    for i in range(1, 10):
        s.append(ln(x0 + i * dx, y0, x0 + i * dx, y0 + gh, '#9FD8C0', 1, None, .35 if i != 5 else .7))
    for j in range(1, 8):
        s.append(ln(x0, y0 + j * dy, x0 + gw, y0 + j * dy, '#9FD8C0', 1, None, .35 if j != 4 else .7))
    wave = [(x0 + gw * k / 300, y0 + gh / 2 - 2.6 * dy * math.sin(2 * math.pi * (10 * k / 300) / divs)) for k in range(301)]
    s.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in wave)}" stroke="#7CFFB8" stroke-width="7" stroke-opacity=".35" filter="url(#glow)"/>'
             + poly(wave, '#B6FFD8', 2.6))
    yb = y0 + gh - 18
    s.append(ln(x0, yb, x0 + divs * dx, yb, G, 2.4) + arrowhead(x0, yb, 'l', G, 8) + arrowhead(x0 + divs * dx, yb, 'r', G, 8))
    s.append(t(x0 + divs * dx / 2, yb - 8, f'{divs} div = {T:.1f} ms', 'wl', 'middle'))
    s.append(t(x0 + gw - 8, y0 + 22, f'{tdiv} ms/div', 'wl', 'end'))
    # the CRT: gun, plates, beam to the screen
    y = 540
    s.append(f'<path d="M690 {y - 20} H850 L1080 {y - 90} V{y + 90} L850 {y + 20} H690Z" fill="url(#gb)" stroke="#fff" stroke-width="2"/>')
    s.append(f'<rect x="760" y="{y - 14}" width="40" height="5" fill="url(#gy)"/><rect x="760" y="{y + 9}" width="40" height="5" fill="url(#gy)"/>')
    s.append(f'<path d="M700 {y} H780 Q820 {y} 1078 {y - 46}" stroke="#7CFFB8" stroke-width="2"/>' + f'<circle cx="1078" cy="{y - 46}" r="5" fill="#B6FFD8"/>')
    s.append(t(780, y - 26, 'plates', 'wl', 'middle') + t(780, y + 46, f'V{sub("a")} = {Va} V', 'wl', 'middle'))
    s.append(t(1095, y - 40, '1 cm', 'wl') + t(1095, y - 18, f'at {Vd:.0f} V', 'wl'))
    s.append(bub(1150, 300, 22, 5, 2) + bub(668, 236, 16, 3, 1))
    boxes = bk() + calc(870, 640 - 46, 250, [f'f = 1 ÷ {T:.1f} ms = <b>{f:.0f} Hz</b>', f'S = Ll ÷ 2dV<sub>a</sub> = {S:.1f} mm/V'], 'right')
    return spec('ei-sensor-u6-L5', 'Filters,<br>Amplifiers &amp;<br>Displays', 'Count the divisions,<br>× <span class="hl">time per div</span>', ''.join(s), boxes)


# =========================================================================================== hooks and topics
THUMBS = os.path.join(_here, '..', 'thumbs.json')
_tj = json.load(open(THUMBS, encoding='utf-8'))['lessons']
HOOKS = {k: v['hook'] for k, v in _tj.items()}
TOPICS = {k: v['topic'] for k, v in _tj.items()}

ORDER = [u1L1, u1L2, u1L3, u2L1, u2L2, u2L3, u3L1, u3L2, u3L3, u4L1, u4L2, u4L3, u4L4, u4L5,
         u5L1, u5L2, u5L3, u5L4, u5L5, u6L1, u6L2, u6L3, u6L4, u6L5]


def specs():
    only = os.environ.get('ONLY')
    return [f() for f in ORDER if not only or only in f.__name__]
