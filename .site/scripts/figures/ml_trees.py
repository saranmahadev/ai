"""Diagrams for Machine Learning: Trees and Ensembles."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Machine Learning/Trees and Ensembles"

f = Figure("tree", 440, 210)
f.box(130, 10, 180, 40, "income > 50k?", style="soft", size=14)
f.box(20, 90, 110, 40, "no loan", size=13)
f.box(260, 90, 160, 40, "debt > 20k?", style="soft", size=14)
f.box(190, 165, 110, 40, "review", size=13)
f.box(320, 165, 110, 40, "approve", style="accent", size=13)
f.arrow(180, 52, 90, 88); f.arrow(260, 52, 330, 88)
f.arrow(310, 132, 250, 163); f.arrow(360, 132, 376, 163)
f.text(118, 68, "no", 12, "muted"); f.text(316, 68, "yes", 12, "muted")
f.text(256, 148, "yes", 12, "muted"); f.text(392, 148, "no", 12, "muted")
f.save(CH)

f = Figure("boost", 440, 80)
x = 10
for label, width, style in (("constant", 100, "soft"), ("small tree 1", 120, "plain"), ("small tree 2", 120, "plain")):
    f.box(x, 16, width, 44, label, style=style, size=13)
    x += width
    if x < 360:
        f.text(x + 10, 44, "+", 18, "ink")
        x += 20
f.text(415, 44, "+ …", 16, "ink")
f.save(CH + "/Gradient Boosting")
