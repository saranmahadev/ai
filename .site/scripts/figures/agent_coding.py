"""Diagram for Agents: the coding agent loop."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("coding", 440, 110)
for i, label in enumerate(("explore", "plan", "edit", "test")):
    x = 8 + 112 * i
    f.box(x, 16, 90, 38, label, style="accent" if label == "test" else "plain", size=12)
    if i < 3:
        f.arrow(x + 90, 35, x + 110, 35)
f.line(389, 54, 389, 80, "muted", 1.5, False); f.line(389, 80, 277, 80, "muted", 1.5, False); f.arrow(277, 80, 277, 58)
f.text(333, 100, "fails: go back", 12, "muted")
f.save("Agents/Agent Environments and Action Spaces")
