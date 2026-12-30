"""Diagrams for Deep Learning: Graphs, Structure and Beyond Grids."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Deep Learning/Graphs, Structure and Beyond Grids"

f = Figure("message", 440, 170)
for x, y in ((70, 34), (70, 85), (70, 136)):
    f.arrow(x + 22, y, 196, 85 + (y - 85) * 0.22)
    f.rect(x - 22, y - 18, 44, 36, "plain", 18)
f.rect(200, 60, 50, 50, "accent", 25)
f.arrow(254, 85, 306, 85)
f.box(310, 63, 116, 44, "new vector", size=13)
f.text(70, 166, "neighbours", 12, "muted")
f.text(225, 140, "this node", 12, "muted")
f.save(CH)

f = Figure("moe", 440, 190)
f.box(6, 76, 66, 40, "input", size=13); f.box(108, 76, 80, 40, "router", style="soft", size=13)
f.arrow(74, 96, 106, 96)
for i in range(4):
    y = 8 + i * 46
    f.box(250, y, 90, 36, f"expert {i + 1}", style="accent" if i == 1 else "plain", size=13)
f.arrow(190, 90, 248, 72)
f.arrow(342, 72, 370, 90)
f.box(372, 76, 64, 40, "output", size=13)
f.save(CH)

f = Figure("selective", 440, 170)
f.line(30, 140, 420, 140, "muted", 1)
def trace(ys, color):
    pts = [(40 + i * 46, 140 - v * 100) for i, v in enumerate(ys)]
    for a, b in zip(pts, pts[1:]):
        f.line(*a, *b, color, 2.5)
trace([0.05, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0], "orange")
trace([0.05, 1.0, 0.72, 0.52, 0.37, 0.27, 0.19, 0.14, 0.1], "muted")
f.text(86, 160, "important input", 12, "ink")
f.text(420, 28, "gate keeps it", 12, "link", "end")
f.text(420, 112, "fixed decay forgets", 12, "muted", "end")
f.save(CH)
