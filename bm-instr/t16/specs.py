"""t16 thumbnails for Biomedical Instrumentation (bm-instr), biomed look (glass and leaf, t16_looks.py).
One spec per lesson, each drawn from that lesson's own book worked example (books/bme/bm-instr/bm-instr-u<N>.html).
Every number on a plot, label or calc box is computed here from the example's givens.
Build: python3 t16_split.py build specs.py <out dir>   (T16_TOOL = folder holding t16_split.py, if not beside this file)"""
import math, os, random, sys

_here = os.path.dirname(os.path.abspath(__file__))
for _p in (os.environ.get('T16_TOOL', ''), os.path.join(_here, '..', 'tool'), _here):
    if _p and os.path.exists(os.path.join(_p, 't16_looks.py')) and _p not in sys.path:
        sys.path.insert(0, _p)
from t16_looks import biomed as BM, arrowhead

N, G, LEAF_D = BM.NAVY, BM.GOLD, BM.LEAF_D
TEAL, RED, GREEN = '#2F6E8E', '#B5473A', '#3E7A3A'
SUBJECT = 'BIOMEDICAL INSTRUMENTATION'
CSS = ('.calc.g{background:rgba(255,255,255,.24);border:1.4px solid rgba(255,255,255,.85);border-radius:14px;padding:9px 14px}'
       '.calc .s{font:600 13px IBM Plex Sans;letter-spacing:.12em;text-transform:uppercase;color:#1F5C7C}')


def m(v):
    """number text with a true minus sign"""
    return str(v).replace('-', '−')


def f(v, nd=2):
    return m(f'{v:.{nd}f}')


def sp(n):
    """12000 -> '12 000'"""
    return f'{n:,.0f}'.replace(',', ' ')


def sub(t, size=11):
    return f'<tspan baseline-shift="sub" font-size="{size}">{t}</tspan>'


def sup(t, size=11):
    return f'<tspan baseline-shift="super" font-size="{size}">{t}</tspan>'


def T(x, y, s, cls='ax', anchor='start', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}" {extra}>{s}</text>'


def ln(x1, y1, x2, y2, col=N, w=1.4, dash='', op=1):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}"{d}/>'


def poly(pts, col=G, w=3.6, glow=True, fill='none', op=1):
    p = ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)
    s = f'<polyline points="{p}" stroke="#FFE9A8" stroke-width="{w * 2.5:.1f}" stroke-opacity=".55" filter="url(#glow)"/>' if glow else ''
    return s + f'<polyline points="{p}" stroke="{col}" stroke-width="{w}" fill="{fill}" stroke-opacity="{op}"/>'


def dbl(x1, y1, x2, y2, col=N, w=1.6, s=8):
    """a dimension line with an arrowhead at each end"""
    d = 'r' if x2 > x1 + 1 else 'l' if x2 < x1 - 1 else 'd' if y2 > y1 else 'u'
    back = {'r': 'l', 'l': 'r', 'u': 'd', 'd': 'u'}[d]
    return ln(x1, y1, x2, y2, col, w) + arrowhead(x2, y2, d, col, s) + arrowhead(x1, y1, back, col, s)


def dot(x, y, r=11, col=N):
    return BM.bubble(x, y, r) + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{col}"/>'


def calc(left, top, width, lines, align='left', glass=True):
    body = ''.join(f'<div>{l}</div>' for l in lines)
    return f'<div class="calc{" g" if glass else ""}" style="left:{left}px;top:{top}px;width:{width}px;text-align:{align}">{body}</div>'


def tag(left=698, top=72):
    return f'<div class="bk" style="left:{left}px;top:{top}px">Book example</div>'


def deco(*bs):
    """small decorative glass droplets [(x, y, r, beads)]"""
    return ''.join(BM.bubble(x, y, r, b, i) for i, (x, y, r, b) in enumerate(bs))


class Plot:
    """a plot: origin (x0, y0) bottom left, (x1, y1) top right in pixels; data ranges xr, yr; optional log axes"""

    def __init__(s, x0, y0, x1, y1, xr, yr, logx=False, logy=False):
        s.x0, s.y0, s.x1, s.y1, s.xr, s.yr, s.lx, s.ly = x0, y0, x1, y1, xr, yr, logx, logy

    def X(s, v):
        a, b = s.xr
        t = (math.log10(v) - math.log10(a)) / (math.log10(b) - math.log10(a)) if s.lx else (v - a) / (b - a)
        return s.x0 + t * (s.x1 - s.x0)

    def Y(s, v):
        a, b = s.yr
        t = (math.log10(v) - math.log10(a)) / (math.log10(b) - math.log10(a)) if s.ly else (v - a) / (b - a)
        return s.y0 - t * (s.y0 - s.y1)

    def axes(s, xt=(), yt=(), xlab='', ylab='', xfmt=None, yfmt=None, xlab_dy=-10):
        x0, y0, x1, y1 = s.x0, s.y0, s.x1, s.y1
        o = [f'<g stroke="{N}" stroke-width="2"><path d="M{x0} {y1 - 14} V{y0} H{x1 + 14}"/></g>',
             f'<path d="M{x0 - 5} {y1 - 6} L{x0} {y1 - 16} L{x0 + 5} {y1 - 6}" stroke="{N}" stroke-width="2"/>',
             f'<path d="M{x1 + 6} {y0 - 5} L{x1 + 16} {y0} L{x1 + 6} {y0 + 5}" stroke="{N}" stroke-width="2"/>']
        for v in xt:
            x = s.X(v)
            o.append(ln(x, y0, x, y0 + 5, N, 1.4) + T(x, y0 + 19, (xfmt or m)(v), 'ax', 'middle'))
        for v in yt:
            y = s.Y(v)
            o.append(ln(x0 - 5, y, x0, y, N, 1.4) + T(x0 - 8, y + 5, (yfmt or m)(v), 'ax', 'end'))
        if xlab:
            o.append(T(x1 + 10, y0 + xlab_dy, xlab, 'axl', 'end'))
        if ylab:
            o.append(T(x0 + 10, y1 - 4, ylab, 'axl'))
        return ''.join(o)

    def curve(s, fn, a, b, n=120, **kw):
        return poly([(s.X(a + (b - a) * i / n), s.Y(fn(a + (b - a) * i / n))) for i in range(n + 1)], **kw)

    def guide(s, xv, yv, col=N, xaxis=True, yaxis=True):
        x, y = s.X(xv), s.Y(yv)
        o = ''
        if xaxis:
            o += ln(x, s.y0, x, y, col, 1.2, '3 4')
        if yaxis:
            o += ln(s.x0, y, x, y, col, 1.2, '3 4')
        return o


PANEL = BM.glass_panel(680, 58, 440, 334)


def art():
    """the look's background, with the glucose ring moved right so the long subject badge does not cover it"""
    old = f'<g stroke-opacity=".8" stroke-width="1.3">{BM.formula_glucose(560, 120)}</g>'
    a = BM.background()
    assert old in a
    return a.replace(old, f'<g stroke-opacity=".8" stroke-width="1.3">{BM.formula_glucose(612, 112)}</g>')


def spec(key, title, hook, take, drawing, boxes, page_title, css=''):
    return dict(key=key, dept='biomed', subject=SUBJECT, title=title, question=hook, takeaway=take, art=art(),
                drawing=BM.scene(drawing), boxes=boxes, page_title=page_title + ': Biomedical Instrumentation', css=CSS + css)


# ====================================================================== u1-L1 action potential
def u1_l1():
    rest, thr, peak = -70, -55, 30
    dep, amp = thr - rest, peak - rest                       # 15, 100 mV
    p = Plot(752, 352, 1080, 130, (0, 10), (-90, 45))

    def v(t):                                                # rest, slow rise to threshold, spike, fall back to rest
        if t < 2: return rest
        if t < 3.2: return rest + (thr - rest) * ((t - 2) / 1.2) ** 2
        if t < 4.0: return thr + (peak - thr) * math.sin((t - 3.2) / .8 * math.pi / 2)
        if t < 6.2: return peak + (rest - peak) * (1 - math.cos((t - 4) / 2.2 * math.pi)) / 2
        return rest
    s = [PANEL, p.axes((), (rest, thr, 0, peak), 'time', 'membrane voltage, mV', yfmt=lambda x: m(f'{x:+d}' if x > 0 else x))]
    s.append(ln(p.x0, p.Y(0), p.x1, p.Y(0), N, 1, '2 5', .5))
    s.append(p.guide(9.4, thr, TEAL, xaxis=False) + T(p.X(9.4), p.Y(thr) - 8, 'threshold', 'lab2', 'end'))
    s.append(p.curve(v, 0, 10, 300))
    s.append(dbl(p.X(1.6), p.Y(rest), p.X(1.6), p.Y(thr), TEAL) + T(p.X(1.6) + 10, p.Y(-62.5) + 12, f'{dep} mV', 'lab2'))
    s.append(p.guide(3.95, peak, N, xaxis=False))
    s.append(dbl(p.X(6.9), p.Y(rest), p.X(6.9), p.Y(peak), N) + T(p.X(6.9) + 10, p.Y(-20), f'{amp} mV', 'lab') + T(p.X(6.9) + 10, p.Y(-20) + 18, 'spike', 'ax'))
    s.append(dot(p.X(4.0), p.Y(peak)) + dot(p.X(3.2), p.Y(thr), 9))
    # the neuron
    cx, cy = 790, 540
    for a in (200, 235, 160, 130):
        x2, y2 = cx + 92 * math.cos(math.radians(a)), cy + 92 * math.sin(math.radians(a))
        s.append(f'<path d="M{cx:.0f} {cy:.0f} Q{(cx + x2) / 2 + 8:.0f} {(cy + y2) / 2 - 10:.0f} {x2:.0f} {y2:.0f}" stroke="#fff" stroke-width="5" stroke-opacity=".8"/>')
    s.append(f'<path d="M{cx + 40} {cy} C900 {cy - 30} 960 {cy + 40} 1120 {cy + 10}" stroke="#fff" stroke-width="7" stroke-opacity=".8"/>')
    s.append(BM.bubble(cx, cy, 48, 5, 7))
    s.append(BM.wlabel(cx - 20, cy + 42, [(cx - 60, cy + 90)], cx - 110, cy + 106, 'neuron'))
    boxes = tag() + calc(906, 590, 236, [f'(−55) − (−70) = <b>{dep} mV</b>', f'(+30) − (−70) = <b>{amp} mV</b>'])
    s.append(deco((1160, 300, 22, 5), (668, 230, 14, 2), (1180, 470, 12, 0)))
    return spec('bm-instr-u1-L1', 'Action<br>Potential', 'How big is one nerve spike?',
                'Rest to peak is a<br><span class="hl">100 mV</span> swing', ''.join(s), boxes, 'Action Potential')


