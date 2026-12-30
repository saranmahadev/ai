"""Diagrams for Neural Networks: pretraining and self-organization."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("greedy", 440, 170)
for col, trained in enumerate((1, 2, 3)):
    x = 16 + col * 146
    f.box(x, 126, 120, 30, "data", size=12)
    for k in range(trained):
        y = 90 - k * 36
        f.box(x, y, 120, 30, f"layer {k + 1}", style="accent" if k == trained - 1 else "soft", size=12)
f.arrow(138, 105, 160, 105); f.arrow(284, 105, 306, 105)
f.save("Neural Networks/Layer-Wise and Unsupervised Pretraining")

f = Figure("som", 440, 200)
pts = {(r, c): (90 + c * 56, 30 + r * 46) for r in range(4) for c in range(5)}
pts[(1, 2)] = (222, 92); pts[(1, 3)] = (264, 84); pts[(0, 2)] = (212, 44); pts[(2, 2)] = (214, 122); pts[(1, 1)] = (158, 80)
for (r, c), p in pts.items():
    if (r, c + 1) in pts:
        f.line(*p, *pts[(r, c + 1)], "muted", 1)
    if (r + 1, c) in pts:
        f.line(*p, *pts[(r + 1, c)], "muted", 1)
for key, (x, y) in pts.items():
    f.dot(x, y, 8 if key == (1, 2) else 5, "orange" if key == (1, 2) else "ink")
f.dot(252, 106, 7, "orange")
f.line(252, 106, 222, 92, "orange", 2, False)
f.text(262, 108, "input", 12, "link", "start")
f.text(220, 196, "the winner and its neighbours move towards it", 12, "muted")
f.save("Neural Networks/Self-Organization and Competitive Learning")
