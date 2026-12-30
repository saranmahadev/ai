"""Diagrams for Deep Learning: Efficiency and Deployment."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Deep Learning/Efficiency and Deployment"

f = Figure("distill", 440, 170)
f.box(6, 66, 70, 40, "input", size=13)
f.box(118, 16, 118, 52, "teacher", style="soft", size=14)
f.box(140, 112, 74, 40, "student", style="accent", size=13)
f.box(300, 22, 134, 40, "probabilities", size=13); f.box(300, 112, 134, 40, "probabilities", size=13)
f.arrow(78, 76, 116, 48); f.arrow(78, 96, 138, 126)
f.arrow(238, 42, 298, 42); f.arrow(216, 132, 298, 132)
f.arrow(367, 64, 367, 110)
f.text(358, 92, "match", 12, "link", "end")
f.save(CH)
