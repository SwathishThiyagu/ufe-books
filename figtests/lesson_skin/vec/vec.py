"""Better vector graphics from the ORIGINAL four-stroke figure (scene 6, cell 1 of the lesson).
Every dimension that matters is the original's: bore 50..190, head line y 96, piston 130 x 44, crank centre (120, 336),
crank radius 44, rod 154, valve axes x 89 and x 151, valve lift 16. Only the drawing is new: cut metal with section
hatching, cooling fins, rings, a real rod and crank web, poppet valves with springs, ports, gases for each stroke.
  python3 vec.py  ->  out/four_stroke_panel.svg (4 strokes side by side), out/four_stroke_cycle.svg (animated, SMIL),
                      out/*.png previews, out/four_stroke_cycle.mp4 (preview of the animation)"""
import math, os, sys, subprocess, shutil
sys.path.insert(0, '/home/claude/ls/p2/mech'); import mech
OUT = '/home/claude/ls/p2/vec/out'
# ---- the original's geometry (figure units) ----
BX0, BX1, HEAD, BBOT = 50.0, 190.0, 96.0, 246.0
CX, CY, R, L, PIN = 120.0, 336.0, 44.0, 154.0, 30.0
PW, PH = 130.0, 44.0; VIN, VEX, LIFT = 89.0, 151.0, 16.0
INK = '#18213A'; CARD = '#FBFBF8'; AMBER = '#b35c00'; MUTED = '#5b6482'
STROKES = [('INTAKE', 'Inlet valve open. Piston moves down. Fresh charge is drawn in.', 105),
           ('COMPRESSION', 'Both valves shut. Piston moves up. The charge is squeezed.', 290),
           ('POWER', 'Spark. The burning gas drives the piston down.', 405),
           ('EXHAUST', 'Exhaust valve open. Piston moves up. Burned gas leaves.', 630)]

DEFS = f'''<defs>
<linearGradient id="cyl" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#7f8898"/><stop offset=".18" stop-color="#c9d0db"/><stop offset=".5" stop-color="#f1f4f8"/><stop offset=".82" stop-color="#bcc4d1"/><stop offset="1" stop-color="#768092"/></linearGradient>
<linearGradient id="rod" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#8891a2"/><stop offset=".45" stop-color="#eef1f6"/><stop offset="1" stop-color="#8891a2"/></linearGradient>
<radialGradient id="web" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#eef1f6"/><stop offset=".6" stop-color="#b3bccb"/><stop offset="1" stop-color="#7c8698"/></radialGradient>
<linearGradient id="cast" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#d4d9e2"/><stop offset="1" stop-color="#b4bcc9"/></linearGradient>
<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="url(#cast)"/><line x1="0" y1="0" x2="0" y2="6" stroke="#8a93a5" stroke-width="1.1"/></pattern>
<linearGradient id="gIn" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#9fd4f7"/><stop offset="1" stop-color="#d6ecfb"/></linearGradient>
<linearGradient id="gCo" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#4f8fdd"/><stop offset="1" stop-color="#8fc0f2"/></linearGradient>
<radialGradient id="gFi" cx=".5" cy=".12" r=".95"><stop offset="0" stop-color="#fff6c2"/><stop offset=".3" stop-color="#ffc21a"/><stop offset=".68" stop-color="#f26a0b"/><stop offset="1" stop-color="#b3261e"/></radialGradient>
<linearGradient id="gEx" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#7d7f8a"/><stop offset="1" stop-color="#b9bbc4"/></linearGradient>
<linearGradient id="oil" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#d9a441" stop-opacity=".75"/><stop offset="1" stop-color="#a86a12" stop-opacity=".9"/></linearGradient>
<filter id="glow" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="1.5" stdDeviation="1.6" flood-color="{INK}" flood-opacity=".28"/></filter>
<marker id="ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="context-stroke"/></marker>
</defs>'''
S = f'stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"'


def pin_y(th): t = math.radians(th); return CY - (R * math.cos(t) + math.sqrt(L * L - (R * math.sin(t)) ** 2))
def crown(th): return pin_y(th) - PIN
def rod_ang(th): t = math.radians(th); return math.degrees(math.atan2(R * math.sin(t), CY - R * math.cos(t) - pin_y(th)))
def lift(th, a, b):
    c = th % 720
    if not a <= c <= b: return 0.0
    u = min(1.0, (c - a) / 25.0, (b - c) / 25.0); return LIFT * u * u * (3 - 2 * u)
