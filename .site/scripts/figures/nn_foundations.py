"""Diagrams for Neural Networks: Biological and Historical Foundations."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Neural Networks/Biological and Historical Foundations"

f = Figure("neuron", 440, 160)
for y in (26, 78, 128):
    f.line(34, y, 108, 80, "muted", 3)
    f.dot(34, y, 5, "muted")
f.rect(106, 56, 62, 50, "accent", 25)
f.line(168, 81, 340, 81, "ink", 3)
for y in (46, 81, 116):
    f.line(340, 81, 400, y, "ink", 2)
    f.dot(404, y, 6, "orange")
f.text(34, 154, "dendrites", 12, "ink")
f.text(137, 134, "cell body", 12, "ink")
f.text(255, 68, "axon", 12, "ink")
f.text(392, 148, "synapses", 12, "ink")
f.save(CH)

f = Figure("xor", 440, 180)
f.box(14, 24, 60, 38, "a", size=14); f.box(14, 120, 60, 38, "b", size=14)
f.box(170, 24, 110, 38, "a and not b", style="soft", size=13); f.box(170, 120, 110, 38, "b and not a", style="soft", size=13)
f.box(360, 72, 62, 38, "OR", style="accent", size=14)
f.arrow(76, 43, 168, 43); f.arrow(76, 139, 168, 139)
f.line(76, 50, 168, 132, "muted", 1.5); f.line(76, 132, 168, 50, "muted", 1.5)
f.arrow(282, 43, 358, 84); f.arrow(282, 139, 358, 100)
f.text(122, 176, "crossed lines veto", 12, "muted")
f.save(CH)
