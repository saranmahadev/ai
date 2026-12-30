"""Diagrams for Deep Learning: Representation Learning."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Deep Learning/Representation Learning"

f = Figure("autoencoder", 440, 160)
def bar(x, h, label, style="plain"):
    f.rect(x, 75 - h / 2, 34, h, style, 6)
    f.text(x + 17, 150, label, 12, "ink")
bar(30, 110, "input"); bar(120, 70, "encoder", "soft"); bar(203, 30, "code", "accent"); bar(286, 70, "decoder", "soft"); bar(376, 110, "output")
for a, b in ((68, 116), (158, 199), (241, 282), (324, 372)):
    f.arrow(a, 75, b, 75)
f.save(CH)

f = Figure("clip", 440, 190)
f.box(10, 30, 92, 40, "image", size=13); f.box(10, 120, 92, 40, "“a dog”", size=13)
f.box(132, 30, 100, 40, "encoder", style="soft", size=13); f.box(132, 120, 100, 40, "encoder", style="soft", size=13)
f.arrow(104, 50, 130, 50); f.arrow(104, 140, 130, 140)
f.rect(286, 20, 144, 150, "plain", 12)
f.arrow(234, 50, 296, 70); f.arrow(234, 140, 296, 92)
f.dot(316, 74, 7, "orange"); f.dot(330, 90, 7, "ink")
f.dot(398, 130, 7, "muted"); f.dot(388, 146, 7, "muted")
f.text(358, 42, "one space", 12, "muted")
f.text(346, 76, "match", 12, "link", "start")
f.save(CH)
