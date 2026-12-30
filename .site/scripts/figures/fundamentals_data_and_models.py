"""Diagrams for AI Fundamentals: Data and Models."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Fundamentals/Data and Models"

f = Figure("image-numbers", 440, 230)
for r in range(5):
    for c in range(5):
        on = r == 2 or c == 2
        f.rect(20 + c * 34, 20 + r * 34, 32, 32, "fill" if on else "soft", 3)
        f.rect(248 + c * 34, 20 + r * 34, 32, 32, "accent" if on else "plain", 3)
        f.text(264 + c * 34, 40 + r * 34, "255" if on else "0", 12, "ink" if on else "muted")
f.text(104, 212, "what you see", 13, "muted")
f.text(332, 212, "what is stored", 13, "muted")
f.arrow(198, 104, 240, 104)
f.save(f"{CH}/Data as Raw Material")

f = Figure("feature-space", 440, 300)
x = lambda red: 60 + red * 360
y = lambda bump: 250 - bump * 240
f.line(60, 250, 424, 250); f.line(60, 250, 60, 16)
f.text(242, 284, "redness", 13, "muted")
f.text(66, 22, "bumpiness", 13, "muted", "start")
for red in (0, 0.5, 1):
    f.text(x(red), 267, f"{red:g}", 12, "muted")
for bump in (0.5, 1):
    f.text(52, y(bump) + 4, f"{bump:g}", 12, "muted", "end")
for p in [(0.80, 0.25), (0.70, 0.35), (0.66, 0.30)]:
    f.dot(x(p[0]), y(p[1]), 6, "orange")
for p in [(0.30, 0.72), (0.40, 0.62), (0.35, 0.76)]:
    f.dot(x(p[0]), y(p[1]), 6, "muted")
f.line(x(0.40), y(0.65), x(0.35), y(0.70), "ink", 1.5)
f.dot(x(0.40), y(0.65), 7, "ink")
f.text(x(0.40) + 14, y(0.65) + 4, "new fruit", 13, "ink", "start", True)
f.text(x(0.73), y(0.30) - 26, "apples", 13, "muted")
f.text(x(0.35), y(0.76) - 16, "oranges", 13, "muted")
f.save(CH)
