"""Diagrams for LLMs: a language model's loop and the data pipeline."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

FOLDER = "LLMs/Pretraining Data and Objectives"
f = Figure("lm", 440, 130)
f.box(10, 36, 110, 40, "text so far", size=12)
f.box(160, 36, 90, 40, "model", style="accent", size=12)
f.box(290, 36, 140, 40, "next-token odds", style="soft", size=12)
f.arrow(120, 56, 158, 56); f.arrow(250, 56, 288, 56)
f.line(360, 76, 360, 108, "muted", 1.5, False); f.line(360, 108, 65, 108, "muted", 1.5, False); f.arrow(65, 108, 65, 80)
f.text(214, 124, "pick one and append it", 12, "muted")
f.save(FOLDER)

f = Figure("pipeline", 440, 130)
for x, y, label in ((10, 14, "raw crawl"), (160, 14, "extract text"), (310, 14, "filter"),
                    (310, 80, "deduplicate"), (160, 80, "tokenize"), (10, 80, "shards")):
    f.box(x, y, 120, 36, label, style="soft", size=12)
f.arrow(130, 32, 158, 32); f.arrow(280, 32, 308, 32); f.arrow(370, 50, 370, 78)
f.arrow(310, 98, 282, 98); f.arrow(160, 98, 132, 98)
f.save(FOLDER)
