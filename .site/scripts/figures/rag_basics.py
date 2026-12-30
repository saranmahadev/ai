"""Diagrams for RAG: two kinds of knowledge and the two paths of a pipeline."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "RAG/Why Retrieval and Grounding"
f = Figure("two", 440, 110)
f.box(30, 30, 150, 46, "weights", style="soft", size=13)
f.box(260, 30, 150, 46, "documents", style="accent", size=13)
f.text(105, 96, "changed by training", 12, "muted")
f.text(335, 96, "changed by editing", 12, "muted")
f.text(220, 58, "+", 18, "ink")
f.save(FOLDER)

f = Figure("pipeline", 440, 160)
f.text(10, 20, "ahead of time", 12, "muted", "start")
for x, label in ((10, "documents"), (120, "chunk"), (230, "embed"), (340, "index")):
    f.box(x, 28, 90, 34, label, style="accent" if label == "index" else "plain", size=12)
for x in (100, 210, 320):
    f.arrow(x, 45, x + 20, 45)
f.text(10, 98, "at question time", 12, "muted", "start")
for x, label in ((10, "question"), (120, "retrieve"), (230, "assemble"), (340, "model")):
    f.box(x, 106, 90, 34, label, style="soft", size=12)
for x in (100, 210, 320):
    f.arrow(x, 123, x + 20, 123)
f.line(385, 62, 165, 102, "orange", 1.5, False)
f.arrow(190, 97, 165, 104)
f.save(FOLDER)
