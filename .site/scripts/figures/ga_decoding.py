"""Diagram for Generative AI: greedy against beam search."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("beam", 440, 180)
f.box(10, 70, 60, 36, "start", size=12)
f.box(130, 20, 90, 36, "the  0.6", style="soft", size=12)
f.box(130, 122, 90, 36, "a  0.4", style="accent", size=12)
f.arrow(70, 80, 128, 42); f.arrow(70, 96, 128, 140)
f.box(280, 20, 140, 36, "cat sat  0.12", style="soft", size=12)
f.box(280, 122, 140, 36, "wizard  0.9 × 0.95", style="accent", size=12)
f.arrow(220, 38, 278, 38); f.arrow(220, 140, 278, 140)
f.text(350, 76, "total 0.072", 12, "muted")
f.text(350, 178, "total 0.342", 12, "link")
f.save("Generative AI/Decoding and Prompting")
