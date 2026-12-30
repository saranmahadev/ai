"""Diagrams for Generative AI: the text-to-image pipeline and the U-Net."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "Generative AI/Image Generation and Editing"
f = Figure("t2i", 440, 160)
f.box(10, 16, 90, 40, "prompt", size=12)
f.box(124, 16, 110, 40, "text encoder", style="soft", size=12)
f.box(10, 100, 90, 40, "noise", size=12)
f.box(124, 100, 110, 40, "denoiser", style="accent", size=12)
f.box(258, 100, 80, 40, "decoder", style="soft", size=12)
f.box(362, 100, 70, 40, "image", size=12)
f.arrow(100, 36, 122, 36); f.arrow(179, 56, 179, 98)
f.arrow(100, 120, 122, 120); f.arrow(234, 120, 256, 120); f.arrow(338, 120, 360, 120)
f.text(179, 156, "repeated many times", 12, "muted")
f.save(FOLDER)

f = Figure("unet", 440, 190)
for x, y, w, label in ((10, 16, 120, "64 × 64"), (50, 80, 90, "32 × 32"), (100, 144, 70, "16 × 16"), (260, 80, 90, "32 × 32"), (310, 16, 120, "64 × 64")):
    f.box(x, y, w, 34, label, style="soft", size=12)
f.arrow(70, 50, 90, 78); f.arrow(100, 114, 125, 142)
f.arrow(170, 150, 262, 110); f.arrow(330, 80, 350, 52)
f.arrow(130, 33, 308, 33); f.arrow(140, 97, 258, 97)
f.text(220, 24, "skip connection", 12, "link")
f.save(FOLDER)
