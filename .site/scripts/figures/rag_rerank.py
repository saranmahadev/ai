"""Diagram for RAG: the two-stage funnel."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("funnel", 440, 150)
for y, x, w, label, style in ((8, 20, 400, "1,000,000 passages", "soft"), (58, 100, 240, "100 candidates", "plain"),
                              (108, 165, 110, "5 passages", "accent")):
    f.box(x, y, w, 34, label, style=style, size=12)
f.arrow(220, 42, 220, 56)
f.arrow(220, 92, 220, 106)
f.text(232, 53, "fast search", 11, "muted", "start")
f.text(232, 103, "re-ranker", 11, "muted", "start")
f.save("RAG/Advanced RAG Patterns")
