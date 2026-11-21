"""t16 thumbnails for Surveying and Geomatics (ce-survey), civil look (Engineering Graphics sheet, pencil drawing).
One spec per lesson. Each drawing is a worked example from that lesson's own chapters of
books/civil/ce-survey/ce-survey-u<N>.html (main), computed below and worked to the book's answer.
Build: python3 t16_split.py build specs.py <out dir>   (run from the t16_split tool folder)."""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t16_looks import civil, arrowhead, g

INK, RED, BLUE, FAINT = civil.INK, civil.RED, civil.BLUE, civil.FAINT
SUBJ = 'SURVEYING AND GEOMATICS'
TB0 = 'SURVEYING &amp; GEOMATICS'
h = civil.hatch
rad, deg = math.radians, math.degrees


def T(x, y, s, cls='lab', a='start', fill=None, extra=''):
    f = f' fill="{fill}"' if fill else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{a}"{f}{extra}>{s}</text>'


def L(x0, y0, x1, y1, w=2, col=None, dash=None, op=None):
    c = f' stroke="{col}"' if col else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' opacity="{op}"' if op else ''
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke-width="{w}"{c}{d}{o}/>'


def poly(pts, w=2, col=None, fill='none', close=False, dash=None):
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    c = f' stroke="{col}"' if col else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<{"polygon" if close else "polyline"} points="{p}" stroke-width="{w}" fill="{fill}"{c}{d}/>'


def dim_v(x, y0, y1, text, side='r', col=INK):
    """vertical dimension line with arrowheads; text beside it"""
    tx = x + 10 if side == 'r' else x - 10
    return (L(x, y0, x, y1, 1.3, col) + arrowhead(x, y0, 'u', col) + arrowhead(x, y1, 'd', col)
            + T(tx, (y0 + y1) / 2 + 6, text, 'dim', 'start' if side == 'r' else 'end', col))


def arc(cx, cy, r, a0, a1, w=1.6, col=INK):
    """arc by azimuth (degrees clockwise from north, page y down)"""
    p0 = (cx + r * math.sin(rad(a0)), cy - r * math.cos(rad(a0)))
    p1 = (cx + r * math.sin(rad(a1)), cy - r * math.cos(rad(a1)))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f'<path d="M{p0[0]:.1f} {p0[1]:.1f} A{r} {r} 0 {large} 1 {p1[0]:.1f} {p1[1]:.1f}" stroke-width="{w}" stroke="{col}"/>'


def dms(d, sec=True):
    s = round(d * 3600)
    D, rem = divmod(s, 3600)
    M, S = divmod(rem, 60)
    return f'{D}°{M:02d}′{S:02d}″' if sec else f'{D}°{M:02d}′'


def notes(lines, left=640, top=None, width=462):
    top = top or 574 - 27 * (len(lines) - 2)
    return (f'<div class="notes" style="left:{left}px;top:{top}px;width:{width}px"><b class="h">BOOK EXAMPLE</b><br>'
            + '<br>'.join(lines) + '</div>')


def spec(key, title, q, take, s, nts, tb, page, **kw):
    d = dict(key=key, dept='civil', subject=SUBJ, title=title, question=q, takeaway=take,
             drawing=civil.pencil(''.join(s)), boxes=nts, tb=[TB0, tb, 'NOT TO SCALE'], page_title=page + ': Surveying and Geomatics')
    d.update(kw)
    return d


def r(v, n):
    return f'{v:.{n}f}'


# ---------------------------------------------------------------- u1-L1: curvature correction on a 10 km sight
def u1L1():
    R, d = 6371000.0, 10000.0
    c = d * d / (2 * R)
    assert abs(c - 7.848) < 0.001
    x0, x1, y0, drop = 700, 1100, 200, 150
    s = [L(x0, y0, x1 + 40, y0, 2.2), T(x0 + 150, y0 - 12, f'horizontal line, d = {g(d / 1000)} km', 'lab2'),
         f'<circle cx="{x0}" cy="{y0}" r="5" fill="{INK}"/>', T(x0 - 6, y0 - 12, 'A', 'lab', 'end')]
    pts = [(x, y0 + drop * ((x - x0) / (x1 - x0)) ** 2) for x in range(x0, x1 + 1, 10)]
    s.append(poly(pts, 2.6, RED))
    s.append(T(x0 + 150, y0 + 84, "level line (the earth's curve)", 'lab2', fill=RED))
    s.append(f'<circle cx="{x1}" cy="{y0 + drop}" r="5" fill="{RED}"/>')
    s.append(dim_v(x1 + 22, y0 + 6, y0 + drop - 4, f'c = {c:.2f} m', 'r', RED))
    tx, ty = 720, 430
    rows = [(1, 1000.0), (5, 5000.0), (10, 10000.0), (30, 30000.0)]
    s.append(T(tx, ty - 26, 'c = d² ÷ 2R,  R = 6371 km', 'lab2'))
    s.append(L(tx, ty - 14, tx + 430, ty - 14, 1.4))
    for i, (km, dd) in enumerate(rows):
        x = tx + 20 + i * 108
        cc = dd * dd / (2 * R)
        col = RED if km == 10 else INK
        s.append(T(x, ty + 12, f'{km} km', 'dim', fill=col))
        s.append(T(x, ty + 40, f'{cc:.2f} m' if cc < 10 else f'{cc:.1f} m', 'dim', fill=col))
    s.append(L(tx, ty + 52, tx + 430, ty + 52, 1.4))
    nts = notes([f'c = d² ÷ 2R = 10 000² ÷ 12 742 000 = <span class="r">{c:.2f} m</span>',
                 'Town 12 × 8 = 96 km² &lt; 250 km²: <span class="b">plane survey</span>'])
    return spec('ce-survey-u1-L1', 'Survey<br>Principles<br>&amp; Errors', "When does the earth's curve matter?",
                f'A 10 km sight drops<br><span class="hl">{c:.2f} m</span> below level', s, nts, 'CURVATURE', 'Survey principles and measurement errors')


# ---------------------------------------------------------------- u1-L2: ellipsoidal, geoid and orthometric heights
def u1L2():
    hh, N = 52.3, -82.0
    H = hh - N
    assert abs(H - 134.3) < 1e-9
    k = 2.6
    yP = 150
    yE = yP + hh * k
    yG = yE - N * k
    xp = 900
    s = [f'<path d="M680 {yP + 30} C 760 {yP + 10}, 820 {yP + 4}, {xp - 30} {yP + 8} L{xp + 30} {yP + 8} C 1000 {yP + 12}, 1080 {yP + 30}, 1200 {yP + 22}" stroke-width="2.2"/>',
         f'<rect x="{xp - 12}" y="{yP}" width="24" height="10" stroke-width="2" fill="#ECE7DA"/>',
         f'<circle cx="{xp}" cy="{yP}" r="5" fill="{INK}"/>', T(xp - 20, yP - 12, 'GNSS on pillar', 'lab2', 'end')]
    s.append(f'<path d="M680 {yE + 14} Q {xp} {yE - 14} 1200 {yE + 14}" stroke-width="2.4" stroke="{BLUE}"/>')
    s.append(T(1196, yE + 40, 'ellipsoid (WGS84)', 'lab2', 'end', BLUE))
    gp = []
    for x in range(680, 1201, 8):
        gp.append((x, yG + 10 * math.sin((x - 680) / 75) + 6 * math.sin((x - 680) / 31)))
    yGp = yG + 10 * math.sin((xp - 680) / 75) + 6 * math.sin((xp - 680) / 31)
    s.append(poly(gp, 2.4, RED))
    s.append(T(1196, yG + 44, 'geoid (mean sea level)', 'lab2', 'end', RED))
    s.append(L(xp, yP, xp, yGp, 1, FAINT, '6 5'))
    s.append(dim_v(xp + 60, yP + 4, yE - 4, f'h = {g(hh)} m', 'r', BLUE))
    s.append(dim_v(xp + 60, yE + 4, yGp - 4, f'N = −{abs(N):.1f} m', 'r', RED))
    s.append(dim_v(xp - 60, yP + 4, yGp - 4, f'H = {H:.1f} m', 'l', INK))
    nts = notes([f'H = h − N = {g(hh)} − (−{abs(N):.1f})', f'= {g(hh)} + {abs(N):.1f} = <span class="r">{H:.1f} m</span> above the geoid'])
    return spec('ce-survey-u1-L2', 'Scales,<br>Datums &amp;<br>Coordinates', 'Why is H bigger than the GNSS height?',
                f'Geoid 82 m below the ellipsoid:<br>H = <span class="hl">{H:.1f} m</span>', s, nts, 'HEIGHT DATUMS', 'Map scales, datums and coordinates')


