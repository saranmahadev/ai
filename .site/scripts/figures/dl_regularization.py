"""Diagrams for Deep Learning: Regularization and Generalization."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Deep Learning/Regularization and Generalization"

f = Figure("double-descent", 440, 210)
f.line(45, 170, 425, 170, "muted", 1.5, True); f.line(45, 170, 45, 15, "muted", 1.5, True)
f.text(235, 198, "model size", 12, "muted"); f.text(52, 20, "test error", 12, "muted", "start")
pts = [(55, 80), (90, 118), (125, 125), (160, 108), (190, 70), (205, 30), (220, 72), (250, 112), (300, 132), (360, 142), (415, 146)]
for a, b in zip(pts, pts[1:]):
    f.line(*a, *b, "orange", 2.5)
f.line(205, 170, 205, 35, "crust", 1.5)
f.text(212, 36, "just fits the data", 12, "ink", "start")
f.text(108, 158, "classical", 12, "muted"); f.text(330, 158, "very large", 12, "muted")
f.save(CH)

f = Figure("norm-axes", 440, 180)
def grid(x0, title, highlight):
    for r in range(3):
        for c in range(4):
            f.rect(x0 + c * 40, 40 + r * 32, 36, 28, "accent" if highlight(r, c) else "plain", 4)
    f.text(x0 + 78, 160, title, 13, "ink")
    f.text(x0 + 78, 28, "features →", 11, "muted")
grid(40, "batch norm", lambda r, c: c == 1)
grid(250, "layer norm", lambda r, c: r == 1)
f.text(20, 100, "↓", 14, "muted")
f.text(20, 82, "ex.", 11, "muted")
f.save(CH)
