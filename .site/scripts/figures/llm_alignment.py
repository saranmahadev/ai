"""Diagrams for LLMs: LoRA and the RLHF loop."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "LLMs/Instruction Tuning and Alignment"
f = Figure("lora", 440, 140)
f.rect(20, 20, 90, 90, "soft", 6)
f.text(65, 132, "frozen W", 12, "ink")
f.text(146, 70, "+", 18, "ink")
f.rect(180, 20, 22, 90, "accent", 4)
f.rect(220, 20, 90, 22, "accent", 4)
f.text(191, 132, "B", 12, "link")
f.text(265, 62, "A", 12, "link")
f.text(306, 92, "only B and A train", 12, "muted", "start")
f.save(FOLDER)

f = Figure("rlhf", 440, 140)
f.box(20, 20, 110, 40, "policy", style="accent", size=13)
f.box(170, 20, 100, 40, "answers", size=12)
f.box(310, 20, 120, 40, "reward model", style="soft", size=12)
f.arrow(130, 40, 168, 40); f.arrow(270, 40, 308, 40)
f.line(370, 60, 370, 92, "muted", 1.5, False); f.line(370, 92, 75, 92, "muted", 1.5, False); f.arrow(75, 92, 75, 64)
f.text(222, 108, "update towards high scores", 12, "ink")
f.text(222, 128, "but stay near the reference model", 12, "muted")
f.save(FOLDER)
