"""Diagram for RAG: the order of an assembled prompt."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("prompt", 440, 190)
for y, label, style in ((8, "instructions", "soft"), (44, "strongest passage", "accent"), (80, "weaker passages", "plain"),
                        (116, "second strongest", "accent"), (152, "question", "soft")):
    f.box(100, y, 240, 30, label, style=style, size=12)
f.save("RAG/Generation with Retrieved Context")
