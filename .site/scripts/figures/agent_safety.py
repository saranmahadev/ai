"""Diagram for Agents: the three things that are dangerous together."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("trifecta", 440, 180)
f.box(140, 8, 160, 40, "private data", size=12)
f.box(8, 126, 170, 40, "untrusted content", size=12)
f.box(262, 126, 170, 40, "way to send out", size=12)
f.line(180, 48, 100, 126, "muted", 1.5, False)
f.line(260, 48, 340, 126, "muted", 1.5, False)
f.line(178, 146, 262, 146, "muted", 1.5, False)
f.text(220, 108, "all three: danger", 13, "ink", "middle", True)
f.save("Agents/Agent Safety and Governance")
