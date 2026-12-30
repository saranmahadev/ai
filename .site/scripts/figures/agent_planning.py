"""Diagram for Agents: a plan as a dependency graph."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("plan", 440, 110)
f.box(4, 37, 74, 36, "dates", style="soft", size=12)
f.box(112, 8, 82, 36, "flights", size=12)
f.box(112, 66, 82, 36, "hotel", size=12)
f.box(232, 37, 74, 36, "visa", size=12)
f.box(342, 37, 90, 36, "pack", style="accent", size=12)
f.arrow(78, 50, 110, 28); f.arrow(78, 60, 110, 82)
f.arrow(194, 28, 230, 50); f.arrow(194, 82, 230, 60)
f.arrow(306, 55, 340, 55)
f.save("Agents/Planning and Task Decomposition")
