"""Diagram for Transformers: Tokenization."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("patches", 440, 170)
for r in range(3):
    for c in range(3):
        f.rect(16 + c * 46, 16 + r * 46, 44, 44, "accent" if (r + c) % 2 == 0 else "soft", 4)
f.arrow(160, 85, 196, 85)
for i in range(9):
    f.rect(202 + i * 26, 70, 22, 30, "accent" if i % 2 == 0 else "soft", 4)
f.text(84, 166, "image", 12, "ink")
f.text(318, 124, "a sequence of patches", 12, "ink")
f.save("Transformers/Tokenization")