def stroke_of(th): return int((th % 720) // 180)
def mirror(x): return 240 - x


def port(side):
    """a port through the head, from the outside flange down to the valve seat"""
    m = (lambda x: x) if side == 'in' else mirror
    p = [(22, 52), (70, 52), (104, 52), (104, 80), (104, 96), (74, 96), (74, 84), (74, 68), (62, 68), (22, 68)]; q = [(m(x), y) for x, y in p]
    return f'M{q[0][0]},{q[0][1]} L{q[1][0]},{q[1][1]} Q{q[2][0]},{q[2][1]} {q[3][0]},{q[3][1]} L{q[4][0]},{q[4][1]} L{q[5][0]},{q[5][1]} L{q[6][0]},{q[6][1]} Q{q[7][0]},{q[7][1]} {q[8][0]},{q[8][1]} L{q[9][0]},{q[9][1]} Z'


def fixed():
    fins = ''.join(f'<rect x="{x}" y="{104 + i * 17}" width="15" height="7" rx="2.5" fill="url(#cast)" {S}/>' for i in range(8) for x in (21.5, 203.5))
    case = f'<path d="M36,246 L204,246 L204,258 Q218,262 218,280 L218,384 Q218,410 192,410 L48,410 Q22,410 22,384 L22,280 Q22,262 36,258 Z" fill="url(#hatch)" {S}/>'
    cav = f'<path d="M50,240 L190,240 L190,262 Q206,266 206,282 L206,380 Q206,398 188,398 L52,398 Q34,398 34,380 L34,282 Q34,266 50,262 Z" fill="#eef1f6" stroke="{INK}" stroke-width="1.1"/>'
    oil = '<path d="M34,372 L206,372 L206,380 Q206,398 188,398 L52,398 Q34,398 34,380 Z" fill="url(#oil)"/>'
    walls = f'<rect x="36" y="96" width="14" height="150" fill="url(#hatch)" {S}/><rect x="190" y="96" width="14" height="150" fill="url(#hatch)" {S}/>'
    head = f'<path d="M30,40 L210,40 Q214,40 214,44 L214,96 L26,96 L26,44 Q26,40 30,40 Z" fill="url(#hatch)" {S}/>'
    feet = ''.join(f'<rect x="{x}" y="410" width="34" height="6" rx="2" fill="url(#cast)" {S}/>' for x in (34, 172))
    bolts = ''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#eef1f6" {S}/>' for x, y in ((29, 252), (211, 252), (29, 396), (211, 396)))
    return fins, case + cav + oil + feet + bolts, walls + head


def valve(x):
    spring = 'M' + ' L'.join(f'{x + (7 if k % 2 else -7)},{39 - k * 2.2:.1f}' for k in range(7))
    return (f'<path d="{spring}" fill="none" stroke="{MUTED}" stroke-width="1.5"/><rect x="{x - 9}" y="21" width="18" height="4.5" rx="1.5" fill="#dfe4ec" {S}/>'
            f'<rect x="{x - 2.6}" y="24" width="5.2" height="66" fill="url(#rod)" stroke="{INK}" stroke-width="1.1"/>'
            f'<path d="M{x - 15},96 L{x + 15},96 L{x + 13},92.5 Q{x + 4},90 {x + 2.6},86 L{x - 2.6},86 Q{x - 4},90 {x - 13},92.5 Z" fill="url(#cyl)" {S}/>')


def plug():
    return (f'<rect x="113" y="20" width="14" height="9" rx="1.5" fill="#f4f1ea" {S}/><rect x="111" y="29" width="18" height="11" rx="1.5" fill="#dfe4ec" {S}/>'
            f'<rect x="115.5" y="40" width="9" height="56" fill="url(#rod)" stroke="{INK}" stroke-width="1.1"/><path d="M120,96 L120,101 M117,101 L123,101" stroke="{INK}" stroke-width="1.4" fill="none"/>')


def piston():
    rings = ''.join(f'<line x1="55.8" y1="{y}" x2="184.2" y2="{y}" stroke="{INK}" stroke-width="1.5"/>' for y in (6.5, 12, 17.5))
    return (f'<rect x="55" y="0" width="{PW}" height="{PH}" rx="4" fill="url(#cyl)" {S} filter="url(#sh)"/>{rings}'
            f'<path d="M72,{PH} Q72,30 86,30 L154,30 Q168,30 168,{PH}" fill="none" stroke="{MUTED}" stroke-width="1.1" opacity=".7"/>')


def rod():
    """drawn hanging from its small end at (0, 0); the big end is at (0, L)"""
    return (f'<path d="M-6,8 L6,8 L9.5,{L - 13} L-9.5,{L - 13} Z" fill="url(#rod)" {S}/><line x1="0" y1="14" x2="0" y2="{L - 20}" stroke="#ffffff" stroke-width="2.2" opacity=".7"/>'
            f'<circle r="11" fill="url(#web)" {S}/><circle r="5.2" fill="#3a4460" stroke="{INK}" stroke-width="1"/>'
            f'<circle cy="{L}" r="16" fill="url(#web)" {S}/><circle cy="{L}" r="8.6" fill="#dfe4ec" stroke="{INK}" stroke-width="1.1"/><circle cy="{L}" r="3" fill="#3a4460"/>')


def crank():
    """drawn at crank angle 0 (crankpin straight up); turns about (CX, CY)"""
    P = lambda a, r: (CX + r * math.sin(math.radians(a)), CY - r * math.cos(math.radians(a)))
    a0, a1 = P(118, 54), P(242, 54); b0, b1 = P(60, 17), P(300, 17)
    cw = f'M{b0[0]:.1f},{b0[1]:.1f} L{a0[0]:.1f},{a0[1]:.1f} A54,54 0 0 1 {a1[0]:.1f},{a1[1]:.1f} L{b1[0]:.1f},{b1[1]:.1f} Z'
    arm = f'M{CX - 15},{CY} L{CX - 12},{CY - R} A12,12 0 0 1 {CX + 12},{CY - R} L{CX + 15},{CY} A15,15 0 0 1 {CX - 15},{CY} Z'
    return (f'<path d="{cw}" fill="url(#web)" {S} filter="url(#sh)"/><path d="{arm}" fill="url(#web)" {S}/>'
            f'<circle cx="{CX}" cy="{CY}" r="12" fill="#dfe4ec" {S}/><circle cx="{CX}" cy="{CY}" r="4" fill="#3a4460"/>')


GASFILL = ['gIn', 'gCo', 'gFi', 'gEx']


def flow(side, col):
    m = (lambda x: x) if side == 'in' else mirror; d = 1 if side == 'in' else -1
    a = [(26, 60, 58, 60), (66, 61, 86, 74), (89, 100, 96 if side == 'in' else 89, 118)] if side == 'in' else [(96, 118, 89, 100), (86, 74, 66, 61), (58, 60, 26, 60)]
    return ''.join(f'<line x1="{m(x1)}" y1="{y1}" x2="{m(x2)}" y2="{y2}" stroke="{col}" stroke-width="2.6" stroke-linecap="round" marker-end="url(#ar)"/>' for x1, y1, x2, y2 in a)


def engine(th, anim=None):
    """the whole engine at crank angle th (0..720, intake first). anim: dict of SMIL snippets keyed by part, or None for a still."""
    A = anim or {}; s = stroke_of(th); c = crown(th); fins, case, body = fixed()
    li, le = lift(th, 0, 180), lift(th, 540, 720); g = ''
    # gas: one rectangle per kind so the animated file can cross-fade them
    for k, fid in enumerate(GASFILL):
        op = 1 if k == s else 0
        g += f'<rect x="{BX0}" y="{HEAD}" width="{BX1 - BX0}" height="{max(0.1, c - HEAD):.2f}" fill="url(#{fid})" opacity="{op}">{A.get("gh", "")}{A.get("g%d" % k, "")}</rect>'
    fire = f'<ellipse cx="120" cy="{HEAD + 10}" rx="62" ry="22" fill="#ffd24a" filter="url(#glow)" opacity="{0.9 if s == 2 and (th % 720) < 450 else 0}">{A.get("fire", "")}</ellipse>'
    ports = (f'<path d="{port("in")}" fill="{"#d6ecfb" if s == 0 else "#eef1f6"}" stroke="{INK}" stroke-width="1.1">{A.get("pin", "")}</path>'
             f'<path d="{port("ex")}" fill="{"#c5c7cf" if s == 3 else "#eef1f6"}" stroke="{INK}" stroke-width="1.1">{A.get("pex", "")}</path>')
    fl = (f'<g opacity="{1 if s == 0 else 0}">{flow("in", "#2f7fd1")}{A.get("fin", "")}</g><g opacity="{1 if s == 3 else 0}">{flow("ex", "#5d5f6b")}{A.get("fex", "")}</g>')
    spark = (f'<g opacity="{1 if 356 <= (th % 720) <= 372 else 0}"><path d="M120,95 l3,6 l7,-2 l-4,6 l6,5 l-8,0 l-1,8 l-4,-7 l-7,3 l4,-7 l-6,-5 l8,0 Z" fill="#fff6c2" stroke="{AMBER}" stroke-width="1"/>{A.get("spark", "")}</g>')
    up = s in (1, 3)
    arrow = (f'<g><line x1="232" y1="{150 if not up else 200}" x2="232" y2="{200 if not up else 150}" stroke="{AMBER}" stroke-width="3" stroke-linecap="round" marker-end="url(#ar)"/>{A.get("arr", "")}</g>') if anim is None else A.get('arrows', '')
    return (f'{case}{g}{fire}{body}{ports}{fins}'
            f'<g transform="rotate({th % 360:.2f} {CX} {CY})">{crank()}{A.get("crank", "")}</g>'
            f'<g transform="translate({CX} {pin_y(th):.2f})">{A.get("rodT", "")}<g transform="rotate({-rod_ang(th):.2f})">{rod()}{A.get("rodR", "")}</g></g>'
            f'<g transform="translate(0 {c:.2f})">{piston()}{A.get("pist", "")}</g>'
            f'<circle cx="{CX}" cy="{pin_y(th):.2f}" r="5.2" fill="#3a4460" stroke="{INK}" stroke-width="1">{A.get("pinc", "")}</circle>'
            f'<g transform="translate(0 {li:.2f})">{valve(VIN)}{A.get("vin", "")}</g><g transform="translate(0 {le:.2f})">{valve(VEX)}{A.get("vex", "")}</g>{plug()}{fl}{spark}{arrow}')


def panel_svg():
    W, H = 1120, 640; b = ''
    for i, (name, line, th) in enumerate(STROKES):
        x = 40 + i * 270
        b += (f'<g transform="translate({x} 40)"><svg x="0" y="0" width="250" height="420" viewBox="-6 12 252 412">{engine(th)}</svg>'
              f'<text x="6" y="470" font-size="34" font-weight="800" fill="{AMBER}">{i + 1}</text><text x="34" y="468" font-size="21" font-weight="800" fill="{INK}" letter-spacing=".5">{name}</text>'
              f'<line x1="6" y1="482" x2="244" y2="482" stroke="{INK}" stroke-width="1.5" opacity=".25"/>'
              + ''.join(f'<text x="6" y="{506 + k * 21}" font-size="14.5" fill="{MUTED}">{t}</text>' for k, t in enumerate(wrap(line, 34))) + '</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="\'Nunito Sans\',\'DM Sans\',Arial,sans-serif">{DEFS}'
            f'<rect width="{W}" height="{H}" fill="{CARD}"/>{b}</svg>', (W, H))


def wrap(t, n):
    out, line = [], ''
    for w in t.split():
        if len(line) + len(w) + 1 > n: out.append(line); line = w
        else: line = (line + ' ' + w).strip()
    return out + [line]


def cycle_svg(dur=8.0, K=144):
    """one engine, animated with SMIL: the same slider-crank law, sampled every 5 degrees"""
    th = [720 * k / K for k in range(K + 1)]; V = lambda f: ';'.join(f(t) for t in th)
    an = lambda attr, vals, extra='': f'<animate attributeName="{attr}" values="{vals}" dur="{dur}s" repeatCount="indefinite" {extra}/>'
    at = lambda typ, vals: f'<animateTransform attributeName="transform" type="{typ}" values="{vals}" dur="{dur}s" repeatCount="indefinite"/>'
    A = {'crank': f'<animateTransform attributeName="transform" type="rotate" from="0 {CX} {CY}" to="720 {CX} {CY}" dur="{dur}s" repeatCount="indefinite"/>',
         'rodT': at('translate', V(lambda t: f'{CX} {pin_y(t):.2f}')), 'rodR': at('rotate', V(lambda t: f'{-rod_ang(t):.2f}')),
         'pist': at('translate', V(lambda t: f'0 {crown(t):.2f}')), 'pinc': an('cy', V(lambda t: f'{pin_y(t):.2f}')),
         'vin': at('translate', V(lambda t: f'0 {lift(t, 0, 180):.2f}')), 'vex': at('translate', V(lambda t: f'0 {lift(t, 540, 720):.2f}')),
         'gh': an('height', V(lambda t: f'{max(0.1, crown(t) - HEAD):.2f}')),
         'fire': an('opacity', V(lambda t: f'{max(0.0, 0.95 * (1 - ((t % 720) - 360) / 150)) if 360 <= (t % 720) <= 510 else 0:.2f}')),
         'spark': an('opacity', V(lambda t: '1' if 355 <= (t % 720) <= 372 else '0'), 'calcMode="discrete"'),
         'pin': an('fill', V(lambda t: '#d6ecfb' if (t % 720) < 180 else '#eef1f6'), 'calcMode="discrete"'), 'pex': an('fill', V(lambda t: '#c5c7cf' if (t % 720) >= 540 else '#eef1f6'), 'calcMode="discrete"'),
         'fin': an('opacity', V(lambda t: '1' if 12 < (t % 720) < 168 else '0'), 'calcMode="discrete"'), 'fex': an('opacity', V(lambda t: '1' if 552 < (t % 720) < 708 else '0'), 'calcMode="discrete"')}
    for k in range(4): A[f'g{k}'] = an('opacity', V(lambda t, k=k: '1' if stroke_of(t if t < 720 else 0) == k else '0'), 'calcMode="discrete"')
    lab = ''.join(f'<g opacity="0"><text x="262" y="150" font-size="40" font-weight="800" fill="{AMBER}">{i + 1}</text><text x="296" y="148" font-size="24" font-weight="800" fill="{INK}">{n}</text>'
                  + ''.join(f'<text x="262" y="{182 + j * 22}" font-size="15" fill="{MUTED}">{t}</text>' for j, t in enumerate(wrap(line, 30)))
                  + an('opacity', V(lambda t, i=i: '1' if stroke_of(t if t < 720 else 0) == i else '0'), 'calcMode="discrete"') + '</g>' for i, (n, line, _) in enumerate(STROKES))
    A['arrows'] = (f'<g><line x1="234" y1="150" x2="234" y2="200" stroke="{AMBER}" stroke-width="3" stroke-linecap="round" marker-end="url(#ar)"/>' + an('opacity', V(lambda t: '1' if stroke_of(t if t < 720 else 0) in (0, 2) else '0'), 'calcMode="discrete"') + '</g>'
                   f'<g><line x1="234" y1="200" x2="234" y2="150" stroke="{AMBER}" stroke-width="3" stroke-linecap="round" marker-end="url(#ar)"/>' + an('opacity', V(lambda t: '1' if stroke_of(t if t < 720 else 0) in (1, 3) else '0'), 'calcMode="discrete"') + '</g>')
    W, H = 560, 430
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="-6 10 560 416" font-family="\'Nunito Sans\',\'DM Sans\',Arial,sans-serif">{DEFS}'
            f'<rect x="-6" y="10" width="560" height="416" fill="{CARD}"/>{engine(0, A)}{lab}</svg>', (W, H))


