"""Diagram for Generative AI: layers of content safety."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("layers", 440, 120)
f.rect(8, 8, 424, 84, "soft", 14)
for x, w, label in ((24, 90, "request"), (126, 100, "input filter"), (240, 62, "model"), (316, 108, "output filter")):
    f.box(x, 30, w, 40, label, style="accent" if label != "request" else "plain", size=12)
for a, b in ((114, 124), (226, 238), (302, 314)):
    f.arrow(a, 50, b, 50)
f.text(220, 112, "logging, monitoring and human review around it all", 12, "muted")
f.save("Generative AI/Risks and Responsible Generation")