# ---------------------------------------------------------------- u1-L3: phase EDM, whole units plus fraction
def u1L3():
    coarse = 1000 * 152.3 / 360
    frac = 110.52 / 360
    fine = 10 * frac
    Nw = round((coarse - fine) / 10)
    dist = 10 * (Nw + frac)
    slope = dist - 0.030
    hor = slope * math.cos(rad(3))
    assert Nw == 42 and abs(dist - 423.070) < 0.001 and abs(slope - 423.040) < 0.001 and abs(hor - 422.460) < 0.002
    xa, ya = 730, 440
    ang = 14         # drawn steeper than 3° so the angle can be read (not to scale)
    Lp = 430
    yl = ya - 14
    xb, yb = xa + Lp * math.cos(rad(ang)), yl - Lp * math.sin(rad(ang))
    s = [L(680, ya + 46, 1200, ya + 46, 2), f'<g stroke-width="1.1">{h(680, ya + 46, 520, 10)}</g>',
         f'<path d="M{xa - 22} {ya + 46} L{xa} {ya} L{xa + 22} {ya + 46} M{xa} {ya} V{ya + 46}" stroke-width="2"/>',
         f'<rect x="{xa - 14}" y="{ya - 26}" width="28" height="22" rx="3" stroke-width="2" fill="#ECE7DA"/>',
         T(xa - 20, ya - 34, 'EDM', 'lab', 'end'),
         f'<path d="M{xb:.1f} {yb + 12:.1f} V{ya + 46}" stroke-width="2"/><circle cx="{xb:.1f}" cy="{yb:.1f}" r="11" stroke-width="2.2" fill="#ECE7DA"/>',
         f'<path d="M{xb - 6:.1f} {yb - 3:.1f} L{xb:.1f} {yb + 6:.1f} L{xb + 6:.1f} {yb - 3:.1f} Z" stroke-width="1.4"/>',
         T(xb + 18, yb + 6, 'prism', 'lab', 'start')]
    s.append(L(xa, yl, xb, yb, 2.4, BLUE))
    s.append(L(xa, yl, xb, yl, 1.6, INK, '8 5'))
    s.append(arc(xa, yl, 80, 90 - ang, 90, 1.8))
    s.append(T(xa + 88, yl - 6, '+3°00′', 'dim'))
    ux, uy = math.cos(rad(ang)), -math.sin(rad(ang))
    nx, ny = -uy, ux
    wave = []
    lam = 46
    for i in range(0, 361):
        t = 30 + i / 360 * (Lp - 50)
        a = 13 * math.sin(2 * math.pi * (t - 30) / lam)
        wave.append((xa + ux * t + nx * (-30 + a), yl + uy * t + ny * (-30 + a)))
    s.append(poly(wave, 1.6, RED))
    s.append(T(xa + 20, yl - 196, f'N = {Nw} whole units of λ/2 = 10 m', 'lab2', fill=RED))
    s.append(T(xa + 20, yl - 170, f'+ fraction {fine:.3f} m (110.52°)', 'lab2', fill=RED))
    s.append(T(xa + 220, yl + 28, f'horizontal {hor:.3f} m', 'dim'))
    mx, my = xa + ux * Lp * 0.62, yl + uy * Lp * 0.62
    s.append(T(mx + 8, my + 34, f'slope {slope:.3f} m', 'dim', fill=BLUE))
    nts = notes([f'coarse {coarse:.1f} m; N = ({coarse:.1f} − {fine:.2f}) ÷ 10 = {Nw}',
                 f'd = 10 × ({Nw} + {frac:.4f}) = <span class="r">{dist:.3f} m</span>',
                 f'prism −0.030: {slope:.3f}; × cos 3° = <span class="b">{hor:.3f} m</span>'])
    return spec('ce-survey-u1-L3', 'Chain, Tape<br>&amp; EDM', 'How does an EDM count whole waves?',
                f'{Nw} whole waves + {fine:.3f} m<br>= <span class="hl">{dist:.3f} m</span>', s, nts, 'PHASE EDM', 'Chain, tape and EDM distances')


# ---------------------------------------------------------------- u2-L1: local attraction in a closed compass traverse
def u2L1():
    obs = {'AB': 46.0, 'BA': 226.0, 'BC': 130.0, 'CB': 310.0, 'CD': 220.5, 'DC': 40.0, 'DA': 309.5, 'AD': 130.0}
    corrD = (obs['CD'] - 180) - obs['DC']
    assert abs(corrD - 0.5) < 1e-9
    cor = dict(obs); cor['DC'] += corrD; cor['DA'] += corrD
    assert abs((cor['DA'] - 180) - cor['AD']) < 1e-9
    angA = cor['AD'] - cor['AB']; angB = cor['BA'] - cor['BC']; angC = cor['CB'] - cor['CD']; angD = cor['DC'] + 360 - cor['DA']
    assert abs(angA + angB + angC + angD - 360) < 1e-9
    # shape: lengths are not in the example, so AB = BC are taken equal and CD, DA close the figure (not to scale)
    bs = [cor['AB'], cor['BC'], cor['CD'], cor['DA']]
    v = lambda b: (math.sin(rad(b)), math.cos(rad(b)))
    e0 = v(bs[0])[0] + v(bs[1])[0]; n0 = v(bs[0])[1] + v(bs[1])[1]
    a11, a12, a21, a22 = v(bs[2])[0], v(bs[3])[0], v(bs[2])[1], v(bs[3])[1]
    det = a11 * a22 - a12 * a21
    lc = (-e0 * a22 + a12 * n0) / det; ld = (-a11 * n0 + a21 * e0) / det
    lens = [1, 1, lc, ld]
    P = [(0.0, 0.0)]
    for b, l in zip(bs, lens):
        P.append((P[-1][0] + l * v(b)[0], P[-1][1] + l * v(b)[1]))
    xs = [p[0] for p in P]; ys = [p[1] for p in P]
    k = 330 / max(max(xs) - min(xs), max(ys) - min(ys))
    ox, oy = 760 - min(xs) * k, 180 + max(ys) * k
    Q = [(ox + x * k, oy - y * k) for x, y in P[:4]]
    s = [poly(Q, 2.6, close=True)]
    names = 'ABCD'
    off = [(-24, 8), (-4, -16), (22, 10), (-4, 34)]
    for (x, y), n, (dx, dy) in zip(Q, names, off):
        col = RED if n == 'D' else INK
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{col}"/>' + T(x + dx, y + dy, n, 'lab', 'middle', col))
    lab = [('AB', bs[0], INK), ('BC', bs[1], INK), ('CD', bs[2], INK), ('DA', bs[3], RED)]
    for i, (nm, b, col) in enumerate(lab):
        (x0, y0), (x1, y1) = Q[i], Q[(i + 1) % 4]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = (y1 - y0), -(x1 - x0); nl = math.hypot(nx, ny); nx, ny = nx / nl, ny / nl
        s.append(T(mx - nx * 34, my - ny * 34 + 6, f'{nm} {dms(b, False)}', 'dim', 'middle', col))
    xD, yD = Q[3]
    s.append(f'<circle cx="{xD:.1f}" cy="{yD:.1f}" r="22" stroke="{RED}" stroke-width="2" stroke-dasharray="5 4"/>')
    s.append(f'<path d="M{xD + 20} {yD + 12} L{xD + 70} {yD + 44} H{xD + 120}" stroke-width="1.3"/>')
    s.append(T(xD + 124, yD + 50, 'D attracted: +30′', 'note', fill=RED))
    s.append(T(1060, 200 + 0, 'N', 'lab', 'middle') + L(1060, 260, 1060, 214, 2) + arrowhead(1060, 208, 'u', INK, 11))
    nts = notes([f'C free: CD {dms(cor["CD"], False)}, so DC should be {dms(cor["DC"], False)}',
                 f'observed 40°00′: <span class="r">+30′ at D</span>, DA → {dms(cor["DA"], False)}',
                 f'angles {dms(angA, False)}, {dms(angB, False)}, {dms(angC, False)}, {dms(angD, False)}: 360°'])
    return spec('ce-survey-u2-L1', 'Bearings &amp;<br>Local<br>Attraction', 'Which station has local attraction?',
                'Only D is <span class="hl">attracted</span>:<br>correct it by <span class="b">+30′</span>', s, nts, 'LOCAL ATTRACTION', 'Bearings, compass and local attraction')


# ---------------------------------------------------------------- u2-L2: latitudes and departures of a closed traverse
def u2L2():
    legs = [('AB', 200, 45.0), ('BC', 180, 135.0), ('CD', 160, 210.0), ('DA', 226, 303 + 20 / 60)]
    lat = [l * math.cos(rad(b)) for _, l, b in legs]; dep = [l * math.sin(rad(b)) for _, l, b in legs]
    SL = sum(round(x, 2) for x in lat); SD = sum(round(x, 2) for x in dep)
    assert abs(SL + 0.23) < 0.005 and abs(SD + 0.12) < 0.005
    k = 1.32
    ox, oy = 720, 340
    P = [(0, 0)]
    for a, b in zip(lat, dep):
        P.append((P[-1][0] + b, P[-1][1] + a))
    Q = [(ox + x * k, oy - y * k) for x, y in P]
    s = [poly(Q[:4] + [Q[0]], 2.6)]
    # latitude and departure of AB shown as its two legs
    (xa, ya), (xb, yb) = Q[0], Q[1]
    s.append(L(xa, ya, xa, yb, 1.8, BLUE, '7 5') + L(xa, yb, xb, yb, 1.8, RED, '7 5'))
    s.append(T(xa - 8, (ya + yb) / 2, f'L +{lat[0]:.2f}', 'dim', 'end', BLUE))
    s.append(T((xa + xb) / 2, yb - 10, f'D +{dep[0]:.2f}', 'dim', 'middle', RED))
    off = [(-22, 20), (0, -14), (24, 6), (0, 30)]
    for (x, y), n, (dx, dy) in zip(Q[:4], 'ABCD', off):
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{INK}"/>' + T(x + dx, y + dy, n, 'lab', 'middle'))
    for i, (nm, l, b) in enumerate(legs):
        (x0, y0), (x1, y1) = Q[i], Q[i + 1]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = (y1 - y0), -(x1 - x0); nl = math.hypot(nx, ny); nx, ny = nx / nl, ny / nl
        bb = dms(b, False) if nm == 'DA' else f'{g(b)}°'
        dx, dy, a = {'AB': (16, 26, 'start'), 'BC': (22, -14, 'start'), 'CD': (20, 26, 'start'), 'DA': (-22, 30, 'end')}[nm]
        s.append(T(mx + dx, my + dy, f'{l} m, {bb}', 'dim', a))
    s.append(T(1170, 420, 'N', 'lab', 'middle') + L(1170, 480, 1170, 434, 2) + arrowhead(1170, 428, 'u', INK, 11))
    nts = notes([f'ΣL = 141.42 − 127.28 − 138.56 + 124.19 = <span class="r">−{-SL:.2f}</span>',
                 f'ΣD = 141.42 + 127.28 − 80.00 − 188.82 = <span class="b">−{-SD:.2f}</span>',
                 'neither is zero: the traverse does not close'])
    return spec('ce-survey-u2-L2', 'Latitudes &amp;<br>Departures', 'Does this traverse close exactly?',
                f'The sums miss zero:<br>ΣL <span class="hl">−{-SL:.2f}</span>, ΣD <span class="b">−{-SD:.2f}</span> m', s, nts, 'LATITUDE &amp; DEPARTURE', 'Plane table, latitudes and departures')


