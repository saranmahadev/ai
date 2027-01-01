import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("selfplay", 460, 190)
f.box(10, 60, 120, 56, "network", "quick opinions", "accent")
f.box(170, 10, 120, 56, "search", "thinks ahead")
f.box(330, 60, 120, 56, "games", "against itself")
f.arrow(118, 58, 168, 42); f.arrow(292, 42, 342, 58)
f.line(390, 118, 390, 156); f.line(390, 156, 70, 156); f.arrow(70, 156, 70, 118)
f.text(230, 148, "train on what the search chose", 13, "muted"); f.text(230, 176, "and on who won", 13, "muted")
f.save("Reinforcement Learning/Planning with a Model")
