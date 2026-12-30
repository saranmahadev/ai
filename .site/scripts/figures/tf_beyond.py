"""Diagrams for Transformers: mixture of experts, vision and multimodal inputs."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("moe", 440, 210)
f.box(10, 86, 64, 36, "token", size=12)
f.box(110, 86, 70, 36, "router", style="accent", size=12)
f.arrow(74, 104, 108, 104)
for i in range(4):
    y = 12 + i * 50
    on = i in (0, 2)
    f.box(240, y, 90, 36, f"expert {i + 1}", style="accent" if on else "plain", size=12)
    if on:
        f.line(180, 104, 238, y + 18, "orange", 2, True)
        f.line(330, y + 18, 362, 104, "muted", 1.5, True)
    else:
        f.line(180, 104, 238, y + 18, "muted", 1)
f.box(364, 86, 66, 36, "sum", size=12)
f.save("Transformers/Scaling the Block")

f = Figure("vit", 440, 130)
for r in range(2):
    for c in range(2):
        f.rect(10 + c * 34, 34 + r * 34, 32, 32, "accent" if r == c else "soft", 4)
f.box(100, 46, 90, 40, "vectors", "+ position", style="soft", size=12)
f.box(220, 46, 90, 40, "encoder", style="accent", size=13)
f.box(342, 46, 88, 40, "class", size=13)
f.arrow(80, 66, 98, 66); f.arrow(190, 66, 218, 66); f.arrow(310, 66, 340, 66)
f.text(44, 118, "patches", 12, "muted")
f.save("Transformers/Transformers Beyond Text")

f = Figure("multimodal", 440, 130)
for i in range(6):
    f.rect(40 + i * 30, 52, 26, 30, "soft", 4)
for i in range(4):
    f.rect(232 + i * 42, 52, 38, 30, "accent", 4)
f.text(128, 106, "image patches", 12, "ink")
f.text(314, 106, "words", 12, "ink")
f.text(220, 24, "one sequence of equal-width vectors", 13, "ink", bold=True)
f.save("Transformers/Transformers Beyond Text")
