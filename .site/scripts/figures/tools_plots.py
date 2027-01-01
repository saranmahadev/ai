import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
S = {"A": (x, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
     "B": (x, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
     "C": (x, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
     "D": ([8] * 7 + [19] + [8] * 3, [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89])}
f = Figure("anscombe", 460, 280)
for i, (name, (a, b)) in enumerate(S.items()):
    ox, oy = 8 + (i % 2) * 228, 8 + (i // 2) * 136
    f.rect(ox, oy, 216, 124, "plain", 6)
    px = lambda v: ox + 10 + (v - 3) * 196 / 17
    py = lambda v: oy + 114 - (v - 2) * 104 / 12
    f.line(px(3.2), py(3 + 0.5 * 3.2), px(19.8), py(3 + 0.5 * 19.8), "crust", 2)
    for u, w in zip(a, b): f.dot(round(px(u), 1), round(py(w), 1), 4)
    f.text(ox + 12, oy + 20, name, 13, "muted", "start", True)
f.save("Programming and Tools/Working with Data")
