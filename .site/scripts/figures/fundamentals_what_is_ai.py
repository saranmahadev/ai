import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from figkit import Figure

CH = "Fundamentals/What Is AI"

f = Figure("ai-nesting", 440, 320)
f.rect(8, 8, 424, 304, "soft", 16); f.text(24, 34, "Artificial intelligence", anchor="start", bold=True)
f.text(24, 52, "also search, logic, hand-written rules", 12, "muted", "start")
f.rect(24, 66, 392, 232, "plain", 14); f.text(40, 92, "Machine learning", anchor="start", bold=True)
f.text(40, 110, "also trees, linear models, clustering", 12, "muted", "start")
f.rect(40, 124, 360, 160, "soft", 12); f.text(56, 150, "Deep learning", anchor="start", bold=True)
f.text(56, 168, "also image labelling, detection", 12, "muted", "start")
f.parts.append('<ellipse cx="330" cy="170" rx="70" ry="132" style="fill:none;stroke:var(--orange,#e8690f);stroke-width:2;stroke-dasharray:6 4"/>')
f.text(330, 214, "Generative AI", bold=True); f.text(330, 232, "named by output", 12, "muted")
f.save(CH)

f = Figure("rules-vs-learning", 440, 300)
f.text(12, 20, "Rules", anchor="start", bold=True)
f.box(12, 34, 120, 52, "A person", "knows how")
f.arrow(134, 60, 166, 60)
f.box(170, 34, 110, 52, "Program", "written", "accent")
f.arrow(282, 60, 314, 60)
f.box(318, 34, 110, 52, "Answers")
f.text(12, 130, "Learning", anchor="start", bold=True)
f.box(12, 144, 120, 52, "Examples", "input + answer")
f.box(12, 204, 120, 52, "Model", "and training")
f.arrow(134, 170, 168, 194); f.arrow(134, 230, 168, 206)
f.box(170, 174, 110, 52, "Program", "learned", "accent")
f.arrow(282, 200, 314, 200)
f.box(318, 174, 110, 52, "Answers")
f.box(170, 244, 110, 40, "New input", style="soft")
f.arrow(225, 242, 225, 228)
f.save(CH + "/Rules vs Learning")

CH_H = CH + "/A Short History of AI"
f = Figure("ai-timeline", 440, 468)
X = 92
def y(i): return 26 + i * 34
events = [("1943", "A neuron as a logic unit"), ("1950", "Turing's imitation game"), ("1956", "Dartmouth names the field"),
          ("1958", "The perceptron learns"), ("1974", "First winter"), ("1980", "Expert systems go commercial"),
          ("1987", "Second winter"), ("1986", "Backpropagation spreads"), ("1997", "Deep Blue beats Kasparov"),
          ("2012", "AlexNet: deep learning wins"), ("2017", "The Transformer"), ("2020", "GPT-3 and AlphaFold 2"), ("2022", "ChatGPT")]
events[6], events[7] = events[7], events[6]
for i, (year, _) in enumerate(events):
    if _.endswith("winter"):
        f.rect(16, y(i) - 15, 408, 30, "soft", 6)
f.line(X, y(0), X, y(len(events) - 1), "crust", 3)
for i, (year, what) in enumerate(events):
    f.text(X - 16, y(i) + 5, year, 13, "muted", "end")
    f.dot(X, y(i), 5, "muted" if what.endswith("winter") else "orange")
    f.text(X + 18, y(i) + 5, what, 14, "ink", "start")
f.save(CH_H)

f = Figure("assistant-stack", 440, 372)
f.text(100, 20, "Built once", bold=True); f.text(332, 20, "On every request", bold=True)
for i, (t, s) in enumerate([("Data", "text, code, images"), ("Pretraining", "predict what comes next"), ("Tuning", "follow instructions"), ("Model", "fixed parameters")]):
    f.box(12, 36 + i * 86, 176, 60, t, s, "accent" if t == "Model" else "plain")
    if i < 3: f.arrow(100, 98 + i * 86, 100, 120 + i * 86)
f.box(236, 36, 192, 60, "Your request", "as tokens")
f.box(236, 122, 192, 60, "Retrieval", "adds relevant documents", "soft")
f.box(236, 208, 192, 60, "The model writes", "may call tools on the way", "accent")
f.box(236, 294, 192, 60, "Reply", "one token at a time")
f.arrow(332, 98, 332, 120); f.arrow(332, 184, 332, 206); f.arrow(332, 270, 332, 292)
f.line(190, 324, 212, 324); f.line(212, 324, 212, 238); f.arrow(212, 238, 234, 238)
f.save(CH)

f = Figure("learning-loop", 440, 236)
f.text(12, 20, "Build", anchor="start", bold=True)
f.box(12, 32, 118, 58, "Data", "past examples")
f.arrow(132, 61, 158, 61)
f.box(161, 32, 118, 58, "Learning", "find patterns")
f.arrow(281, 61, 307, 61)
f.box(310, 32, 118, 58, "Model", "the patterns", "accent")
f.line(369, 92, 369, 126); f.line(369, 126, 220, 126); f.arrow(220, 126, 220, 162)
f.text(12, 150, "Use", anchor="start", bold=True)
f.box(12, 164, 118, 58, "New input", "never seen")
f.arrow(132, 193, 158, 193)
f.box(161, 164, 118, 58, "Inference", "apply model")
f.arrow(281, 193, 307, 193)
f.box(310, 164, 118, 58, "Output", "or action")
f.save(CH)
