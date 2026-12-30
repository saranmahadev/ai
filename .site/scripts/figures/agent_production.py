"""Diagram for Agents: the parts of a production agent."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("production", 440, 170)
f.box(8, 40, 90, 38, "queue", size=12)
f.box(132, 34, 150, 50, "agent loop", style="accent", size=13)
f.box(330, 8, 104, 36, "model", size=12)
f.box(330, 72, 104, 36, "gated tools", size=12)
f.arrow(98, 59, 130, 59)
f.arrow(282, 48, 328, 28); f.arrow(282, 70, 328, 90)
f.box(132, 126, 70, 36, "state", style="soft", size=12)
f.box(212, 126, 70, 36, "traces", style="soft", size=12)
f.arrow(167, 84, 167, 124); f.arrow(247, 84, 247, 124)
f.save("Agents/Agents in Practice")
