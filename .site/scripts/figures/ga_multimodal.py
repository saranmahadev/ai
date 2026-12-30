"""Diagrams for Generative AI: multimodal generation."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "Generative AI/Multimodal Generation"
f = Figure("unified", 440, 100)
for i in range(10):
    image = 3 <= i <= 7
    f.rect(20 + i * 40, 28, 36, 34, "accent" if image else "soft", 5)
f.text(76, 84, "words", 12, "ink")
f.text(240, 84, "image codes", 12, "link")
f.text(378, 84, "words", 12, "ink")
f.save(FOLDER)

f = Figure("vlm", 440, 150)
f.box(10, 20, 80, 40, "image", size=12)
f.box(114, 20, 110, 40, "vision encoder", style="soft", size=12)
f.box(248, 20, 84, 40, "projector", style="accent", size=12)
f.box(114, 96, 110, 40, "question", size=12)
f.box(352, 56, 80, 44, "LLM", style="soft", size=13)
f.arrow(90, 40, 112, 40); f.arrow(224, 40, 246, 40)
f.arrow(332, 40, 360, 56); f.arrow(224, 116, 350, 88)
f.save(FOLDER)