# ---------------------------------------------------------------- u2-L3: area by coordinates
def u2L3():
    C = [('A', 10, 10), ('B', 30, 10), ('C', 40, 30), ('D', 20, 40)]
    n = len(C)
    terms = [C[i][1] * (C[(i + 1) % n][2] - C[i - 1][2]) for i in range(n)]
    S = sum(terms); A = S / 2
    assert terms == [-300, 600, 1200, -400] and A == 550
    k, ox, oy = 6.0, 700, 500
    p = lambda e, nn: (ox + e * k, oy - nn * k)
    s = []
    for v in range(0, 51, 10):
        s.append(L(*p(v, 0), *p(v, 50), 1, FAINT, '3 5') + L(*p(0, v), *p(50, v), 1, FAINT, '3 5'))
        s.append(T(p(v, 0)[0], oy + 24, str(v), 'dim', 'middle') + (T(ox - 10, p(0, v)[1] + 6, str(v), 'dim', 'end') if v else ''))
    s.append(L(ox, oy, ox + 50 * k + 16, oy, 1.8) + L(ox, oy, ox, oy - 50 * k - 16, 1.8))
    s.append(T(ox + 50 * k + 20, oy + 6, 'E', 'lab2') + T(ox, oy - 50 * k - 24, 'N', 'lab2', 'middle'))
    Q = [p(e, nn) for _, e, nn in C]
    s.append(poly(Q, 2.6, RED, close=True))
    xs, ys = [q[0] for q in Q], [q[1] for q in Q]
    clip = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in Q) + 'Z'
    s.append(f'<clipPath id="plot"><path d="{clip}"/></clipPath><g clip-path="url(#plot)" stroke="{RED}" stroke-width="1" opacity=".45">'
             + ''.join(L(x, max(ys), x + 120, max(ys) - 160, 1) for x in range(int(min(xs)) - 160, int(max(xs)), 11)) + '</g>')
    off = [(-14, 26), (14, 26), (16, 6), (-14, -12)]
    for (nm, e, nn), (x, y), (dx, dy) in zip(C, Q, off):
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{INK}"/>' + T(x + dx, y + dy, f'{nm} ({e}, {nn})', 'dim', 'middle' if dx == 0 else ('end' if dx < 0 else 'start')))
    s.append(T(p(26, 24)[0], p(26, 24)[1], f'{g(A)} m²', 'lab', 'middle', RED))
    tx = 1020
    for i, ((nm, e, nn), t) in enumerate(zip(C, terms)):
        nxt, prv = C[(i + 1) % n][2], C[i - 1][2]
        s.append(T(tx, 380 + i * 30, f'{nm}  {e} × ({nxt} − {prv}) = {t}'.replace('-', '−'), 'dim'))
    nts = notes([f'S = −300 + 600 + 1200 − 400 = {S} m²',
                 f'Area = S ÷ 2 = <span class="r">{g(A)} m²</span> = {A / 10000:.3f} ha'])
    return spec('ce-survey-u2-L3', 'Closing<br>Error &amp;<br>Area', 'How do coordinates give the area?',
                f'Half the coordinate sum:<br>area <span class="hl">{g(A)} m²</span>', s, nts, 'AREA BY COORDINATES', 'Closing error and area by coordinates')


# ---------------------------------------------------------------- u3-L1: HI and reduced levels from one set-up
def u3L1():
    BM = 120.450
    reads = [('BS', 1.865, 'BM on culvert'), ('IS', 0.635, 'plinth'), ('IS', 2.410, 'road edge'), ('FS', 1.250, 'TBM peg')]
    HI = BM + reads[0][1]
    RL = [HI - x for _, x, _ in reads]
    assert abs(HI - 122.315) < 1e-9 and [round(v, 3) for v in RL[1:]] == [121.680, 119.905, 121.065]
    k, ys = 95, 190
    xs = [712, 840, 1010, 1150]
    xl = 930
    gy = [ys + x * k for _, x, _ in reads]
    s = [L(680, ys, 1180, ys, 2, RED, '10 6'), T(1130, ys - 36, f'line of sight, HI {HI:.3f}', 'lab2', 'end', RED)]
    # ground through the four points and the instrument
    ground = [(680, gy[0] + 8), (xs[0], gy[0]), (xs[1] - 30, gy[1] + 40), (xs[1] - 30, gy[1]), (xs[1] + 40, gy[1]), (xs[1] + 40, gy[1] + 60),
              (xl, gy[1] + 120), (xs[2], gy[2]), (1080, gy[3] + 30), (xs[3], gy[3]), (1185, gy[3] + 4)]
    s.append(poly(ground, 2.2))
    for (kind, rd, nm), x, y, rl in zip(reads, xs, gy, RL):
        col = BLUE if kind == 'BS' else (RED if kind == 'FS' else INK)
        s.append(f'<rect x="{x - 7}" y="{ys - 26}" width="14" height="{y - ys + 26}" stroke-width="1.8" fill="#F4F0E4"/>')
        for t in range(int(ys - 20), int(y), 14):
            s.append(L(x - 7, t, x - 1, t, 1))
        s.append(T(x + 12, ys + 30, f'{kind} {rd:.3f}', 'dim', fill=col))
        oy_ = 84 if nm == 'plinth' else 28
        s.append(T(x, y + oy_, nm, 'dim', 'middle') + T(x, y + oy_ + 22, f'{rl:.3f}', 'dim', 'middle', col))
    yi = gy[1] + 120
    s.append(f'<path d="M{xl - 24} {yi} L{xl} {ys + 22} L{xl + 24} {yi} M{xl} {ys + 22} V{yi}" stroke-width="2"/>'
             f'<rect x="{xl - 30}" y="{ys - 10}" width="60" height="20" rx="4" stroke-width="2" fill="#ECE7DA"/>')
    nts = notes([f'HI = {BM:.3f} + 1.865 = <span class="b">{HI:.3f} m</span>',
                 f'plinth {RL[1]:.3f}, road {RL[2]:.3f}, TBM <span class="r">{RL[3]:.3f}</span>'])
    return spec('ce-survey-u3-L1', 'Levelling<br>Terms &amp;<br>Adjustments', 'What RL does each staff reading give?',
                f'RL = HI <span class="hl">minus</span> the reading<br>HI = <span class="b">{HI:.3f} m</span>', s, nts, 'HEIGHT OF INSTRUMENT', 'Levelling terms and level adjustments')


