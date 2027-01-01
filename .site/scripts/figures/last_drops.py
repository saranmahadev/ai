import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

# Jensen: travel time 90/s, chord above curve
f = Figure("jensen", 460, 250)
X = lambda s: 40 + (s - 20) * 4.2
Y = lambda t: 215 - (t - 0.7) * 62
f.line(40, 215, 440, 215); f.line(40, 215, 40, 15)
pts = [(X(s), Y(90 / s)) for s in range(25, 106, 5)]
for (a, b), (c, d) in zip(pts, pts[1:]):
    f.line(a, b, c, d, "ink", 2)
f.line(X(30), Y(3), X(90), Y(1), "orange", 2)
f.dot(X(30), Y(3)); f.dot(X(90), Y(1)); f.dot(X(60), Y(2)); f.dot(X(60), Y(1.5), 5, "ink")
f.line(X(60), Y(2), X(60), Y(1.5), "muted", 1.5)
f.text(X(60) + 10, Y(2) - 6, "average of the results", 13, "ink", "start")
f.text(X(60) - 6, Y(1.5) + 20, "result at the average", 13, "ink", "end")
f.text(430, 236, "speed", 13, "muted", "end"); f.text(50, 24, "time", 13, "muted", "start")
f.save("Math/Probability")

# residual quantization
f = Figure("residual", 470, 130)
for i, (t, s) in enumerate([("round 1", "a rough match"), ("round 2", "fixes what is left"), ("round 3", "finer still")]):
    f.box(10 + i * 158, 20, 134, 56, t, s, "accent" if i == 0 else "plain")
    if i: f.arrow(-12 + i * 158, 48, 8 + i * 158, 48)
    f.text(77 + i * 158, 106, f"code {(417, 52, 903)[i]}", 14, "ink")
    f.arrow(77 + i * 158, 78, 77 + i * 158, 92)
f.save("Generative AI/Audio and Speech Generation")
