"""Diagrams for Deep Learning: Generative Deep Learning."""
import sys, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Deep Learning/Generative Deep Learning"

f = Figure("vae", 440, 120)
f.box(6, 40, 66, 40, "input", size=13); f.box(94, 40, 78, 40, "encoder", style="soft", size=13)
f.box(194, 16, 62, 36, "mean", size=13); f.box(194, 68, 62, 36, "spread", size=13)
f.box(280, 40, 66, 40, "code z", style="accent", size=13); f.box(368, 40, 68, 40, "decoder", style="soft", size=13)
f.arrow(74, 60, 92, 60); f.arrow(173, 52, 192, 36); f.arrow(173, 68, 192, 84)
f.arrow(258, 36, 278, 52); f.arrow(258, 84, 278, 68); f.arrow(348, 60, 366, 60)
f.save(CH)

f = Figure("gan", 440, 160)
f.box(6, 96, 66, 40, "noise", size=13); f.box(100, 96, 92, 40, "generator", style="soft", size=13)
f.box(100, 20, 92, 40, "real data", size=13); f.box(238, 58, 106, 40, "discriminator", style="accent", size=13)
f.box(372, 58, 64, 40, "real?", size=13)
f.arrow(74, 116, 98, 116); f.arrow(194, 40, 236, 68); f.arrow(194, 116, 236, 88); f.arrow(346, 78, 370, 78)
f.save(CH)

f = Figure("diffusion", 440, 150)
r = random.Random(3)
pts = [(math.cos(k * math.pi / 4), math.sin(k * math.pi / 4), r.gauss(0, 1), r.gauss(0, 1)) for k in range(8) for _ in range(6)]
for i, (abar, label) in enumerate(((1.0, "data"), (0.96, "a little noise"), (0.75, "more"), (0.0, "pure noise"))):
    cx = 55 + i * 110
    for x, y, ex, ey in pts:
        px = math.sqrt(abar) * x + math.sqrt(1 - abar) * ex * 0.55 + ex * 0.04
        py = math.sqrt(abar) * y + math.sqrt(1 - abar) * ey * 0.55 + ey * 0.04
        f.dot(cx + max(-1.25, min(1.25, px)) * 36, 62 + max(-1.25, min(1.25, py)) * 36, 2.5, "orange")
    f.text(cx, 140, label, 12, "ink")
f.save(CH + "/Diffusion Models")

f = Figure("latent", 440, 150)
f.box(6, 14, 84, 38, "text", size=13); f.box(114, 14, 112, 38, "text encoder", style="soft", size=13)
f.box(6, 92, 84, 38, "noise", size=13); f.box(114, 92, 112, 38, "denoiser", style="accent", size=13)
f.box(260, 92, 68, 38, "latent", size=13); f.box(362, 92, 72, 38, "decoder", style="soft", size=13)
f.box(362, 14, 72, 38, "image", size=13)
f.arrow(92, 33, 112, 33); f.arrow(170, 54, 170, 90); f.arrow(92, 111, 112, 111)
f.arrow(228, 111, 258, 111); f.arrow(330, 111, 360, 111); f.arrow(398, 90, 398, 54)
f.text(243, 82, "repeat", 11, "muted")
f.save(CH)
