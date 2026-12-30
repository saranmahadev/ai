"""Diagrams for Machine Learning: Reinforcement Learning Basics."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("loop", 440, 150)
f.box(20, 50, 130, 50, "agent", style="accent", size=15)
f.box(290, 50, 130, 50, "environment", size=15)
f.line(85, 48, 85, 22, "muted", 1.5); f.line(85, 22, 355, 22, "muted", 1.5); f.line(355, 22, 355, 48, "muted", 1.5, True)
f.line(355, 102, 355, 128, "muted", 1.5); f.line(355, 128, 85, 128, "muted", 1.5); f.line(85, 128, 85, 102, "muted", 1.5, True)
f.text(220, 16, "action", 12, "ink")
f.text(220, 145, "next state and reward", 12, "ink")
f.save("Machine Learning/Reinforcement Learning Basics")
