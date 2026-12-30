"""Diagrams for Math: Linear Algebra."""
import sys, pathlib
from math import cos, sin, pi, sqrt, atan2
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Linear Algebra"

def path(f, pts, color, width=2):
    for a, b in zip(pts, pts[1:]):
        f.line(round(a[0], 1), round(a[1], 1), round(b[0], 1), round(b[1], 1), color, width)

f = Figure("vector", 440, 260)
X = lambda x: 120 + x * 60
Y = lambda y: 228 - y * 48
f.line(60, Y(0), 400, Y(0)); f.line(X(0), 8, X(0), 248)
f.line(X(3), Y(0), X(3), Y(4), "crust", 2); f.line(X(0), Y(4), X(3), Y(4), "crust", 2)
f.line(X(0), Y(0), X(3), Y(4), "orange", 2.5, True)
f.text(X(3) + 10, Y(4), "(3, 4)", 14, "ink", "start", True)
f.text(X(1.5), Y(0) + 18, "3", 13, "ink"); f.text(X(0) - 10, Y(2), "4", 13, "ink", "end")
f.text(X(1.5) + 18, Y(2) + 8, "length 5", 13, "muted", "start")
f.save(CH)

f = Figure("vector-add", 440, 240)
o, a, s = (70, 200), (250, 160), (370, 40)
f.line(*o, *a, "ink", 2.5, True); f.line(*a, *s, "muted", 2.5, True); f.line(*o, *s, "orange", 2.5, True)
f.text(180, 200, "a", 15, "ink", "middle", True); f.text(326, 116, "b", 15, "muted", "start", True)
f.text(196, 100, "a + b", 15, "ink", "end", True)
f.save(CH)

f = Figure("unit-balls", 440, 180)
for i, (name, p) in enumerate((("L1", 1), ("L2", 2), ("L∞", None))):
    cx, cy, r = 80 + i * 140, 90, 52
    f.line(cx - 66, cy, cx + 66, cy, "crust", 1); f.line(cx, cy - 66, cx, cy + 66, "crust", 1)
    pts = []
    for k in range(129):
        t = 2 * pi * k / 128
        c, s = cos(t), sin(t)
        n = max(abs(c), abs(s)) if p is None else (abs(c) ** p + abs(s) ** p) ** (1 / p)
        pts.append((cx + r * c / n, cy - r * s / n))
    path(f, pts, "orange", 2.5)
    f.text(cx, 174, name, 14, "ink", "middle", True)
f.save(CH)

f = Figure("transform", 440, 220)
for ox, cols, label in ((50, ((1, 0), (0, 1)), "before"), (240, ((2, .5), (.5, 1.5)), "after")):
    u = 58
    P = lambda x, y: (ox + x * u, 180 - y * u)
    f.line(ox - 16, 180, ox + 170, 180); f.line(ox, 20, ox, 196)
    (a, b), (c, d) = cols
    corners = [P(0, 0), P(a, b), P(a + c, b + d), P(c, d), P(0, 0)]
    path(f, corners, "muted", 1.5)
    f.line(*P(0, 0), *P(a, b), "orange", 3, True); f.line(*P(0, 0), *P(c, d), "ink", 3, True)
    f.text(ox + 60, 214, label, 13, "muted")
f.save(CH)

f = Figure("matmul", 440, 150)
def grid(x, y, values, hot):
    for i, row in enumerate(values):
        for j, v in enumerate(row):
            f.box(x + j * 34, y + i * 34, 32, 32, str(v), style="accent" if hot(i, j) else "plain", size=13)
grid(30, 40, [[1, 2], [3, 4]], lambda i, j: i == 1)
grid(130, 40, [[0, 1], [1, 0]], lambda i, j: j == 0)
f.text(118, 77, "×", 16, "muted"); f.text(214, 77, "=", 16, "muted")
grid(234, 40, [[2, 1], [4, 3]], lambda i, j: (i, j) == (1, 0))
f.text(220, 136, "row 2 · column 1 = 3·0 + 4·1 = 4", 13, "ink")
f.text(63, 26, "A", 13, "muted"); f.text(163, 26, "B", 13, "muted"); f.text(267, 26, "AB", 13, "muted")
f.save(CH)

