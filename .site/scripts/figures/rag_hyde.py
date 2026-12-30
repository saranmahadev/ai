"""Diagram for RAG: HyDE searches with a made-up answer."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("hyde", 440, 90)
for x, w, label, style in ((4, 76, "question", "plain"), (94, 118, "made-up answer", "soft"),
                           (226, 66, "embed", "plain"), (306, 130, "real passages", "accent")):
    f.box(x, 24, w, 42, label, style=style, size=12)
for a, b in ((80, 92), (212, 224), (292, 304)):
    f.arrow(a, 45, b, 45)
f.save("RAG/Retrieval Strategies")
