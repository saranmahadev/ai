"""Diagrams for Agents: the loop and the augmented model."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "Agents/Foundations of Agentic Systems"
f = Figure("loop", 440, 130)
f.box(30, 20, 100, 40, "decide", style="accent", size=13)
f.box(170, 20, 100, 40, "act", size=13)
f.box(310, 20, 100, 40, "observe", style="soft", size=13)
f.arrow(130, 40, 168, 40); f.arrow(270, 40, 308, 40)
f.line(360, 60, 360, 98, "muted", 1.5, False); f.line(360, 98, 80, 98, "muted", 1.5, False); f.arrow(80, 98, 80, 64)
f.text(220, 118, "until the goal is met or a limit is hit", 12, "muted")
f.save(FOLDER)

f = Figure("augmented", 440, 160)
f.box(160, 56, 120, 44, "model", style="accent", size=14)
f.box(10, 56, 100, 44, "retrieval", size=12)
f.box(330, 56, 100, 44, "tools", size=12)
f.box(170, 118, 100, 36, "memory", size=12)
f.arrow(110, 78, 158, 78); f.arrow(282, 78, 328, 78); f.arrow(220, 100, 220, 116)
f.text(220, 34, "it asks; your code does", 12, "muted")
f.save(FOLDER)
