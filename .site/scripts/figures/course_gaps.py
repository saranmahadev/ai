import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("modern-block", 460, 200)
for i, (a, b) in enumerate((("RMSNorm", ""), ("attention", "RoPE"), ("+", ""), ("RMSNorm", ""), ("feed-forward", "SwiGLU"), ("+", ""))):
    x = [8, 84, 188, 232, 308, 424][i]; w = [62, 90, 30, 62, 102, 30][i]
    f.box(x, 90, w, 52, a, b, "accent" if i in (1, 4) else "plain", size=12)
for x1, x2 in ((71, 82), (175, 186), (219, 230), (295, 306), (411, 422)):
    f.arrow(x1, 116, x2, 116)
for start, end in ((3, 203), (224, 439)):
    f.line(start, 116, start, 50); f.line(start, 50, end, 50); f.arrow(end, 50, end, 88)
f.text(103, 38, "skip connection", 13, "muted"); f.text(330, 38, "skip connection", 13, "muted")
f.save("Transformers/Transformers in Practice")

f = Figure("late", 460, 190)
f.text(8, 20, "Early", anchor="start", bold=True)
f.box(8, 30, 100, 44, "cut"); f.arrow(110, 52, 138, 52); f.box(140, 30, 150, 44, "model", "each piece alone"); f.arrow(292, 52, 320, 52); f.box(322, 30, 130, 44, "chunk vectors")
f.text(8, 112, "Late", anchor="start", bold=True)
f.box(8, 124, 150, 44, "model", "whole document", "accent"); f.arrow(160, 146, 188, 146); f.box(190, 124, 100, 44, "cut"); f.arrow(292, 146, 320, 146); f.box(322, 124, 130, 44, "chunk vectors")
f.save("RAG/Document Processing and Chunking")

f = Figure("tree", 460, 200)
f.box(170, 8, 120, 42, "summary of all", style="accent", size=12)
for x in (60, 280):
    f.box(x, 80, 120, 42, "summary", size=13); f.arrow(x + 60, 80, 200 if x < 200 else 260, 52)
for i, x in enumerate((10, 122, 236, 348)):
    f.box(x, 152, 100, 40, f"chunk {i+1}", size=13); f.arrow(x + 50, 152, 90 + 220 * (i // 2) + 30 * (i % 2), 124)
f.save("RAG/Advanced RAG Patterns")

f = Figure("neurosymbolic", 460, 90)
for i, (a, b) in enumerate((("image", ""), ("network", "digits + odds"), ("rule", "a + b = c"), ("answer", ""))):
    x = 4 + i * 119
    f.box(x, 18, 98, 54, a, b, "accent" if i == 2 else "plain", size=13)
    if i < 3: f.arrow(x + 100, 45, x + 117, 45)
f.save("Fundamentals/Classic AI")
