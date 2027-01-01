import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure, v

f = Figure("dbscan", 460, 190)
core = [(80, 110), (120, 88), (164, 80), (206, 92), (240, 120)]
for x, y in core:
    f.parts.append(f'<circle cx="{x}" cy="{y}" r="48" style="fill:none;stroke:{v("crust")};stroke-width:1.5"/>')
for (a, b), (c, d) in zip(core, core[1:]):
    f.line(a, b, c, d, "orange", 2)
for x, y in core + [(98, 128), (142, 106), (186, 62), (224, 72), (100, 66)]:
    f.dot(x, y, 5)
f.dot(282, 138, 5, "link"); f.dot(410, 60, 5, "muted")
f.text(150, 180, "core points, each near the next", 13, "muted"); f.text(318, 128, "edge", 13, "muted"); f.text(410, 88, "noise", 13, "muted")
f.save("Machine Learning/Unsupervised Learning")

f = Figure("hmm", 460, 160)
for i, (s, o) in enumerate((("healthy", "quiet"), ("healthy", "rattle"), ("worn", "rattle"), ("worn", "quiet"))):
    x = 14 + i * 114
    f.box(x, 14, 90, 42, s, style="accent", size=13); f.box(x, 104, 90, 38, o, size=13)
    f.arrow(x + 45, 58, x + 45, 102)
    if i < 3: f.arrow(x + 92, 35, x + 112, 35)
f.save("Math/Probability")
