"""Diagrams for Neural Networks: Energy-Based Networks."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Neural Networks/Energy-Based Networks"

f = Figure("hopfield", 440, 200)
pts = [(220 + 80 * math.cos(a), 100 + 80 * math.sin(a)) for a in (math.radians(d) for d in (-90, -18, 54, 126, 198))]
for i, a in enumerate(pts):
    for b in pts[i + 1:]:
        f.line(*a, *b, "muted", 1.2)
for i, (x, y) in enumerate(pts):
    f.rect(x - 17, y - 17, 34, 34, "accent" if i in (0, 2) else "plain", 17)
    f.text(x, y + 5, "+1" if i % 2 == 0 else "−1", 13, "ink")
f.save(CH)

f = Figure("rbm", 440, 170)
top = [100 + i * 80 for i in range(4)]
bottom = [60 + i * 64 for i in range(6)]
for x in top:
    for z in bottom:
        f.line(x, 40, z, 116, "muted", 0.8)
for x in top:
    f.rect(x - 15, 25, 30, 30, "accent", 15)
for x in bottom:
    f.rect(x - 15, 101, 30, 30, "plain", 15)
f.text(386, 44, "hidden", 12, "ink", "start")
f.text(220, 156, "visible (the data)", 12, "ink")
f.save(CH)
