"""Diagrams for Machine Learning in Practice."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("workflow", 440, 200)
steps = [("frame", "soft"), ("data", "soft"), ("split", "soft"), ("baseline", "plain"),
         ("model", "plain"), ("evaluate", "accent"), ("deploy", "plain"), ("monitor", "plain")]
pos = [(10, 20), (120, 20), (230, 20), (340, 20), (340, 90), (230, 90), (120, 90), (10, 90)]
for (name, style), (x, y) in zip(steps, pos):
    f.box(x, y, 90, 40, name, style=style, size=13)
for i in range(7):
    (x1, y1), (x2, y2) = pos[i], pos[i + 1]
    if y1 != y2:
        f.arrow(x1 + 45, y1 + 42, x2 + 45, y2 - 2)
    elif x2 > x1:
        f.arrow(x1 + 92, y1 + 20, x2 - 2, y2 + 20)
    else:
        f.arrow(x1 - 2, y1 + 20, x2 + 92, y2 + 20)
f.line(55, 88, 55, 75, "link", 1.5); f.line(55, 75, 165, 75, "link", 1.5); f.line(165, 75, 165, 62, "link", 1.5, True)
f.text(100, 155, "monitoring sends you back", 12, "muted")
f.text(275, 148, "test set: once, here", 12, "link")
f.save("Machine Learning/Machine Learning in Practice")
