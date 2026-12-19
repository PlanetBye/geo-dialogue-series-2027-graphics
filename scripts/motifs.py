import math, random, re, sys, os
OUT = sys.argv[1]
TEAL, BLUE, GREEN = '#71ACB2', '#0060A9', '#008B7B'
W, H = 1920, 640

def ss(e0, e1, x):
    t = min(1, max(0, (x - e0) / (e1 - e0))); return t * t * (3 - 2 * t)

def terrain(x, i, seed=0):
    return (38 * math.sin(x / 260 + 0.9 + seed + i * 0.05) + 22 * math.sin(x / 120 + 2.1 + seed * 2 - i * 0.09)
            + 12 * math.sin(x / 57 + 0.4 + seed * 3 + i * 0.13) + 60 * math.sin(x / 700 + seed))

def path(pts):
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)

def grad(gid, stops):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">{s}</linearGradient>'

def svg(defs, body, w=W, h=H):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<defs>{defs}</defs>{body}</svg>')

def station(x, y, top, col, r=6):
    return (f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{top:.1f}" stroke="{col}" stroke-width="2"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{col}"/>'
            f'<circle cx="{x:.1f}" cy="{top:.1f}" r="{r}" fill="#fff" stroke="{col}" stroke-width="2.4"/>')

def elbow(a, b, col, w=1.4, op=0.8):
    (x1, y1), (x2, y2) = a, b; mx = (x1 + x2) / 2
    return f'<path d="M{x1:.1f} {y1:.1f} L{mx:.1f} {y1:.1f} L{mx:.1f} {y2:.1f} L{x2:.1f} {y2:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}"/>'

def lines_svg(fn, n, gid, sw=1.8, op=1.0, x0=0, x1=W, step=8):
    out = []
    for i in range(n):
        pts = [(x, fn(x, i)) for x in range(x0, x1 + 1, step)]
        pts = [p for p in pts if p[1] is not None]
        o = op * (0.6 + 0.4 * (1 - i / n))
        out.append(f'<path d="{path(pts)}" fill="none" stroke="url(#{gid})" stroke-width="{sw}" stroke-opacity="{o:.2f}"/>')
    return ''.join(out)

def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s)

# ---------- MASTER: grounded terrain + in-situ stations + knowledge network
def master():
    n = 30
    f = lambda x, i: 330 + i * 10.5 + terrain(x, i) * (0.6 + 0.6 * ss(0, W, x))
    defs = grad('g', [(0, TEAL), (0.5, BLUE), (1, GREEN)])
    body = lines_svg(f, n, 'g')
    xs = [180, 430, 690, 930, 1180, 1420, 1690]
    cols = [TEAL, TEAL, BLUE, BLUE, BLUE, GREEN, GREEN]
    tops = [175, 120, 190, 95, 160, 110, 185]
    nodes = []
    for x, c, t in zip(xs, cols, tops):
        y = f(x, 0); body += station(x, y, t, c); nodes.append((x, t))
    for a, b in zip(nodes, nodes[1:]):
        body += elbow(a, b, BLUE, 1.4, 0.55)
    save('motif-series.svg', svg(defs, body))

# ---------- D1: separate project bundles converge into one continuous legacy band
def d1():
    centers = [250, 330, 410, 490]; starts = [0, 140, 60, 260]; ends = [980, 1060, 900, 1120]
    defs = grad('g', [(0, '#9fc9cd'), (0.45, TEAL), (1, GREEN)])
    body = ''
    for b in range(4):
        for j in range(7):
            def fn(x, i, b=b, j=j):
                if x < starts[b]: return None
                m = ss(560, 1350, x)
                c = centers[b] * (1 - m) + 360 * m
                gap = 9 * (1 - m) + 4.2 * m
                return c + (j + b * 7 * m) * gap + terrain(x, j, seed=b * 1.7) * (0.55 - 0.15 * m)
            body += lines_svg(fn, 1, 'g', 1.8, 1.0 - j * 0.05, step=8)
    # project stations (scattered, left) and legacy stations (regular, right)
    for x, b, t in [(150, 0, 140), (360, 2, 200), (520, 1, 150), (700, 3, 230)]:
        y = centers[b] + terrain(x, 0, seed=b * 1.7) * 0.55
        body += station(x, y, t, TEAL)
    prev = None
    for k, x in enumerate(range(1460, 1861, 130)):
        y = 360 + terrain(x, 0, seed=0) * 0.4; t = 150
        body += station(x, y, t, GREEN)
        if prev: body += f'<line x1="{prev:.1f}" y1="{t}" x2="{x:.1f}" y2="{t}" stroke="{GREEN}" stroke-width="2"/>'
        prev = x
    save('motif-d1-legacy.svg', svg(defs, body))

