"""Diagram for Transformers: rotary position embedding."""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("rope", 440, 190)
for cx, name, label, base, turn in ((110, "query at m", "turned by mθ", 10, 40), (330, "key at n", "turned by nθ", 45, 70)):
    cy = 130
    f.text(cx, 20, name, 13, "ink", bold=True)
    for angle, color, width in ((base, "muted", 1.5), (base + turn, "orange", 3)):
        a = math.radians(angle)
        f.line(cx, cy, cx + 84 * math.cos(a), cy - 84 * math.sin(a), color, width, True)
    f.dot(cx, cy, 4, "ink")
    f.text(cx, 160, label, 12, "link")
f.text(220, 184, "the score depends only on (n − m)θ", 12, "muted")
f.save("Transformers/Positional Information Beyond Sinusoids")
