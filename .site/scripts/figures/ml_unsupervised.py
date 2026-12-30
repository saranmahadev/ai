"""Diagrams for Machine Learning: Unsupervised Learning."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("dendrogram", 440, 230)
X = {"a": 50, "b": 120, "c": 210, "d": 280, "e": 380}
for k, x in X.items():
    f.text(x, 216, k, 14, "ink")
base = 195
def join(x1, y1, x2, y2, h):
    f.line(x1, y1, x1, h, "ink", 2); f.line(x2, y2, x2, h, "ink", 2); f.line(x1, h, x2, h, "ink", 2)
    return (x1 + x2) // 2, h
ab = join(50, base, 120, base, 165)
cd = join(210, base, 280, base, 150)
abcd = join(*ab, *cd, 95)
join(*abcd, 380, base, 30)
f.line(20, 122, 420, 122, "orange", 2)
f.text(312, 114, "cut: three clusters", 12, "link")
f.save("Machine Learning/Unsupervised Learning")
