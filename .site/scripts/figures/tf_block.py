"""Diagrams for Transformers: embeddings, the block and the original architecture."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("tying", 440, 150)
f.box(160, 54, 120, 44, "one table", style="accent", size=13)
f.box(10, 10, 96, 36, "token id", size=12)
f.box(10, 100, 96, 36, "scores", size=12)
f.box(330, 10, 100, 36, "vector", size=12)
f.box(330, 100, 100, 36, "final vector", size=12)
f.arrow(106, 32, 158, 66); f.arrow(282, 66, 328, 32)
f.arrow(328, 112, 282, 88); f.arrow(158, 88, 108, 112)
f.text(220, 34, "look up", 12, "muted")
f.text(220, 126, "compare", 12, "muted")
f.save("Transformers/Embeddings and Masking")

FOLDER = "Transformers/The Transformer Block"
f = Figure("norms", 440, 190)
for x0, label, pre in ((20, "post-norm", False), (240, "pre-norm", True)):
    cx = x0 + 40
    f.text(x0 + 90, 16, label, 13, "ink", bold=True)
    f.line(cx, 30, cx, 180, "ink", 2, True)
    if pre:
        f.box(x0 + 90, 56, 80, 30, "norm", style="accent", size=12)
        f.box(x0 + 90, 104, 80, 30, "f", style="soft", size=12)
        f.line(cx, 44, x0 + 90, 70, "muted", 1.5, True)
        f.arrow(x0 + 130, 86, x0 + 130, 102)
        f.line(x0 + 90, 120, cx + 4, 146, "muted", 1.5, True)
    else:
        f.box(x0 + 90, 72, 80, 30, "f", style="soft", size=12)
        f.line(cx, 50, x0 + 90, 86, "muted", 1.5, True)
        f.line(x0 + 90, 98, cx + 4, 122, "muted", 1.5, True)
        f.box(x0, 134, 80, 30, "norm", style="accent", size=12)
    f.dot(cx, 148 if pre else 124, 6, "orange")
f.save(FOLDER)

f = Figure("block", 440, 120)
items = [(34, "norm"), (116, "attention"), (248, "norm"), (330, "feed-forward")]
for x, label in items:
    f.box(x, 14, 66 if label == "norm" else 92, 34, label, style="accent" if label != "norm" else "soft", size=12)
f.line(10, 90, 430, 90, "ink", 2, True)
for start, end, back in ((14, 34, 228), (228, 248, 428)):
    f.line(start, 90, start, 31, "muted", 1.5, False); f.arrow(start, 31, start + 20, 31)
for a, b in ((100, 116), (314, 330)):
    f.arrow(a, 31, b, 31)
f.line(208, 31, 218, 31, "muted", 1.5, False); f.line(218, 31, 218, 86, "muted", 1.5, True)
f.line(422, 31, 428, 31, "muted", 1.5, False); f.line(428, 31, 428, 86, "muted", 1.5, True)
f.dot(218, 90, 6, "orange"); f.dot(428, 90, 6, "orange")
f.text(220, 112, "residual stream", 12, "muted")
f.save(FOLDER)

f = Figure("transformer", 440, 230)
f.rect(10, 30, 190, 150, "soft", 14); f.rect(240, 10, 190, 190, "soft", 14)
f.text(105, 48, "encoder × 6", 13, "ink", bold=True)
f.text(335, 28, "decoder × 6", 13, "ink", bold=True)
f.box(30, 64, 150, 34, "self-attention", size=12)
f.box(30, 118, 150, 34, "feed-forward", size=12)
f.box(260, 42, 150, 34, "masked self-attention", size=12)
f.box(260, 94, 150, 34, "cross-attention", style="accent", size=12)
f.box(260, 146, 150, 34, "feed-forward", size=12)
f.arrow(105, 98, 105, 116); f.arrow(335, 76, 335, 92); f.arrow(335, 128, 335, 144)
f.arrow(200, 111, 258, 111)
f.text(105, 224, "source sentence", 12, "muted")
f.text(335, 224, "translation so far", 12, "muted")
f.arrow(105, 208, 105, 184); f.arrow(335, 212, 335, 204)
f.save(FOLDER)
