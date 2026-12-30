"""Diagrams for Math: Statistics."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Statistics"

f = Figure("confounder", 420, 170)
f.box(150, 8, 120, 38, "Difficulty", style="accent", size=15)
f.box(20, 112, 130, 38, "New tool", size=15)
f.box(270, 112, 130, 38, "Solved", size=15)
f.line(180, 50, 100, 108, "muted", 1.5, True)
f.line(240, 50, 320, 108, "muted", 1.5, True)
f.line(154, 131, 266, 131, "orange", 2.5, True)
f.text(210, 160, "the effect we want", 12, "muted")
f.save(CH)

f = Figure("resampling", 420, 220)
def row(y, values, label, median, style):
    f.text(104, y + 20, label, 13, "muted", "end")
    for i, v in enumerate(values):
        f.box(114 + i * 42, y, 36, 30, v, style=style, size=14)
    f.text(346, y + 20, "median " + median, 12, "ink", "start")
row(8, ["3", "5", "8", "9", "14"], "sample", "8", "accent")
row(78, ["5", "5", "9", "14", "3"], "resample 1", "5", "plain")
row(126, ["8", "3", "14", "14", "9"], "resample 2", "9", "plain")
row(174, ["9", "8", "3", "8", "5"], "resample 3", "8", "plain")
f.line(12, 58, 408, 58, "muted", 1)
f.save(CH + "/Bootstrap and Resampling")

f = Figure("graphs", 440, 190)
def node(x, y, name, style="plain"): f.box(x, y, 32, 32, name, style=style, size=14)
def arrow(a, b): f.line(*a, *b, "muted", 1.5, True)
for x0, title, rule, kind in ((8, "confounder", "adjust", 0), (156, "mediator", "do not adjust", 1), (304, "collider", "do not adjust", 2)):
    third = {0: "C", 1: "M", 2: "K"}[kind]
    ty = {0: 14, 1: 58, 2: 104}[kind]
    y = {0: 90, 1: 58, 2: 30}[kind]
    node(x0, y, "T"); node(x0 + 96, y, "Y"); node(x0 + 48, ty, third, "accent")
    if kind == 0:
        arrow((x0 + 52, ty + 32), (x0 + 20, y)); arrow((x0 + 76, ty + 32), (x0 + 108, y)); arrow((x0 + 34, y + 16), (x0 + 94, y + 16))
    elif kind == 1:
        arrow((x0 + 34, 74), (x0 + 46, 74)); arrow((x0 + 82, 74), (x0 + 94, 74))
    else:
        arrow((x0 + 20, y + 32), (x0 + 52, ty)); arrow((x0 + 108, y + 32), (x0 + 76, ty))
    f.text(x0 + 64, 164, title, 13, "ink", "middle", True)
    f.text(x0 + 64, 182, rule, 12, "muted")
f.save(CH)
