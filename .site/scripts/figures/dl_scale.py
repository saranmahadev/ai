"""Diagrams for Deep Learning: Training at Scale."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Deep Learning/Training at Scale"

f = Figure("data_parallel", 440, 200)
for i in range(3):
    x = 14 + i * 146
    f.box(x, 8, 120, 34, f"data slice {i + 1}", size=13)
    f.arrow(x + 60, 44, x + 60, 62)
    f.box(x, 64, 120, 38, "model copy", style="soft", size=13)
    f.arrow(x + 60, 104, 220 + (i - 1) * 80, 142)
f.box(100, 146, 240, 40, "average the gradients", style="accent", size=13)
f.save(CH)
