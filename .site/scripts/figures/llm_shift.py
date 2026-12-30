"""Diagram for Causal Language Modeling as a Pretraining Objective."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("shifted-targets", 440, 180)
f.text(12, 46, "input", 13, "muted", anchor="start")
f.text(12, 156, "target", 13, "muted", anchor="start")
for i, (a, b) in enumerate([("the", "cat"), ("cat", "sat"), ("sat", "down"), ("down", ".")]):
    x = 82 + 90 * i
    f.box(x, 24, 76, 36, a)
    f.arrow(x + 38, 62, x + 38, 130)
    f.box(x, 134, 76, 36, b, style="soft")
f.text(264, 101, "predict the word that comes next", 13, "link")
f.save("LLMs/Pretraining Data and Objectives")
