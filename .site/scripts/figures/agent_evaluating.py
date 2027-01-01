import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("benchmark-loop", 460, 150)
for i, (a, b, s) in enumerate((("reset", "a fresh world", "plain"), ("act", "the agent works", "plain"), ("grade", "the world it left", "accent"))):
    x = 8 + i * 158
    f.box(x, 20, 126, 54, a, b, s)
    if i < 2: f.arrow(x + 128, 47, x + 156, 47)
f.line(387, 76, 387, 112); f.line(387, 112, 71, 112); f.arrow(71, 112, 71, 78)
f.text(229, 134, "next attempt", 13, "muted")
f.save("Agents/Evaluating Agents")
