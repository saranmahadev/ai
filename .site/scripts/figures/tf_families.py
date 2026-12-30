"""Diagrams for Transformers: cross-attention and grouped-query attention."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("cross", 440, 150)
f.box(20, 20, 130, 44, "encoder output", style="soft", size=12)
f.box(20, 90, 130, 44, "decoder states", style="soft", size=12)
f.box(280, 55, 140, 44, "cross-attention", style="accent", size=12)
f.arrow(150, 42, 278, 68); f.arrow(150, 112, 278, 88)
f.text(222, 38, "keys, values", 12, "link")
f.text(222, 126, "queries", 12, "link")
f.save("Transformers/Architectural Families")

f = Figure("gqa", 440, 130)
for i in range(8):
    f.box(14 + i * 52, 14, 46, 30, f"q{i + 1}", style="soft", size=12)
for g, x in enumerate((62, 270)):
    f.box(x, 92, 110, 30, f"key, value {g + 1}", style="accent", size=12)
    for i in range(4):
        f.line(37 + (g * 4 + i) * 52, 46, x + 55, 90, "muted", 1.2)
f.save("Transformers/Efficient and Scaled Attention")
