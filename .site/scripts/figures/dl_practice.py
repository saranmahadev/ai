"""Diagrams for Deep Learning: Deep Learning in Practice."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Deep Learning/Deep Learning in Practice"

f = Figure("pipeline", 440, 130)
steps = ["frame", "data", "train", "shrink", "abstain", "test", "monitor"]
for i, s in enumerate(steps):
    x, y = 8 + (i % 4) * 110, 12 if i < 4 else 74
    f.box(x, y, 92, 40, s, style="accent" if s == "test" else "plain", size=13)
    if i % 4 != 3 and i < len(steps) - 1:
        f.arrow(x + 94, y + 20, x + 108, y + 20)
f.arrow(384, 54, 62, 72)
f.save(CH)
