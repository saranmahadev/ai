"""Diagrams for Machine Learning: Instance and Probability Methods."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure
import numpy as np

f = Figure("gp", 440, 240)
def k(a, b):
    return np.exp(-0.5 * (a[:, None] - b[None]) ** 2)
x = np.array([-3.0, -2, -1, 2.5]); y = np.sin(x)
q = np.linspace(-4, 4, 81)
K = k(x, x) + 1e-6 * np.eye(4)
s = k(x, q)
mean = s.T @ np.linalg.solve(K, y)
sd = np.sqrt(np.clip(1 - np.sum(s * np.linalg.solve(K, s), axis=0), 0, None))
X = lambda v: round(float(20 + (v + 4) * 50), 1)
Y = lambda v: round(float(120 - v * 45), 1)
for i in range(0, 81, 2):
    f.line(X(q[i]), Y(mean[i] + 2 * sd[i]), X(q[i]), Y(mean[i] - 2 * sd[i]), "oat" if False else "crust", 5)
for i in range(80):
    f.line(X(q[i]), Y(mean[i]), X(q[i + 1]), Y(mean[i + 1]), "orange", 2.5)
for a, b in zip(x, y):
    f.dot(X(a), Y(b), 5, "ink")
f.text(220, 232, "line: prediction · bars: two standard deviations · dots: data", 12, "muted")
f.save("Machine Learning/Instance and Probability Methods")
