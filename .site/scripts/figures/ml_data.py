"""Diagrams for Machine Learning: Data and Features."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Machine Learning/Data and Features"

f = Figure("ring", 440, 250)
for k in range(18):
    a = 2 * math.pi * k / 18
    f.dot(round(220 + 100 * math.cos(a)), round(122 + 100 * math.sin(a)), 6, "muted")
for k, r in enumerate((10, 36, 24, 44, 30, 16, 40, 28, 46, 20, 34)):
    a = 2 * math.pi * k / 11 + 0.3
    f.dot(round(220 + r * math.cos(a)), round(122 + r * math.sin(a)), 6, "orange")
for k in range(48):
    a, b = 2 * math.pi * k / 48, 2 * math.pi * (k + 0.55) / 48
    f.line(round(220 + 72 * math.cos(a), 1), round(122 + 72 * math.sin(a), 1), round(220 + 72 * math.cos(b), 1), round(122 + 72 * math.sin(b), 1), "ink", 2)
f.text(330, 30, "r² = constant", 12, "ink", "start")
f.save(CH)

f = Figure("walk", 440, 170)
for row, train in enumerate((150, 220, 290)):
    y = 14 + row * 44
    f.box(10, y, train, 32, "train", style="soft", size=13)
    f.box(14 + train, y, 66, 32, "test", style="accent", size=13)
f.line(10, 150, 420, 150, "muted", 1.5, True)
f.text(215, 166, "time", 12, "muted")
f.save(CH)
