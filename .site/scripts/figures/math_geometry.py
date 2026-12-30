"""Diagrams for Math: Geometry and Trigonometry."""
import sys, pathlib
from math import cos, sin, pi
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Geometry and Trigonometry"

f = Figure("distance", 440, 260)
X = lambda x: 90 + x * 62
Y = lambda y: 236 - y * 33
f.line(40, Y(0), 420, Y(0)); f.line(X(0), 10, X(0), 250)
f.line(X(1), Y(2), X(4), Y(2), "muted", 2); f.line(X(4), Y(2), X(4), Y(6), "muted", 2)
f.line(X(1), Y(2), X(4), Y(6), "orange", 2.5)
f.dot(X(1), Y(2), 5); f.dot(X(4), Y(6), 5)
f.text(X(1), Y(2) + 20, "(1, 2)", 12, "ink")
f.text(X(4) + 10, Y(6) + 4, "(4, 6)", 12, "ink", "start")
f.text(X(2.5), Y(2) + 20, "3", 14, "ink")
f.text(X(4) + 14, Y(4) + 4, "4", 14, "ink", "start")
f.text(X(2.5) - 16, Y(4) - 4, "5", 14, "ink", "end", True)
f.save(CH)

f = Figure("radian", 440, 260)
cx, cy, r = 190, 132, 108
pt = lambda a, k=1: (round(cx + r * k * cos(a), 1), round(cy - r * k * sin(a), 1))
for i in range(90):
    f.line(*pt(2 * pi * i / 90), *pt(2 * pi * (i + 1) / 90), "muted", 1.5)
f.line(cx, cy, *pt(0), "ink", 2); f.line(cx, cy, *pt(1), "ink", 2)
for i in range(20):
    f.line(*pt(i / 20), *pt((i + 1) / 20), "orange", 4)
    f.line(*pt(i / 20, .28), *pt((i + 1) / 20, .28), "muted", 1.5)
f.text(cx + r / 2, cy + 18, "r", 14, "ink")
f.text(pt(.5)[0] + 16, pt(.5)[1], "arc = r", 14, "ink", "start", True)
f.text(cx + 46, cy - 14, "1 rad", 12, "ink", "start")
f.save(CH)

f = Figure("waves", 440, 220)
X = lambda x: 30 + x * 95
Y = lambda y: 108 - y * 66
f.line(30, Y(0), 420, Y(0)); f.line(30, 24, 30, 192)
for period, color, width in ((4, "orange", 2.5), (1, "muted", 1.8)):
    pts = [(i / 40, sin(2 * pi * i / 40 / period)) for i in range(161)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        f.line(round(X(a), 1), round(Y(b), 1), round(X(c), 1), round(Y(d), 1), color, width)
for x in (1, 2, 3, 4):
    f.line(X(x), 186, X(x), 192); f.text(X(x), 204, str(x), 12, "muted")
f.text(40, 16, "period 4", 13, "ink", "start", True)
f.text(130, 16, "period 1", 13, "muted", "start")
f.text(225, 217, "x", 12, "muted"); f.line(30, 189, 420, 189, "crust", 1)
f.save(f"{CH}/Sine, Cosine and the Unit Circle")

f = Figure("boundary", 440, 260)
X = lambda x: 80 + x * 55
Y = lambda y: 236 - y * 48
f.line(40, Y(0), 420, Y(0)); f.line(X(0), 10, X(0), 250)
line = lambda x: (10 - 3 * x) / 4
f.line(X(-0.6), Y(line(-0.6)), X(3.9), Y(line(3.9)), "orange", 2.5)
m = (2, 1)
# equal pixel scales are not used, so the normal is computed in pixels
dx, dy = X(3.9) - X(-0.6), Y(line(3.9)) - Y(line(-0.6))
n = (dy, -dx); size = (n[0] ** 2 + n[1] ** 2) ** .5
nx, ny = n[0] / size, n[1] / size
f.line(X(m[0]), Y(m[1]), round(X(m[0]) + 70 * nx, 1), round(Y(m[1]) + 70 * ny, 1), "ink", 2, True)
f.text(X(m[0]) + 70 * nx + 10, Y(m[1]) + 70 * ny, "w", 15, "ink", "start", True)
f.dot(X(4), Y(3), 5); f.text(X(4), Y(3) - 12, "score > 0", 13, "ink")
f.dot(X(0.8), Y(0.6), 5); f.text(X(0.8) + 10, Y(0.6) + 4, "score < 0", 13, "ink", "start")
f.text(X(4.0), Y(line(3.9)) - 8, "score = 0", 13, "muted", "start")
f.save(CH)
