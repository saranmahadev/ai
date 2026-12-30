"""Diagrams for Generative AI: classifier-free guidance and ControlNet."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "Generative AI/Conditioning and Guidance"
f = Figure("cfg", 440, 170)
f.dot(60, 130, 6, "ink")
f.arrow(60, 130, 170, 130)
f.arrow(60, 130, 160, 86)
f.line(160, 86, 290, 29, "orange", 3, True)
f.text(186, 148, "unconditional", 12, "muted")
f.text(170, 80, "conditional", 12, "ink", "start")
f.text(300, 30, "guided, g = 2", 12, "link", "start")
f.save(FOLDER)

f = Figure("controlnet", 440, 190)
f.box(20, 20, 120, 40, "noisy image", size=12)
f.box(20, 126, 120, 40, "control image", size=12)
f.box(180, 20, 130, 40, "frozen model", style="soft", size=12)
f.box(180, 126, 130, 40, "trainable copy", style="accent", size=12)
f.box(342, 20, 88, 40, "output", size=12)
f.arrow(140, 40, 178, 40); f.arrow(310, 40, 340, 40); f.arrow(140, 146, 178, 146)
f.arrow(140, 50, 180, 130)
f.line(245, 126, 245, 64, "orange", 2.5, True)
f.text(256, 98, "zero-initialised", 12, "link", "start")
f.save(FOLDER)
