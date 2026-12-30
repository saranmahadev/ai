"""Diagrams for Machine Learning: Linear Models."""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Machine Learning/Linear Models"

f = Figure("shapes", 440, 220)
def axes(cx):
    f.line(cx - 85, 120, cx + 85, 120, "muted", 1.5, True)
    f.line(cx, 200, cx, 30, "muted", 1.5, True)
def loop(pts, color, width=2.5):
    for a, b in zip(pts, pts[1:] + pts[:1]):
        f.line(round(a[0], 1), round(a[1], 1), round(b[0], 1), round(b[1], 1), color, width)
for cx, name in ((110, "ridge"), (330, "lasso")):
    axes(cx)
    f.text(cx, 216, name, 14, "ink", bold=True)
loop([(110 + 50 * math.cos(2 * math.pi * k / 48), 120 + 50 * math.sin(2 * math.pi * k / 48)) for k in range(48)], "ink")
loop([(380, 120), (330, 70), (280, 120), (330, 170)], "ink")
f.dot(145, 85, 6, "orange")
f.dot(330, 70, 6, "orange")
def arc(cx, cy, r, a0, a1):
    pts = [(cx + r * math.cos(a0 + (a1 - a0) * k / 16), cy + r * math.sin(a0 + (a1 - a0) * k / 16)) for k in range(17)]
    for a, b in zip(pts, pts[1:]):
        f.line(round(a[0], 1), round(a[1], 1), round(b[0], 1), round(b[1], 1), "orange", 1.5)
# loss contours centred on the unpenalised solution, each touching its region
arc(178, 52, math.hypot(33, 33), math.radians(75), math.radians(195))
arc(372, 44, math.hypot(42, 26), math.radians(95), math.radians(200))
f.dot(178, 52, 4, "muted"); f.dot(372, 44, 4, "muted")
f.text(184, 40, "best fit", 12, "muted", "start")
f.text(376, 28, "best fit", 12, "muted", "start")
f.save(CH)

f = Figure("margin", 440, 240)
f.line(100, 220, 300, 20, "ink", 2.5)
f.line(60, 200, 240, 20, "muted", 1.5)
f.line(160, 220, 340, 40, "muted", 1.5)
for x, y in ((60, 60), (100, 90), (40, 130), (130, 45), (70, 110)):
    f.dot(x, y, 6, "muted")
for x, y in ((320, 130), (360, 180), (300, 190), (390, 100), (340, 210)):
    f.dot(x, y, 6, "orange")
for x, y, c in ((150, 110, "muted"), (100, 160, "muted"), (250, 130, "orange"), (300, 80, "orange")):
    f.dot(x, y, 6, c)
    f.dot(x, y, 2, "card")
f.text(232, 16, "street edge", 12, "muted", "end")
f.text(220, 236, "ringed: support vectors", 12, "ink", "middle")
f.save(CH + "/Support Vector Machines")
