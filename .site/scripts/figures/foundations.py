import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

# linear program: x loaves, y cakes
f = Figure("lp", 460, 290)
X = lambda v: 50 + v * 3.6
Y = lambda v: 250 - v * 3.6
f.line(X(0), Y(0), X(108), Y(0)); f.line(X(0), Y(0), X(0), Y(64))
corners = [(0, 0), (80, 0), (40, 40), (0, 50), (0, 0)]
for (a, b), (c, d) in zip(corners, corners[1:]):
    f.line(X(a), Y(b), X(c), Y(d), "ink", 2.5)
for z in (120, 200, 280):
    y0 = z / 5; x1 = min(z / 2, 105); y1 = (z - 2 * x1) / 5
    f.line(X(0), Y(y0), X(x1), Y(y1), "orange" if z == 280 else "muted", 2 if z == 280 else 1)
f.dot(X(40), Y(40), 6)
f.text(X(40) + 12, Y(40) - 10, "best corner: 40 and 40", 13, "ink", "start", True)
f.text(X(22), Y(18), "allowed", 13, "muted")
f.text(X(108), Y(0) + 24, "loaves", 13, "muted", "end"); f.text(X(0) + 8, Y(62), "cakes", 13, "muted", "start")
f.text(X(74), Y(28), "earns 280", 13, "muted", "start")
f.save("Math/Optimization")
