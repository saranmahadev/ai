import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

# 1. bootstrapping: Monte Carlo waits for the end, TD uses the next guess
f = Figure("bootstrap", 500, 215)
for i, x in enumerate(range(20, 420, 95)):
    f.box(x, 25, 74, 38, ["now", "next", "…", "…", "end"][i], style="accent" if i < 2 else "plain")
    if i: f.arrow(x - 21, 44, x - 2, 44)
f.arrow(94, 86, 60, 70)
f.text(100, 90, "TD: learn from the next guess, at once", 13, "orange", "start")
f.line(462, 140, 462, 170); f.line(462, 170, 57, 170); f.arrow(57, 170, 57, 72)
f.text(259, 190, "Monte Carlo: wait for the end, then learn", 13, "muted")
f.save("Reinforcement Learning/Learning from Experience")

# 2. actor and critic
f = Figure("actor-critic", 460, 210)
f.box(20, 20, 130, 50, "actor", "chooses the action", "accent")
f.box(300, 20, 130, 50, "world", "pays a reward")
f.box(160, 130, 140, 50, "critic", "what is usual here")
f.arrow(152, 45, 298, 45)
f.line(430, 72, 430, 155); f.arrow(430, 155, 302, 155)
f.arrow(158, 155, 90, 155)
f.arrow(85, 150, 85, 74)
f.text(225, 36, "action", 13, "muted"); f.text(366, 112, "reward, new state", 13, "muted")
f.text(120, 112, "surprise", 13, "orange")
f.save("Reinforcement Learning/Learning a Policy")

# 3. MCTS four steps
f = Figure("mcts", 470, 170)
for i, (t, s) in enumerate([("select", "best so far"), ("expand", "one new node"),
                            ("play out", "to the end"), ("back up", "carry it home")]):
    f.box(12 + i * 117, 40, 104, 56, t, s, "accent" if i == 0 else "plain", 12)
    if i: f.arrow(-5 + i * 117, 68, 10 + i * 117, 68)
f.line(440, 110, 440, 138); f.line(440, 138, 64, 138); f.arrow(64, 138, 64, 100)
f.text(252, 158, "repeat while there is time", 13, "muted")
f.save("Reinforcement Learning/Planning with a Model")

# 4. lost in the middle
f = Figure("middle", 460, 230)
X = lambda i: 50 + i * 36
Y = lambda a: 200 - (a - 0.5) * 300
f.line(40, 200, 440, 200); f.line(40, 200, 40, 25)
acc = [0.75, 0.68, 0.62, 0.58, 0.56, 0.56, 0.58, 0.62, 0.68, 0.73]
pts = [(X(i), Y(a)) for i, a in enumerate(acc)]
for a, b in zip(pts, pts[1:]):
    f.line(*a, *b, "orange", 2.5)
for x, y in pts: f.dot(x, y, 4)
f.text(50, 222, "answer near the start", 13, "muted", "start")
f.text(430, 222, "near the end", 13, "muted", "end")
f.text(244, 62, "answer in the middle", 13, "ink")
f.line(244, 72, 244, 168, "muted", 1)
f.text(48, 36, "accuracy", 13, "muted", "start")
f.save("LLMs/Context, Memory and Long-Range Behavior")