f = Figure("projection", 440, 230)
o = (60, 190); d = (360 / sqrt(360**2 + 90**2), -90 / sqrt(360**2 + 90**2))
a = (200, 46)
t = (a[0] - o[0]) * d[0] + (a[1] - o[1]) * d[1]
p = (o[0] + t * d[0], o[1] + t * d[1])
f.line(*o, 420, 100, "muted", 1.5)
f.line(*o, *a, "ink", 2.5, True)
f.line(*o, round(p[0], 1), round(p[1], 1), "orange", 3.5, True)
f.line(round(p[0], 1), round(p[1], 1), *a, "muted", 2)
f.text(a[0] - 4, a[1] - 10, "a", 15, "ink", "end", True)
f.text(408, 90, "b", 15, "muted", "middle", True)
f.text(round(p[0]) - 30, round(p[1]) + 34, "projection", 13, "ink", "start")
f.text((a[0] + p[0]) / 2 + 12, (a[1] + p[1]) / 2, "residual", 13, "muted", "start")
f.save(CH)

f = Figure("quadratic-forms", 440, 180)
for i, (name, form) in enumerate((("bowl", (1, 0, 1)), ("narrow bowl", (.2, 0, 2.2)), ("saddle", (1, 0, -1)))):
    cx, cy = 74 + i * 146, 84
    a, _, c = form
    for level in (.35, 1, 2):
        if c > 0:
            path(f, [(cx + 30 * sqrt(level / a) * cos(2 * pi * k / 72) * (1 if a >= 1 else .62), cy - 30 * sqrt(level / c) * sin(2 * pi * k / 72)) for k in range(73)], "orange" if level == 1 else "muted", 1.8)
        else:
            r = 30 * sqrt(level)
            for sx, vertical in ((1, False), (-1, False), (1, True), (-1, True)):
                pts = []
                for k in range(-30, 31):
                    u = k / 24
                    u1, u2 = sx * r * ((1 + u * u) ** .5), r * u
                    x, y = (u2, u1) if vertical else (u1, u2)
                    if abs(x) <= 62 and abs(y) <= 62:
                        pts.append((cx + x, cy - y))
                path(f, pts, "muted" if vertical else "orange", 1.8)
    f.dot(cx, cy, 3, "ink")
    f.text(cx, 172, name, 13, "ink")
f.save(CH)

f = Figure("svd", 440, 220)
M = ((1.6, .6), (.4, 1.0))
S = [[M[0][0]**2 + M[1][0]**2, M[0][0]*M[0][1] + M[1][0]*M[1][1]]]
p, q, r = S[0][0], S[0][1], M[0][1]**2 + M[1][1]**2
ang = .5 * atan2(2 * q, p - r)
V = [(cos(ang), sin(ang)), (-sin(ang), cos(ang))]
apply = lambda v: (M[0][0]*v[0] + M[0][1]*v[1], M[1][0]*v[0] + M[1][1]*v[1])
for cx, fn, label, names in ((95, lambda v: v, "inputs", ("v₁", "v₂")), (310, apply, "outputs", ("σ₁u₁", "σ₂u₂"))):
    u, cy = 52, 105
    P = lambda v: (cx + v[0] * u, cy - v[1] * u)
    path(f, [P(fn((cos(2*pi*k/90), sin(2*pi*k/90)))) for k in range(91)], "muted", 1.8)
    for v, color, name in zip(V, ("orange", "ink"), names):
        e = P(fn(v))
        f.line(cx, cy, round(e[0], 1), round(e[1], 1), color, 2.5, True)
        dx, dy = e[0] - cx, e[1] - cy
        n = sqrt(dx*dx + dy*dy)
        f.text(round(e[0] + 20 * dx / n), round(e[1] + 20 * dy / n) + 4, name, 13, "ink")
    f.text(cx, 214, label, 13, "muted")
f.save(f"{CH}/SVD and PCA")
