"""Diagrams for Deep Learning: Sequence Models."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Deep Learning/Sequence Models"

f = Figure("unroll", 440, 170)
for k, x in enumerate((60, 190, 320)):
    f.box(x, 62, 70, 44, "cell", style="accent", size=14)
    f.arrow(x + 35, 138, x + 35, 108); f.text(x + 35, 156, f"x{'₁₂₃'[k]}", 14, "ink")
    f.arrow(x + 35, 60, x + 35, 32); f.text(x + 35, 22, f"y{'₁₂₃'[k]}", 14, "ink")
for x1, x2, label in ((14, 58, "h₀"), (132, 188, "h₁"), (262, 318, "h₂"), (392, 430, "h₃")):
    f.arrow(x1, 84, x2, 84); f.text((x1 + x2) / 2, 76, label, 13, "muted")
f.save(CH)

f = Figure("seq2seq", 440, 170)
for k, (x, w) in enumerate(((10, "I"), (58, "am"), (106, "here"))):
    f.box(x, 62, 40, 40, "", size=12)
    f.arrow(x + 20, 134, x + 20, 104); f.text(x + 20, 152, w, 13, "ink")
f.text(78, 46, "encoder", 12, "muted")
f.arrow(148, 82, 180, 82)
f.box(182, 60, 68, 44, "vector", style="accent", size=13)
f.arrow(252, 82, 284, 82)
for x, w in ((286, "je"), (334, "suis"), (382, "là")):
    f.box(x, 62, 40, 40, "", size=12)
    f.arrow(x + 20, 60, x + 20, 32); f.text(x + 20, 22, w, 13, "ink")
f.text(354, 126, "decoder", 12, "muted")
f.save(CH)