# ---------------------------------------------------------------- u3-L2: profile levelling, cut, fill and the zero point
def u3L2():
    HI1 = 85.250 + 1.420
    ch = [0, 20, 40, 60, 80, 100, 120]
    rl = [HI1 - 1.865, HI1 - 2.310, HI1 - 2.945, HI1 - 3.280]
    HI2 = rl[3] + 0.865
    rl += [HI2 - 1.540, HI2 - 2.105, HI2 - 2.660]
    fm = [84.200 - c / 50 for c in ch]
    dz = [a - b for a, b in zip(rl, fm)]
    z = 80 + 20 * dz[4] / (dz[4] - dz[5])
    assert abs(rl[0] - 84.805) < 1e-6 and abs(rl[-1] - 81.595) < 1e-6 and abs(z - 93.94) < 0.005
    kx, ky, x0, ytop, top = 3.9, 100, 720, 150, 85.0
    X = lambda c: x0 + c * kx
    Y = lambda v: ytop + (top - v) * ky
    gpts = [(X(c), Y(v)) for c, v in zip(ch, rl)]
    fpts = [(X(c), Y(v)) for c, v in zip(ch, fm)]
    s = []
    # cut area (ground above formation) and fill area
    cut = gpts[:5] + [(X(z), Y(84.2 - z / 50))] + fpts[:5][::-1]
    fill = [(X(z), Y(84.2 - z / 50))] + gpts[5:] + fpts[5:][::-1]
    for pg, col, sgn in ((cut, BLUE, 1), (fill, RED, -1)):
        d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pg) + 'Z'
        cid = 'cut' if col == BLUE else 'fill'
        s.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})" stroke="{col}" stroke-width="1" opacity=".55">'
                 + ''.join(L(x, 560, x + 200 * sgn, 560 - 200 * 1 if sgn > 0 else 560 - 200, 1) for x in range(500, 1300, 9)) + '</g>')
    s.append(poly(gpts, 2.6, INK) + poly(fpts, 2.4, RED, dash='12 6'))
    for c, v in zip(ch, rl):
        s.append(f'<circle cx="{X(c):.1f}" cy="{Y(v):.1f}" r="4.5" fill="{INK}"/>')
    yb = Y(81.4)
    s.append(L(x0 - 10, yb, X(120) + 16, yb, 1.6))
    for c in ch:
        s.append(L(X(c), yb - 6, X(c), yb + 6, 1.4) + T(X(c), yb + 26, str(c), 'dim', 'middle'))
    s.append(T(x0 - 14, yb + 26, 'ch', 'dim', 'end'))
    s.append(T(X(0) + 4, Y(rl[0]) - 14, f'ground {rl[0]:.3f}', 'dim', fill=INK))
    s.append(T(X(2), Y(fm[0]) + 62, f'cut {dz[0]:.3f}', 'dim', fill=BLUE) + T(X(2), Y(fm[0]) + 86, f'→ {dz[4]:.3f} m', 'dim', fill=BLUE))
    s.append(T(X(120) + 6, Y(rl[-1]) + 30, f'fill {-dz[6]:.3f}', 'dim', 'end', RED))
    s.append(T(X(60), Y(fm[3]) - 46, 'formation 1 in 50', 'dim', fill=RED))
    zx, zy = X(z), Y(84.2 - z / 50)
    s.append(f'<circle cx="{zx:.1f}" cy="{zy:.1f}" r="7" stroke="{RED}" stroke-width="2.4"/>')
    s.append(f'<path d="M{zx} {zy - 8} L{zx + 20} {zy - 70} H{zx + 40}" stroke-width="1.3"/>' + T(zx + 44, zy - 64, f'zero at {z:.2f} m', 'note', fill=RED))
    nts = notes([f'ch 80: cut {dz[4]:.3f} m · ch 100: fill {-dz[5]:.3f} m',
                 f'80 + 20 × 0.115 ÷ 0.165 = <span class="r">{z:.2f} m</span>'])
    return spec('ce-survey-u3-L2', 'Levelling<br>Runs &amp; the<br>Level Book', 'Where does cutting turn to filling?',
                f'Cut turns to fill<br>at chainage <span class="hl">{z:.2f} m</span>', s, nts, 'PROFILE LEVELLING', 'Levelling runs and the level book')


# ---------------------------------------------------------------- u3-L3: contours interpolated on a 20 m grid
def u3L3():
    rows = 'ABC'
    G = {'A1': 101.6, 'A2': 102.4, 'A3': 103.5, 'B1': 100.8, 'B2': 101.7, 'B3': 102.6, 'C1': 100.2, 'C2': 100.9, 'C3': 101.8}
    sp, x0, y0 = 150, 760, 175
    pos = {f'{r}{c}': (x0 + (c - 1) * sp, y0 + i * sp) for i, r in enumerate(rows) for c in (1, 2, 3)}

    def cross(a, b, v):
        t = (v - G[a]) / (G[b] - G[a])
        (xa, ya), (xb, yb) = pos[a], pos[b]
        return (xa + t * (xb - xa), ya + t * (yb - ya)), 20 * t
    lines = {101: [('A1', 'B1'), ('B1', 'B2'), ('B2', 'C2'), ('C2', 'C3')],
             102: [('A1', 'A2'), ('A2', 'B2'), ('B2', 'B3'), ('B3', 'C3')],
             103: [('A2', 'A3'), ('A3', 'B3')]}
    want = {101: [15.0, 4.4, 17.5, 2.2], 102: [10.0, 11.4, 6.7, 15.0], 103: [10.9, 11.1]}
    s = []
    for r in rows:
        s.append(L(pos[r + '1'][0], pos[r + '1'][1], pos[r + '3'][0], pos[r + '3'][1], 1.4, FAINT))
    for c in '123':
        s.append(L(pos['A' + c][0], pos['A' + c][1], pos['C' + c][0], pos['C' + c][1], 1.4, FAINT))
    cols = {101: BLUE, 102: RED, 103: BLUE}
    for v, segs in lines.items():
        pts = []
        for (a, b), w in zip(segs, want[v]):
            p, dist = cross(a, b, v)
            assert abs(round(dist, 1) - w) < 1e-9, (v, a, b, dist)
            pts.append(p)
        d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f} ' + ' '.join(f'Q{(pts[i][0] + pts[i + 1][0]) / 2 + 0:.1f} {(pts[i][1] + pts[i + 1][1]) / 2:.1f} {pts[i + 1][0]:.1f} {pts[i + 1][1]:.1f}' for i in range(len(pts) - 1))
        s.append(poly(pts, 2.8, cols[v]))
        for p in pts:
            s.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4" fill="{cols[v]}"/>')
        lx, ly = pts[-1]
        s.append(T(lx + (12 if v != 101 else 10), ly + (24 if v == 101 else -10), f'{v} m', 'lab', 'start', cols[v]))
    for k_, (x, y) in pos.items():
        s.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}"/>' + T(x - 8, y - 10, f'{k_} {G[k_]}', 'dim', 'end'))
    s.append(civil.dim_h(pos['C1'][0], pos['C2'][0], pos['C1'][1] + 40, '20 m', pos['C1'][1] + 8))
    s.append(T(1170, 330, 'N', 'lab', 'middle') + L(1170, 390, 1170, 344, 2) + arrowhead(1170, 338, 'u', INK, 11))
    nts = notes(['102 m on A1–A2: 20 × 0.4 ÷ 0.8 = <span class="r">10.0 m</span>',
                 'C1 to A3: 3.3 m in 56.6 m, <span class="b">about 1 in 17</span>'])
    return spec('ce-survey-u3-L3', 'Reciprocal<br>Levelling &amp;<br>Contours', 'Where does the 102 m contour run?',
                'Interpolate along each side:<br>the ground <span class="hl">rises NE</span>', s, nts, 'CONTOUR INTERPOLATION', 'Reciprocal levelling and contours')


