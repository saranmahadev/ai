"""Diagrams for AI Fundamentals: Classic AI."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Fundamentals/Classic AI"

f = Figure("minimax", 440, 250)
mids = [80, 220, 360]
for i, (x, v, leaves) in enumerate(zip(mids, [3, 2, 2], [[3, 12, 8], [2, 4, 6], [14, 5, 2]])):
    f.line(220, 52, x, 108, "orange" if i == 0 else "crust", 2.5 if i == 0 else 1.5)
    for j, leaf in enumerate(leaves):
        lx = x + (j - 1) * 42
        f.line(x, 138, lx, 190, "crust")
        f.box(lx - 18, 190, 36, 32, str(leaf), style="soft", size=13)
    f.box(x - 24, 108, 48, 32, str(v), style="accent" if i == 0 else "plain")
f.box(196, 22, 48, 32, "3", style="accent")
f.text(20, 34, "your turn: max", 12, "muted", "start")
f.text(20, 68, "their turn: min", 12, "muted", "start")
f.text(220, 242, "final scores", 12, "muted")
f.save(f"{CH}/Adversarial Search")

f = Figure("australia", 440, 300)
pos = {"WA": (60, 130), "NT": (170, 50), "SA": (210, 160), "Q": (310, 60), "NSW": (340, 170), "V": (290, 250), "T": (380, 275)}
for a, b in [s.split() for s in ["WA NT", "WA SA", "NT SA", "NT Q", "SA Q", "SA NSW", "SA V", "Q NSW", "NSW V"]]:
    f.line(*pos[a], *pos[b], "muted")
for name, (x, y) in pos.items():
    f.box(x - 27, y - 18, 54, 36, name, style="accent" if name == "SA" else "plain", size=13)
f.save(CH)

f = Figure("alarm-network", 440, 270)
f.box(40, 20, 150, 46, "Burglary")
f.box(250, 20, 150, 46, "Earthquake")
f.box(145, 112, 150, 46, "Alarm", style="accent")
f.box(40, 204, 150, 46, "John calls")
f.box(250, 204, 150, 46, "Mary calls")
for a, b, c, d in [(115, 68, 190, 110), (325, 68, 250, 110), (190, 160, 115, 202), (250, 160, 325, 202)]:
    f.arrow(a, b, c, d)
f.save(CH)
