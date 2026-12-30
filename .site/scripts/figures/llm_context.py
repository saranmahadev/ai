"""Diagram for LLMs: what goes into each request of a long conversation."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("memory", 440, 100)
for x, w, label, style in ((10, 110, "instructions", "soft"), (124, 100, "summary", "accent"),
                           (228, 110, "recent turns", "plain"), (342, 88, "new one", "plain")):
    f.box(x, 24, w, 40, label, style=style, size=12)
f.text(65, 86, "stable", 12, "muted")
f.text(386, 86, "changes", 12, "muted")
f.arrow(120, 82, 320, 82)
f.save("LLMs/Context, Memory and Long-Range Behavior")
