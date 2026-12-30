"""Diagram for RAG: fixed-size cuts against cuts at natural breaks."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("cuts", 440, 110)
sentences = ((10, 150), (165, 90), (260, 170))          # (x, width) of three sentences
for row, y, label in ((0, 24, "fixed size"), (1, 76, "at natural breaks")):
    f.text(10, y - 7, label, 12, "muted", "start")
    for x, w in sentences:
        f.rect(x, y, w, 20, "soft", 4)
for x in (115, 220, 325):
    f.line(x, 18, x, 50, "orange", 2.5, False)
for x in (162, 257):
    f.line(x, 70, x, 102, "orange", 2.5, False)
f.save("RAG/Document Processing and Chunking")
