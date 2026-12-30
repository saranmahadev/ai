"""Diagrams for Math: Algebra and Functions."""
import sys, pathlib
from math import exp, log
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Algebra and Functions"

def curve(f, fn, a, b, X, Y, color, width, lo, hi, steps=60):
    pts = [(a + (b - a) * i / steps, fn(a + (b - a) * i / steps)) for i in range(steps + 1)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        if lo <= y1 <= hi and lo <= y2 <= hi:
            f.line(round(X(x1), 1), round(Y(y1), 1), round(X(x2), 1), round(Y(y2), 1), color, width)

f = Figure("transform", 440, 280)
X = lambda x: 100 + x * 52
Y = lambda y: 240 - y * 24
f.line(20, Y(0), 420, Y(0)); f.line(X(0), 12, X(0), 250)
for x in (1, 2, 3, 4, 5):
    f.text(X(x), 258, str(x), 12, "muted")
curve(f, lambda x: x * x, -1.5, 3.1, X, Y, "muted", 2, 0, 9.6)
curve(f, lambda x: 2 * (x - 3) ** 2 + 1, 0.9, 5.1, X, Y, "orange", 2.5, 0, 9.6)
f.dot(X(3), Y(1), 5)
f.text(X(3), Y(1) - 14, "(3, 1)", 12, "ink")
f.text(X(-1.25), 24, "x²", 13, "muted")
f.text(420, Y(1.2), "2(x − 3)² + 1", 13, "ink", "end", True)
f.save(CH)

f = Figure("slope", 440, 270)
X = lambda x: 60 + x * 70
Y = lambda y: 236 - y * 21
f.line(40, Y(0), 420, Y(0)); f.line(X(0), 12, X(0), 250)
f.line(X(0), Y(1), X(4.7), Y(10.4), "orange", 2.5)
f.line(X(1), Y(3), X(4), Y(3), "muted", 1.5); f.line(X(4), Y(3), X(4), Y(9), "muted", 1.5)
f.dot(X(1), Y(3), 5); f.dot(X(4), Y(9), 5)
f.text(X(1) - 8, Y(3) - 8, "(1, 3)", 12, "ink", "end")
f.text(X(4) - 10, Y(9) - 6, "(4, 9)", 12, "ink", "end")
f.text(X(2.5), Y(3) + 18, "run = 3", 13, "ink")
f.text(X(4) + 8, Y(6), "rise = 6", 13, "ink", "start")
f.text(X(0) - 8, Y(1) + 4, "1", 12, "muted", "end")
f.save(CH)

f = Figure("activations", 440, 330)
panels = [("sigmoid", lambda x: 1 / (1 + exp(-x)), 0, 0),
          ("tanh", lambda x: (exp(x) - exp(-x)) / (exp(x) + exp(-x)), 1, 0),
          ("ReLU", lambda x: max(0, x), 0, 1),
          ("softplus", lambda x: log(1 + exp(x)), 1, 1)]
for name, fn, col, row in panels:
    cx, cy = 115 + col * 215, 110 + row * 160
    X = lambda x, cx=cx: cx + x * 22
    Y = lambda y, cy=cy: cy - y * 26
    f.line(cx - 92, cy, cx + 92, cy, "crust", 1); f.line(cx, cy - 92, cx, cy + 36, "crust", 1)
    for level in (1, -1) if name == "tanh" else (1,):
        f.line(cx - 92, Y(level), cx + 92, Y(level), "crust", 1)
        f.text(cx + (6 if level < 0 else -6), Y(level) - 4, str(level), 12, "muted", "start" if level < 0 else "end")
    curve(f, fn, -4, 4, X, Y, "orange", 2.5, -1.2, 3.3)
    f.text(cx - 88, cy - 82, name, 13, "ink", "start", True)
f.save(f"{CH}/Functions AI Loves")
