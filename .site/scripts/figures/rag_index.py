"""Diagram for RAG: the layers of an HNSW graph."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("hnsw", 440, 170)
top = [(60, 34), (220, 30), (390, 36)]
bottom = [(40, 130), (90, 148), (140, 122), (190, 145), (240, 128), (290, 150), (340, 120), (400, 140)]
for a, b in zip(top, top[1:]):
    f.line(*a, *b, "muted", 1.2, False)
for a, b in zip(bottom, bottom[1:]):
    f.line(*a, *b, "muted", 1.2, False)
for x, y in top + bottom:
    f.dot(x, y, 6, "ink")
f.line(60, 34, 390, 36, "orange", 2.5, False)
f.arrow(390, 36, 340, 114)
f.dot(340, 120, 8, "orange")
f.text(10, 16, "few points, long links", 12, "muted", "start")
f.text(10, 167, "every point, short links", 12, "muted", "start")
f.save("RAG/Vector Search and Indexing")
