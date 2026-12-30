"""Diagrams for LLMs in practice: the context window and the capstone's stages."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "LLMs/LLMs in Practice"
f = Figure("context", 440, 130)
f.rect(10, 14, 420, 92, "soft", 8)
for x, y, label in ((22, 24, "instructions"), (160, 24, "tools"), (298, 24, "documents"),
                    (22, 66, "memory"), (160, 66, "history"), (298, 66, "question")):
    f.box(x, y, 120, 32, label, style="accent" if label == "question" else "plain", size=12)
f.text(220, 123, "one window, one budget", 12, "muted")
f.save(FOLDER)

f = Figure("stages", 440, 80)
for x, label, style in ((8, "pretrain", "soft"), (120, "SFT", "plain"), (232, "DPO", "accent"), (344, "serve", "plain")):
    f.box(x, 18, 88, 40, label, style=style, size=13)
for x in (96, 208, 320):
    f.arrow(x, 38, x + 22, 38)
f.save(FOLDER)
