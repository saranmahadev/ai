"""Diagrams for Math: Probability."""
import sys, pathlib
from math import cos, sin, pi, exp, sqrt
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Probability"

f = Figure("test-tree", 420, 250)
f.box(145, 8, 130, 36, "1,000 people", size=14)
f.box(40, 94, 130, 36, "10 ill", size=14)
f.box(250, 94, 130, 36, "990 healthy", size=14)
f.line(190, 44, 115, 94, "muted", 1.5, True)
f.line(230, 44, 305, 94, "muted", 1.5, True)
for x, title, sub, style in ((8, "9", "positive", "accent"), (110, "1", "negative", "plain"), (212, "89", "positive", "accent"), (314, "901", "negative", "plain")):
    f.box(x, 180, 96, 46, title, sub=sub, style=style, size=15)
for x1, x2 in ((85, 56), (125, 158), (295, 260), (335, 362)):
    f.line(x1, 130, x2, 180, "muted", 1.5, True)
f.save(CH)

f = Figure("chain", 420, 150)
f.box(70, 55, 100, 40, "Sunny", style="accent", size=15)
f.box(250, 55, 100, 40, "Rainy", size=15)
f.line(170, 64, 250, 64, "muted", 1.5, True)
f.line(250, 88, 170, 88, "muted", 1.5, True)
f.text(210, 56, "0.2", 14, "ink")
f.text(210, 108, "0.4", 14, "ink")
for cx, side, label in ((70, -1, "0.8"), (350, 1, "0.6")):
    # a loop: most of a circle leaving from the box edge and returning to it
    ox, pts = cx + side * 20, []
    for k in range(31):
        t = -2.4 + 4.8 * k / 30
        pts.append((round(ox + side * 24 * cos(t), 1), round(75 + 24 * sin(t), 1)))
    for a, b in zip(pts[:-2], pts[1:-1]):
        f.line(*a, *b, "muted", 1.5)
    f.line(*pts[-2], *pts[-1], "muted", 1.5, True)
    f.text(ox + side * 4, 42, label, 14, "ink")
f.save(CH)

f = Figure("ellipses", 440, 180)
def ellipse(cx, cy, a, b, angle, color):
    pts = []
    for k in range(61):
        t = 2 * pi * k / 60
        x, y = a * cos(t), b * sin(t)
        pts.append((round(cx + x * cos(angle) - y * sin(angle), 1), round(cy - x * sin(angle) - y * cos(angle), 1)))
    for p, q in zip(pts, pts[1:]):
        f.line(*p, *q, color, 1.5)
for cx, a, b, ang, label in ((70, 1, 1, 0, "independent"), (220, 1.6, .65, 0, "unequal spread"), (370, 1.6, .5, pi / 6, "correlated")):
    for r in (14, 28, 42):
        ellipse(cx, 80, r * a * (1 if a == 1 else .9), r * b * (1 if a == 1 else .9), ang, "orange" if r == 28 else "muted")
    f.dot(cx, 80, 4)
    f.text(cx, 170, label, 13, "ink")
f.save(CH)

f = Figure("rejection", 420, 230)
X = lambda x: 40 + 340 * x
Y = lambda y: 190 - 95 * y
dens = lambda x: 1.5 * exp(-((x - .3) / .12) ** 2) + 1.0 * exp(-((x - .75) / .09) ** 2)
f.line(X(0), Y(0), X(1), Y(0), "muted", 1.5)
f.line(X(0), Y(1.7), X(1), Y(1.7), "ink", 2)
f.text(X(1), Y(1.7) - 8, "M q(x)", 13, "ink", "end")
for i in range(100):
    a, b = i / 100, (i + 1) / 100
    f.line(X(a), Y(dens(a)), X(b), Y(dens(b)), "orange", 2.5)
for x, share in ((.16, .4), (.27, .8), (.33, .5), (.31, .2), (.72, .7), (.78, .3)):
    f.dot(X(x), Y(dens(x) * share), 4, "orange")          # under the curve
for x, y in ((.08, 1.2), (.5, .7), (.52, 1.4), (.92, .9), (.62, 1.1), (.15, 1.55)):
    assert dens(x) + .1 < y < 1.7
    f.dot(X(x), Y(y), 4, "muted")                         # between curve and ceiling
f.text(210, 220, "orange dots are kept, grey are rejected", 13, "muted")
f.save(CH + "/Sampling and Monte Carlo")
