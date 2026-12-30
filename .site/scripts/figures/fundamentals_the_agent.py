"""Diagrams for AI Fundamentals: The Agent."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Fundamentals/The Agent"

f = Figure("agent-loop", 440, 220)
f.box(12, 70, 130, 80, "Environment", "the world", "soft")
f.rect(228, 24, 200, 172)
f.text(328, 46, "Agent", bold=True)
f.box(248, 58, 160, 34, "Sensors", size=13)
f.box(248, 104, 160, 34, "Decide", style="accent", size=13)
f.box(248, 150, 160, 34, "Actuators", size=13)
f.line(77, 68, 77, 40); f.arrow(77, 40, 224, 40)
f.text(150, 31, "percepts", 12, "muted")
f.line(246, 180, 77, 180); f.arrow(77, 180, 77, 154)
f.text(150, 198, "actions", 12, "muted")
f.save(f"{CH}/Agents and Environments")

def room(lag, steps=40):
    temps, temp = [], 16.0
    for t in range(steps):
        seen = temps[t - 1 - lag] if t - 1 - lag >= 0 else 16.0
        temp += (2.0 if seen < 20 else 0.0) - 1.0
        temps.append(temp)
    return temps

f = Figure("thermostat-delay", 440, 250)
x = lambda t: 46 + t * 9.6
y = lambda temp: 212 - (temp - 14) * 15
for temp in (15, 20, 25):
    f.line(46, y(temp), 424, y(temp), "crust" if temp != 20 else "muted", 1 if temp != 20 else 1.5)
    f.text(38, y(temp) + 4, f"{temp}°", 12, "muted", "end")
for lag, color, width in ((5, "orange", 2.5), (0, "ink", 2)):
    temps = room(lag)
    for t in range(len(temps) - 1):
        f.line(round(x(t), 1), y(temps[t]), round(x(t + 1), 1), y(temps[t + 1]), color, width)
f.line(60, 20, 84, 20, "ink", 2); f.text(90, 24, "no delay", 12, "muted", "start")
f.line(180, 20, 204, 20, "orange", 2.5); f.text(210, 24, "delay of 5 steps", 12, "muted", "start")
f.text(235, 240, "time", 12, "muted")
f.save(CH)

f = Figure("belief-update", 440, 220)
for i, (label, p) in enumerate([("start", 0.50), ('"open"', 0.73), ('"open"', 0.88), ('"closed"', 0.67)]):
    left = 56 + i * 96
    f.rect(left, 24, 56, 150, "soft", 6)
    f.rect(left, round(174 - 150 * p, 1), 56, round(150 * p, 1), "fill", 6)
    f.text(left + 28, round(174 - 150 * p - 6, 1) if p < 0.85 else 17, f"{round(p * 100)}%", 13, bold=True)
    f.text(left + 28, 194, label, 12, "muted")
f.text(220, 213, "chance the door is open, after each sensor reading", 12, "muted")
f.save(f"{CH}/State and Representation")
