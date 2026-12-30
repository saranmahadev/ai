"""Diagrams for Deep Learning: Convolutional Neural Networks."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Deep Learning/Convolutional Neural Networks"

f = Figure("conv", 440, 190)
for r in range(5):
    for c in range(5):
        f.rect(20 + c * 28, 15 + r * 28, 26, 26, "accent" if 1 <= r <= 3 and 1 <= c <= 3 else "plain", 3)
for r in range(3):
    for c in range(3):
        f.rect(300 + c * 34, 43 + r * 34, 32, 32, "accent" if (r, c) == (1, 1) else "plain", 3)
f.arrow(166, 85, 294, 94)
f.text(228, 70, "weighted sum", 12, "muted")
f.text(89, 180, "image", 13, "ink"); f.text(350, 180, "feature map", 13, "ink")
f.save(CH)

f = Figure("residual", 440, 130)
f.text(24, 78, "x", 16, "ink")
f.arrow(36, 72, 78, 72)
f.box(80, 52, 90, 40, "layer", size=13)
f.arrow(172, 72, 196, 72)
f.box(198, 52, 90, 40, "layer", size=13)
f.arrow(290, 72, 326, 72)
f.box(328, 52, 40, 40, "+", style="accent", size=18)
f.arrow(370, 72, 396, 72)
f.text(420, 77, "y", 16, "ink")
f.line(55, 72, 55, 20, "orange", 2); f.line(55, 20, 348, 20, "orange", 2); f.line(348, 20, 348, 50, "orange", 2, True)
f.text(200, 14, "skip", 12, "muted")
f.text(184, 118, "F(x)", 13, "ink")
f.save(CH)