# ---------- D2: organic field data snapping to a machine-ready grid
def d2():
    n = 24; G = 24
    def fn(x, i):
        raw = 300 + i * 11 + terrain(x, i, seed=0.8) * 1.0
        m = ss(760, 1248, x)
        q = round((300 + i * 11 + terrain(1248, i, seed=0.8)) / G) * G
        return raw * (1 - m) + q * m
    defs = grad('g', [(0, TEAL), (0.5, BLUE), (1, BLUE)])
    body = ''
    X1 = 1248
    for i in range(n):
        pts = [(x, fn(x, i)) for x in range(0, X1 + 1, 6)]
        y = fn(X1, i)
        for gx in range(X1, W + G, G):
            ny = round((300 + i * 11 + terrain(gx, i, seed=0.8)) / G) * G
            pts.append((gx, y)); pts.append((gx, ny)); y = ny
        o = 0.6 + 0.4 * (1 - i / n)
        body += f'<path d="{path(pts)}" fill="none" stroke="url(#g)" stroke-width="1.8" stroke-opacity="{o:.2f}"/>'
    # dot grid on right = machine-readable
    for gx in range(1344, W, 48):
        for gy in range(72, 260, 48):
            a = ss(1300, 1700, gx)
            body += f'<circle cx="{gx}" cy="{gy}" r="2.4" fill="{BLUE}" fill-opacity="{0.25 + 0.6 * a:.2f}"/>'
    for x, t in [(200, 170), (460, 120), (760, 190)]:
        body += station(x, fn(x, 0), t, TEAL)
    for x, t in [(1392, 168), (1584, 120), (1776, 168)]:
        body += station(x, round((300 + terrain(x, 0, seed=0.8)) / G) * G, t, BLUE)
    save('motif-d2-machine-ready.svg', svg(defs, body))

# ---------- D3: a sustained backbone band carrying many stations
def d3():
    n = 26
    def fn(x, i):
        squeeze = 0.35 + 0.65 * (abs(x - W / 2) / (W / 2)) ** 1.6
        return 380 + (i - n / 2) * 6.2 * squeeze + terrain(x, i, seed=2.2) * 0.45 * squeeze + 18 * math.sin(x / 400)
    defs = grad('g', [(0, TEAL), (0.35, GREEN), (0.7, GREEN), (1, BLUE)])
    body = lines_svg(fn, n, 'g', 1.6, 1.0)
    top_y = 120; prev = None
    for k, x in enumerate(range(150, W - 100, 135)):
        y = fn(x, 0); t = top_y + (35 if k % 2 else 0)
        c = GREEN if 3 <= k <= 9 else (TEAL if k < 3 else BLUE)
        body += station(x, y, t, c, r=5.5)
        if prev: body += elbow(prev, (x, t), GREEN, 1.4, 0.6)
        prev = (x, t)
    save('motif-d3-backbone.svg', svg(defs, body))

# ---------- D4: the in-situ ecosystem read by AI - stations meshed into a network
def d4():
    n = 28
    f = lambda x, i: 360 + i * 9.5 + terrain(x, i, seed=3.1) * 0.9
    defs = grad('g', [(0, TEAL), (0.5, BLUE), (1, GREEN)])
    body = lines_svg(f, n, 'g', 1.7, 0.95)
    random.seed(7)
    pts = []
    for k in range(13):
        x = 110 + k * 140 + random.uniform(-30, 30)
        pts.append((x, random.uniform(70, 260), f(x, 0)))
    cols = [TEAL, BLUE, GREEN]
    mesh = ''
    for a in range(len(pts)):
        ds = sorted(range(len(pts)), key=lambda b: (pts[a][0] - pts[b][0]) ** 2 + (pts[a][1] - pts[b][1]) ** 2)
        for b in ds[1:4]:
            if b > a or a not in sorted(range(len(pts)), key=lambda c: (pts[b][0] - pts[c][0]) ** 2 + (pts[b][1] - pts[c][1]) ** 2)[1:4]:
                mesh += f'<line x1="{pts[a][0]:.1f}" y1="{pts[a][1]:.1f}" x2="{pts[b][0]:.1f}" y2="{pts[b][1]:.1f}" stroke="{BLUE}" stroke-width="1.3" stroke-opacity="0.45"/>'
    body += mesh
    for k, (x, t, y) in enumerate(pts):
        body += station(x, y, t, cols[k * 3 // len(pts)], r=6)
    save('motif-d4-ai-ready.svg', svg(defs, body))

master(); d1(); d2(); d3(); d4()

# ---------- GEO wordmark (three colours) from the template's logo paths
src = open(sys.argv[2]).read()
ps = re.findall(r'<path d="([^"]+)"', src)
O, GE = ps[0], ps[1]
wm = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="104 148 402 191" width="804" height="382">'
      f'<defs><clipPath id="l"><rect x="100" y="140" width="128.3" height="210"/></clipPath>'
      f'<clipPath id="r"><rect x="228.3" y="140" width="140" height="210"/></clipPath></defs>'
      f'<path d="{GE}" fill="{TEAL}" clip-path="url(#l)"/><path d="{GE}" fill="{BLUE}" clip-path="url(#r)"/>'
      f'<path d="{O}" fill="{GREEN}"/></svg>')
save('geo-wordmark-colour.svg', wm)
save('geo-wordmark-white.svg', wm.replace(TEAL, '#FFFFFF').replace(BLUE, '#FFFFFF').replace(GREEN, '#FFFFFF'))
