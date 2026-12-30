"""Diagrams for Math: Numerical Computing."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Numerical Computing"

f = Figure("spacing", 440, 110)
X = lambda v: round(20 + v * 400 / 8, 1)
f.line(X(0), 50, X(8), 50, "muted", 1.5)
for lo, hi in ((1, 2), (2, 4), (4, 8)):
    for k in range(5):
        v = lo + (hi - lo) * k / 4
        f.line(X(v), 42, X(v), 58, "orange", 1.5)
for v in (1, 2, 4, 8):
    f.line(X(v), 34, X(v), 66, "ink", 2)
    f.text(X(v), 84, str(v), 13, "ink")
f.text(220, 106, "four steps in each range: the gap doubles", 12, "muted")
f.save(CH)

f = Figure("formats", 440, 210)
unit = 10.5
for row, (name, e, m) in enumerate((("float32", 8, 23), ("float16", 5, 10), ("bfloat16", 8, 7), ("FP8 E4M3", 4, 3))):
    y = 12 + row * 40
    f.text(84, y + 19, name, 13, "ink", "end")
    x = 92
    for width, style in ((1, "plain"), (e, "accent"), (m, "soft")):
        f.rect(x, y, width * unit, 28, style, 3)
        x += width * unit
f.rect(92, 180, 14, 14, "accent", 3); f.text(112, 192, "exponent: range", 12, "ink", "start")
f.rect(250, 180, 14, 14, "soft", 3); f.text(270, 192, "fraction: precision", 12, "ink", "start")
f.save(CH)
