"""Diagram for Self-Attention by Hand."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "Deep Learning/Attention and the Road to Transformers/Self-Attention from Scratch"
f = Figure("attention-by-hand", 440, 300)
f.text(16, 22, "the query of “the”", 13, "muted", anchor="start")
f.box(16, 30, 92, 40, "(0, 1)", style="accent")
f.text(150, 22, "keys", 13, "muted")
f.text(238, 22, "weights", 13, "muted")
f.text(326, 22, "values", 13, "muted")
for i, (word, key, weight, value) in enumerate([("the", "(1, 0)", "0.14", "(2, 0)"), ("cat", "(0, 2)", "0.58", "(0, 2)"), ("sat", "(1, 1)", "0.28", "(2, 1)")]):
    y = 92 + 52 * i
    f.text(34, y + 24, word, 14, bold=True)
    f.arrow(108, 50, 116, y + 18)
    f.box(118, y, 64, 36, key)
    f.arrow(182, y + 18, 206, y + 18)
    f.box(208, y, 60, 36, weight, style="fill" if word == "cat" else "soft")
    f.text(280, y + 23, "×", 16, "muted")
    f.box(294, y, 64, 36, value)
    f.line(358, y + 18, 382, y + 18)
f.line(382, 110, 382, 214)
f.arrow(382, 214, 382, 248)
f.box(278, 250, 148, 40, "(0.85, 1.44)", style="accent")
f.text(262, 275, "new vector for “the”", 13, "muted", anchor="end")
f.save(FOLDER)