def still_svg(th, with_label=True):
    i = stroke_of(th); n, line, _ = STROKES[i]
    lab = (f'<text x="262" y="150" font-size="40" font-weight="800" fill="{AMBER}">{i + 1}</text><text x="296" y="148" font-size="24" font-weight="800" fill="{INK}">{n}</text>'
           + ''.join(f'<text x="262" y="{182 + j * 22}" font-size="15" fill="{MUTED}">{t}</text>' for j, t in enumerate(wrap(line, 30)))) if with_label else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="832" viewBox="-6 10 560 416" font-family="\'Nunito Sans\',\'DM Sans\',Arial,sans-serif">{DEFS}'
            f'<rect x="-6" y="10" width="560" height="416" fill="{CARD}"/>{engine(th)}{lab}</svg>', (1120, 832))


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    p, sz = panel_svg(); open(f'{OUT}/four_stroke_panel.svg', 'w').write(p)
    c, _ = cycle_svg(); open(f'{OUT}/four_stroke_cycle.svg', 'w').write(c)
    mech.render([('four_stroke_panel', p.replace(f'width="{sz[0]}" height="{sz[1]}" viewBox', f'width="{sz[0] * 2}" height="{sz[1] * 2}" viewBox', 1), (sz[0] * 2, sz[1] * 2))], OUT)
    if '--video' in sys.argv:
        d = '/tmp/vec_frames'; shutil.rmtree(d, ignore_errors=True); N = 192
        mech.render([(f'{k:04d}', *still_svg(720 * k / N)) for k in range(N)], d)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '24', '-i', f'{d}/%04d.png', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{OUT}/four_stroke_cycle.mp4'], check=True)
    print({f: os.path.getsize(f'{OUT}/{f}') for f in sorted(os.listdir(OUT))})
