"""Diagrams for Agents: a gated chain and an orchestrator with workers."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "Agents/Workflow Patterns Before Autonomy"
f = Figure("chain", 440, 80)
for x, label, style in ((10, "draft", "plain"), (160, "check", "accent"), (310, "translate", "plain")):
    f.box(x, 20, 120, 40, label, style=style, size=13)
f.arrow(130, 40, 158, 40); f.arrow(280, 40, 308, 40)
f.save(FOLDER)

f = Figure("orchestrator", 440, 180)
f.box(150, 8, 140, 36, "orchestrator", style="accent", size=12)
for x in (20, 170, 320):
    f.box(x, 74, 100, 36, "worker", size=12)
    f.arrow(220, 44, x + 50, 72)
    f.arrow(x + 50, 110, 220, 138)
f.box(150, 140, 140, 36, "synthesis", style="soft", size=12)
f.save(FOLDER)