# ---------------------------------------------------------------- u4-L1: angle by repetition, face left and face right
def u4L1():
    sec = lambda d, m, s_: d + m / 60 + s_ / 3600
    FL = (sec(128, 33, 40) + (sec(308, 34, 20) - 180)) / 2
    FR = (sec(128, 34, 40) + (sec(308, 35, 20) - 180)) / 2
    aL, aR = FL / 3, FR / 3
    A = (aL + aR) / 2
    assert dms(aL) == '42°51′20″' and dms(aR) == '42°51′40″' and dms(A) == '42°51′30″'
    qx, qy, Lr = 740, 330, 330
    azP = 30
    s = []
    for az, nm in ((azP, 'P'), (azP + A, 'R')):
        ex, ey = qx + Lr * math.sin(rad(az)), qy - Lr * math.cos(rad(az))
        s.append(L(qx, qy, ex, ey, 2.4) + f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="6" fill="{INK}"/>' + T(ex + 14, ey + 6, nm, 'lab'))
    s.append(f'<circle cx="{qx}" cy="{qy}" r="8" fill="#ECE7DA" stroke-width="2.2"/>' + T(qx - 14, qy + 6, 'Q', 'lab', 'end'))
    s.append(arc(qx, qy, 100, azP, azP + A, 2.6, RED))
    mid = azP + A / 2
    s.append(T(qx + 112 * math.sin(rad(mid)) + 6, qy - 112 * math.cos(rad(mid)) + 6, dms(A), 'lab', 'start', RED))
    for i in range(1, 4):
        r_ = 150 + i * 22
        s.append(arc(qx, qy, r_, azP + (i - 1) * A, azP + i * A, 1.8, BLUE))
        ax, ay = qx + r_ * math.sin(rad(azP + i * A)), qy - r_ * math.cos(rad(azP + i * A))
        s.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="3.5" fill="{BLUE}"/>' + (T(ax + 10, ay + 18 if i == 3 else ay + 4, f'×{i}', 'dim', 'start', BLUE) if i > 1 else ''))
    ex, ey = qx + 216 * math.sin(rad(azP + 3 * A)), qy - 216 * math.cos(rad(azP + 3 * A))
    s.append(T(ex + 46, ey - 8, f'face left after 3: {dms(FL)}', 'dim', 'start', BLUE))
    nts = notes([f'face left {dms(FL)} ÷ 3 = {dms(aL)}',
                 f'face right {dms(FR)} ÷ 3 = {dms(aR)}',
                 f'mean of faces = <span class="r">{dms(A)}</span>'])
    return spec('ce-survey-u4-L1', 'The<br>Theodolite<br>&amp; Its Angles', 'Why measure the angle on both faces?',
                f'Mean of both faces:<br>PQR = <span class="hl">{dms(A)}</span>', s, nts, 'ANGLE BY REPETITION', 'The theodolite and its angles')


# ---------------------------------------------------------------- u4-L2: height of an inaccessible top, stations in line
def u4L2():
    tA, tB, sQ = 0.22169, 0.16376, 60.000
    axP, axQ = 100 + 1.625, 100 + 1.385
    dd = axQ - axP
    D = (sQ * tB + dd) / (tA - tB)
    RL1 = axP + D * tA; RL2 = axQ + (D + sQ) * tB
    assert abs(D - 165.47) < 0.005 and abs(RL1 - 138.308) < 0.002 and abs(RL2 - 138.308) < 0.002
    kx, kz = 1.95, 6.0
    xT = 1150
    xP, xQ = xT - D * kx, xT - (D + sQ) * kx
    yAx = 470
    yTop = yAx - (RL1 - axP) * kz
    gy = 520
    s = [L(680, gy, 1200, gy, 2.2)]
    # water tower: legs and tank
    s.append(f'<path d="M{xT - 26} {gy} L{xT - 12} {yTop + 70} M{xT + 26} {gy} L{xT + 12} {yTop + 70} M{xT - 20} {gy - 80} H{xT + 20} M{xT - 16} {gy - 160} H{xT + 16}" stroke-width="2"/>')
    s.append(f'<rect x="{xT - 30}" y="{yTop + 6}" width="60" height="64" rx="6" stroke-width="2.4" fill="#ECE7DA"/><path d="M{xT - 34} {yTop + 8} L{xT} {yTop - 4} L{xT + 34} {yTop + 8}" stroke-width="2.2"/>')
    s.append(f'<circle cx="{xT}" cy="{yTop - 4}" r="5" fill="{RED}"/>' + T(xT - 44, yTop - 14, f'T  RL {RL1:.3f}', 'lab', 'end', RED))
    for x, yA, nm, col in ((xP, yAx, 'P', RED), (xQ, yAx + (axP - axQ) * kz * 4, 'Q', BLUE)):
        s.append(f'<path d="M{x - 14} {gy} L{x} {yA + 8} L{x + 14} {gy}" stroke-width="2"/><circle cx="{x:.1f}" cy="{yA:.1f}" r="6" fill="#ECE7DA" stroke-width="2"/>')
        s.append(T(x, gy + 26, nm, 'lab', 'middle'))
        s.append(L(x, yA, xT, yTop - 4, 2, col))
        s.append(L(x, yA, xT - 40, yA, 1.2, FAINT, '6 5'))
    yQ = yAx + (axP - axQ) * kz * 4
    s.append(arc(xP, yAx, 70, 90 - deg(math.atan((yAx - yTop) / (xT - xP))), 90, 2, RED) + T(xP + 76, yAx - 10, '12°30′', 'dim', 'start', RED))
    s.append(arc(xQ, yQ, 56, 90 - deg(math.atan((yQ - yTop) / (xT - xQ))), 90, 2, BLUE) + T(xQ + 62, yQ - 4, '9°18′', 'dim', 'start', BLUE))
    s.append(civil.dim_h(xQ, xP, gy + 50, f's = {sQ:.3f} m', gy + 34) + civil.dim_h(xP, xT, gy + 50, f'D = {D:.2f} m', gy + 34))
    nts = notes([f'D = (9.8256 − 0.240) ÷ 0.05793 = {D:.2f} m',
                 f'RL T = 101.625 + {D:.2f} × 0.22169 = <span class="r">{RL1:.3f}</span>'])
    return spec('ce-survey-u4-L2', 'Trig<br>Levelling &amp;<br>Tacheometry', 'How tall is a tower you cannot reach?',
                f'Two stations, one line:<br>top at RL <span class="hl">{RL1:.3f} m</span>', s, nts, 'TRIG LEVELLING', 'Trigonometric levelling and tacheometry')


# ---------------------------------------------------------------- u4-L3: one triangulation triangle
def u4L3():
    S = lambda d, m, s_: d + m / 60 + s_ / 3600
    obs = [S(62, 18, 10), S(57, 42, 5), S(60, 0, 0)]
    err = sum(obs) - 180
    A, B, C = [a - err / 3 for a in obs]
    base = 500.000 - 500.000 * 250 / 6370000
    # the book's five-figure sines and cosines, so the answers match it to the centimetre
    sA, sB, sC = 0.88540, 0.84526, 0.86601
    assert all(abs(x - math.sin(rad(y))) < 1e-5 for x, y in ((sA, A), (sB, B), (sC, C)))
    BC = round(base * sA / sC, 2); AC = round(base * sB / sC, 2)
    base = round(base, 3)
    EB, NB = 5000 + base * 0.96815, 3000 + base * 0.25038
    EC, NC = 5000 + AC * 0.22833, 3000 + AC * 0.97358
    assert round(err * 3600) == 15 and abs(base - 499.980) < 1e-3 and BC == 511.17 and AC == 488.00
    assert f'{EB:.2f} {NB:.2f} {EC:.2f} {NC:.2f}' == '5484.06 3125.18 5111.43 3475.11'
    k, ox, oy = 0.74, 735, 520
    p = lambda e, n: (ox + (e - 5000) * k, oy - (n - 3000) * k)
    pa, pb, pc = p(5000, 3000), p(EB, NB), p(EC, NC)
    s = [poly([pa, pb, pc], 2.6, close=True)]
    s.append(L(*pa, *pb, 4, BLUE))
    for (x, y), nm, lab, dx, dy, a in ((pa, 'A', '(5000.00, 3000.00)', -14, 30, 'start'), (pb, 'B', f'({EB:.2f}, {NB:.2f})', -40, 34, 'start'), (pc, 'C', f'({EC:.2f}, {NC:.2f})', 18, 4, 'start')):
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{INK}"/>' + T(x + dx, y + dy, f'{nm} {lab}', 'dim', a))
    s.append(T((pa[0] + pb[0]) / 2 + 10, (pa[1] + pb[1]) / 2 + 36, f'base {base:.3f} m', 'dim', 'middle', BLUE))
    s.append(T((pb[0] + pc[0]) / 2 + 14, (pb[1] + pc[1]) / 2 - 8, f'BC {BC:.2f} m', 'dim', 'start', RED))
    s.append(T((pa[0] + pc[0]) / 2 - 12, (pa[1] + pc[1]) / 2, f'AC {AC:.2f} m', 'dim', 'end'))
    s.append(T(pa[0] + 40, pa[1] - 44, dms(A), 'dim', 'start') + T(pb[0] - 62, pb[1] - 26, dms(B), 'dim', 'end') + T(pc[0] - 6, pc[1] + 44, dms(C), 'dim', 'middle'))
    nts = notes([f'Σ = 180°00′15″, so −5″ each; base {base:.3f} m',
                 f'BC = {base:.3f} × sin A ÷ sin C = <span class="r">{BC:.2f} m</span>'])
    return spec('ce-survey-u4-L3', 'Triangulation<br>&amp; Survey<br>Control', 'How does one base fix a whole triangle?',
                f'One base, three angles:<br>BC = <span class="hl">{BC:.2f} m</span>', s, nts, 'TRIANGULATION', 'Triangulation and survey control')


# ---------------------------------------------------------------- u4-L4: simple circular curve, R 300 m, deflection 40°
def u4L4():
    R, D, chI = 300.0, 40.0, 2450.000
    Tl = R * math.tan(rad(D / 2)); l = math.pi * R * D / 180
    LC = 2 * R * math.sin(rad(D / 2)); E = R * (1 / math.cos(rad(D / 2)) - 1); M = R * (1 - math.cos(rad(D / 2)))
    T1 = chI - Tl; T2 = T1 + l
    assert abs(Tl - 109.19) < 0.005 and abs(l - 209.44) < 0.005 and abs(T1 - 2340.81) < 0.005 and abs(T2 - 2550.25) < 0.005
    # total deflections as the book tabulates them; each checked against 1718.9 c ÷ R to within 1″
    book = ['1°49′57″', '3°44′33″', '5°39′08″', '7°33′44″', '9°28′19″', '11°22′55″', '13°17′30″', '15°12′06″', '17°06′41″', '19°01′17″', '20°00′00″']
    T1r = round(T1, 2)
    chords = [2360 - T1r] + [20] * 9 + [round(T2, 2) - 2540]
    tot = 0
    for c_, b_ in zip(chords, book):
        tot += 1718.9 * c_ / R / 60
        d_, m_, s_ = re.match(r'(\d+)°(\d+)′(\d+)″', b_).groups()
        assert abs(tot - (int(d_) + int(m_) / 60 + int(s_) / 3600)) * 3600 < 1.5, (b_, dms(tot))
    k = 2.25
    ix, iy = 950, 180
    c20, s20 = math.cos(rad(D / 2)), math.sin(rad(D / 2))
    t1 = (ix - Tl * k * c20, iy + Tl * k * s20)
    t2 = (ix + Tl * k * c20, iy + Tl * k * s20)
    oy = iy + R / math.cos(rad(D / 2)) * k
    s = []
    ext = 34
    s.append(L(t1[0] - ext * c20, t1[1] + ext * s20, ix, iy, 2.2) + L(ix, iy, t2[0] + ext * c20, t2[1] + ext * s20, 2.2))
    s.append(f'<path d="M{t1[0]:.1f} {t1[1]:.1f} A{R * k:.1f} {R * k:.1f} 0 0 1 {t2[0]:.1f} {t2[1]:.1f}" stroke-width="3" stroke="{RED}"/>')
    s.append(L(*t1, *t2, 1.4, BLUE, '8 5'))
    yA = oy - R * k
    s.append(dim_v(ix - 8, iy + 4, yA - 2, f'E {E:.2f}', 'l'))
    s.append(dim_v(ix + 8, yA + 2, t1[1] - 2, f'M {M:.2f}', 'r'))
    for c in [2360 + 20 * i for i in range(10)]:
        ang = -rad(D / 2) + (c - T1) / R
        px, py = ix + R * k * math.sin(ang), oy - R * k * math.cos(ang)
        s.append(L(px - 6 * math.sin(ang), py + 6 * math.cos(ang), px + 6 * math.sin(ang), py - 6 * math.cos(ang), 1.8, RED))
    for (x, y), nm, ch_ in ((t1, 'T₁', T1), (t2, 'T₂', T2)):
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{INK}"/>' + T(x, y + 34, f'{nm} {ch_:.2f}', 'lab', 'middle'))
    s.append(f'<circle cx="{ix}" cy="{iy}" r="6" fill="{INK}"/>' + T(ix + 14, iy - 10, f'I  {chI:.3f}', 'lab'))
    s.append(T(ix - 120, iy - 10, f'Δ = {g(D)}°', 'dim', 'end', BLUE))
    s.append(T((t1[0] + ix) / 2 - 16, (t1[1] + iy) / 2 - 12, f'T = {Tl:.2f}', 'dim', 'end'))
    s.append(T(ix, t1[1] + 30, f'long chord {LC:.2f} m · curve {l:.2f} m', 'dim', 'middle', BLUE))
    # deflection table
    tx, ty = 720, 352
    s.append(T(tx, ty, f'total deflections, R = {g(R)} m, pegs every 20 m', 'lab2'))
    s.append(L(tx, ty + 10, tx + 470, ty + 10, 1.3))
    pegs = [str(2360 + 20 * i) for i in range(10)] + ['T₂']
    for i, (pg, b_) in enumerate(zip(pegs, book)):
        col, row = divmod(i, 6)
        x, y = tx + col * 250, ty + 36 + row * 26
        last = pg == 'T₂'
        s.append(T(x, y, pg, 'dim', 'start', RED if last else INK) + T(x + 70, y, b_, 'dim', 'start', RED if last else INK))
    nts = notes([f'T = 300 tan 20° = {Tl:.2f} m; l = {l:.2f} m',
                 f'T₁ = 2450.000 − {Tl:.2f} = <span class="r">{T1:.2f}</span>',
                 f'T₂ = T₁ + l = <span class="b">{T2:.2f}</span>'])
    return spec('ce-survey-u4-L4', 'Weights,<br>Adjustment<br>&amp; Curves', "Where do the curve's tangent points go?",
                f'T₂ is T₁ + curve length:<br><span class="hl">{T2:.2f} m</span>, not I + T', s, nts, 'SIMPLE CURVE', 'Weights, adjustment and curves')


# ---------------------------------------------------------------- u5-L1: GNSS range, clock bias and pseudorange
def u5L1():
    c = 299792458.0
    S = (15e6, 10e6, 20e6); Rv = (6378137.0, 0, 0)
    r_ = math.dist(S, Rv)
    bias = c * 1e-3
    rho = r_ + bias
    assert abs(r_ - 23965319) < 1 and abs(rho - 24265111.6) < 0.1
    cx, cy, Re = 800, 430, 110
    s = [f'<circle cx="{cx}" cy="{cy}" r="{Re}" stroke-width="2.4" fill="#F1EDE2"/>', L(cx - Re, cy, cx + Re, cy, 1.2, FAINT, '8 5'),
         T(cx - Re + 12, cy - 10, 'equator', 'dim')]
    rx, ry = cx + Re, cy
    s.append(f'<circle cx="{rx}" cy="{ry}" r="7" fill="{RED}"/>' + T(rx + 4, ry + 32, 'receiver (6 378 137, 0, 0)', 'dim', 'start', RED))
    sx, sy = 1000, 236
    s.append(f'<rect x="{sx - 12}" y="{sy - 12}" width="24" height="24" stroke-width="2" fill="#ECE7DA"/>'
             f'<rect x="{sx - 44}" y="{sy - 7}" width="28" height="14" stroke-width="1.6"/><rect x="{sx + 16}" y="{sy - 7}" width="28" height="14" stroke-width="1.6"/>')
    s.append(T(sx - 54, sy - 4, 'satellite', 'dim', 'end') + T(sx - 54, sy + 20, '(15, 10, 20) × 10⁶ m', 'dim', 'end'))
    ux, uy = (sx - rx), (sy - ry); ln = math.hypot(ux, uy); ux, uy = ux / ln, uy / ln
    s.append(L(rx, ry, sx - ux * 16, sy - uy * 16, 2.6, BLUE))
    s.append(T((rx + sx) / 2 - 12, (ry + sy) / 2 - 40, f'r = {r_:,.0f} m'.replace(',', ' '), 'dim', 'end', BLUE))
    nx, ny = uy, -ux       # the side away from the earth
    nx, ny = -nx, -ny
    off = 58
    ex = (sx + ux * 46 + nx * off, sy + uy * 46 + ny * off)
    s.append(L(rx + nx * off, ry + ny * off, sx + nx * off, sy + ny * off, 1.6, RED, '7 5'))
    s.append(L(sx + nx * off, sy + ny * off, *ex, 3.6, RED))
    s.append(T(ex[0] + 12, ex[1] + 6, f'+ c δt = {bias:,.0f} m'.replace(',', ' '), 'dim', 'start', RED))
    s.append(T(rx + 104, ry - 40, 'ρ = r + c δt', 'note', 'start', RED))
    s.append(T(rx + 104, ry - 16, 'clock 1.000 ms ahead', 'note', 'start', RED))
    nts = notes([f'r = √(Δx² + Δy² + Δz²) = {r_:,.0f} m'.replace(',', ' '),
                 f'ρ = r + c δt = <span class="r">{rho:,.1f} m</span>'.replace(',', ' ')])
    return spec('ce-survey-u5-L1', 'Total Station<br>&amp; GNSS', 'Why is every pseudorange too long?',
                f'A 1 ms clock error adds<br><span class="hl">{bias:,.0f} m</span> to every range'.replace(',', ' '), s, nts, 'GNSS PSEUDORANGE', 'Total station and GNSS positioning')


# ---------------------------------------------------------------- u5-L2: HDOP of a spread pair and a pair in line
def u5L2():
    def hdop(us):
        a = sum(u[0] * u[0] for u in us); b = sum(u[0] * u[1] for u in us); d = sum(u[1] * u[1] for u in us)
        det = a * d - b * b
        return math.inf if abs(det) < 1e-12 else math.sqrt((a + d) / det)
    h1 = hdop([(0, 1), (1, 0)]); h2 = hdop([(0, 1), (0, 1)])
    assert abs(h1 - 1.414) < 0.001 and h2 == math.inf
    s = []
    for ox, label, sats, hv, col in ((770, 'spread', [(0, 10000, 'A (0, 10000)'), (10000, 0, 'B (10000, 0)')], f'HDOP = √2 = {h1:.3f}', BLUE),
                                     (1050, 'in line', [(0, 10000, 'A (0, 10000)'), (0, 20000, 'B (0, 20000)')], 'HDOP = ∞', RED)):
        oy = 470
        k = 0.016
        s.append(f'<circle cx="{ox}" cy="{oy}" r="7" fill="{INK}"/>' + T(ox - 12, oy + 28, 'R (0, 0)', 'dim', 'middle'))
        for i, (e, n, nm) in enumerate(sats):
            x, y = ox + e * k, oy - n * k
            s.append(L(ox, oy, x, y, 2.2 if i == 0 else 2.2, col, None if i == 0 else '9 5'))
            s.append(f'<rect x="{x - 9}" y="{y - 9}" width="18" height="18" stroke-width="2" fill="#ECE7DA"/>')
            s.append(T(x + (14 if e else 16), y + (6 if e else 6), nm, 'dim', 'start'))
        s.append(T(ox + 40, 560 - 6, '', 'dim'))
        s.append(T(ox + (60 if ox < 900 else 0), 524 + 10, hv, 'lab', 'middle', col))
        s.append(T(ox + (60 if ox < 900 else 0), 140, label, 'lab2', 'middle', col))
    s.append(arc(770, 470, 48, 0, 90, 1.8, BLUE) + T(770 + 46, 470 - 46, '90°', 'dim', 'start', BLUE))
    nts = notes(['spread: HᵀH = I, HDOP = √2 = <span class="b">1.414</span>',
                 'in line: HᵀH = [[0,0],[0,2]], det 0: <span class="r">∞</span>'])
    return spec('ce-survey-u5-L2', 'Satellite<br>Geometry<br>&amp; LiDAR', 'Why do satellites in a line fail a fix?',
                f'Spread: HDOP <span class="b">{h1:.3f}</span><br>In line: HDOP <span class="hl">∞</span>', s, nts, 'DILUTION OF PRECISION', 'Satellite geometry and LiDAR')


# ---------------------------------------------------------------- u5-L3: drone GSD, footprint and photo spacing
def u5L3():
    p, f, H = 2.4e-6, 0.0088, 120.0
    gsd = p * H / f
    along, across = 3648 * gsd, 5472 * gsd
    spacing = along * (1 - 0.80)
    n = math.ceil(3000 / spacing) + 1
    strip = across * (1 - 0.70)
    assert abs(gsd - 0.0327) < 1e-4 and abs(along - 119.4) < 0.05 and abs(spacing - 23.9) < 0.05 and n == 127 and abs(strip - 53.7) < 0.05
    k = 2.3
    gy = 470
    dy = gy - H * k
    c0 = 850
    s = [L(680, gy, 1200, gy, 2.2), f'<g stroke-width="1.1">{h(680, gy, 520, 12)}</g>']
    for i in range(3):
        cx = c0 + i * spacing * k
        col = [BLUE, INK, RED][i]
        s.append(f'<path d="M{cx - 22} {dy - 6} H{cx + 22} M{cx - 30} {dy - 12} L{cx - 14} {dy - 4} M{cx + 30} {dy - 12} L{cx + 14} {dy - 4}" stroke-width="2" stroke="{col}"/>'
                 f'<rect x="{cx - 9}" y="{dy - 8}" width="18" height="12" rx="3" stroke-width="2" fill="#ECE7DA" stroke="{col}"/>')
        xa, xb = cx - along * k / 2, cx + along * k / 2
        s.append(L(cx, dy + 4, xa, gy, 1.8 if i == 0 else 1.3, col, None if i == 0 else '6 5') + L(cx, dy + 4, xb, gy, 1.8 if i == 0 else 1.3, col, None if i == 0 else '6 5'))
        s.append(L(xa, gy + 24 + i * 14, xb, gy + 24 + i * 14, 2.6, col))
    s.append(dim_v(c0 - along * k / 2 - 26, dy - 6, gy - 4, f'H = {g(H)} m', 'l'))
    s.append(civil.dim_h(c0, c0 + spacing * k, dy - 40, f'{spacing:.1f} m', dy - 16))
    s.append(T(c0 + 2 * spacing * k + 40, dy - 4, f'GSD {gsd * 100:.2f} cm', 'lab', 'start', RED))
    s.append(T(c0, gy - 18, f'footprint {along:.1f} m', 'note', 'middle', BLUE))
    nts = notes([f'GSD = 2.4 µm × 120 m ÷ 8.8 mm = {gsd * 100:.2f} cm',
                 f'{along:.1f} m × 0.20 = {spacing:.1f} m between photos',
                 f'3000 ÷ {spacing:.2f} → 126 + 1 = <span class="r">{n} photos</span>'])
    return spec('ce-survey-u5-L3', 'Drone &amp;<br>Setting-Out<br>Surveys', 'How many photos does a drone strip need?',
                f'80 % overlap, every {spacing:.1f} m:<br><span class="hl">{n} photos</span> for 3 km', s, nts, 'DRONE MAPPING', 'Drone, setting-out, water and tunnel surveys')


# ---------------------------------------------------------------- u6-L1: Wien's law peaks of the sun, a fire and the earth
def u6L1():
    hc_k = 14388.0   # µm K, second radiation constant, for the curve shapes only
    bodies = [('sun 5800 K', 5800, INK), ('fire 800 K', 800, RED), ('earth 300 K', 300, BLUE)]
    peaks = [2898 / t for _, t, _ in bodies]
    assert abs(peaks[0] - 0.4997) < 1e-3 and abs(peaks[1] - 3.62) < 0.005 and abs(peaks[2] - 9.66) < 0.005
    x0, x1, lo, hi = 700, 1200, math.log10(0.2), math.log10(30)
    X = lambda lam: x0 + (math.log10(lam) - lo) / (hi - lo) * (x1 - x0)
    yb, ht = 470, 250
    s = []
    for a, b, nm in ((0.4, 0.7, 'visible'), (3, 5, '3–5 µm'), (8, 14, '8–14 µm')):
        s.append(f'<rect x="{X(a):.1f}" y="{yb - ht - 10}" width="{X(b) - X(a):.1f}" height="{ht + 10}" stroke="{FAINT}" stroke-width="1" stroke-dasharray="4 4"/>')
        s.append(T((X(a) + X(b)) / 2, yb - ht - 18, nm, 'dim', 'middle'))
    s.append(L(x0 - 6, yb, x1 + 12, yb, 1.8))
    for lam in (0.3, 0.5, 1, 2, 3, 5, 10, 20):
        s.append(L(X(lam), yb, X(lam), yb + 7, 1.4) + T(X(lam), yb + 28, g(lam), 'dim', 'middle'))
    s.append(T(x1 + 12, yb + 28, 'µm', 'dim', 'start'))
    for (nm, t, col), pk in zip(bodies, peaks):
        planck = lambda lam: 1 / (lam ** 5 * (math.exp(hc_k / (lam * t)) - 1))
        bmax = planck(pk)
        pts = [(X(lam), yb - ht * planck(lam) / bmax) for lam in (10 ** (lo + i * (hi - lo) / 300) for i in range(301))]
        s.append(poly(pts, 2.6, col))
        s.append(L(X(pk), yb - ht, X(pk), yb, 1.2, col, '5 4'))
        right = t == 300
        s.append(T(X(pk) + (10 if right else -10), yb - ht + 40, f'{pk:.2f} µm', 'note', 'start' if right else 'end', col))
        s.append(T(X(pk) + (10 if right else -10), yb - ht + 64, nm, 'note', 'start' if right else 'end', col))
    nts = notes(['λ<sub>max</sub> = 2898 ÷ T: sun 0.50, earth 9.66 µm',
                 f'fire 2898 ÷ 800 = <span class="r">{peaks[1]:.2f} µm</span> (3–5 µm)'])
    return spec('ce-survey-u6-L1', 'EM<br>Radiation &amp;<br>Atmosphere', 'Why look for fires near 3.7 µm?',
                f'Hotter peaks shorter:<br>fire at <span class="hl">{peaks[1]:.2f} µm</span>', s, nts, "WIEN'S LAW", 'Electromagnetic radiation and the atmosphere')


# ---------------------------------------------------------------- u6-L2: NDVI of vegetation, soil, water and the shaded crop
def u6L2():
    covers = [('vegetation', 0.05, 0.50), ('dry soil', 0.18, 0.22), ('water', 0.04, 0.02), ('crop in shade', 0.025, 0.25)]
    nd = [(n_ - r_) / (n_ + r_) for _, r_, n_ in covers]
    assert [round(v, 3) for v in nd] == [0.818, 0.100, -0.333, 0.818]
    yb, k, x0, bw = 500, 600, 720, 36
    s = [L(x0 - 20, yb, 1200, yb, 1.8), L(x0 - 20, yb, x0 - 20, yb - 0.55 * k, 1.6)]
    for v in (0.1, 0.2, 0.3, 0.4, 0.5):
        s.append(L(x0 - 26, yb - v * k, x0 - 20, yb - v * k, 1.2) + T(x0 - 30, yb - v * k + 5, f'{v:.1f}', 'dim', 'end'))
    for i, ((nm, rr, nn), v) in enumerate(zip(covers, nd)):
        gx = x0 + 10 + i * 118
        for j, (val, col) in enumerate(((rr, RED), (nn, BLUE))):
            x = gx + j * (bw + 6)
            s.append(f'<rect x="{x}" y="{yb - val * k:.1f}" width="{bw}" height="{val * k:.1f}" stroke="{col}" stroke-width="2.2"/>')
            if val * k > 14:
                s.append(f'<g stroke="{col}" stroke-width="1" opacity=".5">{h(x, yb - val * k, bw, val * k, 8)}</g>')
        s.append(T(gx + bw + 3, yb + 26, nm, 'dim', 'middle'))
        s.append(T(gx + bw + 3, yb - max(rr, nn) * k - 14, f'{v:.3f}'.replace('-', '−'), 'lab', 'middle', RED if i == 3 else INK))
    s.append(T(x0 + 150, 160, 'red', 'lab2', 'start', RED) + T(x0 + 200, 160, 'NIR', 'lab2', 'start', BLUE) + T(x0 + 250, 160, 'NDVI on top', 'lab2'))
    nts = notes(['crop (0.50 − 0.05) ÷ (0.50 + 0.05) = 0.818',
                 'in shade 0.225 ÷ 0.275 = <span class="r">0.818</span>'])
    return spec('ce-survey-u6-L2', 'Spectral<br>Signatures<br>&amp; Sensors', 'Why does NDVI ignore the shade?',
                'Shade halves both bands:<br>NDVI stays <span class="hl">0.818</span>', s, nts, 'NDVI', 'Spectral signatures, sensors and resolution')


# ---------------------------------------------------------------- u6-L3: linear contrast stretch 40-90 to 0-255
def u6L3():
    lo_, hi_ = 40, 90
    f = lambda dn: max(0, min(255, (dn - lo_) / (hi_ - lo_) * 255))
    assert f(40) == 0 and f(90) == 255 and f(65) == 127.5 and round(f(65) + 0.001) == 128 and f(30) == 0
    x0, yb, kx, ky = 730, 500, 4.0, 1.32
    X = lambda v: x0 + v * kx
    Y = lambda v: yb - v * ky
    s = [L(x0, yb, X(110), yb, 1.8) + L(x0, yb, x0, Y(275), 1.8)]
    for v in (0, 20, 40, 60, 80, 100):
        s.append(L(X(v), yb, X(v), yb + 6, 1.3) + T(X(v), yb + 26, str(v), 'dim', 'middle'))
    for v in (0, 128, 255):
        s.append(L(x0 - 6, Y(v), x0, Y(v), 1.3) + T(x0 - 10, Y(v) + 5, str(v), 'dim', 'end'))
    s.append(T(X(112), yb - 10, 'DN in', 'dim', 'end') + T(x0 + 8, Y(275) + 4, 'DN out', 'dim'))
    s.append(poly([(X(0), Y(0)), (X(40), Y(0)), (X(90), Y(255)), (X(105), Y(255))], 2.8, RED))
    s.append(L(X(65), yb, X(65), Y(127.5), 1.3, BLUE, '6 5') + L(x0, Y(127.5), X(65), Y(127.5), 1.3, BLUE, '6 5'))
    s.append(f'<circle cx="{X(65)}" cy="{Y(127.5):.1f}" r="6" fill="{BLUE}"/>' + T(X(65) + 14, Y(127.5) + 22, '65 → 127.5, stored 128', 'dim', 'start', BLUE))
    s.append(f'<circle cx="{X(30)}" cy="{Y(0)}" r="6" stroke="{RED}" stroke-width="2.2"/>' + T(X(30), Y(0) - 18, '30 → 0 (clipped)', 'dim', 'middle', RED))
    s.append(f'<circle cx="{X(90)}" cy="{Y(255):.1f}" r="5" fill="{RED}"/>' + T(X(90) + 10, Y(255) + 26, '90 → 255', 'dim', 'start', RED))
    # the narrow input histogram under the axis
    for i, hgt in enumerate([4, 9, 15, 22, 26, 24, 18, 11, 6, 3]):
        xx = X(40 + i * 5)
        s.append(f'<rect x="{xx:.1f}" y="{yb - hgt * 2:.1f}" width="{5 * kx - 2:.1f}" height="{hgt * 2}" stroke="{FAINT}" stroke-width="1.2"/>')
    nts = notes(['out = (DN − 40) ÷ 50 × 255 = 5.1 (DN − 40)',
                 'DN 65 → 5.1 × 25 = 127.5, stored as <span class="r">128</span>'])
    return spec('ce-survey-u6-L3', 'Reading &amp;<br>Processing<br>Images', 'What does DN 65 become after a stretch?',
                'Stretch 40–90 to 0–255:<br>DN 65 → <span class="hl">128</span>', s, nts, 'CONTRAST STRETCH', 'Image interpretation and processing')


# ---------------------------------------------------------------- u7-L1: 200 m buffer, streets without a main
def u7L1():
    R = 200.0
    streets = [('Gandhi Rd', 0, True), ('Market St', 80, False), ('Temple St', 150, True), ('Lake Rd', 190, False), ('Mill St', 240, False), ('School Ln', 320, False)]
    inside = [(n, d) for n, d, m in streets if d < R and not m]
    lens = [2 * math.sqrt(R * R - d * d) for _, d in inside]
    area = math.pi * R * R
    assert [n for n, _ in inside] == ['Market St', 'Lake Rd'] and abs(sum(lens) - 491.5) < 0.05 and abs(area - 125664) < 1
    k, cx, cy = 0.6, 940, 370
    side = {0: 0, 80: -1, 150: 1, 190: -1, 240: 1, 320: -1}
    s = [f'<circle cx="{cx}" cy="{cy}" r="{R * k:.1f}" stroke="{BLUE}" stroke-width="2.4" stroke-dasharray="10 6"/>']
    for nm, d, main in streets:
        y = cy + side[d] * d * k
        s.append(L(700, y, 1170, y, 2.2 if d < R else 1.6, INK if d < R else FAINT))
        if d < R and not main:
            half = math.sqrt(R * R - d * d) * k
            s.append(L(cx - half, y, cx + half, y, 5, RED))
        pass
        s.append(T(702, y - 8, f'{nm} · {d} m' + (' · main' if main else ''), 'dim', 'start', RED if (d < R and not main) else (INK if d < R else FAINT)))
    s.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/>' + T(cx + 12, cy + 24, 'station', 'dim'))
    s.append(T(cx + R * k * 0.72, cy + R * k * 0.72 + 30, 'R = 200 m', 'dim', 'start', BLUE))
    nts = notes([f'Market St 2√(200² − 80²) = {lens[0]:.1f} m',
                 f'Lake Rd {lens[1]:.1f} m: pipe ≈ <span class="r">{sum(lens):.0f} m</span>'])
    return spec('ce-survey-u7-L1', 'GIS: Parts<br>&amp; Data', 'Which streets inside 200 m need pipe?',
                f'Inside 200 m, no main:<br>about <span class="hl">{sum(lens):.0f} m</span> of pipe', s, nts, 'BUFFER QUERY', 'GIS definition, parts and data')


# ---------------------------------------------------------------- u7-L2: elevation raster, cells at or above 35 m
def u7L2():
    Z = [[22, 25, 31, 34], [24, 29, 35, 38], [27, 33, 41, 45]]
    cell = 20
    high = sum(1 for r_ in Z for v in r_ if v >= 35)
    assert high == 4 and high * cell * cell == 1600 and 12 * cell * cell == 4800
    sp, x0, y0 = 100, 720, 195
    s = []
    for i, row in enumerate(Z):
        for j, v in enumerate(row):
            x, y = x0 + j * sp, y0 + i * sp
            hi = v >= 35
            s.append(f'<rect x="{x}" y="{y}" width="{sp}" height="{sp}" stroke-width="{2.4 if hi else 1.8}" stroke="{RED if hi else INK}"/>')
            if hi:
                s.append(f'<g stroke="{RED}" stroke-width="1" opacity=".45">{h(x, y, sp, sp, 9)}</g>')
            s.append(T(x + sp / 2, y + sp / 2 + 10, str(v), 'lab', 'middle', RED if hi else INK, ' style="font-size:30px"'))
    s.append(civil.dim_h(x0, x0 + sp, y0 + 3 * sp + 36, '20 m', y0 + 3 * sp + 6))
    s.append(T(x0 + 4 * sp + 16, y0 + 1.5 * sp + sp + 20, '≥ 35 m', 'lab', 'start', RED))
    s.append(T(x0, y0 - 16, 'elevation raster, m: 3 rows × 4 columns', 'lab2'))
    nts = notes(['cell 20 × 20 = 400 m²; grid 4 800 m²',
                 f'{high} cells ≥ 35 m: {high} × 400 = <span class="r">1 600 m²</span>'])
    return spec('ce-survey-u7-L2', 'Raster,<br>Vector &amp;<br>Data Input', 'How much ground is above 35 m?',
                f'{high} cells at or above 35 m:<br><span class="hl">1 600 m²</span> of high ground', s, nts, 'RASTER CELLS', 'Raster, vector and data input')


# ---------------------------------------------------------------- u7-L3: UTM zone of a point at 80° E, 13° N
def u7L3():
    lon, lat = 80.0, 13.0
    zone = math.floor((lon + 180) / 6) + 1
    w, e = -180 + 6 * (zone - 1), -180 + 6 * zone
    cm = w + 3
    km = 111.3 * math.cos(rad(lat)) * (cm - lon)
    east = round((500000 - 0.9996 * round(km, 1) * 1000) / 100) * 100
    assert zone == 44 and cm == 81 and abs(km - 108.4) < 0.05 and east == 391600
    x0, k = 700, 60
    X = lambda lo: x0 + (lo - 77) * k
    Y = lambda la: 480 - (la - 8) * 25
    s = [f'<rect x="{X(w):.1f}" y="{Y(20):.1f}" width="{(e - w) * k}" height="{Y(8) - Y(20):.1f}" stroke-width="2.4"/>']
    s.append(f'<g stroke="{BLUE}" stroke-width="1" opacity=".35">{h(X(w), Y(20), (e - w) * k, Y(8) - Y(20), 14)}</g>')
    for lo in range(77, 85):
        s.append(L(X(lo), Y(20) - 6, X(lo), Y(8) + 6, 2.2 if lo in (w, e) else 1, INK if lo in (w, e) else FAINT, None if lo in (w, e) else '4 5'))
        s.append(T(X(lo), Y(8) + 28, f'{lo}°', 'dim', 'middle'))
    s.append(L(X(cm), Y(20) - 14, X(cm), Y(8) + 6, 3, RED))
    s.append(T(X(cm), Y(20) - 22, f'central meridian {cm}° E', 'lab2', 'middle', RED))
    s.append(T(X(cm) + 10, Y(9.2), 'E 500 000', 'dim', 'start', RED))
    for la in (10, 13, 16, 19):
        s.append(T(X(77) - 8, Y(la) + 5, f'{la}°N', 'dim', 'end'))
    px, py = X(lon), Y(lat)
    s.append(L(X(77), py, X(84) + 20, py, 1, FAINT, '3 5'))
    s.append(f'<circle cx="{px}" cy="{py}" r="8" fill="{BLUE}"/>' + T(px - 12, py - 16, '80° E, 13° N', 'lab', 'end', BLUE))
    s.append(civil.dim_h(px, X(cm), py + 40, f'{km:.1f} km', py + 10))
    s.append(T(px - 12, py + 74, f'E ≈ {east:,.0f}'.replace(',', ' '), 'dim', 'end', BLUE))
    s.append(T((X(w) + X(e)) / 2 + 60, Y(18.4), f'zone {zone}', 'lab', 'middle'))
    s.append(T(X(w) + 6, Y(8) - 10, f'{w}° E', 'dim', 'start') + T(X(e) - 6, Y(8) - 10, f'{e}° E', 'dim', 'end'))
    nts = notes([f'floor((80 + 180) ÷ 6) + 1 = <span class="r">{zone}</span>, CM {cm}° E',
                 f'1° × 111.3 × cos 13° = {km:.1f} km west',
                 f'E ≈ <span class="b">{east:,.0f} m</span>'.replace(',', ' ')])
    return spec('ce-survey-u7-L3', 'Map<br>Projections<br>&amp; UTM', 'Which UTM zone holds 80° E?',
                f'80° E falls in<br><span class="hl">zone {zone}</span>, CM {cm}° E', s, nts, 'UTM ZONE', 'Map projections and spatial analysis')


def specs():
    return [u1L1(), u1L2(), u1L3(), u2L1(), u2L2(), u2L3(), u3L1(), u3L2(), u3L3(), u4L1(), u4L2(), u4L3(), u4L4(),
            u5L1(), u5L2(), u5L3(), u6L1(), u6L2(), u6L3(), u7L1(), u7L2(), u7L3()]
