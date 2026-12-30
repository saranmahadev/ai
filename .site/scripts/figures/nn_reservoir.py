"""Diagram for Neural Networks: Alternative Architectures."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("reservoir", 440, 180)
f.box(10, 70, 70, 40, "input", size=13)
f.rect(130, 14, 180, 152, "soft", 16)
pts = [(165, 50), (225, 38), (278, 62), (182, 100), (240, 92), (272, 134), (200, 138)]
for i, j in ((0, 1), (1, 2), (2, 4), (4, 3), (3, 0), (4, 5), (5, 6), (6, 3), (1, 4)):
    f.line(*pts[i], *pts[j], "muted", 1.2)
for x, y in pts:
    f.dot(x, y, 7, "ink")
f.arrow(82, 90, 128, 90)
f.box(362, 70, 70, 40, "output", size=13)
f.line(312, 90, 360, 90, "orange", 3, True)
f.text(220, 178, "fixed, random", 12, "muted")
f.text(336, 62, "trained", 12, "link")
f.save("Neural Networks/Alternative Architectures")
