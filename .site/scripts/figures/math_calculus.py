"""Diagrams for Math: Calculus."""
import sys, pathlib
from math import cos, sin, pi
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Calculus"

f = Figure("slices", 440, 250)
cx, cy = 200, 125
for r in (28, 56, 84, 112):
    pts = [(round(cx + r * 1.5 * cos(2 * pi * k / 72), 1), round(cy + r * .95 * sin(2 * pi * k / 72), 1)) for k in range(73)]
    for a, b in zip(pts, pts[1:]):
        f.line(*a, *b, "muted", 1.2)
px, py = 270, 82
f.line(30, py, 410, py, "orange", 2.5)
f.line(px, 14, px, 236, "ink", 2.5)
f.dot(px, py, 6)
f.text(410, py - 8, "∂f/∂x", 14, "ink", "end", True)
f.text(px + 8, 22, "∂f/∂y", 14, "ink", "start", True)
f.save(CH)

f = Figure("graph", 440, 250)
def node(x, y, title, value, grad, style="plain"):
    f.box(x, y, 62, 34, title, style=style, size=14)
    f.text(x + 31, y + 50, value, 12, "ink")
    f.text(x + 31, y + 66, grad, 12, "link")
node(10, 12, "w", "2", "−18")
node(10, 126, "x", "3", "−12")
node(108, 62, "×", "6", "−6")
node(108, 152, "b", "1", "−6")
node(206, 62, "+", "7", "−6")
node(206, 152, "y", "10", "6")
node(304, 62, "−", "−3", "−6")
node(372, 140, "( )²", "9", "1", "accent")
for x1, y1, x2, y2 in ((72, 29, 108, 74), (72, 143, 108, 86), (170, 79, 206, 79), (170, 160, 206, 92), (268, 79, 304, 79), (268, 160, 304, 92), (366, 82, 396, 140)):
    f.line(x1, y1, x2, y2, "muted", 1.5, True)
f.text(220, 244, "first number: forward value · orange: gradient", 12, "muted")
f.save(CH)
