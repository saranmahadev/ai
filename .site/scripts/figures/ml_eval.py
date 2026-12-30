"""Diagrams for Machine Learning: Evaluation."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure
import numpy as np

CH = "Machine Learning/Evaluation"

f = Figure("confusion", 440, 180)
f.text(215, 18, "predicted yes", 12, "muted"); f.text(355, 18, "predicted no", 12, "muted")
f.text(130, 65, "really yes", 12, "muted", "end"); f.text(130, 130, "really no", 12, "muted", "end")
f.box(145, 30, 140, 58, "true positive", style="accent", size=13)
f.box(285, 30, 140, 58, "false negative", size=13)
f.box(145, 95, 140, 58, "false positive", size=13)
f.box(285, 95, 140, 58, "true negative", style="soft", size=13)
f.save(CH)

rng = np.random.default_rng(0)
z = rng.normal(0, 1.5, 100_000)
y = rng.random(100_000) < 1 / (1 + np.exp(-z))
p = 1 / (1 + np.exp(-2 * z))
bins = np.minimum((p * 8).astype(int), 7)
pts = [(p[bins == b].mean(), y[bins == b].mean()) for b in range(8)]
f = Figure("reliability", 440, 260)
X = lambda v: round(float(90 + v * 260), 1)
Y = lambda v: round(float(215 - v * 200), 1)
f.line(X(0), Y(0), X(1), Y(0), "muted", 1.5); f.line(X(0), Y(0), X(0), Y(1), "muted", 1.5)
f.line(X(0), Y(0), X(1), Y(1), "muted", 1.5)
for a, b in zip(pts, pts[1:]):
    f.line(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), "orange", 2.5)
for a, b in pts:
    f.dot(X(a), Y(b), 4, "orange")
f.text(X(0.5), 240, "predicted probability", 12, "muted")
f.text(80, 24, "observed", 12, "muted", "end")
f.text(X(1) + 8, Y(1) + 8, "perfect", 12, "muted", "start")
f.text(X(1) + 8, Y(pts[-1][1]) + 16, "model", 12, "ink", "start")
f.save(CH)

f = Figure("folds", 440, 200)
for row in range(5):
    for col in range(5):
        x, yy = 30 + col * 78, 10 + row * 34
        f.box(x, yy, 74, 28, "validate" if row == col else "train", style="accent" if row == col else "soft", size=12)
f.save(CH)
