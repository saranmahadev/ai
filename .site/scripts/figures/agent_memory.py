"""Diagram for Agents: short-term and long-term memory."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

f = Figure("memory", 440, 130)
f.box(20, 30, 160, 60, "context window", sub="short-term", style="accent", size=12)
f.box(270, 30, 150, 60, "store", sub="long-term", style="soft", size=12)
f.arrow(180, 45, 268, 45)
f.arrow(270, 78, 182, 78)
f.text(225, 36, "write", 11, "muted")
f.text(225, 102, "search", 11, "muted")
f.save("Agents/Memory and State Management")
