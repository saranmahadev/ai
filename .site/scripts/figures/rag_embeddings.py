"""Diagram for RAG: a bi-encoder keeps question and passage apart until the final comparison."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("bi", 440, 140)
for y, a, b in ((16, "question", "vector q"), (82, "passage", "vector d")):
    f.box(10, y, 100, 38, a, size=12)
    f.box(140, y, 100, 38, "encoder", style="soft", size=12)
    f.box(270, y, 80, 38, b, style="accent", size=12)
    f.arrow(110, y + 19, 138, y + 19)
    f.arrow(240, y + 19, 268, y + 19)
f.arrow(350, 40, 384, 64)
f.arrow(350, 96, 384, 74)
f.text(406, 73, "q · d", 14, "ink")
f.save("RAG/Embeddings for Retrieval")
