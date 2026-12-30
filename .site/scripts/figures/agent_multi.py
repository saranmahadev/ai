"""Diagram for Agents: a supervisor and its workers."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("supervisor", 440, 130)
f.box(150, 8, 140, 36, "supervisor", style="accent", size=12)
for x, label in ((20, "research"), (170, "booking"), (320, "writing")):
    f.box(x, 84, 100, 36, label, size=12)
    f.arrow(212, 44, x + 42, 82)
    f.arrow(x + 58, 84, 228, 46)
f.save("Agents/Multi-Agent Systems")
