"""Diagrams for LLMs: chain of thought, the verifier loop and ReAct."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "LLMs/Reasoning"
f = Figure("steps", 440, 130)
f.box(10, 20, 90, 36, "question", size=12)
f.box(340, 20, 90, 36, "answer", style="soft", size=12)
f.arrow(100, 38, 338, 38)
f.text(220, 28, "one jump", 12, "muted")
f.box(10, 80, 90, 36, "question", size=12)
for x, label in ((125, "step 1"), (195, "step 2"), (265, "step 3")):
    f.box(x, 80, 54, 36, label, style="accent", size=11)
f.box(340, 80, 90, 36, "answer", style="soft", size=12)
for a, b in ((100, 123), (179, 193), (249, 263), (319, 338)):
    f.arrow(a, 98, b, 98)
f.save(FOLDER)

f = Figure("loop", 440, 130)
f.box(10, 20, 100, 40, "model", style="accent", size=13)
f.box(150, 20, 130, 40, "many attempts", size=12)
f.box(320, 20, 110, 40, "checker", style="soft", size=12)
f.arrow(110, 40, 148, 40); f.arrow(280, 40, 318, 40)
f.line(375, 60, 375, 98, "muted", 1.5, False); f.line(375, 98, 60, 98, "muted", 1.5, False); f.arrow(60, 98, 60, 64)
f.text(218, 116, "train on the attempts that pass", 12, "muted")
f.save(FOLDER)

f = Figure("react", 440, 130)
f.box(20, 20, 100, 40, "thought", size=12)
f.box(170, 20, 100, 40, "action", style="accent", size=12)
f.box(320, 20, 100, 40, "tool", style="soft", size=12)
f.arrow(120, 40, 168, 40); f.arrow(270, 40, 318, 40)
f.line(370, 60, 370, 98, "muted", 1.5, False); f.line(370, 98, 70, 98, "muted", 1.5, False); f.arrow(70, 98, 70, 64)
f.text(220, 116, "the observation feeds the next thought", 12, "muted")
f.save(FOLDER)
