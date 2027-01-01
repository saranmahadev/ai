import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("robot", 460, 170)
f.box(6, 14, 124, 44, "camera image"); f.box(6, 70, 124, 44, "“pick up the cup”", size=12)
f.box(176, 36, 110, 56, "one model", "see, read, move", "accent")
f.box(332, 36, 122, 56, "small move", "shift, turn, grip")
f.arrow(132, 36, 174, 56); f.arrow(132, 92, 174, 72); f.arrow(288, 64, 330, 64)
f.line(393, 94, 393, 134); f.line(393, 134, 68, 134); f.arrow(68, 134, 68, 116)
f.text(230, 156, "the world has changed: look again", 13, "muted")
f.save("Agents/Agent Environments and Action Spaces")
