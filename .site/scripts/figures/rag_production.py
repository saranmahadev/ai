"""Diagram for RAG: ingestion and the query service share the index."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("production", 440, 170)
f.box(10, 14, 110, 36, "documents", size=12)
f.box(165, 14, 110, 36, "ingestion", style="soft", size=12)
f.box(320, 14, 110, 36, "index", style="accent", size=12)
f.arrow(120, 32, 163, 32); f.arrow(275, 32, 318, 32)
for x, label in ((10, "question"), (120, "search"), (230, "re-rank"), (340, "model")):
    f.box(x, 90, 90, 36, label, size=12)
for x in (100, 210, 320):
    f.arrow(x, 108, x + 18, 108)
f.arrow(340, 52, 190, 88)
f.text(220, 156, "log and measure every step", 12, "muted")
f.save("RAG/RAG in Practice")
