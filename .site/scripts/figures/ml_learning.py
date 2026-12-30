"""Diagrams for Machine Learning: The Learning Problem."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Machine Learning/The Learning Problem"

f = Figure("split", 440, 100)
f.box(10, 20, 228, 40, "training", style="soft", size=14)
f.box(242, 20, 104, 40, "validation", size=13)
f.box(350, 20, 80, 40, "test", style="accent", size=14)
f.text(124, 82, "fit parameters", 12, "muted")
f.text(294, 82, "choose", 12, "muted")
f.text(390, 82, "report once", 12, "muted")
f.save(CH)

f = Figure("capacity", 440, 250)
f.line(40, 210, 420, 210, "muted", 1.5, True)
f.line(40, 210, 40, 20, "muted", 1.5, True)
f.text(230, 236, "size of the model family", 12, "muted")
f.text(48, 24, "error", 12, "muted", "start")
train = lambda u: 0.1 + 0.8 * (1 - u) ** 3
gap = lambda u: 0.04 + 0.6 * u ** 2
def curve(fn, color):
    pts = [(50 + 350 * i / 40, 205 - 170 * fn(i / 40)) for i in range(41)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        f.line(round(a, 1), round(b, 1), round(c, 1), round(d, 1), color, 2.5)
curve(train, "muted")
curve(gap, "link")
curve(lambda u: train(u) + gap(u), "orange")
best = min(range(41), key=lambda i: train(i / 40) + gap(i / 40))
f.dot(50 + 350 * best / 40, 205 - 170 * (train(best / 40) + gap(best / 40)), 6, "orange")
f.text(330, 204, "training error", 12, "muted")
f.text(400, 146, "gap", 12, "link")
f.text(250, 62, "error on new data", 12, "ink")
f.save(CH)

f = Figure("loop", 440, 200)
f.box(20, 20, 160, 46, "predict", style="accent", size=14)
f.box(260, 20, 160, 46, "measure the loss", size=14)
f.box(260, 134, 160, 46, "compute gradient", size=14)
f.box(20, 134, 160, 46, "update parameters", size=14)
f.arrow(182, 43, 258, 43)
f.arrow(340, 68, 340, 132)
f.arrow(258, 157, 182, 157)
f.arrow(100, 132, 100, 68)
f.save(CH)
