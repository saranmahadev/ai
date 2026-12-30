"""Diagrams for Math: Math in AI."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Math in AI"

f = Figure("network", 440, 200)
def node(x, y, title, value, style="plain"):
    f.box(x, y, 66, 34, title, style=style, size=14)
    f.text(x + 33, y + 50, value, 12, "ink")
node(20, 20, "x₁", "1")
node(20, 110, "x₂", "2")
node(180, 20, "h₁", "0 (off)")
node(180, 110, "h₂", "2.5", "accent")
node(350, 65, "ŷ", "0.73", "accent")
for x1, y1 in ((86, 37), (86, 127)):
    for y2 in (37, 127):
        f.line(x1, y1, 180, y2, "muted", 1.5, True)
for y1 in (37, 127):
    f.line(246, y1, 350, 82, "muted", 1.5, True)
f.text(133, 190, "W₁, b₁, ReLU", 12, "muted")
f.text(300, 190, "w₂, b₂, sigmoid", 12, "muted")
f.save(CH)

f = Figure("attention", 440, 230)
f.box(10, 92, 74, 36, "query", style="accent", size=14)
for i, (weight, y) in enumerate(((".40", 20), (".20", 92), (".40", 164))):
    f.box(160, y, 74, 36, f"key {i + 1}", size=13)
    f.box(250, y, 74, 36, f"value {i + 1}", size=13)
    f.line(86, 110, 158, y + 18, "muted", 1.5, True)
    f.line(326, y + 18, 364, 110, "orange" if weight == ".40" else "muted", 3 if weight == ".40" else 1.5, True)
    f.text(338 if i == 1 else 344, y + (14 if i == 0 else 10 if i == 1 else 32), weight, 12, "ink")
f.box(366, 92, 66, 36, "output", style="accent", size=13)
f.save(CH)
