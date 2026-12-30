"""Diagrams for Math: Sets, Logic and Counting."""
import sys, pathlib
from math import cos, sin, pi
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Sets, Logic and Counting"

def ring(f, cx, cy, r, color, width=2):
    p = lambda i: (round(cx + r * cos(2 * pi * i / 72), 1), round(cy + r * sin(2 * pi * i / 72), 1))
    for i in range(72):
        f.line(*p(i), *p(i + 1), color, width)

f = Figure("venn", 440, 240)
ring(f, 165, 125, 95, "orange"); ring(f, 275, 125, 95, "ink")
f.text(100, 34, "A", 16, "ink", "middle", True); f.text(340, 34, "B", 16, "ink", "middle", True)
f.text(118, 130, "only A", 13, "ink"); f.text(220, 130, "A ∩ B", 14, "ink", "middle", True); f.text(322, 130, "only B", 13, "ink")
f.save(CH)

def graph(f, pos, edges):
    for a, b in edges:
        f.line(*pos[a], *pos[b], "muted", 2)
    for name, (x, y) in pos.items():
        f.dot(x, y, 18)
        f.text(x, y + 5, name, 14, "card", "middle", True)

f = Figure("graph", 440, 220)
graph(f, {"A": (80, 50), "B": (80, 170), "C": (230, 110), "D": (370, 110)}, [("A", "B"), ("A", "C"), ("B", "C"), ("C", "D")])
f.save(f"{CH}/Graphs and Networks")

f = Figure("tree", 440, 220)
pos = {"root": (220, 36), "l": (120, 108), "r": (320, 108), "a": (70, 182), "b": (170, 182), "c": (270, 182), "d": (370, 182)}
for a, b in [("root", "l"), ("root", "r"), ("l", "a"), ("l", "b"), ("r", "c"), ("r", "d")]:
    f.line(*pos[a], *pos[b], "muted", 2)
for name, (x, y) in pos.items():
    f.dot(x, y, 12, "orange" if y > 150 else "ink")
f.text(244, 40, "root", 13, "ink", "start"); f.text(220, 214, "leaves at depth 2", 12, "muted")
f.save(CH)
