"""Diagrams for Deep Learning: Attention and the Road to Transformers."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Deep Learning/Attention and the Road to Transformers"

f = Figure("alignment", 440, 250)
n, s = 8, 24
for r in range(n):
    for c in range(n):
        f.rect(130 + c * s, 30 + r * s, s - 2, s - 2, "fill" if c == n - 1 - r else "plain", 3)
f.text(226, 20, "input position →", 12, "muted")
f.text(120, 130, "output step ↓", 12, "muted", "end")
f.text(226, 244, "reversing: look from the end back", 12, "ink")
f.save(CH)

f = Figure("causal-mask", 440, 180)
words = ["the", "dog", "is", "old"]
for r in range(4):
    f.text(150, 52 + r * 32, words[r], 13, "ink", "end")
    f.text(180 + r * 40, 24, words[r], 13, "ink")
    for c in range(4):
        f.rect(162 + c * 40, 34 + r * 32, 36, 28, "accent" if c <= r else "soft", 4)
f.text(360, 70, "may look", 12, "link", "start"); f.text(360, 88, "(orange)", 12, "muted", "start")
f.text(220, 176, "row looks at column", 12, "muted")
f.save(CH + "/Self-Attention from Scratch")

f = Figure("gpt", 440, 360)
def stage(y, label, style="plain", h=36):
    f.box(120, y, 200, h, label, style=style, size=13)
stage(10, "token + position vectors", "soft")
f.arrow(220, 48, 220, 66)
f.rect(96, 68, 248, 140, "soft", 10)
stage(84, "causal self-attention", "accent")
f.arrow(220, 122, 220, 152)
stage(154, "feed-forward")
f.text(358, 134, "× N", 16, "link", "start")
f.text(358, 156, "each adds", 11, "muted", "start"); f.text(358, 171, "to its input", 11, "muted", "start")
f.arrow(220, 210, 220, 232)
stage(234, "normalise, linear")
f.arrow(220, 272, 220, 294)
stage(296, "next-token probabilities", "soft")
f.save(CH)

f = Figure("paths", 440, 170)
for k in range(5):
    f.dot(20 + k * 42, 80, 9, "ink")
    if k:
        f.arrow(20 + (k - 1) * 42 + 10, 80, 20 + k * 42 - 10, 80)
f.text(104, 150, "recurrent: a chain", 13, "ink")
pts = [(300 + dx, y) for dx, y in ((60, 25), (120, 68), (97, 125), (23, 125), (0, 68))]
for i in range(5):
    for j in range(i + 1, 5):
        f.line(*pts[i], *pts[j], "orange", 1.2)
for x, y in pts:
    f.dot(x, y, 9, "ink")
f.text(360, 160, "attention: all pairs", 13, "ink")
f.save(CH)
