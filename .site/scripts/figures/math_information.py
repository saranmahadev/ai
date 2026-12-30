"""Diagrams for Math: Information Theory."""
import sys, pathlib
from math import log2
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Information Theory"

def curve(f, pts, color, width):
    for a, b in zip(pts, pts[1:]):
        f.line(*a, *b, color, width)

f = Figure("binary-entropy", 420, 220)
X = lambda p: 60 + 320 * p
Y = lambda h: 170 - 130 * h
f.line(X(0), Y(0), X(1), Y(0), "muted", 1.5)
f.line(X(0), Y(0), X(0), Y(1.05), "muted", 1.5)
curve(f, [(round(X(p), 1), round(Y(0 if p in (0, 1) else -p * log2(p) - (1 - p) * log2(1 - p)), 1)) for p in (i / 100 for i in range(101))], "orange", 2.5)
f.dot(X(.5), Y(1), 5, "orange")
f.text(X(.5), Y(1) - 12, "1 bit", 13, "ink")
for p, label in ((0, "0"), (.5, "0.5"), (1, "1")):
    f.text(X(p), 188, label, 13, "muted")
f.text(X(.5), 210, "chance of heads", 13, "muted")
f.text(X(0) - 10, Y(1) + 5, "H", 13, "ink", "end", True)
f.save(CH)

x = np.linspace(-6, 6, 481)
dx = x[1] - x[0]
bell = lambda m, s: np.exp(-(x - m) ** 2 / (2 * s * s)) / (s * np.sqrt(2 * np.pi))
p = 0.5 * bell(-2.2, 0.7) + 0.5 * bell(2.2, 0.7)
mean = (x * p).sum() * dx
std = np.sqrt(((x - mean) ** 2 * p).sum() * dx)
forward = bell(mean, std)

def reverse_kl(m, s):
    q = bell(m, s)
    keep = q > 1e-12
    return float((q[keep] * np.log(q[keep] / p[keep])).sum() * dx)

_, m, s = min((reverse_kl(m, s), m, s) for m in np.arange(-3, 3.01, 0.1) for s in np.arange(0.4, 3.01, 0.05))
reverse = bell(m, s)
print("forward", round(float(mean), 2), round(float(std), 2), " reverse", round(float(m), 2), round(float(s), 2))

f = Figure("forward-reverse", 440, 240)
X = lambda v: round(20 + (v + 6) * 400 / 12, 1)
Y = lambda d: round(170 - d * 260, 1)
f.line(20, 170, 420, 170, "muted", 1.5)
for dens, color, width in ((p, "muted", 2.5), (forward, "orange", 2.5), (reverse, "ink", 1.5)):
    curve(f, [(X(a), Y(b)) for a, b in zip(x[::4], dens[::4])], color, width)
for y, color, label in ((192, "muted", "target p"), (210, "orange", "forward fit: covers both"), (228, "ink", "reverse fit: picks one")):
    f.line(110, y - 4, 140, y - 4, color, 2.5)
    f.text(150, y, label, 13, "ink", "start")
f.save(CH)

f = Figure("huffman", 420, 230)
def node(x, y, label, style="plain"): f.box(x, y, 66, 34, label, style=style, size=13)
node(177, 8, "1.0")
node(80, 68, "a .5", "accent"); node(264, 68, ".5")
node(180, 128, "b .25", "accent"); node(340, 128, ".25")
node(266, 188, "c .125", "accent"); node(350, 188, "d .125", "accent")
for x1, y1, x2, y2, bit, dx_ in ((195, 42, 118, 68, "0", -10), (225, 42, 292, 68, "1", 10), (282, 102, 218, 128, "0", -10), (312, 102, 366, 128, "1", 10), (358, 162, 308, 188, "0", -10), (384, 162, 388, 188, "1", 10)):
    f.line(x1, y1, x2, y2, "muted", 1.5)
    f.text((x1 + x2) / 2 + dx_, (y1 + y2) / 2 + 2, bit, 13, "link")
f.text(12, 224, "a = 0 · b = 10 · c = 110 · d = 111", 13, "muted", "start")
f.save(CH + "/Source Coding and Compression")

f = Figure("elbo", 420, 120)
f.text(10, 18, "log p(x)", 14, "ink", "start", True)
f.line(10, 32, 410, 32, "ink", 2)
f.box(10, 46, 270, 40, "ELBO", style="accent", size=14)
f.box(280, 46, 130, 40, "gap", style="plain", size=14)
f.text(345, 106, "D(q ‖ posterior)", 13, "muted")
f.save(CH)
