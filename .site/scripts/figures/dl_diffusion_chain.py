"""Diagram for Diffusion Models."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("diffusion-chain", 440, 180)
f.text(220, 22, "forward: add noise (a fixed rule)", 13, "muted")
for x, title, sub in [(12, "x₀", "data"), (172, "xₜ", "part noise"), (332, "x₁₀₀", "pure noise")]:
    f.box(x, 52, 96, 60, title, sub, style="accent" if x == 12 else "plain")
for x in (116, 276):
    f.arrow(x, 68, x + 48, 68)
    f.line(x + 48, 98, x, 98, color="orange", width=2.5)
    f.line(x, 98, x + 7, 93, color="orange", width=2.5)
    f.line(x, 98, x + 7, 103, color="orange", width=2.5)
f.text(220, 142, "reverse: a network predicts the noise,", 13, "link")
f.text(220, 162, "and a little of it is removed at each step", 13, "link")
f.save("Deep Learning/Generative Deep Learning/Diffusion Models")
