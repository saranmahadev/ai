"""Diagrams for Deep Learning: Neural Network Foundations."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Deep Learning/Neural Network Foundations"

f = Figure("xor", 440, 220)
def axes(x0, title, xl, yl):
    f.line(x0, 180, x0 + 150, 180, "muted", 1.5, True); f.line(x0, 180, x0, 30, "muted", 1.5, True)
    f.text(x0 + 75, 212, title, 13, "ink")
    f.text(x0 + 152, 196, xl, 12, "muted"); f.text(x0 - 6, 28, yl, 12, "muted", "end")
axes(40, "inputs: no line works", "x₁", "x₂")
for x, y, c in ((60, 160, "muted"), (60, 60, "orange"), (160, 160, "orange"), (160, 60, "muted")):
    f.dot(x, y, 8, c)
axes(260, "hidden units: one line", "h₁", "h₂")
f.dot(280, 160, 8, "muted"); f.dot(380, 160, 8, "orange"); f.dot(380, 60, 8, "muted")
f.text(436, 144, "two inputs", 12, "ink", "end")
f.line(318, 180, 424, 86, "ink", 2)
f.save(CH)

f = Figure("activations", 440, 180)
def panel(x0, name, fn, lo, hi):
    X = lambda z: x0 + (z + 4) / 8 * 120
    Y = lambda v: 130 - (v - lo) / (hi - lo) * 100
    f.line(x0, Y(0), x0 + 120, Y(0), "muted", 1)
    f.line(X(0), 25, X(0), 135, "muted", 1)
    pts = [(X(-4 + k / 5), Y(fn(-4 + k / 5))) for k in range(41)]
    for a, b in zip(pts, pts[1:]):
        f.line(round(a[0], 1), round(a[1], 1), round(b[0], 1), round(b[1], 1), "orange", 2.5)
    f.text(x0 + 60, 165, name, 13, "ink")
panel(15, "sigmoid", lambda z: 1 / (1 + math.exp(-z)), -1.1, 1.1)
panel(160, "tanh", math.tanh, -1.1, 1.1)
panel(305, "ReLU", lambda z: max(z, 0), -1, 4.2)
f.save(CH)
