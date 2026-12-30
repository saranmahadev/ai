"""Diagrams for Deep Learning: Training Deep Networks."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure
import numpy as np

CH = "Deep Learning/Training Deep Networks"

def curve(f, xs, ys, color, width=2.5):
    for (x1, y1), (x2, y2) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
        f.line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), color, width)

def panel(f, x0, title, fn):
    f.line(x0, 120, x0 + 125, 120, "muted", 1); f.line(x0, 120, x0, 20, "muted", 1)
    xs = [x0 + 125 * k / 100 for k in range(101)]
    curve(f, xs, [120 - 90 * fn(k / 100) for k in range(101)], "orange")
    f.text(x0 + 62, 145, title, 13, "ink")

f = Figure("schedules", 440, 155)
panel(f, 15, "step decay", lambda t: 1 if t < 0.4 else 0.4 if t < 0.75 else 0.12)
panel(f, 160, "cosine", lambda t: 0.5 * (1 + math.cos(math.pi * t)))
panel(f, 305, "warmup, cosine", lambda t: t / 0.15 if t < 0.15 else 0.5 * (1 + math.cos(math.pi * (t - 0.15) / 0.85)))
f.save(CH)

exec(open(pathlib.Path(__file__).with_name("dl_training_runs.py")).read())
f = Figure("curves", 440, 220)
f.line(45, 180, 425, 180, "muted", 1.5, True); f.line(45, 180, 45, 15, "muted", 1.5, True)
f.text(235, 205, "training step", 12, "muted"); f.text(52, 20, "loss", 12, "muted", "start")
for lr, color, label, ly in ((0.3, "orange", "good rate", 40), (0.003, "ink", "too small", 58), (3.0, "muted", "too large", 76)):
    run = train(lr=lr)
    ks = range(0, 300, 3)
    curve(f, [45 + 370 * k / 300 for k in ks], [180 - 150 * min(run[k], 1.1) for k in ks], color, 2)
    f.line(290, ly - 4, 320, ly - 4, color, 3); f.text(328, ly, label, 12, "ink", "start")
f.save(CH)
