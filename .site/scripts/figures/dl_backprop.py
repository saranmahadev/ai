"""Diagram for Backpropagation in General."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("backprop-flow", 440, 180)
for x, title, sub in [(10, "input", "H⁰ = X"), (120, "layer 1", "H¹"), (230, "layer 2", "H²"), (340, "loss", "L")]:
    f.box(x, 62, 90, 56, title, sub, style="accent" if title == "loss" else "plain")
f.text(220, 22, "forward: activations, stored for later", 13, "muted")
f.text(220, 166, "backward: deltas, one layer at a time", 13, "link")
for x in (100, 210, 320):
    f.arrow(x, 76, x + 20, 76)
    f.line(x + 20, 104, x, 104, color="orange", width=2.5)
    f.line(x, 104, x + 7, 99, color="orange", width=2.5)
    f.line(x, 104, x + 7, 109, color="orange", width=2.5)
f.text(165, 140, "∂W¹ = Xᵀ δ¹", 13)
f.text(275, 140, "∂W² = H¹ᵀ δ²", 13)
f.save("Deep Learning/Neural Network Foundations")
