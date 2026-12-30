"""Diagrams for Math: Optimization. The loss curves are computed, not drawn by hand."""
import sys, pathlib
from math import cos, sin, pi, log10
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Optimization"
rng = np.random.default_rng(0)                       # the same data as the lessons
X = rng.normal(size=(200, 2)) * np.array([3.0, 0.5])
y = X @ np.array([1.0, -2.0]) + rng.normal(0, 0.1, 200)
loss = lambda w: float(np.mean((X @ w - y) ** 2))
grad = lambda w: 2 * X.T @ (X @ w - y) / len(y)

def train(method, rate, steps, beta=0.9):
    w, v, m, s, out = np.zeros(2), 0, 0, 0, []
    for t in range(1, steps + 1):
        out.append(loss(w))
        g = grad(w)
        if method == "gd": step = g
        elif method == "momentum":
            v = beta * v + g; step = v
        else:
            m, s = 0.9 * m + 0.1 * g, 0.999 * s + 0.001 * g ** 2
            step = (m / (1 - 0.9 ** t)) / (np.sqrt(s / (1 - 0.999 ** t)) + 1e-8)
        w = w - rate * step
    return out

def plot(name, series, steps, labels_y):
    f = Figure(name, 440, 270)
    lo, hi = min(labels_y), max(labels_y)
    X_ = lambda t: round(60 + 360 * t / (steps - 1), 1)
    Y_ = lambda v: round(190 - 170 * (min(max(log10(v), lo), hi) - lo) / (hi - lo), 1)
    f.line(60, 190, 420, 190, "muted", 1.5)
    f.line(60, 20, 60, 190, "muted", 1.5)
    for e in labels_y:
        f.text(52, Y_(10 ** e) + 4, f"{10.0 ** e:g}", 12, "muted", "end")
    f.text(60, 208, "0", 12, "muted"); f.text(420, 208, str(steps), 12, "muted", "end")
    f.text(240, 208, "step", 12, "muted")
    for i, (label, values, color, width) in enumerate(series):
        pts = [(X_(t), Y_(v)) for t, v in enumerate(values)]
        for a, b in zip(pts, pts[1:]):
            if not (a[1] == 20 and b[1] == 20):
                f.line(*a, *b, color, width)
        f.line(70, 226 + 18 * i - 4, 100, 226 + 18 * i - 4, color, 2.5)
        f.text(108, 226 + 18 * i, label, 12, "ink", "start")
    f.save(CH)

plot("rates", [("too small (0.01)", train("gd", .01, 60), "muted", 2),
               ("good (0.1)", train("gd", .1, 60), "orange", 2.5),
               ("too large (0.118)", train("gd", .118, 60), "ink", 1.5)], 60, [-2, -1, 0, 1, 2])
plot("curves", [("gradient descent", train("gd", .111, 100), "muted", 2),
                ("momentum", train("momentum", .167, 100, .5), "orange", 2.5),
                ("Adam", train("adam", .2, 100), "ink", 1.5)], 100, [-2, -1, 0, 1, 2])

def path(f, pts, color, width):
    for a, b in zip(pts, pts[1:]):
        f.line(*a, *b, color, width)

f = Figure("convex", 440, 190)
for x0, fn, title in ((20, lambda u: u * u, "convex"), (240, lambda u: 2.2 * (u * u - .5) ** 2 + .12 * u, "not convex")):
    P = lambda u: (round(x0 + 90 + 90 * u, 1), round(140 - 100 * fn(u), 1))
    path(f, [P(-1 + i / 40) for i in range(81)], "orange", 2.5)
    a, b = (-.9, .7) if title == "convex" else (-.72, .72)
    f.line(*P(a), *P(b), "ink", 1.5); f.dot(*P(a), 4); f.dot(*P(b), 4)
    f.text(x0 + 90, 180, title, 13, "ink")
f.save(CH)

def ellipse(f, cx, cy, a, b, angle, color, width=1.2):
    pts = []
    for k in range(73):
        t = 2 * pi * k / 72
        x, y_ = a * cos(t), b * sin(t)
        pts.append((round(cx + x * cos(angle) - y_ * sin(angle), 1), round(cy + x * sin(angle) + y_ * cos(angle), 1)))
    path(f, pts, color, width)

f = Figure("tangency", 420, 220)
for r in (30, 55, 80):
    ellipse(f, 150, 80, r, r, 0, "muted")
f.text(150, 85, "lower", 12, "muted")
d = 80 / 2 ** .5
px, py = 150 + d, 80 + d
f.line(px - 110, py + 110, px + 90, py - 90, "orange", 2.5)
f.dot(px, py, 5)
f.line(px, py, px + 40, py + 40, "ink", 2, True)
f.text(px + 46, py + 52, "both gradients", 12, "ink", "start")
f.text(px + 94, py - 92, "constraint", 13, "ink", "start")
f.save(CH)

f = Figure("l1-l2", 440, 250)
for x0, title in ((20, "L2: a circle"), (240, "L1: a diamond")):
    ox, oy, r = x0 + 60, 165, 45
    f.line(ox - 58, oy, ox + 62, oy, "muted", 1); f.line(ox, oy + 58, ox, oy - 62, "muted", 1)
    cx, cy = ox + 80, oy - 62
    if "circle" in title:
        ellipse(f, ox, oy, r, r, 0, "ink", 2)
        dist = ((cx - ox) ** 2 + (cy - oy) ** 2) ** .5
        px, py = ox + (cx - ox) * r / dist, oy + (cy - oy) * r / dist
        k = dist - r
        ellipse(f, cx, cy, k, k, 0, "orange")
        ellipse(f, cx, cy, k * .6, k * .6, 0, "orange")
    else:
        for a, b in (((0, -r), (r, 0)), ((r, 0), (0, r)), ((0, r), (-r, 0)), ((-r, 0), (0, -r))):
            f.line(ox + a[0], oy + a[1], ox + b[0], oy + b[1], "ink", 2)
        cx, cy = ox + 28, oy - r - 55
        px, py = ox, oy - r
        k = ((cx - px) ** 2 + (cy - py) ** 2) ** .5
        ang = np.arctan2(cy - py, cx - px)
        for scale in (1, .6):
            ellipse(f, cx, cy, k * scale, k * .55 * scale, float(ang), "orange")
    f.dot(px, py, 5, "orange")
    f.text(x0 + 90, 244, title, 13, "ink")
f.save(CH)