# ====================================================================== u1-L2 ECG strip
def u1_l2():
    speed, cal, rr_mm, qrs_mm = 25, 10, 18, 2.0
    rr_s, hr, qrs_s = rr_mm / speed, 60 / (rr_mm / speed), qrs_mm / speed
    px = 8.2                                                  # pixels per mm of paper
    x0, yb = 706, 300                                         # strip origin, baseline
    W, H = 49, 26                                             # strip size in mm
    top = yb - 18 * px
    s = [PANEL, f'<rect x="{x0}" y="{top:.0f}" width="{W * px:.0f}" height="{H * px:.0f}" fill="rgba(255,236,236,.35)" stroke="none"/>']
    for k in range(W + 1):
        s.append(ln(x0 + k * px, top, x0 + k * px, top + H * px, '#C9665E', 1.1 if k % 5 == 0 else .5, '', .55 if k % 5 == 0 else .3))
    for k in range(H + 1):
        s.append(ln(x0, top + k * px, x0 + W * px, top + k * px, '#C9665E', 1.1 if k % 5 == 0 else .5, '', .55 if k % 5 == 0 else .3))

    def ecg(xmm):
        v = 0
        for r in (14, 14 + rr_mm, 14 + 2 * rr_mm):
            d = xmm - r
            v += .15 * math.exp(-((d + 4.2) / .9) ** 2) - .12 * math.exp(-((d + .55) / .22) ** 2) + 1.25 * math.exp(-(d / .28) ** 2) \
                - .3 * math.exp(-((d - .6) / .25) ** 2) + .3 * math.exp(-((d - 6.5) / 1.3) ** 2)
        return v
    pts = [(x0 + 6.5 * px, yb), (x0 + 6.5 * px, yb - cal * px), (x0 + 8.5 * px, yb - cal * px), (x0 + 8.5 * px, yb)]
    pts += [(x0 + xm * px, yb - ecg(xm) * cal * px) for xm in [8.5 + i * .05 for i in range(int((W - 9) / .05))]]
    s.append(poly(pts, N, 2.6, glow=False))
    s.append(T(x0 + 7.5 * px, yb - cal * px - 8, '1 mV = 10 mm', 'ax', 'middle'))
    r1, r2 = x0 + 14 * px, x0 + (14 + rr_mm) * px
    yd = yb + 4.5 * px
    s.append(ln(r1, yb - 13 * px, r1, yd + 4, TEAL, 1.2, '3 4') + ln(r2, yb - 13 * px, r2, yd + 4, TEAL, 1.2, '3 4'))
    s.append(dbl(r1, yd, r2, yd, TEAL) + T((r1 + r2) / 2, yd - 7, f'RR = {rr_mm} mm', 'lab2', 'middle'))
    q1, q2 = r2 - qrs_mm / 2 * px, r2 + qrs_mm / 2 * px
    s.append(T(r2 + 14, yb - 14 * px, f'QRS {qrs_mm:.1f} mm', 'lab', 'start'))
    s.append(f'<path d="M{q1:.1f} {yb - 12.6 * px:.1f} H{q2:.1f}" stroke="{N}" stroke-width="2"/>' + ln(q1, yb - 13.2 * px, q1, yb - 12 * px, N, 2) + ln(q2, yb - 13.2 * px, q2, yb - 12 * px, N, 2))
    s.append(T(x0 + W * px - 4, top + H * px - 8, f'paper {speed} mm/s →', 'lab2', 'end'))
    # paper roll below the panel
    s.append(f'<rect x="700" y="420" width="190" height="96" rx="12" fill="rgba(255,255,255,.18)" stroke="rgba(255,255,255,.85)" stroke-width="1.4"/>'
             f'<ellipse cx="740" cy="468" rx="22" ry="38" fill="url(#gb)" stroke="#fff" stroke-width="1.2"/>'
             f'<path d="M762 440 H880 V496 H762" fill="rgba(255,236,236,.45)" stroke="#fff" stroke-width="1.2"/>')
    s.append(poly([(766 + i * 2, 470 - 22 * math.exp(-(((766 + i * 2 - 800) % 44 - 20) / 2.2) ** 2)) for i in range(57)], N, 1.8, glow=False))
    s.append(BM.wlabel(820, 516, [(820, 552)], 700, 572, 'ECG paper, 25 mm/s'))
    boxes = tag() + calc(910, 420, 230, [f'RR = {rr_mm} ÷ {speed} = <b>{rr_s:.2f} s</b>', f'HR = 60 ÷ {rr_s:.2f} = <b>{hr:.1f} bpm</b>',
                                          f'QRS = {qrs_mm:.1f} ÷ {speed} = <b>{qrs_s * 1000:.0f} ms</b>'])
    s.append(deco((1170, 260, 20, 4), (1100, 640, 14, 2), (668, 420, 10, 0)))
    return spec('bm-instr-u1-L2', 'Reading<br>the ECG', 'How fast is this heart beating?',
                '18 mm at 25 mm/s gives<br><span class="hl">83.3 bpm</span>', ''.join(s), boxes, 'Reading the ECG')


# ====================================================================== u1-L3 nerve conduction velocity
def u1_l3():
    d, td, tp = 200, 2, 6
    dt = tp - td
    v = d / dt
    p = Plot(752, 352, 1080, 130, (0, 10), (0, 2.4))

    def cmap(t, on):
        x = t - on
        return 0 if x < 0 else .55 * math.sin(x / 2.2 * 2 * math.pi) * math.exp(-x / 1.6) * 1.6
    s = [PANEL, p.axes(range(0, 11, 2), (), 'time, ms', 'response at the muscle')]
    for lvl, on, name in ((1.45, td, 'distal stimulus'), (.55, tp, 'proximal stimulus')):
        s.append(ln(p.X(0), p.Y(lvl), p.X(0), p.Y(lvl) - 14, N, 2))
        s.append(p.curve(lambda t: lvl + cmap(t, on), 0, 10, 200))
        s.append(T(p.X(.25), p.Y(lvl) - 18, name, 'ax'))
        s.append(ln(p.X(on), p.Y(lvl) + 4, p.X(on), p.y0, TEAL, 1.2, '3 4'))
        s.append(dot(p.X(on), p.Y(lvl), 8))
    s.append(dbl(p.X(td), p.Y(.18), p.X(tp), p.Y(.18), N) + T(p.X(4), p.Y(.18) - 8, f'Δt = {dt} ms', 'lab', 'middle'))
    # the nerve, two stimulation sites, the muscle
    y = 530
    s.append(f'<path d="M690 {y} C800 {y - 12} 900 {y + 14} 1010 {y}" stroke="#FFE9A8" stroke-width="9" stroke-opacity=".5" filter="url(#glow)"/>'
             f'<path d="M690 {y} C800 {y - 12} 900 {y + 14} 1010 {y}" stroke="{G}" stroke-width="4"/>')
    s.append(f'<ellipse cx="1070" cy="{y}" rx="66" ry="40" fill="url(#en)" stroke="#3E6B2E" stroke-width="1.4"/>')
    s.append(BM.wlabel(1090, y + 30, [(1110, y + 70)], 1110, y + 86, 'muscle', 'middle'))
    for x, lab in ((760, 'proximal'), (960, 'distal')):
        s.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{N}" stroke-width="2"/>' + T(x, y - 22, lab, 'wl', 'middle'))
    s.append(dbl(760, y + 44, 960, y + 44, '#fff') + T(860, y + 68, f'd = {d} mm', 'wl', 'middle'))
    boxes = tag() + calc(700, 618, 300, [f'v = {d} mm ÷ {dt} ms = <b>{v:.0f} m/s</b>'])
    s.append(deco((1160, 300, 22, 5), (1180, 450, 12, 0), (668, 236, 14, 2)))
    return spec('bm-instr-u1-L3', 'Nerve<br>Conduction', 'How fast does a nerve carry a signal?',
                '200 mm in 4 ms is<br><span class="hl">50 m/s</span>', ''.join(s), boxes, 'Nerve Conduction')


# ====================================================================== u1-L4 evoked potential averaging
def u1_l4():
    sig, noise, target = 1, 2, 10
    snr1 = sig / noise
    rootn = target / snr1
    n = rootn ** 2
    p = Plot(752, 352, 1080, 130, (0, 500), (0, 12))
    s = [PANEL, p.axes(range(0, 501, 100), (0, 5, 10), 'trials N', 'SNR after averaging')]
    s.append(p.curve(lambda x: snr1 * math.sqrt(x), 0, 500, 200))
    s.append(p.guide(n, target))
    s.append(dot(p.X(n), p.Y(target)) + T(p.X(n) - 14, p.Y(target) - 16, f'N = {n:.0f}, SNR = {target}', 'lab', 'end'))
    s.append(dot(p.X(1), p.Y(snr1), 7) + T(p.X(1) + 16, p.Y(snr1) - 8, f'one trial: {snr1}', 'lab2'))
    s.append(T(p.X(330), p.Y(6), 'SNR = 0.5 × √N', 'lab2'))
    # single sweep vs averaged
    rnd = random.Random(4)

    def ep(t):
        return math.exp(-((t - .5) / .08) ** 2)
    cl = lambda x: max(-4.5, min(4.5, x))
    one = [(700 + i * 1.9, 476 - 11 * cl(ep(i / 120) * sig + rnd.gauss(0, noise))) for i in range(121)]
    avg = [(940 + i * 1.9, 476 - 11 * (ep(i / 120) * sig + rnd.gauss(0, noise / rootn))) for i in range(121)]
    for x, lab, pts in ((690, '1 trial: 1 µV in 2 µV of noise', one), (930, f'{n:.0f} trials averaged', avg)):
        s.append(f'<rect x="{x}" y="414" width="250" height="112" rx="14" fill="rgba(255,255,255,.18)" stroke="rgba(255,255,255,.85)" stroke-width="1.3"/>')
        s.append(poly(pts, N, 1.6, glow=False) if x == 690 else poly(pts, G, 3))
    s.append(T(700, 546, '1 trial: 1 µV under 2 µV noise', 'wl') + T(940, 546, f'{n:.0f} trials averaged', 'wl'))
    boxes = tag() + calc(700, 584, 400, [f'0.5 × √N = {target}  →  √N = <b>{rootn:.0f}</b>  →  N = <b>{n:.0f}</b>'])
    s.append(deco((1160, 300, 22, 5), (1200, 470, 12, 0)))
    return spec('bm-instr-u1-L4', 'Evoked<br>Potentials', 'How many sweeps reveal a 1 µV wave?',
                'Average <span class="hl">400 trials</span><br>to lift SNR to 10', ''.join(s), boxes, 'Evoked Potentials')


