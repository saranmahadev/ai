"""Diagram for Agents: one application, several MCP servers."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("mcp", 440, 170)
f.box(10, 60, 130, 50, "application", sub="host", style="accent", size=13)
for y, label, system in ((8, "files server", "disk"), (66, "database server", "database"), (124, "calendar server", "calendar")):
    f.box(200, y, 130, 36, label, size=11)
    f.box(360, y, 74, 36, system, style="soft", size=11)
    f.arrow(140, 85, 198, y + 18)
    f.arrow(330, y + 18, 358, y + 18)
f.save("Agents/Tool Use and Function Calling")
