"""Diagram for RAG: find the failing stage in order."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("diagnose", 440, 190)
for i, (question, stage) in enumerate((("in the documents?", "content"), ("retrieved?", "search"),
                                       ("in the prompt?", "ranking"), ("used by the model?", "generation"))):
    y = 8 + 46 * i
    f.box(20, y, 210, 34, question, size=12)
    f.box(300, y, 120, 34, stage, style="soft", size=12)
    f.arrow(230, y + 17, 298, y + 17)
    f.text(264, y + 11, "no", 11, "muted")
    if i < 3:
        f.arrow(125, y + 34, 125, y + 44)
f.save("RAG/Evaluating RAG Systems")
