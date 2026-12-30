"""Diagrams for Math: Arithmetic and Number Sense."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Math/Arithmetic and Number Sense"

f = Figure("number-families", 440, 270)
for i, (title, extra) in enumerate([("Real ℝ", "adds √2, π"), ("Rational ℚ", "adds 1/2, −0.75"),
                                     ("Integer ℤ", "adds 0, −1, −2"), ("Natural ℕ", "1, 2, 3, …")]):
    x, y, w, h = 10 + i * 24, 10 + i * 56, 420 - i * 48, 250 - i * 60
    f.rect(x, y, w, h, "accent" if i == 3 else ("soft" if i % 2 == 0 else "plain"))
    f.text(x + 14, y + 22, title, 14, "ink", "start", True)
    f.text(x + 14, y + 41, extra, 12, "muted", "start")
f.save(CH)

f = Figure("powers", 440, 260)
X = lambda n: 48 + n * 12.4
Y = lambda v: 220 - v * 11
for v in (0, 1, 5, 10, 15):
    f.line(48, Y(v), 420, Y(v), "crust", 1)
    f.text(40, Y(v) + 4, str(v), 12, "muted", "end")
for factor, color, width in ((1.1, "orange", 2.5), (1.0, "muted", 2), (0.9, "ink", 2)):
    for n in range(30):
        f.line(round(X(n), 1), round(Y(factor ** n), 1), round(X(n + 1), 1), round(Y(factor ** (n + 1)), 1), color, width)
f.text(X(30) - 4, Y(1.1 ** 30) - 10, "1.1ⁿ", 13, "ink", "end", True)
f.text(X(30), Y(1.0) - 8, "1.0ⁿ", 12, "muted", "end")
f.text(X(12), Y(0.9 ** 12) + 14, "0.9ⁿ", 12, "ink")
f.text(234, 246, "number of multiplications n, from 0 to 30", 12, "muted")
f.save(CH)

f = Figure("floor-ceil", 440, 170)
X = lambda v: 220 + v * 62
f.line(20, 90, 420, 90, "muted", 1.5)
for v in range(-3, 4):
    f.line(X(v), 84, X(v), 96, "muted", 1.5)
    f.text(X(v), 114, str(v), 12, "muted")
for v, left, right in ((-2.7, -3, -2), (2.7, 2, 3)):
    f.dot(X(v), 90, 6)
    f.text(X(v), 74, str(v), 13, "ink", "middle", True)
f.arrow(X(-2.7), 56, X(-3), 56); f.text(X(-3) + 4, 44, "floor", 12, "ink")
f.arrow(X(-2.7), 134, X(-2), 134); f.text(X(-2) + 10, 152, "ceil, truncate", 12, "ink")
f.arrow(X(2.7), 56, X(3), 56); f.text(X(3) - 6, 44, "ceil", 12, "ink")
f.arrow(X(2.7), 134, X(2), 134); f.text(X(2), 152, "floor, truncate", 12, "ink")
f.save(CH)