# ====================================================================== u2-L1 cuff deflation and Korotkoff sounds
def u2_l1():
    p0, rate, S, M, D = 160, 3, 128, 100, 82
    t_s, t_d = (p0 - S) / rate, (p0 - D) / rate
    pp = S - D
    mapp = D + pp / 3
    cuff, arm = 12, 28
    p = Plot(752, 352, 1080, 130, (0, 40), (60, 170))
    s = [PANEL, p.axes(range(0, 41, 10), (D, M, S, p0), 'time, s', 'cuff pressure, mmHg')]
    s.append(p.curve(lambda t: p0 - rate * t, 0, 33, 60))
    for k in range(17):                                       # Korotkoff sounds between first sound and silence
        t = t_s + (t_d - t_s) * k / 16
        h = 16 if t < (p0 - M) / rate else 9
        s.append(ln(p.X(t), p.Y(p0 - rate * t) + 10, p.X(t), p.Y(p0 - rate * t) + 10 + h, TEAL, 2))
    s.append(p.guide(t_s, S) + p.guide(t_d, D) + p.guide((p0 - M) / rate, M, TEAL, xaxis=False))
    s.append(dot(p.X(t_s), p.Y(S)) + T(p.X(t_s) + 14, p.Y(S) - 12, f'first sound: systolic {S}', 'lab'))
    s.append(T(p.X((p0 - M) / rate) + 12, p.Y(M) - 10, 'muffled', 'lab2'))
    s.append(dot(p.X(t_d), p.Y(D)) + T(p.X(t_d) + 14, p.Y(D) - 30, 'sounds stop:', 'lab2') + T(p.X(t_d) + 14, p.Y(D) - 12, f'diastolic {D}', 'lab'))
    s.append(T(p.X(t_s), p.y0 + 36, f'{t_s:.1f} s', 'lab2', 'middle') + T(p.X(t_d), p.y0 + 36, f'{t_d:.0f} s', 'lab2', 'middle'))
    # arm, cuff and gauge
    s.append('<path d="M690 520 Q820 500 960 512 L960 572 Q820 584 690 566Z" fill="rgba(255,255,255,.22)" stroke="#fff" stroke-width="1.4"/>')
    s.append(f'<rect x="760" y="498" width="110" height="88" rx="12" fill="{N}" fill-opacity=".75" stroke="#fff" stroke-width="1.4"/>')
    s.append(T(815, 548, f'{cuff} cm', 'wl', 'middle'))
    s.append('<path d="M815 586 C815 630 900 640 940 628" stroke="#fff" stroke-width="3"/>')
    s.append(f'<circle cx="980" cy="612" r="40" fill="url(#gb)" stroke="#fff" stroke-width="1.6"/>')
    a = math.radians(-220 + 260 * S / 300)
    s.append(ln(980, 612, 980 + 30 * math.cos(a), 612 + 30 * math.sin(a), N, 3) + f'<circle cx="980" cy="612" r="4" fill="{N}"/>')
    s.append(T(700, 478, f'cuff {cuff} cm ÷ arm {arm} cm = {cuff / arm:.2f}', 'wl'))
    boxes = tag() + calc(1032, 440, 206, [f'PP = {S} − {D} = <b>{pp}</b>', f'MAP = {D} + {pp}/3', f'= <b>{mapp:.1f} mmHg</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u2-L1', 'Blood<br>Pressure', 'Which sound marks the diastolic?',
                'First sound <span class="hl">128</span>, silence<br>at <span class="hl">82</span> mmHg', ''.join(s), boxes, 'Blood Pressure')


# ====================================================================== u2-L2 phonocardiogram and ECG
def u2_l2():
    s1, s2, rr = .05, .35, .80
    sys_ = s2 - s1
    hr, dia = 60 / rr, rr - sys_
    lo, hi, murmur = 25, 400, 600
    r0 = .08
    p = Plot(752, 352, 1080, 150, (0, 1.0), (0, 2.2))

    def ecg(t):
        v = 0
        for r in (r0, r0 + rr):
            d = t - r
            v += 1.0 * math.exp(-(d / .012) ** 2) - .18 * math.exp(-((d - .025) / .01) ** 2) + .22 * math.exp(-((d - .26) / .045) ** 2) \
                + .1 * math.exp(-((d + .14) / .03) ** 2)
        return v

    def pcg(t):
        v = 0
        for c, w, a in ((r0 + s1 + .05, .03, .5), (r0 + s2 + .04, .022, .42), (r0 + rr + s1 + .05, .03, .5)):
            v += a * math.exp(-((t - c) / w) ** 2) * math.sin((t - c) * 2 * math.pi * 40)
        return v
    s = [PANEL, p.axes((0, .2, .4, .6, .8, 1.0), (), 'time, s', '', xfmt=lambda x: f'{x:.1f}')]
    s.append(p.curve(lambda t: 1.55 + .55 * ecg(t), 0, 1.0, 400, col=N, w=2.2, glow=False) + T(p.X(.6), p.Y(1.55) - 12, 'ECG lead II', 'ax', 'middle'))
    s.append(p.curve(lambda t: .7 + pcg(t), 0, 1.0, 600, w=2.4) + T(p.X(.7), p.Y(.7) - 10, 'PCG', 'ax', 'middle'))
    for t, lab in ((r0 + s1, 'S1'), (r0 + s2, 'S2')):
        s.append(ln(p.X(t), p.Y(1.5), p.X(t), p.Y(.2), TEAL, 1.2, '3 4') + T(p.X(t) + 4, p.Y(1.05), lab, 'lab2'))
    s.append(ln(p.X(r0 + rr), p.Y(2.1), p.X(r0 + rr), p.Y(.2), TEAL, 1.2, '3 4'))
    s.append(dbl(p.X(r0 + s1), p.Y(.22), p.X(r0 + s2), p.Y(.22), N) + T(p.X(r0 + (s1 + s2) / 2), p.Y(.22) - 7, f'systole {sys_:.2f} s', 'lab', 'middle'))
    s.append(dbl(p.X(r0 + s2), p.Y(.22), p.X(r0 + rr), p.Y(.22), TEAL) + T(p.X(r0 + (s2 + rr) / 2), p.Y(.22) - 7, f'diastole {dia:.2f} s', 'lab2', 'middle'))
    s.append(dbl(p.X(r0), p.Y(2.12), p.X(r0 + rr), p.Y(2.12), N, 1.3) + T(p.X(r0 + rr / 2), p.Y(2.12) - 6, f'RR {rr:.2f} s', 'ax', 'middle'))
    # filter band, log frequency axis
    f_ = Plot(700, 560, 1000, 470, (10, 1000), (0, 1), logx=True)
    s.append(f'<rect x="{f_.X(lo):.0f}" y="476" width="{f_.X(hi) - f_.X(lo):.0f}" height="84" rx="10" fill="rgba(255,255,255,.28)" stroke="#fff" stroke-width="1.4"/>')
    s.append(ln(700, 560, 1010, 560, '#fff', 1.6))
    for fr in (10, 25, 100, 400, 1000):
        s.append(ln(f_.X(fr), 560, f_.X(fr), 566, '#fff', 1.4) + T(f_.X(fr), 584, str(fr), 'wl', 'middle'))
    s.append(T((f_.X(lo) + f_.X(hi)) / 2, 524, f'PCG filter {lo}–{hi} Hz', 'lab', 'middle'))
    xm = f_.X(murmur)
    s.append(f'<circle cx="{xm:.0f}" cy="520" r="15" fill="rgba(181,71,58,.25)" stroke="{RED}" stroke-width="2"/>'
             f'<path d="M{xm - 9:.0f} 511 L{xm + 9:.0f} 529 M{xm + 9:.0f} 511 L{xm - 9:.0f} 529" stroke="{RED}" stroke-width="2.4"/>')
    s.append(T(xm, 490, f'{murmur} Hz', 'wl', 'middle') + T(1010, 606, 'frequency, Hz', 'wl', 'end'))
    boxes = tag() + calc(1030, 440, 210, [f'HR = 60 ÷ {rr:.2f}', f'= <b>{hr:.0f} bpm</b>', f'{murmur} Hz: above {hi} Hz', '<b>filtered out</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u2-L2', 'Heart<br>Sounds', 'How long does systole last?',
                'S1 to S2 is <span class="hl">0.30 s</span>;<br>diastole <span class="hl">0.50 s</span>', ''.join(s), boxes, 'Heart Sounds')


# ====================================================================== u2-L3 spirogram FEV1/FVC
def u2_l3():
    cases = (('healthy', 4.0, 3.2, G), ('asthma', 3.0, 1.2, TEAL))
    cut = .70
    p = Plot(752, 352, 1080, 130, (0, 6), (0, 4.6))
    s = [PANEL, p.axes(range(0, 7), (0, 1, 2, 3, 4), 'time, s', 'volume breathed out, L')]
    s.append(ln(p.X(1), p.y0, p.X(1), p.Y(4.4), N, 1.2, '3 4') + T(p.X(1) + 6, p.Y(4.35), '1 s', 'ax'))
    for name, fvc, fev1, col in cases:
        tau = -1 / math.log(1 - fev1 / fvc)                  # curve passes through (1 s, FEV1) and levels at FVC
        s.append(p.curve(lambda t: fvc * (1 - math.exp(-t / tau)), 0, 6, 200, col=col, glow=col == G))
        s.append(dot(p.X(1), p.Y(fev1), 9) + T(p.X(1) + 14, p.Y(fev1) + 24, f'FEV1 {fev1}', 'lab' if col == G else 'lab2'))
        s.append(T(p.X(6), p.Y(fvc) - 10, f'{name}: FVC {fvc}', 'lab' if col == G else 'lab2', 'end'))
    # ratio bars against the 0.70 cut-off
    base, h = 610, 150
    for k, (name, fvc, fev1, col) in enumerate(cases):
        r = fev1 / fvc
        x = 712 + k * 100
        s.append(f'<rect x="{x}" y="{base - h}" width="64" height="{h}" rx="10" fill="rgba(255,255,255,.16)" stroke="#fff" stroke-width="1.3"/>'
                 f'<rect x="{x + 6}" y="{base - h * r:.0f}" width="52" height="{h * r - 6:.0f}" rx="7" fill="{"url(#gy)" if col == G else "url(#lq)"}"/>')
        s.append(T(x + 32, base - h * r - 10, f'{r:.2f}', 'wl', 'middle') + T(x + 32, base + 22, name, 'wl', 'middle'))
    yc = base - h * cut
    s.append(ln(700, yc, 884, yc, RED, 2, '6 5') + T(890, yc + 5, f'{cut:.2f} cut-off', 'wl'))
    boxes = tag() + calc(1010, 470, 226, [f'3.2 ÷ 4.0 = <b>{3.2 / 4.0:.2f}</b>', f'1.2 ÷ 3.0 = <b>{1.2 / 3.0:.2f}</b>', f'{1.2 / 3.0:.2f} &lt; {cut:.2f}: obstructive'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u2-L3', 'Lung<br>Function', "Is this patient's airway blocked?",
                'FEV1/FVC of <span class="hl">0.40</span><br>means <span class="hl">obstruction</span>', ''.join(s), boxes, 'Lung Function')


# ====================================================================== u2-L4 pulse oximetry ratio of ratios
def u2_l4():
    red_dc, red_ac, ir_dc, ir_ac = 100, 2, 110, 4
    rr, ri = red_ac / red_dc, ir_ac / ir_dc
    R = round(rr / ri, 2)
    spo2 = 110 - 25 * R
    p = Plot(752, 352, 1080, 130, (0, 1.6), (70, 102))
    s = [PANEL, p.axes((0, .4, .8, 1.2, 1.6), (70, 80, 90, 100), 'ratio R', 'SpO₂, %', xfmt=lambda x: f'{x:.1f}')]
    s.append(p.curve(lambda r: 110 - 25 * r, .32, 1.5, 40))
    s.append(p.guide(R, spo2) + dot(p.X(R), p.Y(spo2)) + T(p.X(R) + 16, p.Y(spo2) + 22, f'R = {R:.2f} → {spo2:.0f} %', 'lab'))
    s.append(T(p.X(1.55), p.Y(74) - 6, 'SpO₂ ≈ 110 − 25R', 'lab2', 'end'))
    # finger probe with red and infrared LEDs
    s.append('<path d="M690 548 Q700 520 760 520 H1010 Q1040 520 1040 548 Q1040 576 1010 576 H760 Q700 576 690 548Z" fill="rgba(255,226,214,.45)" stroke="#fff" stroke-width="1.4"/>')
    s.append(f'<rect x="830" y="486" width="140" height="30" rx="8" fill="{N}" fill-opacity=".8"/><rect x="830" y="580" width="140" height="30" rx="8" fill="{N}" fill-opacity=".8"/>')
    s.append(f'<circle cx="868" cy="501" r="8" fill="#E0574A"/><circle cx="932" cy="501" r="8" fill="#B7A9D9"/><rect x="886" y="588" width="28" height="14" rx="3" fill="#E6F2F8"/>')
    s.append('<g stroke-width="2" stroke-dasharray="4 4"><path d="M868 510 V586" stroke="#E0574A"/><path d="M932 510 V586" stroke="#8E7CC3"/></g>')
    s.append(T(868, 476, 'red', 'wl', 'middle') + T(932, 476, 'infrared', 'wl', 'middle') + T(900, 634, 'photodiode', 'wl', 'middle'))
    boxes = tag() + calc(1050, 420, 190, [f'red {red_ac}/{red_dc} = {rr:.3f}', f'IR {ir_ac}/{ir_dc} = {ri:.4f}', f'R = <b>{R:.2f}</b>', f'SpO₂ ≈ <b>{spo2:.0f} %</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2), (720, 640, 10, 0)))
    return spec('bm-instr-u2-L4', 'Pulse<br>Oximetry', 'How does a finger clip read oxygen?',
                'Ratio <span class="hl">R = 0.55</span><br>reads about <span class="hl">96 %</span>', ''.join(s), boxes, 'Pulse Oximetry')


# ====================================================================== u3-L1 Beer–Lambert calibration
def u3_l1():
    c_std, a_std, a_smp, l = .20, .30, .45, 1.00
    eps = a_std / (c_std * 1e-3 * l)
    c_smp = a_smp / (eps * l) * 1e3
    T_std = 10 ** -a_std
    p = Plot(752, 352, 1080, 130, (0, .4), (0, .6))
    s = [PANEL, p.axes((0, .1, .2, .3, .4), (0, .15, .30, .45, .6), 'c, mmol/L', 'absorbance A', xfmt=lambda x: f'{x:.1f}', yfmt=lambda y: f'{y:.2f}')]
    s.append(p.curve(lambda c: eps * c * 1e-3 * l, 0, .4, 10))
    s.append(p.guide(c_std, a_std) + dot(p.X(c_std), p.Y(a_std)) + T(p.X(c_std) + 14, p.Y(a_std) + 22, 'standard', 'lab2'))
    s.append(p.guide(c_smp, a_smp) + dot(p.X(c_smp), p.Y(a_smp)) + T(p.X(c_smp) - 14, p.Y(a_smp) - 14, f'sample: {c_smp:.2f} mmol/L', 'lab', 'end'))
    # cuvette in the beam
    y = 540
    s.append(f'<path d="M690 {y} H860" stroke="#FFE9A8" stroke-width="16" stroke-opacity=".7" filter="url(#glow)"/><path d="M690 {y} H860" stroke="{G}" stroke-width="7"/>')
    s.append(f'<path d="M950 {y} H1100" stroke="#FFE9A8" stroke-width="10" stroke-opacity=".5" filter="url(#glow)"/><path d="M950 {y} H1100" stroke="{G}" stroke-width="3.5"/>')
    s.append(arrowhead(1112, y, 'r', G, 14))
    s.append(f'<rect x="866" y="{y - 70}" width="78" height="128" rx="6" fill="rgba(255,255,255,.2)" stroke="#fff" stroke-width="1.8"/>'
             f'<rect x="872" y="{y - 40}" width="66" height="92" rx="3" fill="url(#lq)"/>')
    s.append(dbl(866, y + 80, 944, y + 80, '#fff') + T(905, y + 104, f'l = {l:.2f} cm', 'wl', 'middle'))
    s.append(T(700, y - 20, 'I₀', 'wl') + T(1050, y - 20, 'I', 'wl'))
    boxes = tag() + calc(990, 584, 150, [f'T = <b>{T_std * 100:.0f} %</b>'], 'center') + \
        calc(976, 400, 272, [f'ε = 0.30 ÷ (2.0×10⁻⁴ × 1.00)', f'= <b>{eps:.0f}</b> L mol⁻¹ cm⁻¹', f'c = 0.45 ÷ {eps:.0f} = <b>{c_smp:.2f} mmol/L</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u3-L1', 'Measuring<br>with Light', 'How does light measure concentration?',
                'A = εcl: absorbance <span class="hl">0.45</span><br>is <span class="hl">0.30 mmol/L</span>', ''.join(s), boxes, 'Measuring with Light')


# ====================================================================== u3-L2 Coulter counter
def u3_l2():
    vol, d_rbc, n_rbc, d_wbc, n_wbc = .50, 50000, 48000, 500, 7000
    rbc = n_rbc / vol * d_rbc * 1000
    wbc = n_wbc / vol * d_wbc * 1000
    p = Plot(752, 352, 1080, 140, (0, 10), (0, 1.1))
    rnd = random.Random(9)
    peaks = [(.6 + k * .62 + rnd.uniform(-.12, .12), rnd.choice((.62, .7, .78, .85, .9)) if k % 4 else .22) for k in range(15)]

    def v(t):
        return sum(a * math.exp(-((t - c) / .07) ** 2) for c, a in peaks)
    thr = .45
    s = [PANEL, p.axes((), (), 'time', 'aperture pulse height')]
    s.append(ln(p.x0, p.Y(thr), p.x1, p.Y(thr), RED, 1.8, '7 5'))
    s.append(p.curve(v, 0, 10, 600, w=2.8))
    for c, a in peaks:
        if a > thr:
            s.append(f'<circle cx="{p.X(c):.1f}" cy="{p.Y(a) - 12:.1f}" r="4" fill="{N}"/>')
    s.append(T(p.X(.2), p.Y(1.02), '● counted', 'lab') + f'<rect x="{p.x1 - 150}" y="{p.Y(thr) + 6:.0f}" width="150" height="22" rx="6" fill="rgba(255,255,255,.75)"/>' + T(p.x1 - 75, p.Y(thr) + 22, 'red cell threshold', 'lab2', 'middle'))
    # two chambers and the aperture
    s.append('<rect x="690" y="420" width="200" height="160" rx="16" fill="url(#bw)" stroke="#fff" stroke-width="1.4"/>'
             '<rect x="920" y="420" width="150" height="160" rx="16" fill="url(#bw)" stroke="#fff" stroke-width="1.4"/>')
    s.append(f'<rect x="890" y="420" width="30" height="92" fill="{N}" fill-opacity=".55"/><rect x="890" y="538" width="30" height="42" fill="{N}" fill-opacity=".55"/>')
    for x, y in ((760, 470), (800, 550), (840, 500), (868, 526), (730, 545)):
        s.append(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="8" fill="#D9695B" stroke="#fff" stroke-width="1"/>')
    s.append(f'<ellipse cx="905" cy="525" rx="10" ry="7" fill="#D9695B" stroke="#fff" stroke-width="1"/>' + arrowhead(950, 525, 'r', '#fff', 12) + ln(925, 525, 942, 525, '#fff', 2))
    s.append(f'<rect x="712" y="432" width="10" height="44" fill="{G}"/><rect x="1040" y="432" width="10" height="44" fill="{G}"/>')
    s.append(BM.wlabel(905, 538, [(905, 560), (950, 560)], 956, 566, 'aperture'))
    s.append(T(1080, 470, f'{vol:.2f} mL', 'wl') + T(1080, 490, 'metered', 'wl'))
    boxes = tag() + calc(700, 596, 440, [f'{sp(n_rbc)} ÷ {vol:.2f} × {sp(d_rbc)} × 1000', f'= <b>{rbc / 1e12:.1f} × 10¹² /L</b> red cells'], 'center')
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u3-L2', 'Coulter<br>Counter', 'How does a machine count blood cells?',
                '48 000 pulses mean<br><span class="hl">4.8 × 10¹² /L</span>', ''.join(s), boxes, 'Coulter Counter')


# ====================================================================== u3-L3 serum protein electrophoresis
def u3_l3():
    tp = 70
    fr = (('albumin', 60, .12, 1.0), ('α₁', 4, .36, .55), ('α₂', 9, .5, .6), ('β', 12, .66, .62), ('γ', 15, .86, 1.5))
    alb, gam = .60 * tp, .15 * tp
    p = Plot(752, 352, 1080, 150, (0, 1), (0, 1.3))
    w0 = .035

    def scan(x):
        return sum(pct / 60 * .95 / wd * math.exp(-((x - c) / (w0 * wd)) ** 2) for _, pct, c, wd in fr)
    s = [PANEL, p.axes((), (), 'anode (+)  ←  position  →  cathode (−)', 'densitometer scan', xlab_dy=30)]
    s.append(p.curve(scan, 0, 1, 400))
    for name, pct, c, wd in fr:
        h = scan(c)
        s.append(T(p.X(c), p.Y(h) - 12, f'{name} {pct} %', 'lab' if name in ('albumin', 'γ') else 'ax', 'middle'))
    # cellulose acetate strip
    s.append('<rect x="700" y="452" width="420" height="70" rx="8" fill="rgba(255,255,255,.3)" stroke="#fff" stroke-width="1.4"/>')
    for name, pct, c, wd in fr:
        x = 712 + c * 396
        s.append(f'<rect x="{x - 8 * wd:.0f}" y="460" width="{16 * wd:.0f}" height="54" rx="4" fill="{N}" fill-opacity="{.15 + pct / 70:.2f}"/>')
    s.append(T(694, 494, '+', 'wl', 'end', 'style="font-size:22px"') + T(1126, 494, '−', 'wl', 'start', 'style="font-size:22px"'))
    s.append(T(700, 546, 'cellulose acetate, pH 8.6', 'wl'))
    boxes = tag() + calc(700, 572, 410, [f'albumin 0.60 × {tp} = <b>{alb:.0f} g/L</b>   γ 0.15 × {tp} = <b>{gam:.1f} g/L</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2), (1180, 470, 12, 0)))
    return spec('bm-instr-u3-L3', 'Electro-<br>phoresis', 'How much albumin is in this serum?',
                '60 % of 70 g/L is<br><span class="hl">42 g/L</span> albumin', ''.join(s), boxes, 'Electrophoresis')


# ====================================================================== u3-L4 centrifuge RCF
def u3_l4():
    r, n1, n2 = 10, 4000, 8000
    rcf = lambda n: 1.118e-5 * r * n ** 2
    p = Plot(752, 352, 1080, 130, (0, 9000), (0, 8000))
    s = [PANEL, p.axes(range(0, 9001, 2000), (0, 2000, 4000, 6000, 8000), 'rpm', 'RCF, × g', yfmt=sp, xfmt=sp)]
    s.append(p.curve(rcf, 0, 8600, 120))
    for n in (n1, n2):
        s.append(p.guide(n, rcf(n)) + dot(p.X(n), p.Y(rcf(n))))
    s.append(T(p.X(n1) - 12, p.Y(rcf(n1)) - 16, f'{rcf(n1):.1f} g', 'lab', 'end') + T(p.X(n2) - 16, p.Y(rcf(n2)) + 6, f'{rcf(n2):.1f} g', 'lab', 'end'))
    s.append(T(p.X(4200), p.Y(5200), '× 4', 'lab2', 'middle', 'style="font-size:22px"'))
    # rotor seen from above, one tube at r = 10 cm
    cx, cy, R = 830, 540, 98
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#bw)" stroke="#fff" stroke-width="1.6"/><circle cx="{cx}" cy="{cy}" r="14" fill="{N}"/>')
    for k in range(6):
        a = math.radians(60 * k - 90)
        s.append(f'<circle cx="{cx + 70 * math.cos(a):.1f}" cy="{cy + 70 * math.sin(a):.1f}" r="16" fill="rgba(16,40,58,.18)" stroke="#fff" stroke-width="1"/>')
    s.append(f'<circle cx="{cx + 70:.1f}" cy="{cy:.1f}" r="16" fill="url(#gy)" stroke="#fff" stroke-width="1.4"/>')
    s.append(dbl(cx + 14, cy, cx + 54, cy, '#fff', 1.6, 6) + T(cx + 30, cy - 12, 'r', 'wl', 'middle'))
    s.append(f'<path d="M{cx - 70} {cy - R - 14} A{R + 14} {R + 14} 0 0 1 {cx + 70} {cy - R - 14}" stroke="#fff" stroke-width="2"/>' + arrowhead(cx + 76, cy - R - 8, 'd', '#fff', 10))
    s.append(T(cx, cy + R + 28, f'tube at r = {r} cm', 'wl', 'middle'))
    boxes = tag() + calc(970, 440, 266, [f'RCF = 1.118×10⁻⁵ × r × rpm²', f'{sp(n1)} rpm: <b>{rcf(n1):.1f} × g</b>', f'{sp(n2)} rpm: <b>{rcf(n2):.1f} × g</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u3-L4', 'Centrifuge<br>Force', 'Double the rpm, how much more force?',
                'Twice the rpm gives<br><span class="hl">four times</span> the g', ''.join(s), boxes, 'Centrifuge Force')


# ====================================================================== u4-L1 standard addition with a glucose electrode
def u4_l1():
    v0, i0, vs, cs, i1, dil = 5.00, 4.0, .100, 100, 7.0, 5
    spike = vs * cs                                           # µmol
    ratio = i1 / i0
    c = spike / (ratio * (v0 + vs) - v0)                      # mmol/L in the cell
    k = i0 / c
    orig = dil * c
    p = Plot(752, 352, 1080, 140, (0, 10), (0, 8))
    s = [PANEL, p.axes((), (0, 2, 4, 6, 8), 'time', 'current, µA')]
    s.append(poly([(p.X(0), p.Y(i0)), (p.X(4.6), p.Y(i0)), (p.X(5.4), p.Y(i1)), (p.X(10), p.Y(i1))]))
    s.append(p.guide(2.5, i0, N, xaxis=False) + p.guide(7.5, i1, N, xaxis=False))
    s.append(T(p.X(2.5), p.Y(i0) - 14, f'sample: {i0:.1f} µA', 'lab', 'middle') + T(p.X(7.5), p.Y(i1) - 14, f'after spike: {i1:.1f} µA', 'lab', 'middle'))
    s.append(ln(p.X(5), p.y0, p.X(5), p.Y(7.8), TEAL, 1.2, '3 4') + T(p.X(5) + 6, p.Y(1.2), f'+{vs:.3f} mL of {cs} mmol/L', 'lab2'))
    by = 540
    s.append(BM.bowl(700, 1000, by, 110, beads=16, enzymes=((800, by + 64, 10), (900, by + 58, 170)), seed=3))
    s.append(f'<rect x="842" y="{by - 96}" width="14" height="150" rx="5" fill="{N}" fill-opacity=".85"/>' + T(860, by - 102, 'electrode', 'wl', 'middle'))
    s.append(f'<path d="M780 {by - 110} L792 {by - 30} L798 {by - 30} L810 {by - 110}Z" fill="rgba(255,255,255,.4)" stroke="#fff" stroke-width="1.4"/><circle cx="795" cy="{by - 14}" r="5" fill="url(#gy)"/>')
    s.append(T(760, by - 118, 'spike', 'wl', 'end'))
    s.append(BM.wlabel(960, by + 40, [(1010, by + 80)], 1016, by + 86, f'cell, {v0:.2f} mL'))
    boxes = tag() + calc(1010, 410, 226, [f'cell: <b>{c:.2f} mmol/L</b>', f'× {dil} = <b>{orig:.2f} mmol/L</b>', f'= <b>{orig * 18:.0f} mg/dL</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u4-L1', 'Glucose<br>Biosensor', 'How much glucose is in the serum?',
                '4.0 to 7.0 µA after a spike:<br><span class="hl">12.74 mmol/L</span>', ''.join(s), boxes, 'Glucose Biosensor')


# ====================================================================== u4-L2 insulin correction dose and the unit mix-up
def u4_l2():
    bg, target, isf, carbs, ratio = 212, 120, 50, 40, 10
    mmol = bg / 18
    corr = (bg - target) / isf
    t_m, isf_m = target / 18, isf / 18
    wrong = (bg - t_m) / isf_m
    p = Plot(800, 352, 1080, 140, (0, 3), (0, 80))
    s = [PANEL, p.axes((), (0, 20, 40, 60, 80), '', 'correction dose, units')]
    for k, (val, lab, col) in enumerate(((corr, 'correct', 'url(#gy)'), (wrong, '212 put into the mmol/L sum', 'url(#en)'))):
        x = p.X(.6 + k * 1.4)
        h = p.y0 - p.Y(val)
        s.append(f'<rect x="{x - 40:.0f}" y="{p.Y(val):.1f}" width="80" height="{h:.1f}" rx="6" fill="{col if k == 0 else "rgba(181,71,58,.75)"}" stroke="#fff" stroke-width="1.2"/>')
        s.append(T(x, p.Y(val) - 10, f'{val:.2f} units' if k == 0 else f'{val:.1f} units', 'lab', 'middle'))
        s.append(T(x, p.y0 + 20, lab, 'ax', 'middle'))
    s.append(T(p.X(1.3), p.Y(40), f'× {wrong / corr:.0f}', 'lab2', 'middle', 'style="font-size:26px"'))
    # the meter
    s.append(f'<rect x="720" y="420" width="150" height="230" rx="34" fill="rgba(255,255,255,.22)" stroke="#fff" stroke-width="1.8"/>'
             f'<rect x="740" y="446" width="110" height="80" rx="10" fill="{N}" fill-opacity=".85"/>'
             f'<text x="795" y="490" class="lab" text-anchor="middle" style="fill:#FFE9A8;font-size:30px">{bg}</text><text x="795" y="514" class="ax" text-anchor="middle" style="fill:#fff">mg/dL</text>'
             f'<circle cx="795" cy="570" r="20" fill="url(#gb)" stroke="#fff" stroke-width="1.2"/><rect x="782" y="650" width="26" height="6" fill="#fff" opacity="0"/>')
    s.append(f'<rect x="783" y="620" width="24" height="30" rx="3" fill="#E6F2F8" stroke="#fff"/>')
    boxes = tag() + calc(900, 420, 330, [f'{bg} mg/dL ÷ 18 = <b>{mmol:.1f} mmol/L</b>', f'({bg} − {target}) ÷ {isf} = <b>{corr:.2f} units</b>',
                                          f'mix-up: ({bg} − {t_m:.2f}) ÷ {isf_m:.2f}', f'= <b>{wrong:.1f} units</b>, a dangerous overdose'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u4-L2', 'mg/dL or<br>mmol/L?', "What if the meter's unit is misread?",
                'Mixing units turns 1.84<br>into <span class="hl">73.9 units</span>', ''.join(s), boxes, 'Glucose Units')


# ====================================================================== u4-L3 quantum-dot FRET
def u4_l3():
    r0, rb, ru = 5.0, 4.0, 8.0
    E = lambda r: 1 / (1 + (r / r0) ** 6)
    eb, eu = E(rb), E(ru)
    p = Plot(752, 352, 1080, 130, (0, 10), (0, 1.05))
    s = [PANEL, p.axes(range(0, 11, 2), (0, .5, 1), 'distance r, nm', 'transfer efficiency E', yfmt=lambda y: f'{y:g}', xlab_dy=36)]
    s.append(p.curve(E, .5, 10, 200))
    s.append(p.guide(r0, .5, TEAL) + T(p.X(r0) + 8, p.Y(.5) + 20, 'R₀ = 5.0 nm', 'lab2'))
    s.append(p.guide(rb, eb) + dot(p.X(rb), p.Y(eb)) + T(p.X(rb) + 16, p.Y(eb) - 10, f'bound: {eb:.2f}', 'lab'))
    s.append(p.guide(ru, eu) + dot(p.X(ru), p.Y(eu)) + T(p.X(ru), p.Y(eu) - 20, f'unbound: {eu:.3f}', 'lab', 'middle'))
    # quantum dot with its acceptor, bound and unbound
    for k, (r, e, lab) in enumerate(((rb, eb, 'bound'), (ru, eu, 'target gone'))):
        y = 476 + k * 116
        x = 726
        s.append(f'<circle cx="{x}" cy="{y}" r="26" fill="#FFE9A8" opacity="{.25 + .5 * (1 - e):.2f}" filter="url(#glow)"/>' + BM.bubble(x, y, 24, 4, k + 2))
        xa = x + r * 33
        s.append(f'<circle cx="{xa}" cy="{y}" r="14" fill="url(#en)" stroke="#3E6B2E" stroke-width="1.2"/>')
        s.append(dbl(x + 24, y + 30, xa - 14, y + 30, '#fff', 1.4, 6) + T((x + xa) / 2, y + 52, f'{r:.1f} nm', 'wl', 'middle'))
        s.append(T(xa + 24, y + 6, f'{lab}: E = {e * 100:.1f} %' if k else f'{lab}: E = {e * 100:.0f} %', 'wl'))
    s.append(T(700, 432, 'quantum dot', 'wl') + T(870, 432, 'acceptor dye', 'wl'))
    boxes = tag() + calc(1010, 420, 200, [f'{eb:.3f} ÷ {eu:.4f} ≈ <b>{eb / eu:.0f}</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u4-L3', 'Quantum<br>Dots', 'Why does 4 nm matter so much?',
                'Bound <span class="hl">79 %</span>, unbound 5.6 %:<br>about <span class="hl">14 times</span>', ''.join(s), boxes, 'Quantum Dots')


# ====================================================================== u5-L1 defibrillator energy
def u5_l1():
    C, V, r_in, r_chest = 32e-6, 5000, 10, 50
    E = .5 * C * V ** 2
    Q = C * V
    frac = r_chest / (r_chest + r_in)
    e_chest, e_in = frac * E, E - frac * E
    p = Plot(780, 352, 1080, 140, (0, 3), (0, 450))
    s = [PANEL, p.axes((), (0, 100, 200, 300, 400), '', 'energy, J')]
    for k, (val, lab, col) in enumerate(((E, 'stored', 'url(#gy)'), (e_chest, 'into the chest', 'url(#lq)'), (e_in, 'heats the machine', 'rgba(16,40,58,.45)'))):
        x = p.X(.5 + k)
        s.append(f'<rect x="{x - 38:.0f}" y="{p.Y(val):.1f}" width="76" height="{p.y0 - p.Y(val):.1f}" rx="6" fill="{col}" stroke="#fff" stroke-width="1.2"/>')
        s.append(T(x, p.Y(val) - 10, f'{val:.0f} J', 'lab', 'middle') + T(x, p.y0 + 20, lab, 'ax', 'middle'))
    # circuit: capacitor, inductor with internal resistance, paddles on the chest
    y = 470
    s.append(f'<g stroke="#fff" stroke-width="2.4"><path d="M700 {y} H730 M742 {y} H790"/><path d="M730 {y - 24} V{y + 24} M742 {y - 24} V{y + 24}"/>'
             f'<path d="M790 {y} q10 -18 20 0 q10 -18 20 0 q10 -18 20 0 q10 -18 20 0 H900"/><path d="M700 {y} V{y + 130} H760 M900 {y} V{y + 30}"/></g>')
    s.append(T(736, y - 34, '32 µF, 5000 V', 'wl', 'middle') + T(830, y - 26, f'{r_in} Ω inside', 'wl', 'middle'))
    s.append(f'<path d="M880 {y + 30} H920 V{y + 52} H880Z" fill="{N}"/><path d="M760 {y + 120} H800 V{y + 142} H760Z" fill="{N}"/>')
    s.append(f'<path d="M790 {y + 70} Q840 {y + 26} 940 {y + 60} Q1000 {y + 120} 940 {y + 190} Q850 {y + 210} 790 {y + 160} Q760 {y + 120} 790 {y + 70}Z" fill="rgba(255,226,214,.35)" stroke="#fff" stroke-width="1.4"/>')
    s.append(T(870, y + 128, f'chest {r_chest} Ω', 'wl', 'middle'))
    boxes = tag() + calc(1000, 420, 236, ['E = ½ × 32 µF × 5000²', f'= <b>{E:.0f} J</b>, Q = {Q:.2f} C', f'{r_chest}/({r_chest}+{r_in}) × {E:.0f} = <b>{e_chest:.0f} J</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u5-L1', 'Defib<br>Energy', 'How much of 400 J reaches the chest?',
                '400 J stored, about<br><span class="hl">333 J</span> reach the chest', ''.join(s), boxes, 'Defibrillator Energy')


# ====================================================================== u5-L2 TENS pulse train
def u5_l2():
    I, tw, fr, side = 20e-3, 200e-6, 100, 5
    q = I * tw
    duty = tw * fr
    iav = I * duty
    dens = q / (side * side)
    p = Plot(752, 352, 1080, 150, (0, 30), (0, 24))
    s = [PANEL, p.axes((0, 10, 20, 30), (0, 10, 20), 'time, ms', 'current, mA')]
    pts = [(p.X(0), p.y0)]
    for t0 in (2, 12, 22):
        pts += [(p.X(t0), p.y0), (p.X(t0), p.Y(20)), (p.X(t0 + tw * 1e3), p.Y(20)), (p.X(t0 + tw * 1e3), p.y0)]
    pts.append((p.X(30), p.y0))
    s.append(poly(pts, w=3))
    s.append(ln(p.x0, p.Y(iav * 1e3), p.X(30), p.Y(iav * 1e3), TEAL, 2, '6 4') + T(p.X(17), p.Y(iav * 1e3) - 8, f'average {iav * 1e3:.1f} mA', 'lab2', 'middle'))
    s.append(dbl(p.X(2), p.Y(22.5), p.X(12), p.Y(22.5), N, 1.3) + T(p.X(7), p.Y(22.5) - 6, f'{1e3 / fr:.0f} ms ({fr} Hz)', 'ax', 'middle'))
    # zoom of one pulse
    zx, zy = 900, 170
    s.append(f'<rect x="{zx}" y="{zy}" width="150" height="110" rx="10" fill="rgba(255,255,255,.35)" stroke="#fff" stroke-width="1.2"/>'
             f'<rect x="{zx + 40}" y="{zy + 26}" width="70" height="62" fill="url(#gy)" stroke="{N}" stroke-width="1.6"/>')
    s.append(T(zx + 75, zy + 63, f'{q * 1e6:.0f} µC', 'lab', 'middle') + T(zx + 75, zy + 104, '200 µs', 'ax', 'middle') + T(zx + 36, zy + 30, '20 mA', 'ax', 'end'))
    s.append(ln(p.X(22.2), p.Y(20), zx, zy + 26, N, 1, '2 4'))
    # electrodes on the forearm
    s.append('<path d="M690 520 Q840 490 1000 506 L1000 590 Q840 600 690 580Z" fill="rgba(255,226,214,.35)" stroke="#fff" stroke-width="1.4"/>')
    for x in (760, 880):
        s.append(f'<rect x="{x}" y="515" width="64" height="64" rx="6" fill="rgba(255,255,255,.5)" stroke="#fff" stroke-width="1.6"/>')
        s.append(f'<path d="M{x + 32} 515 C{x + 32} 470 {x + 80} 450 {x + 140} 440" stroke="#fff" stroke-width="2"/>')
    s.append(dbl(760, 600, 824, 600, '#fff', 1.4, 6) + T(792, 622, f'{side} cm', 'wl', 'middle'))
    s.append(T(1000, 640, f'{side} cm × {side} cm pads', 'wl', 'end'))
    boxes = tag() + calc(1000, 420, 240, [f'Q = 20 mA × 200 µs = <b>{q * 1e6:.0f} µC</b>', f'duty {duty * 100:.0f} %, avg <b>{iav * 1e3:.1f} mA</b>', f'{dens * 1e6:.2f} µC/cm² per pulse'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u5-L2', 'TENS<br>Pulses', 'How much charge is in a TENS pulse?',
                '<span class="hl">4 µC</span> a pulse, only<br><span class="hl">0.4 mA</span> on average', ''.join(s), boxes, 'TENS Pulses')


# ====================================================================== u5-L3 ellipsoidal reflector
def u5_l3():
    a, b, vw = 150, 90, 1500
    c = math.sqrt(a * a - b * b)
    path = 2 * a
    t_ref, t_dir = path / 1000 / vw * 1e3, 2 * c / 1000 / vw * 1e3
    k = 1.2                                                  # px per mm
    cx, cy = 900, 236
    X = lambda x: cx + x * k
    Y = lambda y: cy - y * k
    s = [PANEL]
    s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{a * k}" ry="{b * k}" stroke="{N}" stroke-width="1.2" stroke-dasharray="5 5"/>')
    refl = ' '.join(f'{X(a * math.cos(math.radians(t))):.1f},{Y(b * math.sin(math.radians(t))):.1f}' for t in range(100, 261, 4))
    s.append(f'<polyline points="{refl}" stroke="#fff" stroke-width="7" stroke-opacity=".9"/><polyline points="{refl}" stroke="{N}" stroke-width="2.6"/>')
    f1, f2 = (X(-c), Y(0)), (X(c), Y(0))
    for t in (120, 150, 200, 235):
        px_, py_ = X(a * math.cos(math.radians(t))), Y(b * math.sin(math.radians(t)))
        s.append(poly([f1, (px_, py_), f2], G, 1.8, glow=False, op=.9))
    s.append(f'<circle cx="{f1[0]:.1f}" cy="{f1[1]:.1f}" r="7" fill="#FFE9A8" filter="url(#glow)"/><circle cx="{f1[0]:.1f}" cy="{f1[1]:.1f}" r="4" fill="{G}"/>')
    s.append(f'<circle cx="{f2[0]:.1f}" cy="{f2[1]:.1f}" r="9" fill="#C87F3A" stroke="#fff" stroke-width="1.4"/>')
    s.append(T(f1[0], f1[1] + 26, 'F₁ spark', 'lab', 'middle') + T(f2[0], f2[1] + 28, 'F₂ stone', 'lab', 'middle'))
    s.append(dbl(f1[0], Y(-b) - 12, f2[0], Y(-b) - 12, TEAL) + T(cx, Y(-b) - 18, f'2c = {2 * c:.0f} mm', 'lab2', 'middle'))
    s.append(T(1104, 112, f'a = {a} mm, b = {b} mm', 'ax', 'end'))
    # timing bars
    tb = Plot(760, 600, 1060, 440, (0, .25), (0, 1))
    s.append(ln(tb.x0, tb.y0, tb.x1 + 10, tb.y0, '#fff', 1.6))
    for t in (0, .05, .1, .15, .2, .25):
        s.append(ln(tb.X(t), tb.y0, tb.X(t), tb.y0 + 6, '#fff', 1.4) + T(tb.X(t), tb.y0 + 24, f'{t:.2f}', 'wl', 'middle'))
    s.append(T(tb.x1 + 10, tb.y0 + 46, 'arrival time, ms', 'wl', 'end'))
    for kk, (t, lab, col) in enumerate(((t_ref, f'every reflected ray, {path:.0f} mm', 'url(#gy)'), (t_dir, f'direct wave, {2 * c:.0f} mm, unfocused', 'rgba(255,255,255,.45)'))):
        y = 470 + kk * 62
        s.append(f'<rect x="{tb.x0}" y="{y}" width="{tb.X(t) - tb.x0:.1f}" height="32" rx="8" fill="{col}" stroke="#fff" stroke-width="1.2"/>')
        s.append(T(tb.x0 + 10, y - 8, lab, 'wl') + T(tb.X(t) + 8, y + 22, f'{t:.2f} ms', 'wl'))
    boxes = tag() + calc(1080, 440, 160, [f'c = √(150² − 90²)', f'= <b>{c:.0f} mm</b>', f'2a = <b>{path:.0f} mm</b>'])
    s.append(deco((1180, 300, 18, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u5-L3', 'Shock Wave<br>Focus', 'How do shock waves meet at the stone?',
                'Every reflected path is<br><span class="hl">300 mm</span>, so all arrive at <span class="hl">0.2 ms</span>', ''.join(s), boxes, 'Shock Wave Focus',
                css='h1{font-size:84px}')


# ====================================================================== u6-L1 hearing level to sound pressure
def u6_l1():
    p0, L, retspl = 20e-6, 60, 7
    p_ins = p0 * 10 ** (L / 20)
    p_sup = p0 * 10 ** ((L + retspl) / 20)
    p = Plot(800, 352, 1080, 130, (0, 80), (1e-5, 1), logy=True)
    lab = {1e-5: '10 µPa', 1e-4: '100 µPa', 1e-3: '1 mPa', 1e-2: '10 mPa', 1e-1: '100 mPa', 1: '1 Pa'}
    s = [PANEL, p.axes(range(0, 81, 20), (1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1), 'level, dB', 'sound pressure (log scale)', yfmt=lambda v: lab[v])]
    s.append(p.curve(lambda d: p0 * 10 ** (d / 20), 0, 80, 40))
    s.append(dot(p.X(0), p.Y(p0), 8) + T(p.X(0) + 14, p.Y(p0) + 4, '0 dB = 20 µPa', 'lab2'))
    s.append(p.guide(L, p_ins) + dot(p.X(L), p.Y(p_ins)) + T(p.X(L) - 14, p.Y(p_ins) + 20, f'{L} dB: {p_ins * 1e3:.0f} mPa', 'lab', 'end'))
    s.append(p.guide(L + retspl, p_sup) + dot(p.X(L + retspl), p.Y(p_sup), 9) + T(p.X(L + retspl) - 16, p.Y(p_sup) - 14, f'{L + retspl} dB: {p_sup * 1e3:.1f} mPa', 'lab', 'end'))
    # the two earphones
    s.append(f'<path d="M730 600 V520 Q730 470 780 470 H790" stroke="#fff" stroke-width="3"/><rect x="788" y="452" width="40" height="36" rx="10" fill="url(#gb)" stroke="#fff" stroke-width="1.4"/>'
             f'<path d="M828 470 H860" stroke="#fff" stroke-width="6"/><ellipse cx="866" cy="470" rx="8" ry="12" fill="url(#gy)"/>')
    s.append(T(800, 520, 'insert earphone', 'wl', 'middle') + T(800, 542, f'{L} dB HL → {p_ins * 1e3:.0f} mPa', 'wl', 'middle'))
    s.append(f'<path d="M940 540 Q1000 440 1060 540" stroke="#fff" stroke-width="5"/><ellipse cx="940" cy="560" rx="24" ry="34" fill="url(#gb)" stroke="#fff" stroke-width="1.6"/>'
             f'<ellipse cx="1060" cy="560" rx="24" ry="34" fill="url(#gb)" stroke="#fff" stroke-width="1.6"/>')
    s.append(T(1000, 622, 'supra-aural, +7 dB', 'wl', 'middle') + T(1000, 644, f'{p_sup * 1e3:.1f} mPa', 'wl', 'middle'))
    boxes = tag() + calc(700, 590, 262, [f'20 µPa × 10<sup>{L}/20</sup>', f'= 20 µPa × 1000 = <b>{p_ins * 1e3:.0f} mPa</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2), (1180, 450, 12, 0)))
    return spec('bm-instr-u6-L1', 'Hearing<br>Level', 'How loud is 60 dB HL really?',
                '60 dB HL is <span class="hl">1000 times</span><br>the 20 µPa reference', ''.join(s), boxes, 'Hearing Level')


# ====================================================================== u6-L2 macro- and micro-shock currents
def u6_l2():
    V, r_dry, r_wet, v_cat, r_cat = 230, 10e3, 1e3, .1, 500
    i_dry, i_wet, i_cat = V / r_dry, V / r_wet, v_cat / r_cat
    p = Plot(752, 352, 1080, 150, (1e-6, 1), (0, 3.6), logx=True)
    lab = {1e-6: '1 µA', 1e-5: '10 µA', 1e-4: '100 µA', 1e-3: '1 mA', 1e-2: '10 mA', 1e-1: '100 mA', 1: '1 A'}
    s = [PANEL, p.axes((1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1), (), 'body current (log scale)', '', xfmt=lambda v: lab[v], xlab_dy=36)]
    for v_, name, yl, anc in ((1e-5, '10 µA CF', 3.45, 'start'), (1e-4, '≈100 µA via heart', 3.1, 'start'), (1e-1, '100 mA fibrillation', 3.45, 'end')):
        s.append(ln(p.X(v_), p.y0, p.X(v_), p.Y(3.55), RED, 1.6, '6 4') + T(p.X(v_) + (4 if anc == 'start' else -4), p.Y(yl), name, 'ax', anc))
    for k, (i, name) in enumerate(((i_cat, f'catheter {i_cat * 1e6:.0f} µA'), (i_dry, f'dry skin {i_dry * 1e3:.0f} mA'), (i_wet, f'wet skin {i_wet * 1e3:.0f} mA'))):
        y = p.Y(2.6 - k * .85)
        s.append(f'<rect x="{p.x0}" y="{y - 13:.1f}" width="{p.X(i) - p.x0:.1f}" height="26" rx="7" fill="url(#gy)" stroke="#fff" stroke-width="1.2" fill-opacity=".9"/>')
        s.append(T(p.X(i) + 8 if k < 2 else p.X(i) - 8, y + 5, name, 'lab', 'start' if k < 2 else 'end'))
    # patient, casing and catheter
    s.append(f'<rect x="700" y="440" width="150" height="110" rx="10" fill="rgba(16,40,58,.6)" stroke="#fff" stroke-width="1.4"/>' + T(775, 500, f'{V} V casing', 'wl', 'middle'))
    s.append('<path d="M850 500 Q900 480 930 520" stroke="#fff" stroke-width="5"/><circle cx="980" cy="470" r="26" fill="url(#gb)" stroke="#fff" stroke-width="1.4"/>'
             '<path d="M980 496 V600 M980 520 L930 520 M980 520 L1030 560 M980 600 L950 650 M980 600 L1010 650" stroke="#fff" stroke-width="5"/>')
    s.append(f'<path d="M996 540 C1040 520 1080 520 1100 560" stroke="{G}" stroke-width="3"/><path d="M968 548 q6 -10 12 0 q-6 10 -12 0" fill="#D9695B"/>')
    s.append(T(1040, 604, f'catheter {r_cat} Ω, {v_cat} V', 'wl'))
    boxes = tag() + calc(700, 580, 222, [f'{v_cat} V ÷ {r_cat} Ω = <b>{i_cat * 1e6:.0f} µA</b>', f'{i_cat / 1e-5:.0f} × the 10 µA limit'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u6-L2', 'Micro-<br>shock', 'Can 0.1 V stop a heart?',
                '0.1 V through a catheter<br>drives <span class="hl">200 µA</span> into the heart', ''.join(s), boxes, 'Micro-shock')


# ====================================================================== u6-L3 patient leakage test, type CF
def u6_l3():
    R, v_n, v_f, lim_n, lim_f = 1e3, 8e-3, 62e-3, 10, 50
    i_n, i_f = v_n / R * 1e6, v_f / R * 1e6
    p = Plot(800, 336, 1080, 140, (0, 2), (0, 75))
    s = [PANEL, p.axes((), (0, 25, 50, 75), '', 'patient leakage, µA')]
    for k, (i, lim, lab) in enumerate(((i_n, lim_n, 'normal'), (i_f, lim_f, 'earth open'))):
        x = p.X(.5 + k)
        ok = i <= lim
        s.append(f'<rect x="{x - 40:.0f}" y="{p.Y(i):.1f}" width="80" height="{p.y0 - p.Y(i):.1f}" rx="6" fill="{"url(#en)" if ok else "rgba(181,71,58,.8)"}" stroke="#fff" stroke-width="1.2"/>')
        s.append(ln(x - 56, p.Y(lim), x + 56, p.Y(lim), N, 2, '6 4'))
        s.append(T(x - 56, p.Y(lim) - 6, f'limit {lim} µA', 'ax') if k == 0 else T(x - 44, p.Y(lim) - 6, f'limit {lim} µA', 'ax', 'end'))
        s.append(T(x, p.y0 + 19, lab, 'ax', 'middle') + T(x, p.y0 + 37, f'{i:.0f} µA, {"pass" if ok else "FAIL"}', 'lab', 'middle'))
    # analyser set-up: monitor, lead to the 1 kΩ measuring device, opened earth
    s.append(f'<rect x="700" y="440" width="170" height="120" rx="12" fill="rgba(255,255,255,.22)" stroke="#fff" stroke-width="1.4"/>'
             f'<rect x="716" y="456" width="138" height="66" rx="6" fill="{N}" fill-opacity=".8"/>')
    s.append(poly([(722 + i * 2, 494 - 18 * math.exp(-(((i * 2) % 44 - 22) / 2.2) ** 2)) for i in range(64)], '#9FE0B0', 1.8, glow=False))
    s.append(T(785, 546, 'ECG monitor, CF', 'wl', 'middle'))
    s.append(f'<path d="M870 470 H930" stroke="#fff" stroke-width="2.4"/><rect x="930" y="456" width="70" height="28" rx="5" fill="url(#gb)" stroke="#fff" stroke-width="1.4"/>'
             f'<path d="M1000 470 H1040 V540" stroke="#fff" stroke-width="2.4"/>' + T(965, 446, '1 kΩ', 'wl', 'middle'))
    s.append(f'<circle cx="965" cy="530" r="24" fill="url(#gb)" stroke="#fff" stroke-width="1.4"/>' + T(965, 536, 'mV', 'lab', 'middle'))
    s.append(ln(941, 530, 930, 530, '#fff', 2) + ln(930, 530, 930, 470, '#fff', 2) + ln(989, 530, 1000, 530, '#fff', 2) + ln(1000, 530, 1000, 470, '#fff', 2))
    s.append(f'<path d="M785 560 V590 M785 590 L808 576" stroke="#fff" stroke-width="2.4"/><path d="M785 606 V614 M771 614 H799 M776 620 H794 M781 626 H789" stroke="#fff" stroke-width="2.4"/>')
    s.append(T(812, 600, 'earth opened', 'wl'))
    boxes = tag() + calc(1010, 560, 226, [f'{v_n * 1e3:.0f} mV ÷ 1 kΩ = <b>{i_n:.0f} µA</b>', f'{v_f * 1e3:.0f} mV ÷ 1 kΩ = <b>{i_f:.0f} µA</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u6-L3', 'Leakage<br>Current', 'Does this monitor pass the CF test?',
                '<span class="hl">62 µA</span> with the earth open:<br>over the <span class="hl">50 µA</span> limit', ''.join(s), boxes, 'Leakage Current')


# ====================================================================== u6-L4 Goldmann applanation tonometry
def u6_l4():
    d, F = 3.06, 20e-3
    r = d / 2
    A = math.pi * r * r
    P = F / (round(A, 2) * 1e-6)                             # the book divides by the rounded 7.35 mm²
    mm = P / 133.3
    p = Plot(752, 352, 1080, 140, (0, 30), (0, 32))
    perF = (1e-3 / (round(A, 2) * 1e-6)) / 133.3           # mmHg per mN for the 3.06 mm circle
    s = [PANEL, p.axes((0, 10, 20, 30), (0, 10, 21, 30), 'knob force, mN', 'IOP, mmHg')]
    s.append(f'<rect x="{p.x0}" y="{p.Y(21):.1f}" width="{p.x1 - p.x0}" height="{p.Y(10) - p.Y(21):.1f}" fill="rgba(141,186,92,.28)"/>' + T(p.x1 - 4, p.Y(12), 'normal 10–21', 'lab2', 'end'))
    s.append(p.curve(lambda f_: perF * f_, 0, 30, 10))
    s.append(p.guide(20, mm) + dot(p.X(20), p.Y(mm)) + T(p.X(20) - 14, p.Y(mm) - 14, f'{mm:.1f} mmHg', 'lab', 'end'))
    # cornea and prism
    cx, cy = 900, 596
    s.append(f'<path d="M{cx - 160} {cy + 80} A170 150 0 0 1 {cx - 34} {cy - 66} L{cx + 34} {cy - 66} A170 150 0 0 1 {cx + 160} {cy + 80}" fill="rgba(255,255,255,.22)" stroke="#fff" stroke-width="2"/>')
    s.append(f'<path d="M{cx - 34} {cy - 66} H{cx + 34} L{cx + 50} {cy - 150} H{cx - 50}Z" fill="url(#bw)" stroke="#fff" stroke-width="1.8"/>')
    s.append(arrowhead(cx, cy - 152, 'd', N, 14) + ln(cx, cy - 186, cx, cy - 162, N, 3) + T(cx + 14, cy - 166, f'F = {F * 1e3:.0f} mN', 'lab'))
    s.append(dbl(cx - 34, cy - 50, cx + 34, cy - 50, N, 1.6, 6) + T(cx, cy - 26, f'd = {d} mm', 'lab', 'middle'))
    s.append(T(cx - 120, cy + 40, 'cornea', 'wl'))
    boxes = tag() + calc(1010, 470, 226, [f'A = π × {r:.2f}² = <b>{A:.2f} mm²</b>', f'P = 20 mN ÷ {A:.2f} mm²', f'= {P:.0f} Pa = <b>{mm:.1f} mmHg</b>'])
    s.append(deco((1160, 300, 20, 4), (668, 236, 14, 2)))
    return spec('bm-instr-u6-L4', 'Eye<br>Pressure', 'How does a prism read eye pressure?',
                '20 mN on 7.35 mm² is<br><span class="hl">20.4 mmHg</span>', ''.join(s), boxes, 'Eye Pressure')


def specs():
    return [u1_l1(), u1_l2(), u1_l3(), u1_l4(), u2_l1(), u2_l2(), u2_l3(), u2_l4(), u3_l1(), u3_l2(), u3_l3(), u3_l4(),
            u4_l1(), u4_l2(), u4_l3(), u5_l1(), u5_l2(), u5_l3(), u6_l1(), u6_l2(), u6_l3(), u6_l4()]
